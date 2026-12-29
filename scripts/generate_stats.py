#!/usr/bin/env python3
"""GitHubの公開情報を集計し、プロフィール用の統計カード(SVG)を作る。

使い方: GH_TOKEN=... python3 scripts/generate_stats.py
1つでも取得に失敗したら、カードを書き換えずに異常終了する。
"""
import datetime
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USER = "atinfinity"
OUT = Path(__file__).resolve().parent.parent / "img"
W = 640  # カードの幅
PAD = 24
# 色は言語ごとに固定し、順位が変わっても塗り替えない。ここにない言語は「その他」にまとめる
LANGUAGES = {"Python": "s1", "C++": "s2", "Dockerfile": "s3"}
THEMES = {
    "light": {"bg": "#ffffff", "border": "#d1d9e0", "ink": "#1f2328", "sub": "#59636e", "grid": "#e7e7e7",
              "axis": "#c2c2c2", "s1": "#257de0", "s2": "#f47230", "s3": "#00b894", "other": "#767676"},
    "dark": {"bg": "#0d1117", "border": "#3d444d", "ink": "#f0f6fc", "sub": "#9198a1", "grid": "#262c36",
             "axis": "#3d444d", "s1": "#338ced", "s2": "#e76624", "s3": "#00a888", "other": "#6e7681"},
}
CALENDAR = """query($u: String!) { user(login: $u) { contributionsCollection { contributionCalendar {
  totalContributions weeks { contributionDays { date contributionCount } } } } } }"""


def get(path, body=None, **params):
    url = f"https://api.github.com/{path}?{urllib.parse.urlencode(params)}"
    payload = json.dumps(body).encode() if body else None
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-stats"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, payload, headers), timeout=30) as res:
                data = json.load(res)
            if not data or not isinstance(data, dict) or not data.get("incomplete_results"):
                return data
            error = RuntimeError(f"検索結果が不完全: {path}")
        except (urllib.error.URLError, TimeoutError) as e:
            error = e
        if attempt < 2:
            time.sleep(10 * (attempt + 1))
    raise error


def count(kind, query):
    # is:public を付け、トークンの権限によらず公開分だけを数える
    return get(f"search/{kind}", q=f"author:{USER} is:public {query}", per_page=1)["total_count"]


def collect():
    repos, page = [], 1
    while batch := get(f"users/{USER}/repos", type="owner", per_page=100, page=page):
        repos += [r for r in batch if not r["fork"] and not r["private"]]
        page += 1
    langs = dict.fromkeys([*LANGUAGES, "その他"], 0)
    for r in repos:
        if r["language"]:
            langs[r["language"] if r["language"] in LANGUAGES else "その他"] += 1
    res = get("graphql", body={"query": CALENDAR, "variables": {"u": USER}})
    if res.get("errors"):
        raise RuntimeError(res["errors"])
    cal = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    # 途中の週は少なく見えてしまうので、7日そろった週だけを描く
    weeks = [
        (datetime.date.fromisoformat(w["contributionDays"][0]["date"]),
         sum(d["contributionCount"] for d in w["contributionDays"]))
        for w in cal["weeks"] if len(w["contributionDays"]) == 7
    ]
    return {
        "total": cal["totalContributions"],
        "tiles": [
            ("獲得スター", sum(r["stargazers_count"] for r in repos)),
            ("公開リポジトリ", len(repos)),
            ("マージされたPR", count("issues", "is:pr is:merged")),
            ("作成したIssue", count("issues", "is:issue")),
        ],
        "weeks": weeks,
        "langs": langs,
    }


def nice_step(peak):
    """目盛りが2〜4本になる、きりのよい間隔"""
    unit = 1
    while True:
        for m in (1, 2, 5):
            if peak / (unit * m) <= 4:
                return unit * m
        unit *= 10


def text(x, y, s, fill, size=12, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" {extra}>{s}</text>'


def columns(weeks, c, top, height):
    """週ごとのコントリビューション数の棒グラフ"""
    left, right = PAD + 38, W - PAD
    base = top + height
    peak = max(1, max(n for _, n in weeks))
    step = nice_step(peak)
    limit = max(peak, step * 2)
    band = (right - left) / len(weeks)
    out = []
    for v in range(0, int(limit) + 1, step):
        y = base - height * v / limit
        out.append(f'<path d="M{left} {y:.1f}H{right}" stroke="{c["axis"] if v == 0 else c["grid"]}"/>')
        out.append(text(left - 8, y + 4, f"{v:,}", c["sub"], 11, 'text-anchor="end"'))
    last_label = None
    for i, (day, n) in enumerate(weeks):
        x, w = left + i * band + 1, band - 2
        if n:
            h = max(1.5, height * n / limit)
            r = min(3, h, w / 2)
            out.append(f'<path fill="{c["s1"]}" d="M{x:.1f} {base:.1f}v{-(h - r):.1f}q0 {-r:.1f} {r:.1f} {-r:.1f}'
                       f'h{w - 2 * r:.1f}q{r:.1f} 0 {r:.1f} {r:.1f}v{h - r:.1f}z"/>')
        if day.day <= 7 and day.month % 2 == 1 and day.month != last_label:
            out.append(text(x, base + 18, f"{day.year}年{day.month}月" if last_label is None else f"{day.month}月", c["sub"], 11))
            last_label = day.month
    i = max(range(len(weeks)), key=lambda k: weeks[k][1])
    x = min(max(left + (i + 0.5) * band, left + 60), right - 60)
    out.append(text(x, base - height * peak / limit - 7, f"最多の週 {peak:,}件", c["ink"], 12, 'text-anchor="middle" font-weight="600"'))
    return out


def languages(langs, c, y):
    """言語構成の帯グラフ。幅が足りない区画の割合は凡例に書く"""
    parts = [(k, n) for k, n in langs.items() if n]
    total = sum(n for _, n in parts)
    room = W - 2 * PAD - 2 * (len(parts) - 1)
    out, x, lx = [], PAD, PAD
    for name, n in parts:
        w, color, share = room * n / total, c[LANGUAGES.get(name, "other")], f"{n / total:.0%}"
        inside = w >= 44
        out.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="28" rx="4" fill="{color}"/>')
        if inside:
            out.append(text(x + 10, y + 19, share, "#ffffff", 13, 'font-weight="600"'))
        x += w + 2
        out.append(f'<rect x="{lx}" y="{y + 42}" width="10" height="10" rx="2" fill="{color}"/>')
        out.append(text(lx + 16, y + 51, name if inside else f"{name} {share}", c["ink"]))
        lx += 120
    return out


def render(s, c):
    height = 436
    summary = [("過去1年のコントリビューション", s["total"]), *s["tiles"]]
    label = "、".join(f"{k} {v:,}" for k, v in summary)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" role="img" '
        f'aria-label="{label}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', \'Hiragino Sans\', '
        f'\'Noto Sans JP\', sans-serif">',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{height - 1}" rx="8" fill="{c["bg"]}" stroke="{c["border"]}"/>',
        text(PAD, 36, "過去1年のコントリビューション", c["sub"], 13),
        text(PAD, 84, f'{s["total"]:,}', c["ink"], 48, 'font-weight="600"'),
    ]
    for i, (k, v) in enumerate(s["tiles"]):
        x, y = 336 + i % 2 * 150, 30 + i // 2 * 48
        out += [text(x, y, k, c["sub"]), text(x, y + 24, f"{v:,}", c["ink"], 22, 'font-weight="600"')]
    out.append(text(PAD, 134, "週ごとの件数", c["ink"], 13, 'font-weight="600"'))
    out += columns(s["weeks"], c, 164, 124)
    out.append(text(PAD, 342, "公開リポジトリの主要言語", c["ink"], 13, 'font-weight="600"'))
    out += languages(s["langs"], c, 354)
    return "\n".join([*out, "</svg>\n"])


def main():
    stats = collect()
    cards = {name: render(stats, colors) for name, colors in THEMES.items()}
    OUT.mkdir(exist_ok=True)
    for name, svg in cards.items():
        (OUT / f"stats-{name}.svg").write_text(svg, encoding="utf-8")
    print(f"コントリビューション: {stats['total']:,}（{len(stats['weeks'])}週分を描画）")
    for k, v in [*stats["tiles"], *stats["langs"].items()]:
        print(f"{k}: {v:,}")


if __name__ == "__main__":
    main()
