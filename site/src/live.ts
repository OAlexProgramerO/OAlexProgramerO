export type Live = { commits: { message: string; date: string }[]; ci: string | null; newTag: string | null };

const API = "https://api.github.com/repos/OAlexProgramerO";

async function get(path: string): Promise<any> {
  const response = await fetch(`${API}/${path}`);
  if (!response.ok) throw new Error(String(response.status));
  return response.json();
}

export async function loadLive(repo: string, known: string[]): Promise<Live> {
  const key = `live:${repo}`;
  try {
    const saved = JSON.parse(sessionStorage.getItem(key) ?? "null");
    if (saved && Date.now() - saved.at < 300000) return saved.data;
  } catch {}
  const [commits, runs, tags] = await Promise.all([get(`${repo}/commits?per_page=4`), get(`${repo}/actions/runs?per_page=1&status=completed`), get(`${repo}/tags?per_page=100`)]);
  const order = (a: string, b: string) => a.localeCompare(b, "en", { numeric: true });
  const fresh = (tags as { name: string }[]).map((t) => t.name).filter((n) => /^v\d+\.\d+\.\d+$/.test(n) && !known.includes(n)).sort(order);
  const data: Live = {
    commits: (commits as any[]).map((c) => ({ message: c.commit.message.split("\n")[0], date: c.commit.author.date.slice(0, 10) })),
    ci: runs.workflow_runs[0]?.conclusion ?? null,
    newTag: fresh.at(-1) ?? null,
  };
  try {
    sessionStorage.setItem(key, JSON.stringify({ at: Date.now(), data }));
  } catch {}
  return data;
}
