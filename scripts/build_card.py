#!/usr/bin/env python3
"""生成主页卡片 SVG（深浅两套，柔和的暖色调，不是纯黑终端）。

设计取向：
- 底色用暖米色/暖炭灰，不再用纯黑 #0d1117，和 GitHub 页面更贴；
- 圆角加大、分隔线换成 1px 淡线、圆点改成低饱和；
- 形象后面垫一层同色系的浅色圆角底，让像素块不直接压在背景上；
- 字体仍内嵌，保证别人的机器上不塌。

输出：assets/card-light.svg（浅色主题）、assets/card-dark.svg（深色主题）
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

FONT = "P"
MARGIN = 40
W = 1000
ART = 420
CELL = ART / PIX["cells"]
ART_X, ART_Y = MARGIN, 108
INFO_X = ART_X + ART + 56
INFO_Y, INFO_STEP = 116, 26
ROW_TOP = INFO_Y + 46
ROWS = 12
INFO_BOTTOM = ROW_TOP + (ROWS - 1) * INFO_STEP
PALETTE_Y = ART_Y + ART + 30
H = int(max(INFO_BOTTOM + 48, PALETTE_Y + 16 + 46, 560))
RADIUS = 24

THEMES = {
    "light": {
        "bg1": "#fffdf9", "bg2": "#fdf3e6", "border": "#ecdfcd",
        "title": "#9b9084", "dot": ["#f3b6b0", "#f3d193", "#a9cfa4"],
        "art_bg": "#fdf0df", "art_border": "#f3e4d1",
        "text": "#4a4440", "muted": "#9d9287", "accent": "#b5622f",
        "rule": "#e8dccc", "swatch": ["#f5cf72", "#eec24f", "#ef9a61",
                                       "#f0a8ad", "#df848d", "#f6e7cf"],
        "updated": "#b3a898",
    },
    "dark": {
        "bg1": "#1d1c22", "bg2": "#242129", "border": "#39343f",
        "title": "#a9a2b3", "dot": ["#a87e7c", "#a68f68", "#7f9a7c"],
        "art_bg": "#2a2630", "art_border": "#39333f",
        "text": "#ece6de", "muted": "#a49dad", "accent": "#f2a273",
        "rule": "#37323d", "swatch": ["#f5cf72", "#eec24f", "#ef9a61",
                                       "#f0a8ad", "#df848d", "#4a424f"],
        "updated": "#8f889a",
    },
}
UPDATED = datetime.date.today().isoformat()


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def font_face(weight, path):
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return (f"@font-face{{font-family:{FONT};font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")


def art_rects():
    parts = []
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
            w = round(run * CELL + 0.35, 2)
            h = round(CELL + 0.35, 2)
            parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')
    return parts


def build(theme_name, font_css):
    t = THEMES[theme_name]
    out = []
    out.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="zxh_fries 的主页卡片：像素薯条形象与个人资料">'
    )
    out.append("<title>zxh_fries running neofetch</title>")
    out.append(f"<style>{font_css}</style>")
    out.append(
        f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{t["bg1"]}"/>'
        f'<stop offset="1" stop-color="{t["bg2"]}"/></linearGradient></defs>'
    )

    # 卡片
    out.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{RADIUS}" '
               f'fill="url(#bg)" stroke="{t["border"]}" stroke-width="2"/>')

    # 顶部：低饱和圆点 + 标题
    for i, color in enumerate(t["dot"]):
        out.append(f'<circle cx="{26 + i * 18}" cy="26" r="5.5" fill="{color}"/>')
    out.append(f'<text x="86" y="31" font-family="{FONT}" font-size="13" '
               f'fill="{t["title"]}">zxh_fries@github</text>')
    out.append(f'<line x1="32" y1="50" x2="{W - 32}" y2="50" stroke="{t["border"]}"/>')

    # 形象底板
    out.append(f'<rect x="{ART_X - 16}" y="{ART_Y - 16}" width="{ART + 32}" '
               f'height="{ART + 32}" rx="20" fill="{t["art_bg"]}" '
               f'stroke="{t["art_border"]}"/>')
    out.extend(art_rects())

    # 信息栏
    out.append(f'<text x="{INFO_X}" y="{INFO_Y}" font-family="{FONT}" font-size="16" '
               f'font-weight="600" fill="{t["accent"]}">zxh_fries@github</text>')
    out.append(f'<line x1="{INFO_X}" y1="{INFO_Y + 14}" x2="{INFO_X + 300}" '
               f'y2="{INFO_Y + 14}" stroke="{t["rule"]}"/>')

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
                       f'fill="{t["muted"]}">{esc(key)}</text>')
        if val:
            out.append(f'<text x="{INFO_X + 92}" y="{y}" font-family="{FONT}" font-size="13" '
                       f'fill="{t["text"]}">{esc(val)}</text>')
        y += INFO_STEP

    # 色板
    for i, color in enumerate(t["swatch"]):
        out.append(f'<rect x="{ART_X + i * 24}" y="{PALETTE_Y}" width="17" height="17" '
                   f'rx="5" fill="{color}"/>')

    out.append(f'<text x="{W - MARGIN}" y="{H - 26}" text-anchor="end" font-family="{FONT}" '
               f'font-size="12" fill="{t["updated"]}">updated {UPDATED}</text>')
    out.append("</svg>")
    return "".join(out)


def main():
    font_css = font_face(400, HERE / "fonts" / "plex-mono-400.woff2") + \
               font_face(600, HERE / "fonts" / "plex-mono-600.woff2")
    ASSETS.mkdir(exist_ok=True)
    for theme in ("light", "dark"):
        p = ASSETS / f"card-{theme}.svg"
        p.write_text(build(theme, font_css), encoding="utf-8")
        print(f"{p.name} {p.stat().st_size / 1024:.1f} KB  {W}x{H}")


if __name__ == "__main__":
    main()
