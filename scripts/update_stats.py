"""Regenerate the profile stats cards (assets/stats.svg, assets/top-langs.svg)
and update the README `monitor --stats` table (design/rendering unchanged).

Queries the GitHub API (GraphQL for contributions/stars/PRs/issues,
REST for followers and per-repo languages) and renders two SVG cards
in the crimson-moon theme.  Runs daily via .github/workflows/stats.yml
(and on manual dispatch); locally it needs a token in GH_TOKEN or
GITHUB_TOKEN.
"""
import json
import os
import re
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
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


def _has_tests(paths):
    seg_re = re.compile(r"(^|[^a-z0-9])(tests?|spec|__tests__|testing)([^a-z0-9]|$)", re.I)
    for p in paths:
        for part in p.split("/"):
            low = part.lower()
            if low in ("test", "tests", "spec", "__tests__", "testing"):
                return True
            if low.startswith("test_") or low.startswith("test.") or "_test" in low or "test_" in low:
                return True
            if re.search(r"Test(s|Case)?\.", part) or part.endswith("Test.java") or part.endswith("Tests.java"):
                return True
            if seg_re.search(part):
                return True
    return False


def fetch_monitor_stats():
    """Snapshot metrics for the README `monitor --stats` table.

    Public, non-fork repos of GH_USER via the REST API: repo/star/fork
    totals, per-repo language bytes, and tree inspection for test
    files/dirs and .github/workflows. Same methodology as the manual
    snapshot; no metrics are invented.
    """
    repos = []
    page = 1
    while True:
        batch = api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    public = [r for r in repos if r.get("visibility", "public") == "public"]
    original = [r for r in public if not r.get("fork")]

    def process(repo):
        full = repo["full_name"]
        branch = repo.get("default_branch") or "main"
        try:
            langs = api("/repos/" + urllib.parse.quote(full) + "/languages") or {}
        except Exception:
            langs = {}
        try:
            tree = api(f"/repos/{full}/git/trees/{branch}?recursive=1")
            paths = [t["path"] for t in tree.get("tree", [])]
        except Exception:
            paths = []
        return langs, paths

    with ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(process, original))

    lang_bytes = {}
    tests = 0
    ci = 0
    for langs, paths in results:
        for name, size in langs.items():
            lang_bytes[name] = lang_bytes.get(name, 0) + size
        if _has_tests(paths):
            tests += 1
        if any(p.startswith(".github/workflows/") for p in paths):
            ci += 1
    ranked = sorted(lang_bytes.items(), key=lambda kv: (-kv[1], kv[0]))
    return {
        "public": len(public),
        "original": len(original),
        "forks": len(public) - len(original),
        "stars": sum(r.get("stargazers_count", 0) for r in original),
        "forks_received": sum(r.get("forks_count", 0) for r in original),
        "languages": [name for name, _ in ranked],
        "tests": tests,
        "ci": ci,
    }


def update_readme_monitor(m):
    """Rewrite snapshot date + monitor table values in README.md in place.

    Tolerant of README layout changes: missing snapshot/table rows are skipped
    so the workflow still refreshes the dynamic cards instead of failing.
    """
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    text, n = re.subn(
        r"\(snapshot: \d{4}-\d{2}-\d{2}\)",
        f"(snapshot: {date.today().isoformat()})",
        text,
        count=1,
    )
    if n != 1:
        print("note: snapshot line not found in README.md (skipping)")

    def sub(pattern, repl, label):
        nonlocal text
        text, n = re.subn(pattern, repl, text, count=1)
        if n != 1:
            print(f"note: monitor row not found, skipping: {label}")

    sub(r"(\| Public repositories \| \*\*)\d+(\*\* \|)", rf"\g<1>{m['public']}\g<2>", "Public repositories")
    sub(r"(\| Original \(non-fork\) \| \*\*)\d+(\*\* \|)", rf"\g<1>{m['original']}\g<2>", "Original (non-fork)")
    sub(r"(\| Total stars \(original\) \| \*\*)\d+(\*\* \|)", rf"\g<1>{m['stars']}\g<2>", "Total stars (original)")
    sub(r"(\| Total forks \(original\) \| \*\*)\d+(\*\* \|)", rf"\g<1>{m['forks_received']}\g<2>", "Total forks (original)")
    langs = ", ".join(m["languages"])
    sub(
        r"\| Languages \(tracked bytes\) \| \*\*\d+\*\* \| .*? \|",
        f"| Languages (tracked bytes) | **{len(m['languages'])}** | {langs} |",
        "Languages (tracked bytes)",
    )
    sub(
        r"(\| Repos with tests detected \| \*\*)\d+ / \d+(\*\* \|)",
        rf"\g<1>{m['tests']} / {m['original']}\g<2>",
        "Repos with tests detected",
    )
    sub(
        r"(\| Repos with CI workflows \| \*\*)\d+ / \d+(\*\* \|)",
        rf"\g<1>{m['ci']} / {m['original']}\g<2>",
        "Repos with CI workflows",
    )
    # Cache-bust the live infographic cards below the table so GitHub's
    # camo image proxy re-fetches fresh stats (design params untouched):
    # vercel cards get cache_seconds=3600, all three get v=<today>,
    # which changes the URL daily and busts camo's cache.
    datestamp = date.today().strftime("%Y%m%d")

    def _bust(match):
        src = match.group(1)
        base, _, query = src.partition("?")
        pairs = [
            (k, v)
            for k, v in urllib.parse.parse_qsl(query, keep_blank_values=True)
            if k not in ("v", "cache_seconds")
        ]
        if "github-readme-stats.vercel.app" in base:
            pairs.append(("cache_seconds", "3600"))
        pairs.append(("v", datestamp))
        return 'src="' + base + "?" + urllib.parse.urlencode(pairs) + '"'

    text, n = re.subn(
        r'src="((?:https://github-readme-stats\.vercel\.app|https://streak-stats\.demolab\.com)[^"]*)"',
        _bust,
        text,
    )
    if n == 0:
        print("note: no dynamic cards found to cache-bust (skipping)")
    else:
        print(f"cache-busted {n} dynamic card(s)")

    path.write_text(text, encoding="utf-8")


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    stats = fetch_stats()
    langs = fetch_languages()
    (ASSETS / "stats.svg").write_text(render_stats(stats), encoding="utf-8")
    (ASSETS / "top-langs.svg").write_text(render_langs(langs), encoding="utf-8")
    print("stats:", stats)
    print("top languages:", langs)
    monitor = fetch_monitor_stats()
    update_readme_monitor(monitor)
    print("monitor:", monitor)


if __name__ == "__main__":
    main()
