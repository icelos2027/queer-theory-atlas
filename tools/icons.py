#!/usr/bin/env python3
"""生成主屏幕图标：燕麦底色上的一本打开的书（线描），和其他几个 app 的图标同一风格。
用法：python3 tools/icons.py  → icons/apple-touch-icon.png（180）、icon-192.png、icon-512.png"""
import pathlib
from PIL import Image, ImageDraw

BG = (242, 237, 229)      # --bg 燕麦
INK = (126, 100, 71)      # --accent
SOFT = (226, 214, 196)    # 地面的浅影
S = 2048                  # 先画大图再缩小，边缘更平滑
out = pathlib.Path(__file__).resolve().parent.parent / 'icons'
out.mkdir(exist_ok=True)

img = Image.new('RGB', (S, S), BG)
d = ImageDraw.Draw(img)
u = S / 180               # 以 180 像素的设计稿为单位
w = round(5 * u)          # 线宽

def P(x, y):
    return (round(x * u), round(y * u))

# 地面浅影
d.ellipse([P(38, 132), P(142, 142)], fill=SOFT)
# 左右两页：外沿略向上翘，中缝在 x=90
left = [P(90, 58), P(70, 50), P(40, 52), P(36, 54), P(36, 124), P(40, 122), P(70, 120), P(90, 128)]
right = [P(90, 58), P(110, 50), P(140, 52), P(144, 54), P(144, 124), P(140, 122), P(110, 120), P(90, 128)]
d.line(left + [left[0]], fill=INK, width=w, joint='curve')
d.line(right + [right[0]], fill=INK, width=w, joint='curve')
# 书脊
d.line([P(90, 58), P(90, 128)], fill=INK, width=w)
# 每页三行字
for y in (72, 86, 100):
    d.line([P(48, y), P(78, y + 1)], fill=INK, width=round(3.2 * u))
    d.line([P(102, y + 1), P(132, y)], fill=INK, width=round(3.2 * u))
# 线端圆头
for pt in left + right:
    r = w / 2
    d.ellipse([pt[0] - r, pt[1] - r, pt[0] + r, pt[1] + r], fill=INK)

for name, size in (('apple-touch-icon.png', 180), ('icon-192.png', 192), ('icon-512.png', 512)):
    img.resize((size, size), Image.LANCZOS).save(out / name, optimize=True)
    print(out / name)
