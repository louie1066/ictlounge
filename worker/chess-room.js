// Play Chess Against Deep Blue: two players on two devices (a Cloudflare Durable Object). Every game code has its own
// ChessRoom. It gives out the two seats, keeps the list of moves and passes it to both players. It only lets a player move on
// their own turn; each browser checks that the move itself is legal (js/deep-blue-game.js).
//
// What is stored: the moves and two random seat keys. No names, no IP addresses. The room is deleted after
// 15 minutes if nobody joins, or 2 hours after the last move.
import { DurableObject } from "cloudflare:workers";

const WAIT_MS = 15 * 60e3, IDLE_MS = 2 * 3600e3, MAX_MOVES = 1000;
const secret = () => crypto.randomUUID().replace(/-/g, "");
const code6 = () => { const b = new Uint32Array(1); crypto.getRandomValues(b); return String(100000 + (b[0] % 900000)); };
const json = (data, status = 200) => new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });

// POST /api/chess?colour=w|b makes a game. /api/chess/<code>/ws joins it.
export async function handleChess(request, env) {
  const url = new URL(request.url), origin = request.headers.get("Origin");
  if (!origin || new URL(origin).host !== url.host) return json({ error: "origin" }, 403);
  if (env.CHESS_LIMIT) {   // high enough for a class sharing one school address, too low to guess codes quickly
    const { success } = await env.CHESS_LIMIT.limit({ key: request.headers.get("CF-Connecting-IP") || "local" });
    if (!success) return json({ error: "busy" }, 429);
  }
  if (url.pathname === "/api/chess") {
    if (request.method !== "POST") return json({ error: "method" }, 405);
    const colour = url.searchParams.get("colour") === "b" ? "b" : "w";
    for (let i = 0; i < 6; i++) {
      const code = code6();
      const token = await env.CHESS_ROOM.get(env.CHESS_ROOM.idFromName(code)).create(colour);
      if (token) return json({ code, token });
    }
    return json({ error: "busy" }, 503);
  }
  const m = /^\/api\/chess\/(\d{6})\/ws$/.exec(url.pathname);
  if (!m) return json({ error: "not found" }, 404);
  if (request.headers.get("Upgrade") !== "websocket") return json({ error: "websocket" }, 426);
  return env.CHESS_ROOM.get(env.CHESS_ROOM.idFromName(m[1])).fetch(request);
}

export class ChessRoom extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.game = null;
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair("ping", "pong"));
    ctx.blockConcurrencyWhile(async () => { this.game = (await ctx.storage.get("game")) || null; });
  }

  async create(colour) {
    if (this.game) return null;   // this code is in use
    const other = colour === "w" ? "b" : "w";
    this.game = { seats: { [colour]: secret(), [other]: null }, moves: [], resigned: null, again: {}, round: 0 };
    await this.save(WAIT_MS);
    return this.game.seats[colour];
  }

  async save(life = IDLE_MS) {
    await this.ctx.storage.put("game", this.game);
    await this.ctx.storage.setAlarm(Date.now() + life);
  }

  async fetch() {
    const [client, server] = Object.values(new WebSocketPair());
    if (this.ctx.getWebSockets().length >= 6) return json({ error: "full" }, 503);
    this.ctx.acceptWebSocket(server);
    server.serializeAttachment({ colour: null });
    return new Response(null, { status: 101, webSocket: client });
  }

  colourOf(ws) { return (ws.deserializeAttachment() || {}).colour; }
  send(ws, data) { try { ws.send(JSON.stringify(data)); } catch (e) { /* closed */ } }
  bye(ws, why) { this.send(ws, { t: "bye", why }); ws.serializeAttachment({ colour: null }); try { ws.close(4000, why); } catch (e) { /* closed */ } }

  // Both players get the whole game each time, so a dropped connection never leaves them out of step.
  tell(without) {
    const g = this.game, open = this.ctx.getWebSockets().filter((ws) => ws !== without && ws.readyState === 1 && this.colourOf(ws));
    const here = new Set(open.map((ws) => this.colourOf(ws)));
    open.forEach((ws) => {
      const c = this.colourOf(ws), o = c === "w" ? "b" : "w";
      this.send(ws, { t: "state", colour: c, token: g.seats[c], moves: g.moves, resigned: g.resigned, round: g.round,
        ready: !!(g.seats.w && g.seats.b), online: here.has(o), again: !!g.again[c], asked: !!g.again[o] });
    });
  }

  async webSocketMessage(ws, raw) {
    let m;
    if (typeof raw !== "string" || raw.length > 200) return this.bye(ws, "size");
    try { m = JSON.parse(raw); } catch (e) { return; }
    const g = this.game;
    if (!g) return this.bye(ws, "nogame");
    const c = this.colourOf(ws);
    if (!c) {
      if (!m || m.t !== "join") return;
      let seat = ["w", "b"].find((s) => g.seats[s] && g.seats[s] === m.token);
      if (!seat) {
        seat = ["w", "b"].find((s) => !g.seats[s]);
        if (!seat) return this.bye(ws, "full");
        g.seats[seat] = secret();
        await this.save();
      }
      this.ctx.getWebSockets().forEach((old) => { if (old !== ws && this.colourOf(old) === seat) this.bye(old, "moved"); });
      ws.serializeAttachment({ colour: seat });
      return this.tell();
    }
    const ready = g.seats.w && g.seats.b;
    if (m.t === "move" && ready && !g.resigned && g.moves.length < MAX_MOVES) {
      const turn = g.moves.length % 2 ? "b" : "w";
      if (c !== turn || m.n !== g.moves.length || !/^[a-h][1-8][a-h][1-8][qrbn]?$/.test(m.uci)) return this.tell();
      g.moves.push(m.uci);
      g.again = {};
    } else if (m.t === "resign" && ready && !g.resigned) {
      g.resigned = c;
    } else if (m.t === "again" && ready) {
      g.again[c] = true;
      if (g.again.w && g.again.b) {   // rematch: colours swap
        g.seats = { w: g.seats.b, b: g.seats.w };
        g.moves = []; g.resigned = null; g.again = {}; g.round += 1;
        this.ctx.getWebSockets().forEach((s) => { const col = this.colourOf(s); if (col) s.serializeAttachment({ colour: col === "w" ? "b" : "w" }); });
      }
    } else if (m.t === "leave") {
      if (!ready) return this.close();
      g.resigned = g.resigned || c;
      g.again = {};
      await this.save();
      this.bye(ws, "left");
      return this.tell(ws);
    } else {
      return;
    }
    await this.save();
    this.tell();
  }

  async close() {
    this.ctx.getWebSockets().forEach((ws) => this.bye(ws, "nogame"));
    this.game = null;
    await this.ctx.storage.deleteAlarm();
    await this.ctx.storage.deleteAll();
  }
  async alarm() { await this.close(); }
  async webSocketClose(ws) { if (this.game && this.colourOf(ws)) this.tell(ws); }
  async webSocketError(ws) { return this.webSocketClose(ws); }
}
