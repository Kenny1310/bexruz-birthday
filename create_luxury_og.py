import os
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def create_luxury_og():
    # 2x Retina resolution: 2400 x 1260 (will downsample to 1200x630 for ultra-crisp graphics)
    W, H = 2400, 1260
    base = Image.new('RGBA', (W, H), (11, 8, 25, 255))
    draw = ImageDraw.Draw(base)

    # 1. Deep Cosmic Radial & Linear Gradients
    for y in range(H):
        ratio = y / H
        r = int(12 + (38 - 12) * ratio)
        g = int(8 + (16 - 8) * ratio)
        b = int(28 + (60 - 28) * ratio)
        draw.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # Add glowing ambient light spots
    glow_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow_layer)
    glow_draw.ellipse([W - 800, -200, W + 400, 800], fill=(255, 77, 109, 90))
    glow_draw.ellipse([-200, H - 700, 700, H + 300], fill=(157, 78, 221, 90))
    glow_draw.ellipse([W//2 - 300, H//2 - 300, W//2 + 300, H//2 + 300], fill=(255, 215, 0, 40))
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(120))
    base = Image.alpha_composite(base, glow_layer)

    # 2. Golden Sparkle Starfield & Confetti
    confetti_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    c_draw = ImageDraw.Draw(confetti_layer)
    random.seed(42)
    for _ in range(160):
        x = random.randint(0, W)
        y = random.randint(0, H)
        size = random.randint(3, 10)
        alpha = random.randint(100, 240)
        color = random.choice([
            (255, 215, 0, alpha),
            (255, 77, 109, alpha),
            (0, 240, 255, alpha),
            (255, 255, 255, alpha)
        ])
        if random.random() > 0.5:
            c_draw.rectangle([x, y, x + size * 2, y + size], fill=color)
        else:
            c_draw.ellipse([x, y, x + size, y + size], fill=color)
    base = Image.alpha_composite(base, confetti_layer)

    # 3. Load & Process Bexruzbek's Hero Photo
    hero_path = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\photo_2026-08-24_21-22-34.jpg"
    if not os.path.exists(hero_path):
        hero_path = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\hero_portrait.jpg"

    if os.path.exists(hero_path):
        hero = Image.open(hero_path).convert('RGB')
        
        # Dimensions of photo card
        card_w, card_h = 820, 1040
        card_x = W - card_w - 100
        card_y = (H - card_h) // 2

        # Crop & resize hero photo to fit
        hero_aspect = hero.width / hero.height
        target_aspect = card_w / card_h
        if hero_aspect > target_aspect:
            new_w = int(hero.height * target_aspect)
            left = (hero.width - new_w) // 2
            hero = hero.crop((left, 0, left + new_w, hero.height))
        else:
            new_h = int(hero.width / target_aspect)
            top = (hero.height - new_h) // 2
            hero = hero.crop((0, top, hero.width, top + new_h))
            
        hero = hero.resize((card_w, card_h), Image.Resampling.LANCZOS)

        # Create rounded mask for photo
        mask = Image.new('L', (card_w, card_h), 0)
        mask_draw = ImageDraw.Draw(mask)
        mask_draw.rounded_rectangle([0, 0, card_w, card_h], radius=48, fill=255)

        # Card shadow
        shadow_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        s_draw = ImageDraw.Draw(shadow_layer)
        s_draw.rounded_rectangle([card_x - 15, card_y - 15, card_x + card_w + 15, card_y + card_h + 15], radius=56, fill=(255, 215, 0, 120))
        s_draw.rounded_rectangle([card_x, card_y + 20, card_x + card_w, card_y + card_h + 40], radius=48, fill=(0, 0, 0, 180))
        shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(30))
        base = Image.alpha_composite(base, shadow_layer)

        # Paste rounded photo
        hero_rgba = hero.convert('RGBA')
        base.paste(hero_rgba, (card_x, card_y), mask)

        # Gold glass frame border
        frame_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        f_draw = ImageDraw.Draw(frame_layer)
        f_draw.rounded_rectangle([card_x, card_y, card_x + card_w, card_y + card_h], radius=48, outline=(255, 215, 0, 220), width=8)
        base = Image.alpha_composite(base, frame_layer)

    # 4. Typography (Fonts)
    draw = ImageDraw.Draw(base)

    # Try loading clean Windows fonts
    font_paths = [
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\seguiemj.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\tahomabd.ttf"
    ]
    
    def get_font(size):
        for p in font_paths:
            if os.path.exists(p):
                try: return ImageFont.truetype(p, size)
                except: pass
        return ImageFont.load_default()

    font_badge = get_font(42)
    font_h1 = get_font(104)
    font_name = get_font(128)
    font_sub = get_font(52)
    font_btn = get_font(48)

    # Left content positioning
    lx = 120

    # Badge Pill: "2014 - 2026 • 12 YOSH TO'YI"
    badge_w, badge_h = 720, 80
    by = 130
    draw.rounded_rectangle([lx, by, lx + badge_w, by + badge_h], radius=40, fill=(255, 215, 0, 40), outline=(255, 215, 0, 200), width=4)
    draw.text((lx + 40, by + 16), "★  2014 - 2026  •  12 YOSH TO'YI  ★", fill=(255, 215, 0), font=font_badge)

    # Main Headline: "HAPPY BIRTHDAY"
    draw.text((lx, by + 125), "HAPPY BIRTHDAY", fill=(255, 255, 255), font=font_h1)

    # Name: "BEXRUZBEK 12!" with gold glow
    name_text = "BEXRUZBEK 12!"
    # Glow offset
    for ox, oy in [(-3,-3), (3,3), (-3,3), (3,-3), (0,4), (0,-4)]:
        draw.text((lx + ox, by + 260 + oy), name_text, fill=(255, 120, 0), font=font_name)
    draw.text((lx, by + 260), name_text, fill=(255, 215, 0), font=font_name)

    # Luxury Card / Description Box
    desc_y = by + 460
    draw.rounded_rectangle([lx, desc_y, lx + 1200, desc_y + 260], radius=32, fill=(35, 20, 65, 200), outline=(255, 255, 255, 40), width=3)
    
    draw.text((lx + 45, desc_y + 35), "Bexruzbekning 12 yosh to'yiga bag'ishlangan", fill=(240, 240, 255), font=font_sub)
    draw.text((lx + 45, desc_y + 105), "Maxsus 3D Interaktiv Bayram Dunyosi!", fill=(255, 117, 143), font=font_sub)
    draw.text((lx + 45, desc_y + 175), "Musiqa, 3D Tort, Feyerverk & Xotiralar", fill=(6, 214, 160), font=font_sub)

    # CTA Button: "BAYRAMGA KIRISH  ➔"
    btn_y = desc_y + 300
    btn_w = 640
    btn_h = 95
    draw.rounded_rectangle([lx, btn_y, lx + btn_w, btn_y + btn_h], radius=48, fill=(255, 77, 109), outline=(255, 215, 0), width=4)
    draw.text((lx + 55, btn_y + 20), "BAYRAMGA KIRISH  ➔", fill=(255, 255, 255), font=font_btn)

    # 5. Downsample to 1200 x 630 with Lanczos for ultra-crisp Retina quality
    final_img = base.convert('RGB').resize((1200, 630), Image.Resampling.LANCZOS)
    
    out_path = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\og_preview.jpg"
    final_img.save(out_path, quality=98)
    print(f"Generated ultra-luxury {out_path} ({os.path.getsize(out_path)} bytes)")

create_luxury_og()
