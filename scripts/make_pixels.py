"""把手绘图采样成细像素块（供 build_card.py 画成 SVG 色块）。

要点：
- 先用中值切分量化到 24 色，去掉 JPEG 噪点，画面才不碎；
- 每格取量化后颜色的均值，再吸附到最近的调色板色；
- 输出 128×128 的色格（缩小后仍是干净形状）。

输出 scripts/pixels-fries.json
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

A = Path(r'D:\hareness\gh-profile\assets')
OUT = Path(r'D:\hareness\gh-profile\scripts')

GRID = 128
ALPHA_CUT = 0.30
COLORS = 24

src = Image.open(A / 'fries.png').convert('RGBA')
H, W = src.size

# 量化到固定调色板（只对不透明部分有意义）
rgb = src.convert('RGB')
quant = rgb.quantize(colors=COLORS, method=Image.MEDIANCUT, dither=Image.NONE)
pal_hex = []
pal_rgb = []
for i in range(COLORS):
    cnt = quant.getpalette()[i * 3:i * 3 + 3]
    pal_hex.append('#%02x%02x%02x' % tuple(cnt))
    pal_rgb.append(cnt)
# 去掉没用到的调色板项
used_idx = {idx for _, idx in quant.getcolors(maxcolors=COLORS * 4) or []}
keep = [i for i in used_idx]
pal_hex = [pal_hex[i] for i in keep]
pal_rgb = np.array([pal_rgb[i] for i in keep], dtype=float)

q_arr = np.array(quant)               # H, W 索引
alpha = np.asarray(src)[..., 3] / 255.0

ys = np.linspace(0, H, GRID + 1).astype(int)
xs = np.linspace(0, W, GRID + 1).astype(int)

lines = []
for r in range(GRID):
    row = []
    for c in range(GRID):
        a = alpha[ys[r]:ys[r + 1], xs[c]:xs[c + 1]]
        cover = float(a.mean()) if a.size else 0.0
        if cover < ALPHA_CUT:
            row.append(None)
            continue
        idxs = q_arr[ys[r]:ys[r + 1], xs[c]:xs[c + 1]].reshape(-1)
        # 该格出现最多的调色板色，避免边缘混色
        vals, counts = np.unique(idxs, return_counts=True)
        idx = int(vals[counts.argmax()])
        # 平均色更平滑：用 mean 后吸附到最近调色板
        mask = keep.index(idx) if idx in keep else 0
        base = pal_rgb[mask]
        # 软化：向白色混 22%，并压低饱和度，避免纯色块太跳
        soft = base * 0.90 + 255.0 * 0.10
        lum = float(0.299 * soft[0] + 0.587 * soft[1] + 0.114 * soft[2])
        soft = lum + (soft - lum) * 0.92
        row.append('#%02x%02x%02x' % tuple(int(round(v)) for v in np.clip(soft, 0, 255)))
    lines.append(row)

data = {'cells': GRID, 'rows': GRID, 'alphaCut': ALPHA_CUT,
        'palette': pal_hex, 'lines': lines}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'pixels-fries.json').write_text(json.dumps(data), encoding='utf-8')
filled = sum(1 for row in lines for v in row if v)
print(f'grid {GRID}x{GRID}  filled {filled}  colors {len(pal_hex)}')
print('palette:', ' '.join(pal_hex[:12]), '...')
print('size', (OUT / 'pixels-fries.json').stat().st_size, 'bytes')
