// news-image-20261206 entry: copies the broadsheet beside this file to the
// grader's output directory. Deterministic: a plain byte-for-byte file copy,
// so repeated runs produce identical output.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

// Gate limits (from the competition kit): at most 1 MiB, at most 1024x1024.
// Report on stderr if entry.png is past either limit; the copy above still runs.
const buf = readFileSync(src);
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngSig.every((v, i) => buf[i] === v);
if (buf.length > 1048576) {
  console.error(`picture cap: entry.png is ${buf.length} bytes (max 1048576)`);
}
if (isPng) {
  const w = buf.readUInt32BE(16);
  const h = buf.readUInt32BE(20);
  if (w > 1024 || h > 1024) {
    console.error(`picture cap: entry.png is ${w}x${h} pixels (max 1024x1024)`);
  }
} else {
  console.error("picture: entry.png is not a PNG");
}
