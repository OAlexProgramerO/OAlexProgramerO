import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "..");
const dir = join(root, "node_modules", "@fontsource", "orbitron", "files");

const files = {
  woff2: "orbitron-latin-800-normal.woff2",
  woff: "orbitron-latin-800-normal.woff"
};

if (!existsSync(dir)) {
  console.error("@fontsource/orbitron is not installed. Run: npm install");
  process.exit(1);
}

const payload = {
  family: "Orbitron",
  weight: 800,
  license: "SIL Open Font License 1.1",
  woff2: readFileSync(join(dir, files.woff2)).toString("base64"),
  woff: readFileSync(join(dir, files.woff)).toString("base64")
};
writeFileSync(join(here, "font_data.json"), JSON.stringify(payload) + "\n");
console.log("font written:", payload.family, payload.weight, "woff2 bytes:", Buffer.from(payload.woff2, "base64").length);
