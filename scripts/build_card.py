#!/usr/bin/env python3
"""生成 GitHub 主页用的卡片 SVG（对标 nine19een 的 neofetch 卡）。

做法：
- ASCII 形象逐字符输出成 <text>，每字一个 fill，颜色取手绘图采样色；
- 等宽字体以 base64 woff2 内嵌（别人机器上没有这个字体会错位）；
- 右侧信息栏、色板、更新时间由脚本算出来；
- 数字来自 scripts/stats.json（由 update_stats.py 刷新）。

输入：scripts/ascii-fries.json, scripts/stats.json, scripts/fonts/*.woff2
输出：assets/card-dark.svg
"""
import base64
import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HERE = ROOT / "scripts"
ASSETS = ROOT / "assets"

ASCII = json.loads((HERE / "ascii-fries.json").read_text(encoding="utf-8"))["card"]
STATS = json.loads((HERE / "stats.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- 版面参数
BG, BORDER, MUTED, TEXT, ACCENT = "#0d1117", "#30363d", "#8b949e", "#c9d1d9", "#6ea8fe"
FONT = "P"

MARGIN = 40
ART_X, ART_Y = MARGIN, 106
CELL_W, CELL_H = 8.0, 15.2           # 高/宽 = 1.9，与 ASCII 取样一致
ART_FS = CELL_W / 0.6                 # 等宽字体字宽约 0.6em

ART_W = ASCII["cols"] * CELL_W
ART_H = ASCII["rows"] * CELL_H

INFO_X = ART_X + ART_W + 58
INFO_Y = 112
INFO_STEP = 26

PALETTE = ["#ffd86b", "#f7c948", "#f59e0b", "#f79ba7", "#e2718a", "#6ea8fe"]
UPDATED = datetime.date.today().isoformat()

ROW_TOP = INFO_Y + 44
ROWS = 12                             # 信息行条数
INFO_BOTTOM = ROW_TOP + (ROWS - 1) * INFO_STEP
PALETTE_Y = ART_Y + ART_H + 28
H = int(max(INFO_BOTTOM + 46, PALETTE_Y + 16 + 44, 545))
W = 1000


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def font_face(weight, path):
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return (f"@font-face{{font-family:{FONT};font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")


def build(font_css):
    out = []
    out.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="zxh_fries 的 GitHub 卡片：ASCII 薯条形象与个人资料">'
    )
    out.append("<title>zxh_fries running neofetch</title>")
    out.append(f"<style>{font_css}</style>")

    out.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" '
               f'fill="{BG}" stroke="{BORDER}"/>')
    out.append('<circle cx="24" cy="23" r="5.5" fill="#ff5f56"/>')
    out.append('<circle cx="42" cy="23" r="5.5" fill="#ffbd2e"/>')
    out.append('<circle cx="60" cy="23" r="5.5" fill="#27c93f"/>')
    out.append(f'<text x="80" y="28" font-family="{FONT}" font-size="13" fill="{MUTED}">'
               'zxh_fries@github — neofetch</text>')
    out.append(f'<line x1="1" y1="46" x2="{W - 1}" y2="46" stroke="#21262d"/>')

    # ASCII 形象
    for r, line in enumerate(ASCII["lines"]):
        for c, (ch, color) in enumerate(line):
            if ch == " " or not color:
                continue
            x = round(ART_X + c * CELL_W, 2)
            y = round(ART_Y + r * CELL_H, 2)
            out.append(
                f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{ART_FS:.2f}" '
                f'fill="{color}">{esc(ch)}</text>'
            )

    # 信息栏
    out.append(f'<text x="{INFO_X}" y="{INFO_Y}" font-family="{FONT}" font-size="15" '
               f'font-weight="600" fill="{ACCENT}">zxh_fries@github</text>')
    out.append(f'<text x="{INFO_X}" y="{INFO_Y + 17}" font-family="{FONT}" font-size="13" '
               f'fill="#30363d">{"-" * 30}</text>')

    rows = [
        ("OS", "计算机科学与技术 · 大二", None),
        ("Host", "zxh-350.github.io/my-portfolio", None),
        ("Uptime", "2025 起", None),
        ("Shell", "pwsh / bash", None),
        ("Kernel", "C++17 · 算法", None),
        ("Focus", "并发 · 图论 · AI 应用", None),
        ("Projects", "concurrency-lab, cpp-thread-pool,", None),
        ("", "algo-lens, ci-pi-demo", None),
        ("Writing", f"{STATS['notes']} 篇算法复盘", None),
        ("GitHub", f"{STATS['repos']} repos · {STATS['stars']} stars · "
                   f"{STATS['followers']} followers", None),
        ("Contact", "github.com/zxh-350", None),
        ("", "", None),
    ]

    y = ROW_TOP
    for key, val, _ in rows:
        if key:
            out.append(f'<text x="{INFO_X}" y="{y}" font-family="{FONT}" font-size="13" '
                       f'fill="{MUTED}">{esc(key)}</text>')
        if val:
            out.append(f'<text x="{INFO_X + 92}" y="{y}" font-family="{FONT}" font-size="13" '
                       f'fill="{TEXT}">{esc(val)}</text>')
        y += INFO_STEP

    # 色板
    for i, color in enumerate(PALETTE):
        out.append(f'<rect x="{ART_X + i * 22}" y="{PALETTE_Y}" width="16" height="16" '
                   f'rx="3" fill="{color}"/>')

    out.append(f'<text x="{W - MARGIN}" y="{H - 24}" text-anchor="end" font-family="{FONT}" '
               f'font-size="12" fill="{MUTED}">updated {UPDATED}</text>')
    out.append("</svg>")
    return "".join(out)


def main():
    font_css = font_face(400, HERE / "fonts" / "plex-mono-400.woff2") + \
               font_face(600, HERE / "fonts" / "plex-mono-600.woff2")
    ASSETS.mkdir(exist_ok=True)
    svg = build(font_css)
    (ASSETS / "card-dark.svg").write_text(svg, encoding="utf-8")
    p = ASSETS / "card-dark.svg"
    print(f"card-dark.svg {p.stat().st_size / 1024:.1f} KB  {W}x{H}")


if __name__ == "__main__":
    main()
