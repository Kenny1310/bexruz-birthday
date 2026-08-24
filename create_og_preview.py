import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def create_og_image():
    # 1200x630 standard OpenGraph banner
    width, height = 1200, 630
    img = Image.new('RGB', (width, height), color=(11, 8, 25))
    draw = ImageDraw.Draw(img)

    # Background gradient
    for y in range(height):
        ratio = y / height
        r = int(11 + (42 - 11) * ratio)
        g = int(8 + (22 - 8) * ratio)
        b = int(25 + (84 - 25) * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # Add glowing circles
    draw.ellipse([800, -100, 1300, 400], fill=(255, 77, 109, 80))
    draw.ellipse([-100, 300, 400, 800], fill=(157, 78, 221, 80))

    # Load hero photo
    hero_path = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\hero_portrait.jpg"
    if os.path.exists(hero_path):
        hero = Image.open(hero_path).convert('RGB')
        
        # Crop & resize to circle / rounded card
        card_w, card_h = 440, 520
        hero_resized = hero.resize((card_w, card_h), Image.Resampling.LANCZOS)
        
        # Gold frame around photo
        draw.rounded_rectangle([700, 55, 700 + card_w + 10, 55 + card_h + 10], radius=32, fill=(255, 215, 0))
        img.paste(hero_resized, (705, 60))

    # Left text content
    try:
        font_title = ImageFont.truetype("arial.ttf", 64)
        font_sub = ImageFont.truetype("arial.ttf", 36)
        font_tag = ImageFont.truetype("arial.ttf", 26)
    except:
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        font_tag = ImageFont.load_default()

    # Badge
    draw.rounded_rectangle([70, 70, 460, 120], radius=25, fill=(255, 215, 0, 40), outline=(255, 215, 0), width=2)
    draw.text((95, 80), "2014-2026 • 12 YOSH TO'YI", fill=(255, 215, 0), font=font_tag)

    # Title
    draw.text((70, 160), "HAPPY BIRTHDAY", fill=(255, 255, 255), font=font_title)
    draw.text((70, 240), "BEXRUZBEK 12!", fill=(255, 215, 0), font=font_title)

    # Subtitle
    draw.text((70, 360), "Bexruzbekning 12 yosh to'yi uchun", fill=(220, 220, 240), font=font_sub)
    draw.text((70, 410), "maxsus 3D interaktiv bayramona sayti!", fill=(255, 117, 143), font=font_sub)
    draw.text((70, 490), "🎁 Tort shamini o'chiring va tabriklang! 🎉", fill=(6, 214, 160), font=font_sub)

    out_path = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\og_preview.jpg"
    img.save(out_path, quality=95)
    print(f"Generated {out_path} ({os.path.getsize(out_path)} bytes)")

create_og_image()
