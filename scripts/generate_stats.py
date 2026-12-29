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
THEMES = {
    "light": {"bg": "#ffffff", "border": "#d1d9e0", "title": "#0969da", "text": "#59636e", "value": "#1f2328"},
    "dark": {"bg": "#0d1117", "border": "#3d444d", "title": "#4493f8", "text": "#9198a1", "value": "#f0f6fc"},
}


def get(path, **params):
    url = f"https://api.github.com/{path}?{urllib.parse.urlencode(params)}"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-stats"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as res:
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
    since = datetime.date.today() - datetime.timedelta(days=365)
    return [
        ("獲得スター", sum(r["stargazers_count"] for r in repos)),
        ("公開リポジトリ", len(repos)),
        ("コミット（過去1年）", count("commits", f"author-date:>={since}")),
        ("マージされたPR", count("issues", "is:pr is:merged")),
        ("作成したIssue", count("issues", "is:issue")),
    ]


def render(stats, c):
    label = "、".join(f"{k} {v:,}" for k, v in stats)
    rows = "".join(
        f'<text x="24" y="{72 + i * 26}" fill="{c["text"]}">{k}</text>'
        f'<text x="376" y="{72 + i * 26}" fill="{c["value"]}" font-weight="600" text-anchor="end">{v:,}</text>\n'
        for i, (k, v) in enumerate(stats)
    )
    height = 72 + (len(stats) - 1) * 26 + 24
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="{height}" viewBox="0 0 400 {height}" '
        f'role="img" aria-label="{label}" font-size="14" '
        f'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', \'Hiragino Sans\', \'Noto Sans JP\', sans-serif">\n'
        f'<rect x="0.5" y="0.5" width="399" height="{height - 1}" rx="6" fill="{c["bg"]}" stroke="{c["border"]}"/>\n'
        f'<text x="24" y="38" fill="{c["title"]}" font-size="16" font-weight="600">GitHubでの活動</text>\n'
        f"{rows}</svg>\n"
    )


def main():
    stats = collect()
    OUT.mkdir(exist_ok=True)
    for name, colors in THEMES.items():
        (OUT / f"stats-{name}.svg").write_text(render(stats, colors), encoding="utf-8")
    for k, v in stats:
        print(f"{k}: {v:,}")


if __name__ == "__main__":
    main()
