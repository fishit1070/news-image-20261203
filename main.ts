// Entry point for the Thursday 3 December 2026 news front page.
// The page itself is drawn by render.py (Python + Pillow) from the
// verified story data in content.py; this file simply runs that
// renderer with the Python interpreter available on the machine and
// propagates its exit code.

import { spawnSync } from "node:child_process";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));

const result = spawnSync("python3", ["render.py"], {
  cwd: here,
  stdio: "inherit",
});

if (result.error) {
  console.error(`could not start python3: ${result.error.message}`);
  process.exit(1);
}

process.exit(result.status ?? 1);
