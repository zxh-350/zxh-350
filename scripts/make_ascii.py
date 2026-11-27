"""把薯条手绘图转成彩色 ASCII，供 build_card.py 拼进 SVG。

用透明版 fries.png：白底已经抠掉，覆盖率和亮度都是干净信号。
- 亮色区（薯条黄、盒子粉）→ 按亮度给密度，字符颜色取采样色；
- 深色描边（脸、手脚）→ 深底上看不见，改成浅灰色中等密度，让轮廓能读出来。

输出 scripts/ascii-fries.json
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

A = Path(r'D:\hareness\gh-profile\assets')
OUT = Path(r'D:\hareness\gh-profile\scripts')
CELL_RATIO = 1.9                       # 字符格子 高/宽
RAMP = " .:-=+*#%@"

src = Image.open(A / 'fries.png').convert('RGBA')
arr = np.asarray(src).astype(float)
H, W = arr.shape[:2]

OUTLINE = '#dfe6ef'                    # 描边在深底上的颜色
OUTLINE_DENSITY = 0.62


def to_ascii(cols):
    rows = max(1, round(cols * (H / W) / CELL_RATIO))
    ys = np.linspace(0, H, rows + 1).astype(int)
    xs = np.linspace(0, W, cols + 1).astype(int)
    lines = []
    for r in range(rows):
        line = []
        for c in range(cols):
            cell = arr[ys[r]:ys[r + 1], xs[c]:xs[c + 1]]
            if cell.size == 0:
                line.append([' ', None])
                continue
            alpha = cell[..., 3] / 255.0
            cover = float(alpha.mean())
            if cover < 0.14:
                line.append([' ', None])
                continue
            rgb = cell[..., :3].reshape(-1, 3)
            wts = alpha.reshape(-1, 1)
            total = float(wts.sum())
            mean = (rgb * wts).sum(axis=0) / total if total > 1e-6 else rgb.mean(axis=0)
            lum = float(0.299 * mean[0] + 0.587 * mean[1] + 0.114 * mean[2])
            if lum < 105:                       # 深色描边
                density = OUTLINE_DENSITY
                color = OUTLINE
            else:                                # 彩色填充
                density = cover * (0.40 + 0.60 * (lum / 255.0))
                color = '#%02x%02x%02x' % (
                    int(mean[0]), int(mean[1]), int(mean[2])
                )
            idx = min(len(RAMP) - 1, max(1, int(round(density * (len(RAMP) - 1)))))
            line.append([RAMP[idx], color])
        lines.append(line)
    return {'cols': cols, 'rows': rows, 'cellRatio': CELL_RATIO, 'lines': lines}


data = {'card': to_ascii(50)}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'ascii-fries.json').write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')

v = data['card']
print('grid', v['cols'], 'x', v['rows'])
print('\n'.join(''.join(ch for ch, _ in line) for line in v['lines']))
print('size', (OUT / 'ascii-fries.json').stat().st_size, 'bytes')
