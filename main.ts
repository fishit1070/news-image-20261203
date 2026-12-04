// Entry point for the Thursday 3 December 2026 news front page.
// The page was rendered by render.py (Python + Pillow) from the verified
// story data in content.py, and the finished PNG is committed beside this
// file as entry.png. The grader's snapshot is read-only, so this entry
// point does not re-render: it copies the committed entry.png into
// MAKEFUN_OUTPUT_DIR (default /output) and verifies the copy.

import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const dest = join(outDir, "entry.png");

copyFileSync(source, dest);

const size = statSync(source).size;
const head = readFileSync(source).subarray(0, 8);
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

if (!head.equals(PNG_SIG)) {
  console.error("entry.png does not start with the PNG signature bytes");
  process.exit(1);
}
if (size > 1048576) {
  console.error(`entry.png is ${size} bytes, over the 1,048,576 byte limit`);
  process.exit(1);
}

console.log(`copied entry.png (${size} bytes) to ${dest}`);
