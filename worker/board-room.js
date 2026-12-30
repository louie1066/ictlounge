// Snakes and Ladders: two players on two devices (a Cloudflare Durable Object). Every game code has its own BoardRoom. It makes the
// board, rolls the dice and marks the answers with js/snakes-engine.js, the same rules a game on one screen uses, and tells both
// screens what happened. The right answer is never sent before the player has answered.
//
// Addresses: POST /api/board makes a game, /api/board/<code>/ws joins it. Seat 0 is the host, seat 1 the player who joins.
// What is stored: the questions, two names, two characters and the score, only while the game is open. Everything is deleted when
// a player leaves, 30 minutes after the code was made if nobody joins, or 2 hours after the last move. No IP address is kept.
import { DurableObject } from "cloudflare:workers";
import { cleanQuiz } from "./quiz-room.js";
import "../js/player-names.js";    // globalThis.PlayerNames
import "../js/snakes-engine.js";   // globalThis.SnakesEngine

const Names = globalThis.PlayerNames, Engine = globalThis.SnakesEngine;
const CHARACTERS = 14, NAME = 15, MAX_QUESTIONS = 100, MAX_IMAGE = 160000, MAX_MESSAGE = 400000;   // CHARACTERS: how many are in js/snakes-characters.js
const LIMITS = [0, 10, 15, 20, 30, 45, 60, 90, 120], LATE_MS = 3000;   // seconds to answer; allowance for a slow connection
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
    for (let i = 0; i < 6; i++) {
      const code = String(100000 + random(900000)), token = await env.BOARD_ROOM.get(env.BOARD_ROOM.idFromName(code)).create(code);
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
    });
  }

  // room = { code, seats: [{ token, name, char, ready }, ...], loaded: the questions are here, game, seq: counts what has happened, again: [] }
  async create(code) {
    if (this.room) return null;   // this code is in use
    this.room = { code, seats: [this.seat(), null], loaded: false, game: null, seq: 0, again: [false, false] };
    await this.save(WAIT_MS);
    return this.room.seats[0].token;
  }
  seat() { return { token: secret(), name: "", char: -1, ready: false }; }
  async save(life = this.room.seats[1] ? IDLE_MS : WAIT_MS) {
    await this.ctx.storage.put("room", this.room);
    await this.ctx.storage.setAlarm(Date.now() + life);
  }

  async fetch() {
    const [client, server] = Object.values(new WebSocketPair());
    if (this.ctx.getWebSockets().length >= 8) return json({ error: "full" }, 503);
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
    const r = this.room, open = this.open(without), here = new Set(open.map((ws) => this.seatOf(ws))), g = r.game;
    const data = { t: "state", code: r.code, loaded: r.loaded, seq: r.seq, again: r.again, event: event || null, now: Date.now(),
      seats: r.seats.map((s, i) => (s ? { name: s.name, char: s.char, ready: s.ready, on: here.has(i) } : null)),
      game: g && { board: g.board, players: g.players, turn: g.turn, phase: g.phase, bonus: g.bonus, dice: g.dice, winner: g.winner, started: g.started, ended: g.ended, ask: Engine.asked(g, this.questions) } };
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
    const me = r.seats[at], other = r.seats[1 - at], g = r.game, playing = g && g.phase !== "end", no = (why) => this.send(ws, { t: "no", why });

    if (m.t === "leave") return this.close("left", ws);
    if (at === 0 && !playing && m.t === "quiz") {   // the host's questions, before a game or between two games
      const quiz = cleanQuiz(m.quiz, MAX_QUESTIONS);
      if (!quiz || quiz.questions.some((q) => q.options.length !== 4)) return no("quiz");
      await this.ctx.storage.delete([...(await this.ctx.storage.list({ prefix: "img:" })).keys()]);
      this.questions = quiz.questions; r.limit = LIMITS.includes(m.limit) ? m.limit : 0; r.loaded = false; r.game = null; r.again = [false, false];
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
      return this.begin();
    }
    if (at === 0 && g && g.phase === "end" && m.t === "changing") return this.tell({ kind: "changing" });

    if (!g && m.t === "pick" && !me.ready) {   // holds a character. The first message to arrive gets it.
      if (!Number.isInteger(m.c) || m.c < 0 || m.c >= CHARACTERS) return;
      if (other && other.char === m.c) { no("taken"); return this.tell(null, null, ws); }
      me.char = m.c;
      await this.save();
      return this.tell();
    }
    if (!g && m.t === "ready" && !me.ready) {
      const typed = Names.check(m.name, NAME);
      if (typed.why) return no(typed.why);
      if (typed.name && other && other.name && same(typed.name, other.name)) return no("same");
      me.name = typed.name || Names.madeUp(new Set(other && other.name ? [other.name.toLowerCase()] : []), random);
      if (me.char < 0) do me.char = random(CHARACTERS); while (other && other.char === me.char);
      me.ready = true;
      return this.begin();
    }

    if (playing && g.phase === "question" && m.n === r.seq && m.t === "late" && g.ask.until) {   // time is up
      if (g.turn !== at && Date.now() < g.ask.until) return;   // the other player can only say so once the time has really gone
      const event = Engine.answer(g, this.questions, -1);
      event.kind = "answer"; r.seq += 1;
      await this.save();
      return this.tell(event);
    }

    if (playing && g.turn === at && m.n === r.seq) {   // m.n stops a double click counting twice
      const event = m.t === "roll" ? Engine.roll(g, this.questions, random, Date.now()) : m.t === "answer" ? Engine.answer(g, this.questions, g.ask && g.ask.until && Date.now() > g.ask.until + LATE_MS ? -1 : m.c) : null;
      if (!event) return;
      if (m.t === "roll") event.kind = "roll:" + event.kind; else event.kind = "answer";
      r.seq += 1;
      await this.save();
      this.tell(event);
      return this.picture(this.open());
    }
    if (g && g.phase === "end" && m.t === "again" && r.loaded) {   // both players have to want another game
      r.again[at] = true;
      if (r.again[1 - at]) return this.begin(g);
      await this.save();
      return this.tell();
    }
  }

  async join(ws, m) {
    const r = this.room;
    let at = r.seats.findIndex((s) => s && s.token === m.token);
    if (at < 0) {
      if (r.seats[1]) return this.bye(ws, "full");
      r.seats[1] = this.seat(); at = 1;
      await this.save();
    }
    this.open().forEach((old) => { if (this.seatOf(old) === at) this.bye(old, "moved"); });
    ws.serializeAttachment({ seat: at });
    this.tell();
    return this.picture([ws]);
  }

  // Starts a game when both players are ready and the questions are here. Otherwise it only passes on the news.
  async begin(old) {
    const r = this.room, go = r.loaded && r.seats.every((s) => s && s.ready);
    if (go) {
      r.game = Engine.newGame(r.seats, this.questions.length, random, Date.now(), old, r.limit || 0);
      r.seq += 1; r.again = [false, false];
    }
    await this.save();
    this.tell(go ? { kind: "start" } : null);
  }

  // Ends the game for both and deletes everything that was stored.
  async close(why, quiet) {
    this.ctx.getWebSockets().forEach((ws) => this.bye(ws, ws === quiet ? "bye" : why));
    this.room = null; this.questions = [];
    await this.ctx.storage.deleteAlarm();
    await this.ctx.storage.deleteAll();
  }
  async alarm() { if (this.room) await this.close("expired"); }
  async webSocketClose(ws) { if (this.room && this.seatOf(ws) >= 0) this.tell(null, ws); }
  async webSocketError(ws) { return this.webSocketClose(ws); }
}
