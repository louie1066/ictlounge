# ffmpeg.wasm files used by the Video Converter tool

These files run FFmpeg inside the visitor's browser. They are copied unchanged from npm, except that
`ffmpeg-core.wasm` is stored gzip-compressed as `ffmpeg-core.wasm.gz.bin` (Cloudflare Pages allows files up to 25 MiB;
the original is 33 MB). js/video-converter.js unzips it in the browser.

| File | Package | Version | Licence |
|---|---|---|---|
| classes.js, const.js, errors.js, index.js, types.js, utils.js, worker.js | @ffmpeg/ffmpeg | 0.12.15 | MIT |
| ffmpeg-core.js, ffmpeg-core.worker.js, ffmpeg-core.wasm.gz.bin | @ffmpeg/core-mt (multi-thread build) | 0.12.10 | GPL-2.0-or-later |

@ffmpeg/core-mt contains FFmpeg built with libx264 and libx265, which are GPL software. Source code:

- ffmpeg.wasm (build scripts and wrapper): https://github.com/ffmpegwasm/ffmpeg.wasm (tag v0.12.10 for the core)
- FFmpeg: https://ffmpeg.org/download.html
- x264: https://code.videolan.org/videolan/x264
- x265: https://bitbucket.org/multicoreware/x265_git

The multi-thread build is used because x265 hangs in the single-thread build (@ffmpeg/core).

To update: `npm i @ffmpeg/ffmpeg @ffmpeg/core-mt`, copy `dist/esm/*.js` from @ffmpeg/ffmpeg and `dist/esm/ffmpeg-core.js` and
`ffmpeg-core.worker.js` from @ffmpeg/core-mt into this folder, then `gzip -9 -c ffmpeg-core.wasm > ffmpeg-core.wasm.gz.bin`, and change the versions above.
