# ffmpeg.wasm files used by the Video Converter tool

These files run FFmpeg inside the visitor's browser. They are copied unchanged from npm, except that
`ffmpeg-core.wasm` is stored gzip-compressed as `ffmpeg-core.wasm.gz.bin` (Cloudflare Pages allows files up to 25 MiB;
the original is 32 MB). js/video-converter.js unzips it in the browser.

| File | Package | Version | Licence |
|---|---|---|---|
| classes.js, const.js, errors.js, index.js, types.js, utils.js, worker.js | @ffmpeg/ffmpeg | 0.12.15 | MIT |
| ffmpeg-core.js, ffmpeg-core.wasm.gz.bin | @ffmpeg/core | 0.12.10 | GPL-2.0-or-later |

@ffmpeg/core contains FFmpeg built with libx264 and libx265, which are GPL software. Source code:

- ffmpeg.wasm (build scripts and wrapper): https://github.com/ffmpegwasm/ffmpeg.wasm (tag v0.12.10 for the core)
- FFmpeg: https://ffmpeg.org/download.html
- x264: https://code.videolan.org/videolan/x264
- x265: https://bitbucket.org/multicoreware/x265_git

To update: `npm i @ffmpeg/ffmpeg @ffmpeg/core`, copy `dist/esm/*.js` from @ffmpeg/ffmpeg and `dist/esm/ffmpeg-core.js` from
@ffmpeg/core into this folder, then `gzip -9 -c ffmpeg-core.wasm > ffmpeg-core.wasm.gz.bin`, and change the versions above.
