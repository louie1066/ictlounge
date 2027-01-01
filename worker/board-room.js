// Penalty Shootout uses the same rooms (POST /api/board?game=penalty): 2 players, with the rules in js/penalty-engine.js.
// Archery Quiz too (POST /api/board?game=archery&players=3): 2 to 4 players, with the rules in js/archery-engine.js. players: how many can join.
// Snakes and Ladders: 2 to 4 players, each on their own device (a Cloudflare Durable Object). Every game code has its own BoardRoom. It makes the
// board, rolls the dice and marks the answers with js/snakes-engine.js, the same rules a game on one screen uses, and tells every
// screen what happened. The right answer is never sent before the player has answered.
//
// Addresses: POST /api/board makes a game, /api/board/<code>/ws joins it. Seat 0 is the host, who starts the game.
// If a player leaves a game of 3 or 4, the others carry on. If the host leaves, the next player becomes seat 0.
// What is stored: the questions, the names, characters and scores, only while the game is open. Everything is deleted when
// fewer than two players are left, 30 minutes after the code was made if nobody joins, or 2 hours after the last move. No IP address is kept.
import { DurableObject } from "cloudflare:workers";
import { cleanQuiz } from "./quiz-room.js";
import "../js/player-names.js";    // globalThis.PlayerNames
import "../js/snakes-engine.js";   // globalThis.SnakesEngine
import "../js/penalty-engine.js";  // globalThis.PenaltyEngine
import "../js/archery-engine.js";  // globalThis.ArcheryEngine, after penalty-engine.js

const Names = globalThis.PlayerNames, Snakes = globalThis.SnakesEngine, Penalty = globalThis.PenaltyEngine, Archery = globalThis.ArcheryEngine;
const CHARACTERS = 16, NAME = 15, MAX_QUESTIONS = 100, MAX_IMAGE = 160000, MAX_MESSAGE = 400000;   // CHARACTERS: how many are in js/snakes-characters.js
const LIMITS = [0, 10, 15, 20, 30, 45, 60, 90, 120], LATE_MS = 3000;   // seconds to answer; allowance for a slow connection
const SEATS = 4, HOLD_MS = 15e3, AWAY_MS = 10e3, ROLL_MS = 20e3;   // most players; how long an answer stays up without a press; how long someone must be gone before the others can carry on
const WAIT_MS = 30 * 60e3, IDLE_MS = 2 * 3600e3;
const secret = () => crypto.randomUUID().replace(/-/g, "");
const random = (n) => { const b = new Uint32Array(1); crypto.getRandomValues(b); return b[0] % n; };
const json = (data, status = 200) => new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });
const same = (a, b) => a.normalize("NFKC").toLowerCase().replace(/\s+/g, "") === b.normalize("NFKC").toLowerCase().replace(/\s+/g, "");

export async function handleBoard(request, env) {
  const url = new URL(request.url), origin = request.headers.get("Origin");
  if (!origin || new URL(origin).host !== url.host) return json({ error: "origin" }, 403);   // only pages on this site
  if (env.BOARD_LIMIT) {   // high enough for a class sharing one school address, too low to guess codes quickly
    const { success } = await env.BOARD_LIMIT.limit({ key: request.headers.get("CF-Connecting-IP") || "local" });
    if (!success) return json({ error: "busy" }, 429);
  }
  if (url.pathname === "/api/board") {
    if (request.method !== "POST") return json({ error: "method" }, 405);
    const game = url.searchParams.get("game"), kind = game === "penalty" || game === "archery" ? game : "", players = Number(url.searchParams.get("players"));
    for (let i = 0; i < 6; i++) {
      const code = String(100000 + random(900000)), token = await env.BOARD_ROOM.get(env.BOARD_ROOM.idFromName(code)).create(code, kind, kind === "archery" && [2, 3, 4].includes(players) ? players : 0);
      if (token) return json({ code, token });
    }
    return json({ error: "busy" }, 503);
  }
  const m = /^\/api\/board\/(\d{6})\/ws$/.exec(url.pathname);
  if (!m) return json({ error: "not found" }, 404);
  if (request.headers.get("Upgrade") !== "websocket") return json({ error: "websocket" }, 426);
  return env.BOARD_ROOM.get(env.BOARD_ROOM.idFromName(m[1])).fetch(request);
}

export class BoardRoom extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.room = null; this.questions = [];
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair("ping", "pong"));
    ctx.blockConcurrencyWhile(async () => {   // the game may have been asleep, so read it back
      this.room = (await ctx.storage.get("room")) || null;
      this.questions = (await ctx.storage.get("questions")) || [];
      if (this.room) this.room.seats = this.room.seats.filter(Boolean);
    });
  }

  // room = { code, seats: [{ token, name, char, ready }, ...], loaded: the questions are here, game, seq: counts what has happened,
  //          again: [who wants another game], played: the first game has started, so nobody new can join, hold: { who, until } while an answer is on screen }
  get engine() { return this.room.kind === "penalty" ? Penalty : this.room.kind === "archery" ? Archery : Snakes; }
  get most() { return this.room.kind === "penalty" ? 2 : this.room.most || SEATS; }
  async create(code, kind, most) {   // kind: "" for Snakes and Ladders, "penalty" or "archery". most: how many can join (Archery Quiz), or 0
    if (this.room) return null;   // this code is in use
    this.room = { code, kind, most, seats: [this.seat(0)], loaded: false, game: null, seq: 0, again: [], played: false, hold: null };
    await this.save(WAIT_MS);
    return this.room.seats[0].token;
  }
  seat(col) { return { token: secret(), name: "", char: -1, ready: false, col, away: 0 }; }   // col: the player's colour, 0 to 3
  async save(life = this.room.seats[1] ? IDLE_MS : WAIT_MS) {
    if (this.room.seq !== this.room.sinceSeq) { this.room.sinceSeq = this.room.seq; this.room.since = Date.now(); }   // when this turn began
    await this.ctx.storage.put("room", this.room);
    await this.ctx.storage.setAlarm(Date.now() + life);
  }

  async fetch() {
    const [client, server] = Object.values(new WebSocketPair());
    if (this.ctx.getWebSockets().length >= 12) return json({ error: "full" }, 503);
    this.ctx.acceptWebSocket(server);
    server.serializeAttachment({ seat: -1 });
    return new Response(null, { status: 101, webSocket: client });
  }

  /* --- sending --- */
  seatOf(ws) { const a = ws.deserializeAttachment(); return a ? a.seat : -1; }
  send(ws, data) { try { ws.send(JSON.stringify(data)); } catch (e) { /* closed */ } }
  bye(ws, why) { this.send(ws, { t: "bye", why }); ws.serializeAttachment({ seat: -1 }); try { ws.close(4000, why); } catch (e) { /* closed */ } }
  open(without) { return this.ctx.getWebSockets().filter((ws) => ws !== without && ws.readyState === 1 && this.seatOf(ws) >= 0); }
  // Everyone gets the whole game each time, so a dropped connection never leaves the two screens out of step. "event" is what just happened.
  tell(event, without, only) {
    const Engine = this.engine, r = this.room, open = this.open(without), here = new Set(open.map((ws) => this.seatOf(ws))), g = r.game;
    const data = { t: "state", code: r.code, loaded: r.loaded, seq: r.seq, most: this.most, again: r.seats.map((s, i) => !!r.again[i]), played: !!r.played, hold: r.hold ? { who: r.hold.who, left: r.hold.until - Date.now() } : null, event: event || null, now: Date.now(),
      seats: r.seats.map((s, i) => ({ name: s.name, char: s.char, ready: s.ready, col: s.col, on: here.has(i), away: s.away ? Date.now() - s.away : 0 })),
      game: g && { board: g.board, players: g.players, turn: g.turn, phase: g.phase, bonus: g.bonus, dice: g.dice, winner: g.winner, started: g.started, ended: g.ended, ask: Engine.asked(g, this.questions), each: g.each, shot: Engine.ready ? Engine.ready(g) : undefined } };
    (only ? [only] : open).forEach((ws) => this.send(ws, Object.assign({ me: this.seatOf(ws), token: r.seats[this.seatOf(ws)].token }, data)));
  }
  async picture(sockets) {   // the picture of the question on screen, sent on its own because it is big
    const g = this.room.game, i = g && g.ask ? g.ask.i : -1, data = i >= 0 && this.questions[i].img && (await this.ctx.storage.get("img:" + i));
    if (data) sockets.forEach((ws) => this.send(ws, { t: "img", i, data }));
  }

  /* --- messages in --- */
  async webSocketMessage(ws, raw) {
    let m;
    if (typeof raw !== "string" || raw.length > MAX_MESSAGE) return this.bye(ws, "size");
    try { m = JSON.parse(raw); } catch (e) { return; }
    if (!m || typeof m !== "object") return;
    const r = this.room;
    if (!r) return this.bye(ws, "nogame");
    const at = this.seatOf(ws);
    if (at < 0) return m.t === "join" ? this.join(ws, m) : undefined;
    const Engine = this.engine, me = r.seats[at], others = r.seats.filter((s, i) => i !== at), g = r.game, playing = g && g.phase !== "end", no = (why) => this.send(ws, { t: "no", why });

    if (m.t === "leave") {
      if (!r.played) return at ? this.drop(at, "left", ws) : this.close("host", ws);
      return r.seats.length > 2 && (g || at) ? this.drop(at, "left", ws) : this.close("left", ws);
    }
    if (m.t === "without") {   // carry on without a player whose connection has been gone for a while
      const s = r.seats[m.i], here = this.open().some((x) => this.seatOf(x) === m.i);
      if (!s || here || !s.away || s.name !== m.name || Date.now() - s.away < AWAY_MS || !(r.played ? r.seats.length > 2 && (g || m.i) : at === 0)) return;
      return this.drop(m.i, "left");
    }
    if (at === 0 && !r.played && m.t === "start" && r.loaded) {   // the host starts the first game when everyone is ready
      const here = new Set(this.open().map((x) => this.seatOf(x)));
      if (r.seats.some((s, i) => !s.ready && here.has(i)) || r.seats.filter((s) => s.ready).length < 2) return;
      for (let i = r.seats.length - 1; i > 0; i--) if (!r.seats[i].ready) await this.drop(i, "left");   // someone who joined and went away
      return this.begin();
    }
    if (at === 0 && !playing && m.t === "quiz") {   // the host's questions, before a game or between two games
      const quiz = cleanQuiz(m.quiz, MAX_QUESTIONS);
      if (!quiz || quiz.questions.some((q) => q.options.length !== 4)) return no("quiz");
      const rules = (Engine.SETTINGS || Penalty.SETTINGS), each = rules.questions.includes(m.each) ? m.each : rules.usual;
      if (r.kind && quiz.questions.length < each * (r.played ? r.seats.length : this.most)) return no("quiz");   // no question is used twice in one game
      await this.ctx.storage.delete([...(await this.ctx.storage.list({ prefix: "img:" })).keys()]);
      this.questions = quiz.questions; r.limit = LIMITS.includes(m.limit) ? m.limit : 0; r.each = each; r.bounce = m.bounce === true; r.loaded = false; r.game = null; r.again = []; r.hold = null;
      await this.ctx.storage.put("questions", this.questions);
      await this.save();
      return this.tell({ kind: "changing" });
    }
    if (at === 0 && !playing && !r.loaded && m.t === "img") {
      if (!this.questions[m.i] || typeof m.data !== "string" || m.data.length > MAX_IMAGE || !/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(m.data)) return;
      this.questions[m.i].img = true;
      return this.ctx.storage.put("img:" + m.i, m.data);
    }
    if (at === 0 && !playing && !r.loaded && m.t === "loaded" && this.questions.length) {
      r.loaded = true;
      await this.ctx.storage.put("questions", this.questions);
      if (r.played) return this.begin();   // the next game starts by itself. The first one waits for the host.
      await this.save();
      return this.tell();
    }
    if (at === 0 && g && g.phase === "end" && m.t === "changing") return this.tell({ kind: "changing" });

    if (!g && m.t === "pick" && !me.ready) {   // holds a character. The first message to arrive gets it.
      if (!Number.isInteger(m.c) || m.c < 0 || m.c >= CHARACTERS) return;
      if (others.some((s) => s.char === m.c)) { no("taken"); return this.tell(null, null, ws); }
      me.char = m.c;
      await this.save();
      return this.tell();
    }
    if (!g && m.t === "ready" && !me.ready) {
      const typed = Names.check(m.name, NAME);
      if (typed.why) return no(typed.why);
      if (typed.name && others.some((s) => s.name && same(typed.name, s.name))) return no("same");
      me.name = typed.name || Names.madeUp(new Set(others.filter((s) => s.name).map((s) => s.name.toLowerCase())), random);
      if (me.char < 0) do me.char = random(CHARACTERS); while (others.some((s) => s.char === me.char));
      me.ready = true;
      await this.save();
      return this.tell();
    }

    if (playing && g.phase === "question" && m.n === r.seq && m.t === "late" && g.ask.until) {   // time is up
      if (g.turn !== at && Date.now() < g.ask.until) return;   // the other player can only say so once the time has really gone
      const event = Engine.answer(g, this.questions, -1);
      event.kind = "answer"; r.seq += 1; r.hold = { who: event.who, until: Date.now() + HOLD_MS };
      await this.save();
      return this.tell(event);
    }

    // Penalty Shootout and Archery Quiz: the shot was never taken, so the game takes it, as if the time limit had ended.
    if (playing && g.phase === "shot" && m.n === r.seq && m.t === "late" && g.turn !== at && Date.now() > g.shot.until + LATE_MS) {
      const event = Engine.shoot(g, NaN, NaN, Date.now());
      r.seq += 1; r.hold = null;
      await this.save();
      return this.tell(event);
    }

    // The player who answered presses the button and every screen moves on. After HOLD_MS any screen may ask, so nobody gets stuck.
    if (r.hold && m.t === "next" && m.n === r.seq && (at === r.hold.who || Date.now() >= r.hold.until)) {
      r.hold = null; r.seq += 1;
      await this.save();
      return this.tell({ kind: "next" });
    }

    // Snakes and Ladders: the player has not rolled in time and their own screen has not done it, so another screen may ask.
    const idle = playing && m.t === "idle" && !r.kind && !r.hold && g.players.length > 1 && Date.now() - r.since >= ROLL_MS;
    if (playing && m.n === r.seq && (idle || (g.turn === at && (!r.hold || r.hold.who === at)))) {   // m.n stops a double click counting twice
      const event = m.t === "roll" || idle ? Engine.roll(g, this.questions, random, Date.now()) : m.t === "answer" ? Engine.answer(g, this.questions, g.ask && g.ask.until && Date.now() > g.ask.until + LATE_MS ? -1 : m.c)
        : m.t === "shoot" && Engine.shoot ? (g.shot && Date.now() > g.shot.until + LATE_MS ? Engine.shoot(g, NaN, NaN, Date.now()) : Engine.shoot(g, m.aimed, m.powered, Date.now())) : null;
      if (!event) return;
      if (m.t === "roll" || idle) event.kind = "roll:" + event.kind; else if (m.t === "answer") event.kind = "answer";
      r.seq += 1; r.hold = event.kind === "answer" && g.phase !== "shot" ? { who: at, until: Date.now() + HOLD_MS } : null;
      await this.save();
      this.tell(event);
      return this.picture(this.open());
    }
    if (g && g.phase === "end" && m.t === "again" && r.loaded) {   // everyone has to want another game
      r.again[at] = true;
      if (r.seats.every((s, i) => r.again[i])) return this.begin(g);
      await this.save();
      return this.tell();
    }
  }

  async join(ws, m) {
    const r = this.room;
    if ((m.game || "") !== (r.kind || "")) return this.bye(ws, "nogame");   // a code from the other game
    let at = r.seats.findIndex((s) => s && s.token === m.token);
    if (at < 0) {
      if (r.played) return this.bye(ws, "started");
      if (r.seats.length >= this.most) return this.bye(ws, "full");
      at = r.seats.push(this.seat([0, 1, 2, 3].find((c) => !r.seats.some((s) => s.col === c)))) - 1;
    }
    r.seats[at].away = 0;
    await this.save();
    this.open().forEach((old) => { if (this.seatOf(old) === at) this.bye(old, "moved"); });
    ws.serializeAttachment({ seat: at });
    this.tell();
    return this.picture([ws]);
  }

  // Takes one player out. The others carry on, and the seats after it move up.
  async drop(i, why, quiet) {
    const Engine = this.engine, r = this.room, g = r.game, name = r.seats[i].name;
    this.ctx.getWebSockets().forEach((ws) => {
      const s = this.seatOf(ws);
      if (s === i) this.bye(ws, ws === quiet ? "bye" : why); else if (s > i) ws.serializeAttachment({ seat: s - 1 });
    });
    r.seats.splice(i, 1); r.again.splice(i, 1); r.seq += 1;
    if (g && g.phase !== "end") Engine.remove(g, i);   // the last game's card keeps everyone's score
    if (r.hold) { if (r.hold.who === i) r.hold = null; else if (r.hold.who > i) r.hold.who -= 1; }
    if (g && g.phase === "end" && r.loaded && r.seats.every((s, k) => r.again[k])) return this.begin(g);
    await this.save();
    this.tell({ kind: "left", name });
  }

  // Starts a game when everyone is ready and the questions are here. Otherwise it only passes on the news.
  async begin(old) {
    const Engine = this.engine, r = this.room, go = r.loaded && r.seats.length > 1 && r.seats.every((s) => s.ready);
    if (go) {
      r.game = Engine.newGame(r.seats, this.questions.length, random, Date.now(), old, r.limit || 0, r.each, !!r.bounce);
      r.seq += 1; r.again = []; r.hold = null; r.played = true;
    }
    await this.save();
    this.tell(go ? { kind: "start" } : null);
  }

  // Ends the game for everyone and deletes everything that was stored.
  async close(why, quiet) {
    this.ctx.getWebSockets().forEach((ws) => this.bye(ws, ws === quiet ? "bye" : why));
    this.room = null; this.questions = [];
    await this.ctx.storage.deleteAlarm();
    await this.ctx.storage.deleteAll();
  }
  async alarm() { if (this.room) await this.close("expired"); }
  async webSocketClose(ws) {
    const at = this.seatOf(ws), s = this.room && this.room.seats[at]; if (!s) return;
    s.away = Date.now(); await this.save();
    this.tell(null, ws);
  }
  async webSocketError(ws) { return this.webSocketClose(ws); }
}
