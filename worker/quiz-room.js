// Blast Off Quiz: one live game (a Cloudflare Durable Object). Every game code has its own QuizRoom, which keeps the host's screen
// and all the players in step over WebSockets. It marks the answers itself, so the right answer is never sent to a player early.
//
// Parts of this file:
//   1. Limits and small helpers (cleaning text; names and the name filter are in js/player-names.js)
//   2. handleGame: the web addresses (POST /api/game makes a game, /api/game/<code>/ws joins it)
//   3. QuizRoom: storage, messages from the host, messages from players, marking, the end of a game
//
// What is stored: the quiz, nicknames, answers and scores, only while the game is open. All of it is deleted when the host closes
// the game, 20 minutes after the final scores, or 2 hours after the start. No IP address or other detail about a player is kept.
import { DurableObject } from "cloudflare:workers";
import "../js/player-names.js";   // made-up names and the name filter, shared with the board game: globalThis.PlayerNames

/* ---------- 1. Limits and helpers ---------- */

const MAX_PLAYERS = 50, MAX_QUESTIONS = 30, MAX_IMAGE = 160000, MAX_MESSAGE = 200000;
const SETUP_MS = 10 * 60e3, GAME_MS = 2 * 3600e3, AFTER_MS = 20 * 60e3;
const READ_MS = 4000;        // the question is shown for this long before the answers open
const GRACE_MS = 400;        // allows for a slow connection at the end of the timer
const POINTS = 1000, SPEED = 500, MISSION = 0.6;   // right answer, most speed points, share of right answers the class needs

const text = (v, max) => String(v == null ? "" : v).replace(/[\u0000-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]+/g, " ").replace(/\s+/g, " ").trim().slice(0, max);
const random = (n) => { const b = new Uint32Array(1); crypto.getRandomValues(b); return b[0] % n; };
const secret = () => crypto.randomUUID().replace(/-/g, "");

// Returns a checked copy of the host's quiz, or null when something is wrong with it.
// Snakes and Ladders (worker/board-room.js) uses it too, with its own limit.
export function cleanQuiz(raw, most = MAX_QUESTIONS) {
  if (!raw || !Array.isArray(raw.questions) || !raw.questions.length || raw.questions.length > most) return null;
  const questions = [];
  for (const q of raw.questions) {
    const options = Array.isArray(q && q.options) ? q.options.map((o) => text(o, 120)) : [];
    const secs = Math.round(Number(q && q.secs)) || 20;
    if (!text(q && q.q, 240) || options.length < 2 || options.length > 4 || options.some((o) => !o)) return null;
    if (!Number.isInteger(q.correct) || q.correct < 0 || q.correct >= options.length) return null;
    questions.push({ q: text(q.q, 240), options, correct: q.correct, secs: Math.min(120, Math.max(5, secs)), explain: text(q.explain, 300), cat: text(q.cat, 60), alt: text(q.alt, 160) });
  }
  return { title: text(raw.title, 80) || "Quiz", questions };
}

/* ---------- 2. Web addresses ---------- */

const json = (data, status = 200) => new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });

export async function handleGame(request, env) {
  const url = new URL(request.url), origin = request.headers.get("Origin");
  if (!origin || new URL(origin).host !== url.host) return json({ error: "origin" }, 403);   // only pages on this site

  if (url.pathname === "/api/game") {
    if (request.method !== "POST") return json({ error: "method" }, 405);
    if (env.GAME_LIMIT) {   // stops one connection making hundreds of games
      const { success } = await env.GAME_LIMIT.limit({ key: request.headers.get("CF-Connecting-IP") || "local" });
      if (!success) return json({ error: "busy" }, 429);
    }
    for (let i = 0; i < 6; i++) {
      const code = String(100000 + random(900000));
      const hostKey = await env.QUIZ_ROOM.get(env.QUIZ_ROOM.idFromName(code)).create(code);
      if (hostKey) return json({ code, hostKey });
    }
    return json({ error: "busy" }, 503);
  }

  const m = /^\/api\/game\/(\d{6})\/ws$/.exec(url.pathname);
  if (!m) return json({ error: "not found" }, 404);
  if (request.headers.get("Upgrade") !== "websocket") return json({ error: "websocket" }, 426);
  return env.QUIZ_ROOM.get(env.QUIZ_ROOM.idFromName(m[1])).fetch(request);
}

/* ---------- 3. One game ---------- */

export class QuizRoom extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.game = null; this.quiz = null; this.players = new Map();
    // Answers the browser's "ping" without waking the game, which keeps school networks from dropping quiet connections.
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair("ping", "pong"));
    ctx.blockConcurrencyWhile(async () => {   // the game may have been asleep, so read it back
      this.game = (await ctx.storage.get("game")) || null;
      if (!this.game) return;
      this.quiz = (await ctx.storage.get("quiz")) || null;
      for (const p of (await ctx.storage.list({ prefix: "p:" })).values()) this.players.set(p.id, p);
    });
  }

  async create(code) {
    if (this.game) return null;   // this code is in use
    this.game = { code, hostKey: secret(), phase: "setup", n: -1, openAt: 0, endAt: 0, expires: Date.now() + SETUP_MS, locked: false, madeUp: false, right: 0, asked: 0 };
    await this.save();
    return this.game.hostKey;
  }

  // Saves the game and sets the alarm for whichever comes first: the end of the question or the end of the game.
  async save() {
    const g = this.game;
    await this.ctx.storage.put("game", g);
    await this.ctx.storage.setAlarm(g.phase === "question" ? Math.min(g.endAt + GRACE_MS, g.expires) : g.expires);
  }
  savePlayer(p) { return this.ctx.storage.put("p:" + p.id, p); }

  async alarm() {
    const g = this.game;
    if (!g) return;
    if (Date.now() >= g.expires) return this.close("expired");
    if (g.phase === "question" && Date.now() >= g.endAt) return this.reveal();
    return this.save();
  }

  async fetch() {
    const [client, server] = Object.values(new WebSocketPair());
    if (this.ctx.getWebSockets().length > MAX_PLAYERS * 3) return json({ error: "full" }, 503);
    this.ctx.acceptWebSocket(server);
    server.serializeAttachment({ role: "new" });
    return new Response(null, { status: 101, webSocket: client });
  }

  /* --- sending --- */
  send(ws, data) { try { ws.send(JSON.stringify(data)); } catch (e) { /* already closed */ } }
  sockets(role, id) {
    return this.ctx.getWebSockets().filter((ws) => {
      const a = ws.deserializeAttachment() || {};
      return ws.readyState === 1 && a.role === role && (id === undefined || a.id === id);
    });
  }
  toHost(data) { this.sockets("host").forEach((ws) => this.send(ws, data)); }
  bye(ws, why) { this.send(ws, { t: "bye", why }); ws.serializeAttachment({ role: "gone" }); try { ws.close(4000, why); } catch (e) { /* closed */ } }
  online() { return new Set(this.sockets("player").map((ws) => ws.deserializeAttachment().id)); }

  /* --- what each screen is told --- */
  crew() { const on = this.online(); return [...this.players.values()].map((p) => ({ id: p.id, name: p.name, ship: p.ship, on: on.has(p.id) })); }
  sendCrew() {
    this.toHost({ t: "crew", players: this.crew(), locked: this.game.locked, max: MAX_PLAYERS });
    if (this.game.phase === "question") this.sendCount();   // someone joined or left in the middle of a question
  }
  sendCount() { this.toHost({ t: "count", a: this.answered(), of: this.players.size }); }
  // Does question n count for this player? p.from is the first one they are marked on, because players can join after the start.
  // Somebody who joins during a question may still answer it, and then it counts.
  counts(p, n) { return n >= (p.from || 0) || !!p.answers[n]; }
  ranked() { return [...this.players.values()].sort((a, b) => b.score - a.score || b.right - a.right || a.ms - b.ms); }
  answered() { return [...this.players.values()].filter((p) => p.answers[this.game.n]).length; }
  boosts() { return Math.max(1, Math.round(this.quiz.questions.length / 4)); }

  async questionMsg() {
    const g = this.game, q = this.quiz.questions[g.n], now = Date.now();
    return { t: "q", n: g.n, total: this.quiz.questions.length, q: q.q, cat: q.cat, options: q.options, alt: q.alt, img: (await this.ctx.storage.get("img:" + g.n)) || "",
      secs: q.secs, wait: Math.max(0, g.openAt - now), left: Math.max(0, g.endAt - now) };
  }
  hostReveal() {
    const g = this.game, q = this.quiz.questions[g.n], counts = q.options.map(() => 0);
    let boosted = 0;
    this.players.forEach((p) => { const a = p.answers[g.n]; if (a && a.c >= 0) { counts[a.c]++; if (a.b) boosted++; } });
    return { t: "reveal", n: g.n, total: this.quiz.questions.length, correct: q.correct, counts, boosted, explain: q.explain, q: q.q, cat: q.cat, options: q.options, players: [...this.players.values()].filter((p) => this.counts(p, g.n)).length,
      board: this.ranked().slice(0, 8).map((p) => ({ id: p.id, name: p.name, ship: p.ship, score: p.score, gain: (p.answers[g.n] || {}).p || 0, streak: p.streak })),
      fuel: g.asked ? g.right / g.asked : 0, mission: MISSION };
  }
  playerReveal(p) {
    const g = this.game, q = this.quiz.questions[g.n], a = p.answers[g.n];
    return { t: "result", n: g.n, total: this.quiz.questions.length, late: !this.counts(p, g.n), answered: !!(a && a.c >= 0), right: !!(a && a.c === q.correct), boosted: !!(a && a.b), gain: a ? a.p : 0,
      answer: q.options[q.correct], options: q.options, correct: q.correct, choice: a ? a.c : -1, explain: q.explain, score: p.score, streak: p.streak, rank: this.ranked().indexOf(p) + 1, of: this.players.size };
  }
  hostEnd() {
    const g = this.game;
    return { t: "end", title: this.quiz.title, fuel: g.asked ? g.right / g.asked : 0, mission: MISSION,
      questions: this.quiz.questions.map((q, i) => {
        const here = [...this.players.values()].filter((p) => this.counts(p, i)), got = here.map((p) => p.answers[i]);
        return { q: q.q, options: q.options, correct: q.correct, played: i <= g.n, of: here.length, right: got.filter((a) => a && a.c === q.correct).length };
      }),
      results: this.ranked().map((p) => ({ id: p.id, name: p.name, ship: p.ship, score: p.score, right: p.right,
        answers: this.quiz.questions.map((q, i) => (p.answers[i] ? p.answers[i].c : this.counts(p, i) ? -1 : -2)) })) };   // -1: no answer, -2: joined later
  }
  playerEnd(p) {
    const g = this.game;
    return { t: "end", rank: this.ranked().indexOf(p) + 1, of: this.players.size, score: p.score, right: p.right, total: this.quiz.questions.filter((q, i) => i <= g.n && this.counts(p, i)).length, fuel: g.asked ? g.right / g.asked : 0, mission: MISSION };
  }
  // The current screen, sent when a host or player connects or reconnects.
  async now(ws, player) {
    const g = this.game;
    if (player) this.send(ws, { t: "you", id: player.id, token: player.token, name: player.name, ship: player.ship, score: player.score, boosts: player.boosts, title: this.quiz.title });
    else { this.send(ws, { t: "room", code: g.code, title: this.quiz ? this.quiz.title : "", phase: g.phase, total: this.quiz ? this.quiz.questions.length : 0 }); this.sendCrew(); }
    if (g.phase === "question") {
      this.send(ws, await this.questionMsg());
      if (!player) this.send(ws, { t: "count", a: this.answered(), of: this.players.size });
      else if (player.answers[g.n]) this.send(ws, { t: "locked", c: player.answers[g.n].c, b: player.answers[g.n].b });
    } else if (g.phase === "reveal") this.send(ws, player ? this.playerReveal(player) : this.hostReveal());
    else if (g.phase === "end") this.send(ws, player ? this.playerEnd(player) : this.hostEnd());
  }

  /* --- messages in --- */
  async webSocketMessage(ws, raw) {
    let m;
    if (typeof raw !== "string" || raw.length > MAX_MESSAGE) return this.bye(ws, "size");
    try { m = JSON.parse(raw); } catch (e) { return; }
    if (!m || typeof m !== "object") return;
    const g = this.game, who = ws.deserializeAttachment() || {};
    if (!g) return this.bye(ws, "nogame");
    if (who.role === "new") return m.t === "host" ? this.joinHost(ws, m) : m.t === "join" ? this.joinPlayer(ws, m) : m.t === "resume" ? this.resume(ws, m) : undefined;
    if (who.role === "host") return this.fromHost(ws, m);
    const p = who.role === "player" && this.players.get(who.id);
    if (p) return this.fromPlayer(ws, m, p);
  }

  async joinHost(ws, m) {
    if (m.key !== this.game.hostKey) return this.bye(ws, "nogame");
    this.sockets("host").forEach((old) => this.bye(old, "moved"));
    ws.serializeAttachment({ role: "host" });
    return this.now(ws);
  }

  async joinPlayer(ws, m) {
    const g = this.game, no = (why) => this.send(ws, { t: "no", why });
    if (g.phase === "setup" || g.phase === "end") return this.bye(ws, "nogame");
    if (g.locked) return no("locked");
    if (g.phase === "reveal" && g.n + 1 >= this.quiz.questions.length) return no("over");   // no questions left to answer
    if (this.players.size >= MAX_PLAYERS) return no("full");
    const taken = new Set([...this.players.values()].map((p) => p.name.toLowerCase()));
    let name = "";
    if (g.madeUp) {
      name = globalThis.PlayerNames.madeUp(taken, random);   // 256 names, 50 players at most
    } else {
      const typed = globalThis.PlayerNames.check(m.name);   // the filter needs the name as it was typed
      if (typed.why || !typed.name) return no(typed.why || "name");
      name = typed.name;
      for (let i = 2, base = name.slice(0, 13).trim(); taken.has(name.toLowerCase()); i++) name = base + " " + i;
    }
    const p = { id: secret().slice(0, 10), token: secret(), name, ship: Math.abs(Math.trunc(Number(m.ship)) || 0) % 48, score: 0, right: 0, ms: 0, streak: 0, boosts: this.boosts(), answers: {}, from: g.n + 1 };
    this.players.set(p.id, p);
    await this.savePlayer(p);
    ws.serializeAttachment({ role: "player", id: p.id });
    await this.now(ws, p);
    this.sendCrew();
  }

  async resume(ws, m) {
    const p = this.players.get(m.id);
    if (!p && (this.game.phase === "setup" || this.game.phase === "end")) return this.bye(ws, "nogame");
    if (!p || p.token !== m.token) return this.send(ws, { t: "rejoin", madeUp: this.game.madeUp });
    this.sockets("player", p.id).forEach((old) => this.bye(old, "moved"));
    ws.serializeAttachment({ role: "player", id: p.id });
    await this.now(ws, p);
    this.sendCrew();
  }

  async fromHost(ws, m) {
    const g = this.game;
    if (m.t === "quiz" && g.phase === "setup") {
      const quiz = cleanQuiz(m.quiz);
      if (!quiz) return this.send(ws, { t: "badquiz" });
      this.quiz = quiz; g.madeUp = !!m.madeUp;
      await this.ctx.storage.put("quiz", quiz);
    } else if (m.t === "img" && g.phase === "setup" && this.quiz) {   // pictures come one at a time, because they are big
      if (this.quiz.questions[m.i] && typeof m.data === "string" && m.data.length <= MAX_IMAGE && /^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(m.data)) await this.ctx.storage.put("img:" + m.i, m.data);
    } else if (m.t === "ready" && g.phase === "setup" && this.quiz) {
      g.phase = "lobby"; g.expires = Date.now() + GAME_MS;
      await this.save();
      await this.now(ws);
    } else if (m.t === "next" && (g.phase === "lobby" || g.phase === "reveal") && m.n === g.n && this.players.size) {   // m.n stops a double click skipping a question
      if (g.n + 1 >= this.quiz.questions.length) return this.finish();
      g.n += 1; g.phase = "question"; g.openAt = Date.now() + READ_MS; g.endAt = g.openAt + this.quiz.questions[g.n].secs * 1000;
      await this.save();
      const q = await this.questionMsg();
      this.toHost(q);
      this.sockets("player").forEach((s) => this.send(s, q));
      this.toHost({ t: "count", a: 0, of: this.players.size });
    } else if (m.t === "show" && g.phase === "question" && m.n === g.n) {
      return this.reveal();
    } else if (m.t === "finish" && g.phase === "reveal") {
      return this.finish();
    } else if (m.t === "lock") {
      g.locked = !!m.on; await this.save(); this.sendCrew();
    } else if (m.t === "kick" && this.players.has(m.id)) {
      this.sockets("player", m.id).forEach((s) => this.bye(s, "kicked"));
      this.players.delete(m.id);
      await this.ctx.storage.delete("p:" + m.id);
      this.sendCrew();
      if (g.phase === "question") return this.checkAll();
    } else if (m.t === "close") {
      return this.close("closed");
    }
  }

  async fromPlayer(ws, m, p) {
    const g = this.game;
    if (m.t === "ship" && g.phase === "lobby") {
      p.ship = Math.abs(Math.trunc(Number(m.ship)) || 0) % 48;
      await this.savePlayer(p); this.sendCrew();
    } else if (m.t === "answer" && g.phase === "question" && m.n === g.n && !p.answers[g.n]) {
      const q = this.quiz.questions[g.n], now = Date.now();
      if (!Number.isInteger(m.c) || m.c < 0 || m.c >= q.options.length || now < g.openAt - 250 || now > g.endAt + GRACE_MS) return;
      const boost = !!m.boost && p.boosts > 0;
      if (boost) p.boosts -= 1;
      p.answers[g.n] = { c: m.c, b: boost, ms: Math.min(q.secs * 1000, Math.max(0, now - g.openAt)), p: 0 };
      await this.savePlayer(p);
      this.send(ws, { t: "locked", c: m.c, b: boost, boosts: p.boosts });
      this.toHost({ t: "count", a: this.answered(), of: this.players.size });
      return this.checkAll();
    }
  }

  // Shows the answer early when every connected player has answered.
  checkAll() {
    const on = this.online();
    if (on.size && [...on].every((id) => { const p = this.players.get(id); return !p || p.answers[this.game.n]; })) return this.reveal();
  }

  // Marks the question. Right: 1,000 points, plus up to 500 for speed. A booster doubles the 1,000, but a boosted wrong answer loses 1,000.
  async reveal() {
    const g = this.game, q = this.quiz.questions[g.n];
    if (g.phase !== "question") return;
    g.phase = "reveal";
    for (const p of this.players.values()) {
      const a = p.answers[g.n], right = !!a && a.c === q.correct;
      if (this.counts(p, g.n)) g.asked += 1;   // someone who has just joined does not cost the class fuel
      if (right) {
        g.right += 1; p.right += 1; p.streak += 1;
        a.p = POINTS * (a.b ? 2 : 1) + Math.round(SPEED * (1 - a.ms / (q.secs * 1000)));
      } else {
        p.streak = 0;
        if (a && a.b) a.p = -Math.min(POINTS, p.score);   // a score never goes below 0
      }
      if (a) { p.score += a.p; p.ms += a.ms; }
      this.savePlayer(p);
    }
    await this.save();
    this.toHost(this.hostReveal());
    this.players.forEach((p) => { const msg = this.playerReveal(p); this.sockets("player", p.id).forEach((s) => this.send(s, msg)); });
  }

  async finish() {
    const g = this.game;
    g.phase = "end"; g.expires = Math.min(g.expires, Date.now() + AFTER_MS);
    await this.save();
    this.toHost(this.hostEnd());
    this.players.forEach((p) => { const msg = this.playerEnd(p); this.sockets("player", p.id).forEach((s) => this.send(s, msg)); });
  }

  // Ends the game for everyone and deletes everything that was stored.
  async close(why) {
    this.ctx.getWebSockets().forEach((ws) => this.bye(ws, why));
    this.game = null; this.quiz = null; this.players.clear();
    await this.ctx.storage.deleteAlarm();
    await this.ctx.storage.deleteAll();
  }

  async webSocketClose(ws) {
    const who = ws.deserializeAttachment() || {};
    if (who.role !== "player" || !this.game) return;
    this.sendCrew();
    if (this.game.phase === "question") return this.checkAll();
  }
  async webSocketError(ws) { return this.webSocketClose(ws); }
}
