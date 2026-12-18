"""Regenerate the profile stats cards (assets/stats.svg, assets/top-langs.svg).

Queries the GitHub API (GraphQL for contributions/stars/PRs/issues,
REST for followers and per-repo languages) and renders two SVG cards
in the crimson-moon theme.  Runs daily via .github/workflows/stats.yml
(and on manual dispatch); locally it needs a token in GH_TOKEN or
GITHUB_TOKEN.
"""
import json
import os
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "fairooz-rubayet")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN", "")
API = "https://api.github.com"
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

LANG_COLORS = {
    "Python": "#22d3ee", "TypeScript": "#3178c6", "JavaScript": "#ffd166",
    "C": "#a78bfa", "C++": "#f472b6", "HTML": "#fb923c", "CSS": "#38bdf8",
    "Shell": "#34d399", "Jupyter Notebook": "#e879f9",
}
FALLBACK_COLORS = ["#22d3ee", "#ff2a95", "#ffd166", "#a78bfa", "#34d399", "#fb923c"]


def api(path, method="GET", payload=None, accept="application/vnd.github+json"):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"Accept": accept, "X-GitHub-Api-Version": "2022-11-28",
               "User-Agent": "fairooz-rubayet-stats"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request(API + path, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def fmt(n):
    if n >= 1000:
        s = f"{n / 1000:.1f}"
        return (s[:-2] if s.endswith(".0") else s) + "k"
    return str(n)


def fetch_stats():
    query = """
    query($u: String!) {
      user(login: $u) {
        contributionsCollection { totalCommitContributions }
        pullRequests { totalCount }
        issues { totalCount }
        followers { totalCount }
        repositories(first: 100, ownerAffiliations: OWNER) {
          nodes { stargazerCount isFork }
        }
      }
    }"""
    data = api("/graphql", method="POST", payload={"query": query, "variables": {"u": USER}})["data"]["user"]
    stars = sum(n["stargazerCount"] for n in data["repositories"]["nodes"] if not n["isFork"])
    return {
        "stars": stars,
        "commits": data["contributionsCollection"]["totalCommitContributions"],
        "prs": data["pullRequests"]["totalCount"],
        "issues": data["issues"]["totalCount"],
        "followers": data["followers"]["totalCount"],
    }


def fetch_languages():
    totals = {}
    page = 1
    repos = []
    while True:
        batch = api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    for repo in repos:
        if repo.get("fork"):
            continue
        try:
            langs = api("/repos/" + urllib.parse.quote(repo["full_name"]) + "/languages")
        except Exception:
            continue
        for name, size in langs.items():
            totals[name] = totals.get(name, 0) + size
    total = sum(totals.values()) or 1
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])[:5]
    return [(name, size / total * 100.0) for name, size in ranked]


def svg_head(title):
    return [
        '<svg xmlns="http://www.w3.org/2000/svg" width="480" height="196" viewBox="0 0 480 196" role="img">',
        f'<title>{escape(title)}</title>',
        '<rect x="1" y="1" width="478" height="194" rx="12" fill="#0d0618" stroke="#ff2a95" stroke-width="2"/>',
        f'<text x="24" y="36" font-family="monospace" font-size="17" fill="#22d3ee">{escape(title)}</text>',
    ]


def render_stats(s):
    year = date.today().year
    rows = [
        ("Total stars", s["stars"]),
        (f"Commits in {year}", s["commits"]),
        ("Pull requests", s["prs"]),
        ("Issues", s["issues"]),
        ("Followers", s["followers"]),
    ]
    out = svg_head(f"{USER} · GitHub stats")
    y = 72
    for label, value in rows:
        out.append(f'<rect x="24" y="{y - 11}" width="9" height="9" fill="#ff2a95"/>')
        out.append(f'<text x="44" y="{y}" font-family="monospace" font-size="14" fill="#cfe8ff">{escape(label)}</text>')
        out.append(f'<text x="456" y="{y}" text-anchor="end" font-family="monospace" font-size="15" font-weight="bold" fill="#ffd166">{fmt(value)}</text>')
        y += 26
    out.append("</svg>")
    return "\n".join(out)


def render_langs(langs):
    out = svg_head(f"{USER} · Top languages")
    y = 66
    for i, (name, pct) in enumerate(langs):
        color = LANG_COLORS.get(name, FALLBACK_COLORS[i % len(FALLBACK_COLORS)])
        width = max(4, int(190 * pct / 100.0))
        out.append(f'<text x="24" y="{y}" font-family="monospace" font-size="13" fill="#cfe8ff">{escape(name)}</text>')
        out.append(f'<rect x="150" y="{y - 11}" width="190" height="11" fill="#1b1030"/>')
        out.append(f'<rect x="150" y="{y - 11}" width="{width}" height="11" fill="{color}"/>')
        out.append(f'<text x="456" y="{y}" text-anchor="end" font-family="monospace" font-size="13" fill="#ffd166">{pct:.1f}%</text>')
        y += 26
    out.append("</svg>")
    return "\n".join(out)


def update_readme_snapshot():
    readme = ROOT / "README.md"
    if not readme.exists():
        return False
    text = readme.read_text(encoding="utf-8")
    today = date.today().isoformat()
    new_text = re.sub(r"snapshot: \d{4}-\d{2}-\d{2}", f"snapshot: {today}", text)
    new_text = re.sub(r"GitHub API snapshot \d{4}-\d{2}-\d{2}", f"GitHub API snapshot {today}", new_text)
    if new_text != text:
        readme.write_text(new_text, encoding="utf-8")
        print("readme snapshot updated:", today)
        return True
    print("readme snapshot unchanged")
    return False


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    stats = fetch_stats()
    langs = fetch_languages()
    (ASSETS / "stats.svg").write_text(render_stats(stats), encoding="utf-8")
    (ASSETS / "top-langs.svg").write_text(render_langs(langs), encoding="utf-8")
    update_readme_snapshot()
    print("stats:", stats)
    print("top languages:", langs)


if __name__ == "__main__":
    main()
