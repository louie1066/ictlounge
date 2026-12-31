// Cloudflare Worker for computelounge.com. Pages, pictures and scripts are served by Cloudflare straight from build/
// and never reach this file. It only answers /api/* and /files/videos/* (see run_worker_first in wrangler.jsonc).
import { onRequestPost as countView } from "../functions/api/views.js";
import { handleGame, QuizRoom } from "./quiz-room.js";   // Blast Off Quiz: live games
import { handleChess, ChessRoom } from "./chess-room.js"; // Deep Blue chess: two players online
import { handleBoard, BoardRoom } from "./board-room.js"; // Snakes and Ladders: two players online
import { handleTeacher } from "./teacher.js";            // Blast Off Quiz: teacher sign in and saved quizzes
import { handleFlash } from "./flash-ai.js";             // Flash cards from study notes
import { handleVideo } from "./video.js";                // Videos in parts, so they play on iPhones and in Safari

export { QuizRoom, ChessRoom, BoardRoom };

export default {
  async fetch(request, env) {
    const path = new URL(request.url).pathname;
    if (path.startsWith("/files/videos/")) return handleVideo(request, env);
    if (path === "/api/game" || path.startsWith("/api/game/")) return handleGame(request, env);
    if (path === "/api/chess" || path.startsWith("/api/chess/")) return handleChess(request, env);
    if (path === "/api/board" || path.startsWith("/api/board/")) return handleBoard(request, env);
    if (path.startsWith("/api/teacher/")) return handleTeacher(request, env);
    if (path === "/api/flash") return handleFlash(request, env);
    if (path === "/api/views") {
      if (request.method !== "POST") return new Response("Method not allowed", { status: 405, headers: { Allow: "POST" } });
      return countView({ request, env });
    }
    return new Response("Not found", { status: 404 });
  },
};
