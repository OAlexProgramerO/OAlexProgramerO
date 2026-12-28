import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outFile = join(here, "..", "assets", "generated", "activity.json");
const owner = process.argv[2] || process.env.GITHUB_REPOSITORY_OWNER || "";
const token = process.env.GITHUB_TOKEN || "";

function clip(text, max) {
  const line = String(text || "").split("\n")[0].trim();
  return line.length > max ? line.slice(0, max - 3) + "..." : line;
}

async function main() {
  if (!owner) {
    console.log("owner required");
    return;
  }
  const headers = { Accept: "application/vnd.github+json", "User-Agent": "portfolio-activity" };
  if (token) headers.Authorization = "Bearer " + token;
  let events;
  try {
    const res = await fetch("https://api.github.com/users/" + owner + "/events/public?per_page=100", { headers });
    if (!res.ok) {
      console.log("activity not refreshed:", res.status);
      return;
    }
    events = await res.json();
  } catch (err) {
    console.log("activity not refreshed:", err.message);
    return;
  }
  const profileRepo = (owner + "/" + owner).toLowerCase();
  const items = [];
  const pushes = new Map();
  for (const ev of events) {
    const repo = ev.repo && ev.repo.name;
    if (!repo || repo.toLowerCase() === profileRepo) continue;
    const name = repo.split("/")[1];
    const date = String(ev.created_at).slice(0, 10);
    const p = ev.payload || {};
    if (ev.type === "PushEvent") {
      const key = name + "|" + date;
      const count = p.distinct_size ?? p.size ?? (p.commits ? p.commits.length : 1);
      if (pushes.has(key)) {
        pushes.get(key).count += count;
      } else {
        const item = { kind: "push", repo: name, date, count };
        pushes.set(key, item);
        items.push(item);
      }
    } else if (ev.type === "CreateEvent") {
      items.push({ kind: "create", repo: name, date, ref_type: p.ref_type, ref: p.ref || "" });
    } else if (ev.type === "PullRequestEvent" && p.pull_request) {
      const action = p.pull_request.merged ? "merged" : p.action;
      items.push({ kind: "pr", repo: name, date, action, title: clip(p.pull_request.title, 70) });
    } else if (ev.type === "IssuesEvent" && p.issue) {
      items.push({ kind: "issue", repo: name, date, action: p.action, title: clip(p.issue.title, 70) });
    } else if (ev.type === "ReleaseEvent" && p.release) {
      items.push({ kind: "release", repo: name, date, title: clip(p.release.name || p.release.tag_name, 70) });
    }
  }
  const payload = { updated: new Date().toISOString().slice(0, 10), items: items.slice(0, 8) };
  mkdirSync(dirname(outFile), { recursive: true });
  writeFileSync(outFile, JSON.stringify(payload, null, 2) + "\n");
  console.log("activity items:", payload.items.length);
}

main();
