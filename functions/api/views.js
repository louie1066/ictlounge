// Page view counter (Cloudflare Pages Function, D1 database bound as DB).
// POST /api/views  body {"path": "/news/2026-11-15.html"}  -> adds 1 and returns {"count": n}
// Nothing about the visitor is stored: no IP address, cookie or identifier. Only a total per page.

// Only these kinds of page are counted: weekly news, AI news, gaming news, blog articles, unit tests, course start pages, tools and guides.
const COUNTED = /^\/(news\/[0-9-]+|ai-news\/[0-9-]+|gaming\/[0-9-]+|blog\/[a-z0-9-]+\/[a-z0-9-]+|lessons\/[a-z0-9-]+-test|[a-z]+-course(-\d)?|excel-(igcse|advanced|expert)|(tools|guides)\/[a-z0-9-]+)$/;

function clean(path) {
  if (typeof path !== "string" || path.length > 120) return "";
  const p = path.replace(/\.html$/, "").replace(/\/(index)?$/, "");   // "/x-course/index.html" counts as "/x-course"
  return COUNTED.test(p) ? p : "";
}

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
  if (!page) return json({ error: "page not counted" }, 400);

  const row = await env.DB.prepare(
    "INSERT INTO views (page, total) VALUES (?1, 1) " +
    "ON CONFLICT(page) DO UPDATE SET total = total + 1 RETURNING total"
  ).bind(page).first();
  return json({ count: row.total });
}
