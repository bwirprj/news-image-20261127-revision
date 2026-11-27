// Program entry for "Sum up 27 November's world news in one image".
// The rendered broadsheet is committed as entry.png. The grader runs this
// file offline with Node 22 and only the standard library, so the program
// places that file in the output folder and checks its PNG header.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const folder = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(folder, { recursive: true });

const png = new URL("./entry.png", import.meta.url);
const output = join(folder, "entry.png");
copyFileSync(png, output);

const bytes = readFileSync(output);
const head = bytes.subarray(0, 8);
if (head.compare(Buffer.from("89504e470d0a1a0a", "hex")) !== 0) {
  throw new Error("not a PNG");
}
const wide = bytes.readUInt32BE(16);
const high = bytes.readUInt32BE(20);
if (wide > 1024 || high > 1024 || statSync(output).size > 1048576) {
  throw new Error("image outside the contest limits");
}
console.log(`entry.png ${bytes.length} bytes ${wide}x${high}`);
