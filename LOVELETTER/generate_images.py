from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path('d:/LOVELETTER/assets/images')
root.mkdir(parents=True, exist_ok=True)

images = [
    ('first-hangout.jpg', 'First Hangout', '#ff8fb8', '#ffffff'),
    ('first-photo.jpg', 'First Photo', '#ff7aa2', '#fff8fb'),
    ('gallery-1.jpg', 'Our Story', '#ff7cb7', '#fff8fb'),
    ('gallery-2.jpg', 'Sweet Moments', '#ff8eb8', '#fff8fb'),
    ('gallery-3.jpg', 'Forever', '#ff7db3', '#fff8fb'),
]

for filename, title, color1, color2 in images:
    img = Image.new('RGB', (800, 600), color1)
    draw = ImageDraw.Draw(img)

    for y in range(600):
        ratio = y / 600
        r = int(255 - (255 - 245) * ratio)
        g = int(233 - (233 - 208) * ratio)
        b = int(243 - (243 - 233) * ratio)
        draw.line([(0, y), (800, y)], fill=(r, g, b))

    try:
        font = ImageFont.truetype('arial.ttf', 44)
    except Exception:
        font = ImageFont.load_default()

    draw.text((120, 220), title, fill=color2, font=font)
    draw.text((180, 290), 'Love Note', fill=color2, font=ImageFont.load_default())
    img.save(root / filename)

print('generated', len(images), 'images')
