// news-image-20261205 — entrypoint: copy the committed entry.png to the output dir.
// The image is drawn by draw.py (PIL, local render) and committed; this program only
// copies and validates it, so both grader runs write byte-identical output.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dst = join(outDir, "entry.png");

const buf = readFileSync(src);
if (buf.length < 8 || buf[0] !== 0x89 || buf[1] !== 0x50 || buf[2] !== 0x4e || buf[3] !== 0x47) {
  throw new Error("entry.png is not a PNG");
}
if (buf.length > 1048576) throw new Error(`entry.png too big: ${buf.length} bytes`);
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error(`entry.png too large: ${width}x${height}`);
if (width !== 1024 || height !== 1024) throw new Error(`unexpected size: ${width}x${height}`);

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
const back = readFileSync(dst);
if (!back.equals(buf)) throw new Error("copy mismatch");
const sha = createHash("sha256").update(buf).digest("hex");
console.log(`entry.png ${width}x${height} ${buf.length} bytes sha256=${sha}`);

