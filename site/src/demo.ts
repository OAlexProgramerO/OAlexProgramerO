import data from "./wifi.json";

type Cell = [number, number, number, number] | null;

const NS = "http://www.w3.org/2000/svg";

function node(tag: string, attrs: Record<string, string>) {
  const element = document.createElementNS(NS, tag);
  Object.entries(attrs).forEach(([key, value]) => element.setAttribute(key, value));
  return element;
}

export function wifiDemo(): HTMLElement {
  const box = document.createElement("div");
  box.className = "demo";
  box.innerHTML = `
    <label>Zone <select></select></label>
    <div class="toggle" role="group" aria-label="Type of day"><button data-day="weekday" aria-pressed="true">Weekday</button><button data-day="weekend" aria-pressed="false">Weekend</button></div>
    <label>Hour <output></output><input type="range" min="0" max="23" value="18"></label>
    <div class="readout" aria-live="polite">
      <div><strong data-out="p"></strong><span>predicted connections</span></div>
      <div><strong data-out="a"></strong><span>actual (synthetic)</span></div>
      <div><strong data-out="h"></strong><span>chance of HIGH demand</span></div>
    </div>
    <div class="meter"><i></i></div>
    <div class="plot"></div>
    <p class="legend"><b>━ predicted</b> <em>┅ actual</em></p>
    <button class="play">▶ Play the day</button>
    <p class="muted note"></p>`;
  const select = box.querySelector("select")!;
  const slider = box.querySelector("input")!;
  const plot = box.querySelector<HTMLElement>(".plot")!;
  const play = box.querySelector<HTMLButtonElement>(".play")!;
  let day: "weekday" | "weekend" = "weekday";
  let timer = 0;

  data.zones.forEach((zone, i) => select.add(new Option(zone.name, String(i))));

  const cells = () => data.zones[Number(select.value)].days[day] as Cell[];
  const text = (key: string, value: string) => (box.querySelector(`[data-out="${key}"]`)!.textContent = value);

  function draw() {
    const all = data.zones.flatMap((z) => Object.values(z.days).flat() as Cell[]);
    const top = Math.max(...cells().map((c) => (c ? Math.max(c[0], c[1]) : 0)), Math.max(...all.map((c) => c?.[0] ?? 0)) * 0.15);
    const x = (hour: number) => 4 + (hour * 392) / 23;
    const y = (value: number) => 116 - (value / top) * 108;
    const path = (index: 0 | 1) => cells().map((c, h) => (c ? `${x(h)},${y(c[index])}` : "")).filter(Boolean).join(" L");
    const svg = node("svg", { viewBox: "0 0 400 124", role: "img", "aria-label": "Predicted and actual connections by hour" });
    svg.append(
      node("path", { d: `M${path(0)}`, class: "predicted", pathLength: "1" }),
      node("path", { d: `M${path(1)}`, class: "actual" }),
      node("line", { x1: "0", x2: "0", y1: "4", y2: "120", class: "cursor" }),
    );
    plot.replaceChildren(svg);
    point();
  }

  function point() {
    const hour = Number(slider.value);
    const cell = cells()[hour];
    box.querySelector("output")!.textContent = `${String(hour).padStart(2, "0")}:00`;
    text("p", cell ? String(cell[0]) : "–");
    text("a", cell ? String(cell[1]) : "–");
    text("h", cell ? `${Math.round(cell[2] * 100)}%` : "–");
    box.querySelector<HTMLElement>(".meter i")!.style.width = `${cell ? cell[2] * 100 : 0}%`;
    const position = String(4 + (hour * 392) / 23);
    plot.querySelector("line")?.setAttribute("x1", position);
    plot.querySelector("line")?.setAttribute("x2", position);
    box.querySelector(".note")!.textContent = `Averages of ${cell?.[3] ?? 0} held-out rows for this hour, ${data.from} to ${data.to}. All data is synthetic. Overall test error: MAE ${data.mae}, R² ${data.r2}.`;
  }

  function stop() {
    clearInterval(timer);
    timer = 0;
    play.textContent = "▶ Play the day";
  }

  select.onchange = draw;
  slider.oninput = () => {
    stop();
    point();
  };
  box.querySelectorAll<HTMLButtonElement>(".toggle button").forEach((button) => {
    button.onclick = () => {
      day = button.dataset.day as typeof day;
      box.querySelectorAll(".toggle button").forEach((b) => b.setAttribute("aria-pressed", String(b === button)));
      draw();
    };
  });
  play.onclick = () => {
    if (timer) return stop();
    play.textContent = "❚❚ Pause";
    timer = window.setInterval(() => {
      if (!box.isConnected) return stop();
      slider.value = String((Number(slider.value) + 1) % 24);
      point();
    }, 420);
  };
  draw();
  return box;
}
