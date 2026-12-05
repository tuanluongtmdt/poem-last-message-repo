// A Poem for the Last Message You Never Sent
// Writes one original poem to /output/entry.txt (plain text, UTF-8).
// No network, no dependencies, no extra files.
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const poem = [
  "Drafts",
  "",
  "At 2 a.m. I typed it out in full —",
  "I miss you, and the rest of it, the part",
  "where I admit the door is still unlocked,",
  "where I say come back, and mean it.",
  "",
  "The cursor blinked. The room was dark",
  "except the phone, a small lit window",
  "I kept open to a house I no longer live in.",
  "",
  "I read it back until the words went thin,",
  "then thumbed each line away, one slow delete,",
  "as if untyping it could unfeel it.",
  "",
  "By morning it was gone, but not quite gone —",
  "somewhere in drafts, a ghost with my name on it,",
  "waiting on a thumb brave enough to send",
  "the sentence my heart already knows by heart.",
  "",
].join("\n");

const outDir = "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.txt"), poem, "utf8");
console.log(`Wrote ${poem.length} characters to /output/entry.txt`);
