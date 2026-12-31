// Videos (/files/videos/*). Cloudflare's static files always answer with the whole file, but Safari and iPhones only play a
// video when they can ask for part of it (a "Range" request). This sends back just the part asked for (206 Partial Content).
const DAY = "public, max-age=86400";   // a changed video needs a new file name

// "bytes=0-99", "bytes=100-" or "bytes=-100" -> [first, last]. null = no usable range (send it all), false = outside the file.
export function readRange(header, size) {
  const m = /^bytes=(\d*)-(\d*)$/.exec((header || "").trim());
  if (!m || (!m[1] && !m[2])) return null;
  let first = Number(m[1]), last = m[2] ? Number(m[2]) : size - 1;
  if (!m[1]) { if (!last) return false; first = Math.max(0, size - last); last = size - 1; }
  if (m[1] && m[2] && last < first) return null;
  return first >= size ? false : [first, Math.min(last, size - 1)];
}

// Passes on only bytes first..last of a stream, then stops reading.
function part(stream, first, last) {
  const reader = stream.getReader();
  let at = 0;
  return new ReadableStream({
    async pull(out) {
      for (;;) {
        const { done, value } = await reader.read();
        if (done) return out.close();
        const start = at;
        at += value.byteLength;
        if (at <= first) continue;
        out.enqueue(value.subarray(Math.max(0, first - start), Math.min(value.byteLength, last + 1 - start)));
        if (at > last) { out.close(); reader.cancel().catch(() => {}); }
        return;
      }
    },
    cancel(reason) { return reader.cancel(reason); },
  });
}

export async function handleVideo(request, env) {
  if (request.method !== "GET" && request.method !== "HEAD") return new Response("Method not allowed", { status: 405, headers: { Allow: "GET, HEAD" } });
  const range = request.headers.get("Range");
  const ask = new Headers(request.headers);
  ask.delete("Range");
  if (range) for (const h of ["If-None-Match", "If-Modified-Since"]) ask.delete(h);
  const file = await env.ASSETS.fetch(new Request(request.url, { method: "GET", headers: ask }));
  if (file.status !== 200) return file;
  const headers = new Headers(file.headers);
  headers.set("Accept-Ranges", "bytes");
  headers.set("Cache-Control", DAY);
  let body = file.body, size = Number(file.headers.get("Content-Length"));
  if (!size) { const all = await file.arrayBuffer(); size = all.byteLength; body = new Response(all).body; }
  const sameFile = !request.headers.has("If-Range") || request.headers.get("If-Range") === file.headers.get("ETag");
  const wanted = sameFile ? readRange(range, size) : null;
  if (wanted === false) {
    await body.cancel();
    headers.set("Content-Range", `bytes */${size}`);
    headers.delete("Content-Length");
    return new Response(null, { status: 416, headers });
  }
  const [first, last] = wanted || [0, size - 1];
  headers.set("Content-Length", String(last - first + 1));
  if (wanted) headers.set("Content-Range", `bytes ${first}-${last}/${size}`);
  const status = wanted ? 206 : 200;
  if (request.method === "HEAD") { await body.cancel(); return new Response(null, { status, headers }); }
  if (!wanted || (first === 0 && last === size - 1)) return new Response(body, { status, headers });
  const { readable, writable } = new FixedLengthStream(last - first + 1);   // so the browser is told the exact length
  part(body, first, last).pipeTo(writable).catch(() => {});                  // the visitor may close the page part way
  return new Response(readable, { status, headers });
}
