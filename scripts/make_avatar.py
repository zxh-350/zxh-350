"""把像素格组合成一张干净的透明 PNG / 头像 PNG。

不用把 512 的原图放大（会糊），而是用 scripts/pixels-fries.json 的色格直接画：
每格 4px，边缘干净，缩小后也清楚。

输出：
  assets/fries-pixel.png       透明底，512（站点/文档用）
  assets/fries-avatar.png      白底圆角 460（GitHub 头像上传用）
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(r'D:\hareness\gh-profile\scripts')
A = Path(r'D:\hareness\gh-profile\assets')
PIX = json.loads((HERE / 'pixels-fries.json').read_text(encoding='utf-8'))
GRID = PIX['cells']
CELL = 4                                  # 每格像素
SIZE = GRID * CELL

art = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
dr = ImageDraw.Draw(art)
for r, row in enumerate(PIX['lines']):
    for c, color in enumerate(row):
        if not color:
            continue
        x, y = c * CELL, r * CELL
        dr.rectangle([x, y, x + CELL - 1, y + CELL - 1], fill=color)

# 透明底大图
art.resize((512, 512), Image.NEAREST).save(A / 'fries-pixel.png')

# 头像：白底 + 圆角，四周留白
AV = 460
pad = 34
card = Image.new('RGBA', (AV, AV), (0, 0, 0, 0))
mask = Image.new('L', (AV, AV), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, AV - 1, AV - 1], radius=52, fill=255)
bg = Image.new('RGBA', (AV, AV), (255, 255, 255, 255))
card.paste(bg, (0, 0), mask)
inner = art.resize((AV - pad * 2, AV - pad * 2), Image.NEAREST)
card.alpha_composite(inner, (pad, pad))
card.convert('RGB').save(A / 'fries-avatar.png')

for f in ('fries-pixel.png', 'fries-avatar.png'):
    print(f, (A / f).stat().st_size, 'bytes')
