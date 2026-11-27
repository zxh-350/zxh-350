"""生成站点图标（像素薯条版）。

从像素图直接画，不用放大原 JPEG，边缘才干净。
- 白底圆角方卡 → favicon / apple-touch / manifest 图标（深浅主题下都清楚）
- 透明底 → 备用
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw

A = Path(r'D:\hareness\gh-profile\assets')
PIX = Path(r'D:\hareness\gh-profile\scripts\pixels-fries.json')
OUT = Path(r'D:\hareness\my-portfolio\public')

data = json.loads(PIX.read_text(encoding='utf-8'))
GRID = data['cells']
CELL = 4
SIZE = GRID * CELL

art = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
dr = ImageDraw.Draw(art)
for r, row in enumerate(data['lines']):
    for c, color in enumerate(row):
        if not color:
            continue
        x, y = c * CELL, r * CELL
        dr.rectangle([x, y, x + CELL - 1, y + CELL - 1], fill=color)

# 图标底：白底圆角，薯条占 92%
BASE = 512
pad = 20
icon = Image.new('RGBA', (BASE, BASE), (0, 0, 0, 0))
mask = Image.new('L', (BASE, BASE), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, BASE - 1, BASE - 1], radius=64, fill=255)
bg = Image.new('RGBA', (BASE, BASE), (253, 246, 236, 255))
icon.paste(bg, (0, 0), mask)
inner = art.resize((BASE - pad * 2, BASE - pad * 2), Image.NEAREST)
icon.alpha_composite(inner, (pad, pad))

sizes = {
    'fries-32.png': 32,
    'fries-64.png': 64,
    'fries-180.png': 180,
    'fries-192.png': 192,
    'fries-512.png': 512,
}
for name, size in sizes.items():
    icon.resize((size, size), Image.LANCZOS).save(OUT / name)
    print(name, (OUT / name).stat().st_size, 'bytes')
