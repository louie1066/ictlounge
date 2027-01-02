// Blast Off Quiz: the teacher's sign in and saved quizzes. Only the site's owner can use this.
//
// The password is the Cloudflare secret TEACHER_PASSWORD. It is never in the code, and never sent back to a browser.
// Signing in sets a signed cookie that page scripts cannot read. It is signed with the password, so changing the password
// ends every sign in at once.
//
// Addresses (all under /api/teacher/):
//   POST in, out                       sign in { password, stay } and sign out
//   GET quizzes                        the list
//   GET, PUT, DELETE quizzes/<id>      open, save, delete
//   POST quizzes/<id>/restore          undo a delete
//   POST notes                         writes questions from notes with AI (worker/quiz-ai.js)
//   GET, PUT quizzes/<id>/<hash>       one picture. Pictures travel one at a time, so every request stays small and quick.

import { questionsFromNotes } from "./quiz-ai.js";

const COOKIE = "__Secure-teacher", MIN_PASSWORD = 14;
const HOUR = 3600e3, DAY = 24 * HOUR, SHORT = 12 * HOUR, LONG = 30 * DAY;
const MAX_TEXT = 200000, MAX_IMAGE = 160000, MAX_QUESTIONS = 30;
const PICTURE = /^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/, HASH = /^[0-9a-f]{64}$/;

const json = (data, status = 200, headers = {}) => new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...headers } });
const bytes = (s) => new TextEncoder().encode(s);
const hex = (buffer) => [...new Uint8Array(buffer)].map((b) => b.toString(16).padStart(2, "0")).join("");
const sha256 = (s) => crypto.subtle.digest("SHA-256", bytes(s));
const text = (v, max) => (typeof v === "string" ? v.slice(0, max) : "");

/* ---------- Signing in ---------- */

const password = (env) => String(env.TEACHER_PASSWORD || "").trim();
const signKey = (env) => crypto.subtle.importKey("raw", bytes("blast-off-teacher:" + password(env)), { name: "HMAC", hash: "SHA-256" }, false, ["sign", "verify"]);

async function signedIn(request, env) {
  if (password(env).length < MIN_PASSWORD) return false;
  const m = new RegExp("(?:^|;\\s*)" + COOKIE + "=(\\d{13})\\.([0-9a-f]{64})(?:;|$)").exec(request.headers.get("Cookie") || "");
  if (!m || Number(m[1]) < Date.now()) return false;
  return crypto.subtle.verify("HMAC", await signKey(env), Uint8Array.from(m[2].match(/../g), (h) => parseInt(h, 16)), bytes(m[1]));
}

const cookie = (value, seconds) => ({ "Set-Cookie": COOKIE + "=" + value + "; Path=/api/teacher; HttpOnly; Secure; SameSite=Strict" + (seconds == null ? "" : "; Max-Age=" + seconds) });

// One home or school connection. An IPv6 connection owns a whole block of addresses, so only the first half is used.
export function connection(request) {
  const ip = request.headers.get("CF-Connecting-IP") || "local";
  if (!ip.includes(":")) return ip;
  const [start, end = ""] = ip.split("::"), a = start ? start.split(":") : [], b = end ? end.split(":") : [];
  return a.concat(Array(Math.max(0, 8 - a.length - b.length)).fill("0"), b).slice(0, 4).join(":");
}

async function signIn(request, env) {
  if (password(env).length < MIN_PASSWORD) return json({ error: "setup" }, 503);
  const { success } = await env.TEACHER_LIMIT.limit({ key: connection(request) });
  if (!success) return json({ error: "busy" }, 429);
  const body = await read(request, 2000);
  const [given, right] = await Promise.all([sha256(text(body && body.password, 200).trim()), sha256(password(env))]);
  if (!crypto.subtle.timingSafeEqual(given, right)) return json({ error: "password" }, 403);   // takes the same time however close the guess is
  const stay = body.stay === true, until = String(Date.now() + (stay ? LONG : SHORT));
  const sign = hex(await crypto.subtle.sign("HMAC", await signKey(env), bytes(until)));
  return json({ ok: true }, 200, cookie(until + "." + sign, stay ? LONG / 1000 : null));   // with no Max-Age the browser forgets it when it closes
}

// The request's JSON, or null when it is too long or not JSON.
async function read(request, max) {
  if (Number(request.headers.get("Content-Length")) > max * 4) return null;
  const t = await request.text();
  if (t.length > max) return null;
  try { return JSON.parse(t); } catch (e) { return null; }
}

/* ---------- Saved quizzes ---------- */

async function list(db) {
  const now = Date.now();
  // Clears quizzes deleted over a day ago, and pictures left behind by them or by a save that was cut off.
  await db.batch([
    db.prepare("DELETE FROM quizzes WHERE deleted < ?1").bind(now - DAY),
    db.prepare("DELETE FROM quiz_pictures WHERE added < ?1 AND quiz NOT IN (SELECT id FROM quizzes)").bind(now - DAY),
  ]);
  const { results } = await db.prepare("SELECT id, title, questions, updated FROM quizzes WHERE deleted IS NULL ORDER BY updated DESC").all();
  return json({ quizzes: results });
}

// Saves a quiz. "base" is the "updated" time of the copy the browser started from (0 for a new quiz), so a change made in
// another tab or on another computer is never overwritten without asking.
async function save(request, db, id) {
  const body = await read(request, MAX_TEXT);
  if (!body || !Array.isArray(body.questions) || !body.questions.length || body.questions.length > MAX_QUESTIONS || !Number.isInteger(body.base)) return json({ error: "quiz" }, 400);
  const questions = body.questions.map((q) => ({
    q: text(q && q.q, 240), options: [0, 1, 2, 3].map((k) => text(q && q.options && q.options[k], 120)), correct: [0, 1, 2, 3].includes(q && q.correct) ? q.correct : 0,
    secs: Math.min(120, Math.max(5, Math.round(Number(q && q.secs)) || 20)), explain: text(q && q.explain, 300), cat: text(q && q.cat, 60), alt: text(q && q.alt, 160), check: text(q && q.check, 300), img: HASH.test(q && q.img) ? q.img : "",
  }));

  const old = await db.prepare("SELECT updated, deleted FROM quizzes WHERE id = ?1").bind(id).first();
  if (body.base && (!old || old.deleted)) return json({ error: "gone" }, 404);
  if (old && old.updated !== body.base) return json({ error: "changed", updated: old.updated }, 409);

  const used = [...new Set(questions.map((q) => q.img).filter(Boolean))];
  const have = new Set((await db.prepare("SELECT hash FROM quiz_pictures WHERE quiz = ?1").bind(id).all()).results.map((r) => r.hash));
  const missing = used.filter((h) => !have.has(h));
  if (missing.length) return json({ error: "pictures", missing }, 409);   // the browser sends these, then saves again

  const updated = Math.max(Date.now(), body.base + 1), title = text(body.title, 80).trim() || "Quiz with no name", data = JSON.stringify(questions);
  const done = old
    ? await db.prepare("UPDATE quizzes SET title = ?2, questions = ?3, data = ?4, updated = ?5 WHERE id = ?1 AND updated = ?6 AND deleted IS NULL").bind(id, title, questions.length, data, updated, body.base).run()
    : await db.prepare("INSERT INTO quizzes (id, title, questions, data, updated) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(id) DO NOTHING").bind(id, title, questions.length, data, updated).run();
  if (!done.meta.changes) return json({ error: "changed", updated: old ? old.updated : 0 }, 409);
  await db.prepare("DELETE FROM quiz_pictures WHERE quiz = ?1 AND hash NOT IN (SELECT value FROM json_each(?2))").bind(id, JSON.stringify(used)).run();
  return json({ updated });
}

async function open(db, id) {
  const row = await db.prepare("SELECT title, data, updated FROM quizzes WHERE id = ?1 AND deleted IS NULL").bind(id).first();
  return row ? json({ title: row.title, questions: JSON.parse(row.data), updated: row.updated }) : json({ error: "gone" }, 404);
}

async function picture(request, db, id, hash) {
  if (request.method === "GET") {
    const row = await db.prepare("SELECT data FROM quiz_pictures WHERE quiz = ?1 AND hash = ?2").bind(id, hash).first();
    return row ? json({ data: row.data }) : json({ error: "gone" }, 404);
  }
  if (request.method !== "PUT") return json({ error: "method" }, 405);
  const body = await read(request, MAX_IMAGE + 100), data = body && body.data;
  if (typeof data !== "string" || data.length >= MAX_IMAGE || !PICTURE.test(data) || hex(await sha256(data)) !== hash) return json({ error: "picture" }, 400);
  await db.prepare("INSERT INTO quiz_pictures (quiz, hash, data, added) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(quiz, hash) DO NOTHING").bind(id, hash, data, Date.now()).run();
  return json({ ok: true });
}

/* ---------- Web addresses ---------- */

export async function handleTeacher(request, env) {
  const url = new URL(request.url), method = request.method, path = url.pathname.slice("/api/teacher/".length);
  if (method !== "GET") {   // changes are only accepted from pages on this site
    const origin = request.headers.get("Origin");
    if (!origin || origin === "null" || new URL(origin).host !== url.host) return json({ error: "origin" }, 403);
  }
  if (path === "in") return method === "POST" ? signIn(request, env) : json({ error: "method" }, 405);
  if (path === "out") return method === "POST" ? json({ ok: true }, 200, cookie("", 0)) : json({ error: "method" }, 405);
  if (!(await signedIn(request, env))) return json({ error: "sign in" }, 401);

  if (path === "notes") return method === "POST" ? json(...(await questionsFromNotes(env, await read(request, 120000)))) : json({ error: "method" }, 405);
  if (path === "quizzes") return method === "GET" ? list(env.DB) : json({ error: "method" }, 405);
  const m = /^quizzes\/([0-9a-f-]{36})(?:\/(restore|[0-9a-f]{64}))?$/.exec(path);
  if (!m) return json({ error: "not found" }, 404);
  const [, id, extra] = m;
  if (extra === "restore") {
    if (method !== "POST") return json({ error: "method" }, 405);
    const back = await env.DB.prepare("UPDATE quizzes SET deleted = NULL WHERE id = ?1").bind(id).run();
    return back.meta.changes ? json({ ok: true }) : json({ error: "gone" }, 404);
  }
  if (extra) return picture(request, env.DB, id, extra);
  if (method === "GET") return open(env.DB, id);
  if (method === "PUT") return save(request, env.DB, id);
  if (method === "DELETE") {
    await env.DB.prepare("UPDATE quizzes SET deleted = ?2 WHERE id = ?1 AND deleted IS NULL").bind(id, Date.now()).run();
    return json({ ok: true });
  }
  return json({ error: "method" }, 405);
}
