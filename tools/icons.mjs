import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "..");
const pkgDir = join(root, "node_modules", "simple-icons");

const SLUGS = [
  "python", "javascript", "openjdk", "php", "nodedotjs", "express", "fastapi", "streamlit",
  "springboot", "laravel", "angular", "typescript", "sqlite", "scikitlearn", "postgresql",
  "mysql", "mongodb", "docker", "githubactions", "git", "github", "linux", "figma", "solidity",
  "eslint", "prettier", "pytest", "ruff", "gnubash", "html5", "markdown", "json", "yaml",
  "mermaid", "npm", "dependabot", "precommit", "swagger", "terraform", "githubpages"
];

if (!existsSync(pkgDir)) {
  console.error("simple-icons is not installed. Run: npm install");
  process.exit(1);
}

const meta = JSON.parse(readFileSync(join(pkgDir, "package.json"), "utf8"));
const icons = await import(join(pkgDir, "index.mjs"));
const out = {};
for (const slug of SLUGS) {
  const key = "si" + slug[0].toUpperCase() + slug.slice(1);
  const icon = icons[key];
  if (!icon) {
    console.warn("missing icon:", slug);
    continue;
  }
  out[slug] = { title: icon.title, hex: icon.hex, path: icon.path };
}
const payload = { source: "simple-icons", version: meta.version, license: meta.license, icons: out };
writeFileSync(join(here, "icon_data.json"), JSON.stringify(payload, null, 1) + "\n");
console.log("icons written:", Object.keys(out).length, "from simple-icons", meta.version);
