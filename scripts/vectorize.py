"""把手绘图矢量化（vtracer），保留它自己的变换，整体内嵌进卡片。

注意：vtracer 的输出里路径是带 group 变换的（含 Y 轴翻转）。
拆开只取 d 会得到上下颠倒的图，所以这里保留整段内容，用「嵌套 svg」放进卡片。

做法：
1. 合成到米色底（与卡片形象底板同色，边缘混色会隐掉）；
2. vtracer 描成彩色 spline；
3. 去掉与底色接近的那层（背景），其余内容原样保留。
"""
import json
import re
from pathlib import Path

import vtracer
from PIL import Image

A = Path(r'D:\hareness\gh-profile\assets')
HERE = Path(r'D:\hareness\gh-profile\scripts')

SIZE = 512
BG = (253, 246, 236)

art = Image.open(A / 'fries.png').convert('RGBA').resize((SIZE, SIZE), Image.LANCZOS)
# alpha 二值化：去掉抗锯齿混色，否则描出来会留一圈灰边
alpha = art.getchannel('A').point(lambda v: 255 if v >= 128 else 0)
art.putalpha(alpha)
flat = Image.new('RGB', (SIZE, SIZE), BG)
flat.paste(art, (0, 0), art)

src = HERE / '_trace-input.png'
out = HERE / '_trace-output.svg'
flat.save(src)

vtracer.convert_image_to_svg_py(
    str(src),
    str(out),
    colormode='color',
    hierarchical='stacked',
    mode='spline',
    filter_speckle=8,
    color_precision=6,
    layer_difference=16,
    corner_threshold=60,
    length_threshold=4.0,
    splice_threshold=45,
    path_precision=4,
)

svg = out.read_text(encoding='utf-8')

vb = re.search(r'viewBox="([^"]+)"', svg)
viewbox = vb.group(1) if vb else f'0 0 {SIZE} {SIZE}'
inner = re.sub(r'^.*?<svg[^>]*>', '', svg, flags=re.S)
inner = re.sub(r'</svg>\s*$', '', inner, flags=re.S)


def near_bg(fill):
    if fill is None:
        return False
    if fill.startswith('#'):
        h = fill.lstrip('#')
        if len(h) == 6:
            rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
        else:
            return False
    else:
        nums = re.findall(r'\d+', fill)
        if len(nums) < 3:
            return False
        rgb = [int(v) for v in nums[:3]]
    # 欧氏距离：边缘混色离米色很近，整条剔除；真正的黄色离米色很远
    return sum((v - b) ** 2 for v, b in zip(rgb, BG)) < 55 ** 2


# 删掉背景层
dropped = 0


def drop_bg(match):
    global dropped
    tag = match.group(0)
    fill = re.search(r'fill="([^"]+)"', tag)
    if fill and near_bg(fill.group(1)):
        dropped += 1
        return ''
    return tag


inner = re.sub(r'<path[^>]*/>', drop_bg, inner)

data = {'viewBox': viewbox, 'inner': inner}
(HERE / 'fries-paths.json').write_text(json.dumps(data), encoding='utf-8')

src.unlink(missing_ok=True)
out.unlink(missing_ok=True)
print(f'viewBox {viewbox}  背景层剔除 {dropped}  '
      f'{(HERE / "fries-paths.json").stat().st_size/1024:.1f} KB')
