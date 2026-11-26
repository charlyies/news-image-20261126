// "THE WORLD TODAY" — Thursday, 26 November 2026 (Node 22, stdlib only).
// The front page is the entry.png beside this file; the program copies it to
// the grader's output path. The gate accepts one PNG of at most 1 MiB and
// 1024 by 1024 pixels, and the judge sees exactly the bytes copied.
//
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The output is byte-identical to entry.png.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
