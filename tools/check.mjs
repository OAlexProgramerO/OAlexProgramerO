import { readdirSync, readFileSync, statSync, existsSync } from "node:fs";
import { dirname, join, relative, extname, basename, normalize } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const SKIP_DIRS = new Set(["node_modules", "dist", ".git", "__pycache__"]);
const SKIP_BIG = new Set(["icon_data.json", "font_data.json", "font_metrics.json", "package-lock.json"]);
const errors = [];
const notes = [];

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    if (SKIP_DIRS.has(name)) continue;
    const full = join(dir, name);
    const st = statSync(full);
    if (st.isDirectory()) walk(full, out);
    else out.push(full);
  }
  return out;
}

const files = walk(root);
const rel = (f) => relative(root, f).split("\\").join("/");
const read = (f) => readFileSync(f, "utf8");

const commentRules = {
  ".py": /^\s*#(?!!)/,
  ".sh": /^\s*#(?!!)/,
  ".yml": /^\s*#/,
  ".yaml": /^\s*#/,
  ".toml": /^\s*#/,
  ".mjs": /^\s*\/\//,
  ".js": /^\s*\/\//,
  ".ps1": /^\s*#(?!requires)/i
};

for (const f of files) {
  const ext = extname(f);
  const name = basename(f);
  const text = SKIP_BIG.has(name) ? "" : read(f);
  const isHook = rel(f).startsWith(".githooks/");
  const rule = commentRules[ext] || (isHook ? commentRules[".sh"] : null);
  if (rule) {
    text.split("\n").forEach((line, i) => {
      if (rule.test(line)) errors.push(rel(f) + ":" + (i + 1) + " comment line");
    });
  }
  if ((ext === ".md" || ext === ".svg") && text.includes("<!--")) errors.push(rel(f) + " contains an HTML comment");
}

const textExt = new Set([".md", ".svg", ".json", ".yml", ".yaml", ".py", ".mjs", ".sh", ".ps1", ".toml", ".jsonc"]);
const emailRe = /[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}/g;
const allowedEmail = /(users\.noreply\.github\.com|example\.(com|org)|github\.com)$/i;
const socialRe = /(linkedin\.com\/in\/|facebook\.com\/|instagram\.com\/|twitter\.com\/|x\.com\/[A-Za-z]|wa\.me\/|t\.me\/|api\.whatsapp\.com)/i;
const phoneRe = /(?<![\d.])(\+\d{1,3}[\s.-]?)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?![\d.])/;
for (const f of files) {
  if (!textExt.has(extname(f)) || SKIP_BIG.has(basename(f))) continue;
  if (rel(f).startsWith("assets/") && extname(f) === ".svg") continue;
  const text = read(f);
  for (const m of text.matchAll(emailRe)) {
    if (!allowedEmail.test(m[0])) errors.push(rel(f) + " email-like text: " + m[0]);
  }
  if (socialRe.test(text)) errors.push(rel(f) + " links to a personal social profile");
  if (phoneRe.test(text)) errors.push(rel(f) + " phone-like number");
}

for (const f of files) {
  if (extname(f) !== ".svg") continue;
  const text = read(f);
  const r = rel(f);
  if (!text.trimStart().startsWith("<svg") || !text.trimEnd().endsWith("</svg>")) errors.push(r + " is not a complete svg");
  if (/<script/i.test(text)) errors.push(r + " contains a script");
  if (/(href|src)="https?:/i.test(text) || /url\(https?:/i.test(text)) errors.push(r + " loads an external resource");
  if (text.length > 1500000) errors.push(r + " is larger than 1.5 MB");
  const stack = [];
  const tagRe = /<\/?([A-Za-z][\w:-]*)([^>]*?)(\/?)>/g;
  for (const m of text.matchAll(tagRe)) {
    const closing = m[0].startsWith("</");
    if (m[3] === "/") continue;
    if (closing) {
      const top = stack.pop();
      if (top !== m[1]) {
        errors.push(r + " tag mismatch near </" + m[1] + ">");
        break;
      }
    } else {
      stack.push(m[1]);
    }
  }
  if (stack.length) errors.push(r + " has unclosed tags");
}

const imgRe = /<img[^>]+src="([^"]+)"/g;
const linkRe = /\]\(([^)\s]+)\)/g;
let mermaidBlocks = 0;
for (const f of files) {
  if (extname(f) !== ".md") continue;
  const text = read(f);
  const base = dirname(f);
  const prose = text.replace(/```[\s\S]*?```/g, "");
  const targets = [...prose.matchAll(imgRe)].map((m) => m[1]).concat([...prose.matchAll(linkRe)].map((m) => m[1]));
  for (const t of targets) {
    if (/^(https?:|mailto:|#)/.test(t)) continue;
    const clean = t.split("#")[0];
    if (!clean) continue;
    if (!existsSync(normalize(join(base, clean)))) errors.push(rel(f) + " broken relative target: " + t);
  }
  const fences = (text.match(/^```/gm) || []).length;
  if (fences % 2 !== 0) errors.push(rel(f) + " has an unbalanced code fence");
  mermaidBlocks += (text.match(/^```mermaid/gm) || []).length;
}

const data = JSON.parse(read(join(root, "portfolio.json")));
const ids = new Set();
const statuses = new Set(["complete", "building", "planned"]);
const sections = new Set(["featured", "development", "roadmap"]);
const phases = new Set(["now", "next", "later"]);
for (const p of data.projects) {
  if (ids.has(p.id)) errors.push("portfolio.json duplicate id " + p.id);
  ids.add(p.id);
  if (!statuses.has(p.status)) errors.push("portfolio.json bad status for " + p.id);
  if (!sections.has(p.section)) errors.push("portfolio.json bad section for " + p.id);
  if (p.section !== "featured" && !phases.has(p.phase)) errors.push("portfolio.json bad phase for " + p.id);
}
for (const [a, b] of data.dependencies) {
  if (!ids.has(a) || !ids.has(b)) errors.push("portfolio.json dependency points to a missing project: " + a + " -> " + b);
}
for (const row of data.evidence) {
  if (row.next && !ids.has(row.next)) errors.push("portfolio.json evidence points to a missing project: " + row.next);
}
notes.push(files.length + " files scanned", data.projects.length + " projects", mermaidBlocks + " mermaid blocks");

if (errors.length) {
  console.error("check failed with " + errors.length + " problem(s):");
  for (const e of errors) console.error(" - " + e);
  process.exit(1);
}
console.log("check passed: " + notes.join(", "));
