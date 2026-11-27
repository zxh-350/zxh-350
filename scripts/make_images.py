"""用矢量路径生成头像与站点图标（源 SVG），PNG 由 render_assets 渲染。

为什么改成矢量：像素块放大后边缘有台阶、缩小后发糊；矢量在任何尺寸都是平滑的。
"""
import json
from pathlib import Path

HERE = Path(r'D:\hareness\gh-profile\scripts')
A = Path(r'D:\hareness\gh-profile\assets')

VEC = json.loads((HERE / 'fries-paths.json').read_text(encoding='utf-8'))
CREAM = '#fdf6ec'
BORDER = '#f0e2ce'


def wrap(size, radius, pad_ratio):
    art = size - round(size * pad_ratio) * 2
    inner = (f'<rect x="0" y="0" width="{size}" height="{size}" rx="{radius}" '
             f'fill="{CREAM}" stroke="{BORDER}" stroke-width="2"/>'
             f'<svg x="{round(size * pad_ratio)}" y="{round(size * pad_ratio)}" '
             f'width="{art}" height="{art}" viewBox="{VEC["viewBox"]}" '
             f'preserveAspectRatio="xMidYMid meet">{VEC["inner"]}</svg>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="0 0 {size} {size}">{inner}</svg>')


(A / 'avatar.svg').write_text(wrap(460, 52, 0.075), encoding='utf-8')
(A / 'icon.svg').write_text(wrap(512, 64, 0.055), encoding='utf-8')
for f in ('avatar.svg', 'icon.svg'):
    print(f, (A / f).stat().st_size, 'bytes')
