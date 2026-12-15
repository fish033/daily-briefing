"""生成「每日要闻」桌面图标 favicon.ico（白底黑字 today，多尺寸 16-256px）。

依赖 Pillow：pip install pillow
运行后在脚本同目录生成 favicon.ico。
"""
from PIL import Image, ImageDraw, ImageFont
import os

sizes = [16, 32, 48, 64, 128, 256]
img = Image.new('RGBA', (256, 256), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# 白底圆角
radius = 48
draw.rounded_rectangle([0, 0, 255, 255], radius=radius, fill=(255, 255, 255, 255))

# 黑字 today
try:
    font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 72)
except Exception:
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 72)
    except Exception:
        font = ImageFont.load_default()

text = "today"
bbox = draw.textbbox((0, 0), text, font=font)
tw = bbox[2] - bbox[0]
th = bbox[3] - bbox[1]
x = (256 - tw) / 2 - bbox[0]
y = (256 - th) / 2 - bbox[1]
draw.text((x, y), text, fill=(0, 0, 0, 255), font=font)

ico_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'favicon.ico')
img.save(ico_path, format='ICO', sizes=[(s, s) for s in sizes])
print(f"ICO saved: {ico_path}")
