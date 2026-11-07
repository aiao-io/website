"""Prepare web assets from the supplied Aiao logos.

Requires Pillow and macOS Arial / PingFang fonts. Published assets are included
in public/assets; asset generation is not a build dependency. Original logo.png
and logo-2.png are read only and retain their supplied colors and transparency.
"""
from pathlib import Path
from PIL import Image, ImageFont, ImageDraw

OUT = Path(__file__).resolve().parents[1] / 'public' / 'assets'
flat_logo = Image.open(OUT / 'logo.png').convert('RGBA')
hero_logo = Image.open(OUT / 'logo-2.png').convert('RGBA')

# Trim excess transparent padding for small uses, with room for antialiasing.
alpha = flat_logo.getchannel('A')
bounds = alpha.point(lambda value: 255 if value > 64 else 0).getbbox()
if bounds is None:
    raise ValueError('The supplied logo is empty.')
left, top, right, bottom = bounds
bounds = (max(0, left - 12), max(0, top - 12), min(flat_logo.width, right + 12), min(flat_logo.height, bottom + 12))
mark = flat_logo.crop(bounds)
side = max(mark.size) + 24
square_mark = Image.new('RGBA', (side, side))
square_mark.alpha_composite(mark, ((side - mark.width) // 2, (side - mark.height) // 2))
square_mark.resize((192, 192), Image.Resampling.LANCZOS).save(OUT / 'brand-mark.webp', quality=95, method=6)
square_mark.resize((64, 64), Image.Resampling.LANCZOS).save(OUT / 'favicon.png', optimize=True)
hero_logo.resize((880, 880), Image.Resampling.LANCZOS).save(OUT / 'hero-logo.webp', quality=92, method=6)

touch = Image.new('RGBA', (180, 180), '#ffffff')
touch.alpha_composite(square_mark.resize((148, 148), Image.Resampling.LANCZOS), (16, 16))
touch.convert('RGB').save(OUT / 'brand-touch.png', optimize=True)

latin_path = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
cn_candidates = [
    Path('/System/Library/Fonts/PingFang.ttc'),
    *Path('/System/Library/AssetsV2/com_apple_MobileAsset_Font7').glob('*/AssetData/PingFang.ttc'),
    Path('/System/Library/Fonts/Hiragino Sans GB.ttc'),
]
cn_path = str(next(path for path in cn_candidates if path.exists()))
def cn(size): return ImageFont.truetype(cn_path, size, index=1)
def latin(size): return ImageFont.truetype(latin_path, size)

cover = Image.new('RGB', (1200, 630), '#fafbff')
draw = ImageDraw.Draw(cover)
brand_mark = square_mark.resize((55, 55), Image.Resampling.LANCZOS)
cover.paste(brand_mark, (72, 46), brand_mark)
draw.text((141, 47), 'aiao', font=latin(48), fill='#191d30')
draw.line((74, 130, 1126, 130), fill='#e5e8f1', width=1)
draw.text((74, 185), '用 AI，创造', font=cn(68), fill='#191d30')
draw.text((74, 281), '更好的产品。', font=cn(68), fill='#3452e9')
draw.text((80, 407), '让技术回归体验，让想法成为产品。', font=cn(22), fill='#646b80')
art = hero_logo.resize((565, 565), Image.Resampling.LANCZOS)
cover.paste(art, (640, 45), art)
draw.line((74, 535, 1126, 535), fill='#e5e8f1', width=1)
draw.text((80, 558), '上海艾奥网络科技有限公司', font=cn(18), fill='#646b80')
draw.text((1023, 555), 'aiao.io', font=latin(24), fill='#3452e9')
cover.save(OUT / 'og-brand.png', optimize=True)
print('Prepared supplied-logo assets: brand-mark.webp, hero-logo.webp, favicon.png, brand-touch.png, og-brand.png')
