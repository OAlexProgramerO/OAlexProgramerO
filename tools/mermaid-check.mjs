import { readdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, relative, extname } from "node:path";
import { fileURLToPath } from "node:url";
import { JSDOM } from "jsdom";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const dom = new JSDOM("<!DOCTYPE html><body></body>");
globalThis.window = dom.window;
globalThis.document = dom.window.document;
Object.defineProperty(globalThis, "navigator", { value: dom.window.navigator, configurable: true });
const { default: mermaid } = await import("mermaid");

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    if (name === "node_modules" || name === ".git") continue;
    const full = join(dir, name);
    if (statSync(full).isDirectory()) walk(full, out);
    else if (extname(full) === ".md") out.push(full);
  }
  return out;
}

let ok = 0;
let bad = 0;
for (const f of walk(root)) {
  const text = readFileSync(f, "utf8");
  for (const m of text.matchAll(/```mermaid\n([\s\S]*?)```/g)) {
    try {
      await mermaid.parse(m[1]);
      ok++;
    } catch (err) {
      bad++;
      console.error(relative(root, f) + ": " + String(err.message || err).split("\n")[0]);
    }
  }
}
console.log("mermaid blocks ok: " + ok + ", failed: " + bad);
process.exit(bad ? 1 : 0);
