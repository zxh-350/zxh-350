#!/usr/bin/env python3
"""生成 GitHub 主页卡片 SVG（对标 nine19een 的 neofetch 卡，形象用细像素块）。

要点：
- 形象由 scripts/pixels-fries.json 的 128×128 色格画成 <rect>，相邻同色横向合并，文件小、边缘干净；
- 等宽字体以 base64 woff2 内嵌（别人机器上没有该字体会导致错位）；
- 右侧信息栏、色板、更新时间由脚本计算；
- 数字来自 scripts/stats.json（update_stats.py 刷新）。

输出：assets/card-dark.svg
"""
import base64
import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HERE = ROOT / "scripts"
ASSETS = ROOT / "assets"

PIX = json.loads((HERE / "pixels-fries.json").read_text(encoding="utf-8"))
STATS = json.loads((HERE / "stats.json").read_text(encoding="utf-8"))

BG, BORDER, MUTED, TEXT, ACCENT = "#0d1117", "#30363d", "#8b949e", "#c9d1d9", "#6ea8fe"
FONT = "P"
MARGIN = 40

W = 1000
ART = 420                                   # 形象绘制边长
CELL = ART / PIX["cells"]                   # 每格边长（128 格）
ART_X, ART_Y = MARGIN, 104

INFO_X = ART_X + ART + 58
INFO_Y, INFO_STEP = 112, 26
ROW_TOP = INFO_Y + 44
ROWS = 12
INFO_BOTTOM = ROW_TOP + (ROWS - 1) * INFO_STEP

PALETTE = ["#ffd86b", "#f7c948", "#f59e0b", "#f79ba7", "#e2718a", "#6ea8fe"]
PALETTE_Y = ART_Y + ART + 26
H = int(max(INFO_BOTTOM + 46, PALETTE_Y + 16 + 44, 545))
UPDATED = datetime.date.today().isoformat()


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def font_face(weight, path):
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return (f"@font-face{{font-family:{FONT};font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")


def art_rects():
    """逐行把同色相邻格合并成一条 rect。"""
    out = []
    for r, row in enumerate(PIX["lines"]):
        c = 0
        while c < len(row):
            color = row[c]
            if not color:
                c += 1
                continue
            start = c
            while c < len(row) and row[c] == color:
                c += 1
            run = c - start
            x = round(ART_X + start * CELL, 2)
            y = round(ART_Y + r * CELL, 2)
            w = round(run * CELL + 0.35, 2)      # 多叠 0.35px，避免缩放时露缝
            h = round(CELL + 0.35, 2)
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')
    return out


def build(font_css):
    out = []
    out.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="zxh_fries 的 GitHub 卡片：像素薯条形象与个人资料">'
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

    out.extend(art_rects())

    out.append(f'<text x="{INFO_X}" y="{INFO_Y}" font-family="{FONT}" font-size="15" '
               f'font-weight="600" fill="{ACCENT}">zxh_fries@github</text>')
    out.append(f'<text x="{INFO_X}" y="{INFO_Y + 17}" font-family="{FONT}" font-size="13" '
               f'fill="#30363d">{"-" * 30}</text>')

    rows = [
        ("OS", "计算机科学与技术 · 大二"),
        ("Host", "zxh-350.github.io/my-portfolio"),
        ("Uptime", "2025 起"),
        ("Shell", "pwsh / bash"),
        ("Kernel", "C++17 · 算法"),
        ("Focus", "并发 · 图论 · AI 应用"),
        ("Projects", "concurrency-lab, cpp-thread-pool,"),
        ("", "algo-lens, ci-pi-demo"),
        ("Writing", f"{STATS['notes']} 篇算法复盘"),
        ("GitHub", f"{STATS['repos']} repos · {STATS['stars']} stars · "
                   f"{STATS['followers']} followers"),
        ("Contact", "github.com/zxh-350"),
        ("", ""),
    ]
    y = ROW_TOP
    for key, val in rows:
        if key:
            out.append(f'<text x="{INFO_X}" y="{y}" font-family="{FONT}" font-size="13" '
                       f'fill="{MUTED}">{esc(key)}</text>')
        if val:
            out.append(f'<text x="{INFO_X + 92}" y="{y}" font-family="{FONT}" font-size="13" '
                       f'fill="{TEXT}">{esc(val)}</text>')
        y += INFO_STEP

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
    print(f"card-dark.svg {p.stat().st_size / 1024:.1f} KB  {W}x{H}  "
          f"rects={svg.count('<rect x=')}")


if __name__ == "__main__":
    main()
