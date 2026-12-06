// news-image-20261206 v7 — the graded program.
//
// The front page itself is drawn at build time (render.py, Pillow) and
// committed here as entry.png. This program only moves that file into
// the output directory the grader hands it, so the graded run needs no
// network, no fonts and no Pillow.
//
// Usage outside the grader:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const source = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));

// A local sanity check on the picture, printed to stderr: the gate
// refuses a file past 1 MiB or 1024x1024, so a bad image is caught here
// instead of at submission time. It reads only the file's first bytes.
import { closeSync, fstatSync, openSync, readSync } from "node:fs";

const fd = openSync(source, "r");
try {
  const size = fstatSync(fd).size;
  const head = Buffer.alloc(Math.min(size, 32));
  readSync(fd, head, 0, head.length, 0);
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = pngSig.every((v, i) => head[i] === v);
  if (!isPng) {
    console.error("entry.png is not a PNG file");
  } else {
    const width = head.readUInt32BE(16);
    const height = head.readUInt32BE(20);
    if (size > 1048576) console.error(`entry.png is ${size} bytes (max 1048576)`);
    if (width > 1024 || height > 1024)
      console.error(`entry.png is ${width}x${height} (max 1024x1024)`);
  }
} finally {
  closeSync(fd);
}
