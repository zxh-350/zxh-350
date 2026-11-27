"""从薯条卡片图生成站点用的图标尺寸。"""
from PIL import Image
from pathlib import Path

card = Image.open(r'D:\hareness\gh-profile\assets\fries-card.png').convert('RGBA')
out = Path(r'D:\hareness\my-portfolio\public')

sizes = {
    'fries-32.png': 32,      # favicon
    'fries-64.png': 64,      # 页头小图标
    'fries-180.png': 180,    # apple-touch-icon
    'fries-192.png': 192,    # manifest
    'fries-512.png': 512,    # manifest
}
for name, size in sizes.items():
    card.resize((size, size), Image.LANCZOS).save(out / name)
    print(name, (out / name).stat().st_size, 'bytes')
