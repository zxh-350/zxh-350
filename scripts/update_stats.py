#!/usr/bin/env python3
"""刷新 scripts/stats.json 里的 GitHub 数字，然后重新生成卡片。

只用标准库，GitHub Action 里不需要装依赖。
GITHUB_TOKEN 存在时会带上（提高限额，也能读私有仓库）。
"""
import json
import os
import pathlib
import urllib.request

USER = "zxh-350"
REPO = "my-portfolio"
ROOT = pathlib.Path(__file__).resolve().parent.parent
HERE = ROOT / "scripts"
STATS = HERE / "stats.json"


def api(path):
    url = f"https://api.github.com{path}"
    req = urllib.request.Request(url, headers={"User-Agent": "zxh-350-profile-card"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    data = json.loads(STATS.read_text(encoding="utf-8")) if STATS.exists() else {}
    try:
        user = api(f"/users/{USER}")
        data["followers"] = user.get("followers", data.get("followers", 0))
        data["repos"] = user.get("public_repos", data.get("repos", 0))

        repos = api(f"/users/{USER}/repos?per_page=100")
        data["stars"] = sum(r.get("stargazers_count", 0) for r in repos)

        notes = api(f"/repos/{USER}/{REPO}/contents/src/content/notes")
        data["notes"] = sum(1 for f in notes if f.get("name", "").endswith((".md", ".mdx")))
    except Exception as exc:                     # 网络问题时保留上次的数字
        print(f"stats 刷新失败，沿用旧值：{exc}")

    STATS.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(data, ensure_ascii=False))


if __name__ == "__main__":
    main()
