// Cloudflare Worker for computelounge.com. Pages, pictures and scripts are served by Cloudflare straight from build/
// and never reach this file. It only answers /api/* (see run_worker_first in wrangler.jsonc).
import { onRequestPost as countView } from "../functions/api/views.js";

export default {
  async fetch(request, env) {
    if (new URL(request.url).pathname === "/api/views") {
      if (request.method !== "POST") return new Response("Method not allowed", { status: 405, headers: { Allow: "POST" } });
      return countView({ request, env });
    }
    return new Response("Not found", { status: 404 });
  },
};
