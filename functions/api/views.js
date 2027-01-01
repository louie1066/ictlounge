// Page view counter (Cloudflare Pages Function, D1 database bound as DB).
// POST /api/views  body {"path": "/news/2026-11-15.html"}  -> adds 1 and returns {"count": n}
// Nothing about the visitor is stored: no IP address, cookie or identifier. Only a total per page.

// Every page of the site is counted. The address must look like one of ours, and onRequestPost checks that the page exists.
const PAGE = /^\/([a-z0-9-]+\/)*([a-z0-9-]+(\.html)?)?$/;

function clean(path) {
  if (typeof path !== "string" || path.length > 120 || !PAGE.test(path)) return "";
  return path.replace(/\.html$/, "").replace(/\/(index)?$/, "") || "/";   // "/x-course/index.html" counts as "/x-course", the home page as "/"
}

const GAMES = ["/tools/blast-off-quiz", "/tools/snakes-and-ladders", "/tools/penalty-shootout", "/tools/archery-quiz"];   // games started are counted as "<page>#play"

function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
  });
}

export async function onRequestPost({ request, env }) {
  // Only accept requests that come from pages on this site.
  const origin = request.headers.get("Origin");
  if (origin && new URL(origin).host !== new URL(request.url).host) return json({ error: "origin" }, 403);

  let body;
  try { body = await request.json(); } catch (e) { return json({ error: "bad request" }, 400); }
  const page = clean(body && body.path);
  // Made-up addresses must not add rows to the database.
  if (!page || !(await env.ASSETS.fetch(new Request(new URL(body.path, request.url), { method: "HEAD" }))).ok) {
    return json({ error: "page not counted" }, 400);
  }

  if (body.play && !GAMES.includes(page)) return json({ error: "not a game" }, 400);

  const row = await env.DB.prepare(
    "INSERT INTO views (page, total) VALUES (?1, 1) " +
    "ON CONFLICT(page) DO UPDATE SET total = total + 1 RETURNING total"
  ).bind(body.play ? page + "#play" : page).first();
  return json({ count: row.total });
}
