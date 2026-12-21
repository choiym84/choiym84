"""Draw a profile card only when all public GitHub counters are available."""
import json
import sys
from pathlib import Path

data = json.load(sys.stdin)
if data.get("errors"):
    raise RuntimeError("GitHub contribution query failed")
c = data["data"]["user"]["contributionsCollection"]
calendar = c["contributionCalendar"]
weeks = calendar["weeks"][-13:]
if len(weeks) != 13:
    raise ValueError("Incomplete contribution calendar")
numbers = [
    ("Commits", "totalCommitContributions", "M1 8H5M11 8H15M8 5A3 3 0 1 0 8 11A3 3 0 1 0 8 5"),
    ("Pull requests", "totalPullRequestContributions", "M3 5V11M4.6 3A1.6 1.6 0 1 1 1.4 3A1.6 1.6 0 1 1 4.6 3M4.6 13A1.6 1.6 0 1 1 1.4 13A1.6 1.6 0 1 1 4.6 13M8 4H11Q13 4 13 6V11M10 2L8 4L10 6M14.6 13A1.6 1.6 0 1 1 11.4 13A1.6 1.6 0 1 1 14.6 13"),
    ("Issues", "totalIssueContributions", "M8 1.5A6.5 6.5 0 1 1 8 14.5A6.5 6.5 0 1 1 8 1.5M8 7V9"),
    ("Code reviews", "totalPullRequestReviewContributions", "M2 2H14V11H7L4 14V11H2ZM5 6L7 8L11 4"),
]
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="437" height="195" viewBox="0 0 437 195" role="img" aria-labelledby="heading">
  <title id="heading">choiym84 · GitHub contributions in the last year</title>
  <rect width="437" height="195" rx="8" fill="#1a1b27"/>
  <g font-family="Arial, sans-serif" font-size="13" fill="#b6d9ec">
    <text x="23" y="34" font-size="18" font-weight="700" fill="#78a3ff">choiym84’s GitHub Stats</text>
    <text x="413" y="33" text-anchor="end" font-size="12" fill="#b4b8d5">Last 12 months</text>
    <path d="M23 50H414" stroke="#333548"/>''']
for i, (label, key, icon) in enumerate(numbers):
    val = c[key]
    if type(val) is not int or val < 0:
        raise ValueError(key)
    y = 78 + i*28
    svg.append(f'    <path d="{icon}" transform="translate(23 {y-13})" fill="none" stroke="#b498f6" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>')
    svg.append(f'    <text x="50" y="{y}">{label}</text><text x="215" y="{y}" text-anchor="end" font-weight="700">{val:,}</text>')
for x, week in enumerate(weeks):
    for day in week["contributionDays"]:
        count = day["contributionCount"]
        color = ["#30354b","#374e80","#4670bb","#6997f3","#a9caff"][sum(count >= n for n in (1,3,6,10))]
        svg.append(f'    <rect x="{260+x*12}" y="{66+int(day["weekday"])*12}" width="9" height="9" rx="2" fill="{color}"/>')
svg.append('    <text x="336" y="168" text-anchor="middle" font-size="12" fill="#b4b8d5">Last 13 weeks</text>\n  </g>\n</svg>')
Path("github-stats.svg").write_text("\n".join(svg)+"\n", encoding="utf-8")
