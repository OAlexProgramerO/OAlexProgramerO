import data from "./data.json";
import "./style.css";
import { createGalaxy } from "./galaxy";
import { loadLive } from "./live";
import { wifiDemo } from "./demo";

type Project = (typeof data.projects)[number];

const panel = document.getElementById("panel")!;
const dock = document.getElementById("dock")!;

function el<K extends keyof HTMLElementTagNameMap>(tag: K, text = "", className = ""): HTMLElementTagNameMap[K] {
  const node = document.createElement(tag);
  node.textContent = text;
  node.className = className;
  return node;
}

function list(items: Node[]) {
  const ul = el("ul");
  items.forEach((item) => {
    const li = el("li");
    li.append(item);
    ul.append(li);
  });
  return ul;
}

function section(title: string, ...nodes: Node[]) {
  const box = el("section");
  box.append(el("h3", title), ...nodes);
  return box;
}

function layers(p: Project) {
  const box = el("div");
  box.style.cssText = "display:grid;gap:6px";
  [...p.flow.map(([name, detail]) => [name, detail, ""]), ...p.planned.map((name) => [name, "planned", "todo"])].forEach(([name, detail, state], i) => {
    const row = el("div", "", `layer ${state}`);
    row.style.setProperty("--i", String(i));
    row.append(el("span", name), el("span", detail, "muted"));
    box.append(row);
  });
  return box;
}

function history(p: Project) {
  const ns = "http://www.w3.org/2000/svg";
  const times = p.tags.map(([, date]) => Date.parse(date));
  const span = times.at(-1)! - times[0] || 1;
  const points = times.map((t, i) => `${((t - times[0]) / span) * 400},${86 - (80 * (i + 1)) / times.length}`);
  const svg = document.createElementNS(ns, "svg");
  svg.setAttribute("viewBox", "0 0 400 90");
  svg.setAttribute("preserveAspectRatio", "none");
  svg.setAttribute("class", "chart");
  svg.setAttribute("role", "img");
  svg.setAttribute("aria-label", `${p.tags.length} tagged releases over time`);
  const path = document.createElementNS(ns, "path");
  path.setAttribute("d", `M${points.join(" L")}`);
  path.setAttribute("pathLength", "1");
  svg.append(path);
  return svg;
}

function open(p: Project) {
  panel.replaceChildren();
  panel.style.setProperty("--c", p.color);
  panel.hidden = false;
  panel.scrollTop = 0;
  const close = el("button", "✕", "close");
  close.setAttribute("aria-label", "Close panel");
  close.onclick = () => select(null);
  const version = el("p", `${p.status} · ${p.version} · ${p.commits} commits`);
  version.style.color = p.color;
  const chips = el("div");
  p.chips.forEach((c) => chips.append(el("span", c, "tag")));
  const live = el("div", "Asking GitHub…", "muted");
  const link = el("a", "Open repository →", "btn");
  link.href = `https://github.com/OAlexProgramerO/${p.id}`;
  link.target = "_blank";
  link.rel = "noopener";
  panel.append(
    close, el("h2", p.name), version, el("p", p.pitch, "muted"), chips,
    ...(p.id === "wifi-tunja-smart-predictor" ? [section("TRY THE MODEL", wifiDemo())] : []),
    section("THE PROBLEM", el("p", p.problem)),
    section("HOW IT WORKS", layers(p)),
    section("LIVE FROM GITHUB", live),
    section(`${p.tags.length} TAGGED RELEASES`, history(p)),
    section("DECISIONS", list(p.decisions.map(([what, why]) => {
      const item = el("div");
      item.append(el("strong", what), el("div", why, "muted"));
      return item;
    }))),
    section("SECURITY", list(p.security.map((s) => el("span", s)))),
    section("QUALITY", el("p", p.quality)),
    section("KNOWN LIMITS", list(p.limits.map((s) => el("span", s)))),
    link,
  );
  Array.from(panel.children).forEach((child, i) => (child as HTMLElement).style.setProperty("--i", String(i)));
  loadLive(p.id, p.tags.map(([tag]) => tag))
    .then((info) => {
      const head = [info.ci ? `Latest CI run: ${info.ci}` : "No CI run found", info.newTag ? `New tag: ${info.newTag}` : ""].filter(Boolean).join(" · ");
      live.replaceChildren(el("p", head), list(info.commits.map((c) => el("span", `${c.date}  ${c.message}`))));
    })
    .catch(() => (live.textContent = "GitHub is not answering right now. The rest of this panel shows the last saved data."));
}

let select = (id: string | null) => {
  const project = data.projects.find((p) => p.id === id);
  galaxy?.select(project?.id ?? null);
  Array.from(dock.children).forEach((b) => b.setAttribute("aria-pressed", String((b as HTMLElement).dataset.id === id)));
  document.body.classList.toggle("focused", Boolean(project));
  if (project) open(project);
  else panel.hidden = true;
};

data.projects.forEach((p) => {
  const button = el("button", `${p.name} `);
  button.dataset.id = p.id;
  button.style.setProperty("--c", p.color);
  button.append(el("b", p.version));
  button.onclick = () => select(p.id);
  dock.append(button);
});

let galaxy: ReturnType<typeof createGalaxy> | null = null;
try {
  galaxy = createGalaxy(
    document.getElementById("sky") as HTMLCanvasElement,
    data.projects.map((p) => ({ id: p.id, name: p.name, version: p.version, color: p.color, built: p.flow.length, planned: p.planned.length })),
    data.upcoming.length,
    select,
  );
} catch {
  document.querySelector("header p")!.textContent = "3D is not available on this device. Pick a system below.";
}

addEventListener("keydown", (e) => {
  if (e.key === "Escape") select(null);
});

const boot = document.getElementById("boot")!;
const log = document.getElementById("log")!;
const finish = () => boot.classList.add("done");
document.getElementById("skip")!.onclick = finish;
const lines = ["> starting mission control", ...data.projects.map((p) => `> ${p.id} ${p.version} … ${p.status.toLowerCase()}`), `> ${data.upcoming.length} future systems charted`, "> ready"];
if (matchMedia("(prefers-reduced-motion: reduce)").matches) finish();
else {
  let i = 0;
  const timer = setInterval(() => {
    log.textContent += `${lines[i++]}\n`;
    if (i === lines.length) {
      clearInterval(timer);
      setTimeout(finish, 600);
    }
  }, 380);
}
