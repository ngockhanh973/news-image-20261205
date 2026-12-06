// news-image-20261205 — entrypoint.
// The image itself is rendered by draw.py (PIL, deterministic, no network) and
// committed as entry.png. This program only validates that committed PNG and
// copies it into the grader output directory, so every grader run writes
// byte-identical output.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;
const EXPECTED_W = 1024;
const EXPECTED_H = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dst = join(outDir, "entry.png");

const buf = readFileSync(src);

// PNG signature starts 89 50 4E 47; reject anything that is not a PNG.
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47];
if (buf.length < PNG_MAGIC.length || !PNG_MAGIC.every((b, i) => buf[i] === b)) {
  throw new Error("entry.png is not a PNG");
}
if (buf.length > MAX_BYTES) {
  throw new Error(`entry.png too big: ${buf.length} bytes (max ${MAX_BYTES})`);
}
// IHDR stores width/height as big-endian uint32 at offsets 16 and 20.
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > EXPECTED_W || height > EXPECTED_H) {
  throw new Error(`entry.png too large: ${width}x${height}`);
}
if (width !== EXPECTED_W || height !== EXPECTED_H) {
  throw new Error(`unexpected size: ${width}x${height}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
const back = readFileSync(dst);
if (!back.equals(buf)) throw new Error("copy mismatch");
const sha = createHash("sha256").update(buf).digest("hex");
console.log(`entry.png ${width}x${height} ${buf.length} bytes sha256=${sha}`);
