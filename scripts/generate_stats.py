#!/usr/bin/env python3
"""Generate clean GitHub-native SVG stats (with streak) and top-languages cards from GitHub API."""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USER", "pepetihemanthkumar-cyber")
TOKEN = os.environ.get("GITHUB_TOKEN") or ""
OUT_DIR = Path(os.environ.get("OUT_DIR", "dist"))
OUT_DIR.mkdir(parents=True, exist_ok=True)

LANG_COLORS = {
    "Java": "#b07219",
    "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a",
    "Rust": "#dea584",
    "HTML": "#e34c26",
    "CSS": "#663399",
    "Python": "#3572A5",
    "Dockerfile": "#384d54",
    "Shell": "#89e051",
    "Kotlin": "#A97BFF",
    "Swift": "#F05138",
}

def gh_graphql(query: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query}).encode("utf-8"),
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "profile-stats-generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    return payload["data"]

def fetch_data() -> dict:
    query = f"""
    {{
      user(login: "{USERNAME}") {{
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {{
          totalCount
          nodes {{
            stargazerCount
            languages(first: 10, orderBy: {{field: SIZE, direction: DESC}}) {{
              edges {{
                size
                node {{
                  name
                }}
              }}
            }}
          }}
        }}
        contributionsCollection {{
          totalCommitContributions
          restrictedContributionsCount
          totalPullRequestContributions
          totalIssueContributions
          contributionCalendar {{
            totalContributions
            weeks {{
              contributionDays {{
                date
                contributionCount
              }}
            }}
          }}
        }}
      }}
    }}
    """
    return gh_graphql(query)["user"]

def compute_streaks(calendar: dict) -> tuple[int, int, int]:
    days = []
    for week in calendar["weeks"]:
        for d in week["contributionDays"]:
            days.append((d["date"], d["contributionCount"]))
    days.sort(key=lambda x: x[0])

    active_days = sum(1 for _, c in days if c > 0)
    longest = 0
    run = 0
    for _, c in days:
        if c > 0:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 0

    # Current streak (allow today to be 0 if user hasn't committed yet today)
    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx][1] == 0:
        idx -= 1
    while idx >= 0 and days[idx][1] > 0:
        current += 1
        idx -= 1

    return active_days, longest, current

def render_stats_svg(stats: dict, theme: str) -> str:
    if theme == "dark":
        bg, border, title, label, val, accent, muted = "#0d1117", "#30363d", "#e6edf3", "#8b949e", "#e6edf3", "#58a6ff", "#6e7681"
    else:
        bg, border, title, label, val, accent, muted = "#ffffff", "#d0d7de", "#1f2328", "#656d76", "#1f2328", "#0969da", "#8c959f"

    rows = [
        ("Commits (this year)", f"{stats['commits']:,}"),
        ("Total Contributions", f"{stats['total_contrib']:,}"),
        ("Longest / Current Streak", f"{stats['longest_streak']}d / {stats['current_streak']}d"),
        ("Active Days", f"{stats['active_days']:,}"),
        ("Public Repositories", f"{stats['repos']:,}"),
        ("Stars Earned", f"{stats['stars']:,}"),
    ]

    row_svg = []
    for i, (k, v) in enumerate(rows):
        y = 70 + i * 24
        row_svg.append(
            f'<text x="24" y="{y}" fill="{label}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="12.5">{k}</text>'
            f'<text x="416" y="{y}" text-anchor="end" fill="{val}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="12.5" font-weight="600">{v}</text>'
        )

    updated = dt.datetime.now(dt.timezone.utc).strftime("%b %d, %Y")
    return f"""<svg width="440" height="224" viewBox="0 0 440 224" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="0.5" y="0.5" width="439" height="223" rx="8" fill="{bg}" stroke="{border}"/>
  <text x="24" y="34" fill="{title}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="15" font-weight="600">GitHub Stats</text>
  <text x="416" y="34" text-anchor="end" fill="{muted}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="11">Updated {updated}</text>
  <line x1="24" y1="46" x2="416" y2="46" stroke="{border}" stroke-width="1"/>
  {"".join(row_svg)}
  <rect x="24" y="210" width="42" height="3" rx="1.5" fill="{accent}"/>
</svg>
"""

def render_langs_svg(langs: list, theme: str) -> str:
    if theme == "dark":
        bg, border, title, label, pct_col, bar_bg, muted = "#0d1117", "#30363d", "#e6edf3", "#e6edf3", "#8b949e", "#21262d", "#6e7681"
    else:
        bg, border, title, label, pct_col, bar_bg, muted = "#ffffff", "#d0d7de", "#1f2328", "#1f2328", "#656d76", "#eaeef2", "#8c959f"

    total = sum(sz for _, sz in langs) or 1
    top = langs[:6]

    bar_x, bar_w = 24, 392
    cursor = bar_x
    segs = []
    for name, sz in top:
        w = max(2, round((sz / total) * bar_w))
        color = LANG_COLORS.get(name, "#8b949e")
        segs.append(f'<rect x="{cursor}" y="62" width="{w}" height="10" fill="{color}"/>')
        cursor += w

    legend = []
    for i, (name, sz) in enumerate(top):
        col = i % 2
        row = i // 2
        lx = 24 + col * 204
        ly = 104 + row * 32
        color = LANG_COLORS.get(name, "#8b949e")
        pct = (sz / total) * 100
        legend.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}"/>'
            f'<text x="{lx + 16}" y="{ly}" fill="{label}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="13" font-weight="500">{name}</text>'
            f'<text x="{lx + 188}" y="{ly}" text-anchor="end" fill="{pct_col}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="12">{pct:.1f}%</text>'
        )

    updated = dt.datetime.now(dt.timezone.utc).strftime("%b %d, %Y")
    return f"""<svg width="440" height="224" viewBox="0 0 440 224" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="bar-clip">
      <rect x="{bar_x}" y="62" width="{bar_w}" height="10" rx="5"/>
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="439" height="223" rx="8" fill="{bg}" stroke="{border}"/>
  <text x="24" y="34" fill="{title}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="15" font-weight="600">Most Used Languages</text>
  <text x="416" y="34" text-anchor="end" fill="{muted}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="11">By code size</text>
  <line x1="24" y1="46" x2="416" y2="46" stroke="{border}" stroke-width="1"/>
  <rect x="{bar_x}" y="62" width="{bar_w}" height="10" rx="5" fill="{bar_bg}"/>
  <g clip-path="url(#bar-clip)">{"".join(segs)}</g>
  {"".join(legend)}
</svg>
"""

def main() -> int:
    if not TOKEN:
        print("GITHUB_TOKEN is required", file=sys.stderr)
        return 1
    user = fetch_data()
    contrib = user["contributionsCollection"]
    calendar = contrib["contributionCalendar"]
    active_days, longest_streak, current_streak = compute_streaks(calendar)
    repos = user["repositories"]
    stars = sum(r["stargazerCount"] for r in repos["nodes"])
    lang_totals: dict[str, int] = {}
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_totals[name] = lang_totals.get(name, 0) + edge["size"]

    stats = {
        "commits": contrib["totalCommitContributions"] + contrib["restrictedContributionsCount"],
        "total_contrib": calendar["totalContributions"],
        "active_days": active_days,
        "longest_streak": longest_streak,
        "current_streak": current_streak,
        "repos": repos["totalCount"],
        "stars": stars,
    }
    langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)

    (OUT_DIR / "stats-dark.svg").write_text(render_stats_svg(stats, "dark"))
    (OUT_DIR / "stats-light.svg").write_text(render_stats_svg(stats, "light"))
    (OUT_DIR / "top-langs-dark.svg").write_text(render_langs_svg(langs, "dark"))
    (OUT_DIR / "top-langs-light.svg").write_text(render_langs_svg(langs, "light"))
    print(f"Generated stats SVGs: {stats}")
    print(f"Top languages: {[(k, v) for k, v in langs[:6]]}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
