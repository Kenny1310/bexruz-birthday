import os
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def draw_gold_star(draw, cx, cy, r_outer, r_inner, color=(255, 215, 0)):
    points = []
    for i in range(10):
        r = r_outer if i % 2 == 0 else r_inner
        angle = i * math.pi / 5 - math.pi / 2
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)
        points.append((x, y))
    draw.polygon(points, fill=color)

def draw_gold_crown(draw, cx, cy, size=40):
    # Draw a 5-point majestic gold crown
    w = size
    h = int(size * 0.65)
    left = cx - w // 2
    top = cy - h // 2
    
    crown_pts = [
        (left, top + h),
        (left, top + int(h * 0.3)),
        (left + int(w * 0.25), top + int(h * 0.6)),
        (cx, top),
        (left + int(w * 0.75), top + int(h * 0.6)),
        (left + w, top + int(h * 0.3)),
        (left + w, top + h)
    ]
    draw.polygon(crown_pts, fill=(255, 215, 0), outline=(255, 245, 180))
    # Crown jewels (dots)
    for px, py in [(left, top + int(h * 0.3)), (cx, top), (left + w, top + int(h * 0.3))]:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 77, 109))

def create_ultimate_custom_og_fixed():
    W, H = 2400, 1260
    base = Image.new('RGBA', (W, H), (10, 6, 26, 255))
    draw = ImageDraw.Draw(base)

    # 1. Dark Luxury Cosmic Gradient Background
    for y in range(H):
        ratio = y / H
        r = int(10 + 26 * math.sin(ratio * math.pi))
        g = int(6 + 14 * math.sin(ratio * math.pi))
        b = int(24 + 55 * math.sin(ratio * math.pi))
        draw.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # Ambient Light Orbs
    aura = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    a_draw = ImageDraw.Draw(aura)
    a_draw.ellipse([W - 900, 50, W + 200, 1150], fill=(255, 215, 0, 95))
    a_draw.ellipse([-100, -100, 900, 800], fill=(255, 77, 109, 90))
    a_draw.ellipse([500, H - 450, 1500, H + 250], fill=(0, 240, 255, 80))
    aura = aura.filter(ImageFilter.GaussianBlur(140))
    base = Image.alpha_composite(base, aura)

    # 2. Confetti & Golden Sparkles
    sparkle = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(sparkle)
    random.seed(999)
    for _ in range(160):
        x = random.randint(0, W)
        y = random.randint(0, H)
        size = random.randint(3, 12)
        alpha = random.randint(120, 255)
        c = random.choice([
            (255, 215, 0, alpha),
            (255, 255, 255, alpha),
            (255, 77, 109, alpha),
            (0, 240, 255, alpha)
        ])
        if random.random() > 0.5:
            draw_gold_star(s_draw, x, y, size * 2, size, c)
        else:
            s_draw.ellipse([x, y, x + size, y + size], fill=c)
    base = Image.alpha_composite(base, sparkle)

    # 3. Bexruzbek's Hero Portrait (Curved 3D Glass Shield)
    photo_path = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\photo_2026-08-24_21-22-34.jpg"
    if os.path.exists(photo_path):
        hero = Image.open(photo_path).convert('RGB')
        
        card_w, card_h = 840, 1060
        card_x = W - card_w - 90
        card_y = (H - card_h) // 2 + 10

        hero_aspect = hero.width / hero.height
        target_aspect = card_w / card_h
        if hero_aspect > target_aspect:
            nw = int(hero.height * target_aspect)
            left = (hero.width - nw) // 2
            hero = hero.crop((left, 0, left + nw, hero.height))
        else:
            nh = int(hero.width / target_aspect)
            top = (hero.height - nh) // 2
            hero = hero.crop((0, top, hero.width, top + nh))
        
        hero = hero.resize((card_w, card_h), Image.Resampling.LANCZOS)

        # 3D Glowing Ambient Shadow
        c_shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        cs_draw = ImageDraw.Draw(c_shadow)
        cs_draw.rounded_rectangle([card_x - 15, card_y - 15, card_x + card_w + 15, card_y + card_h + 15], radius=60, fill=(255, 215, 0, 120))
        cs_draw.rounded_rectangle([card_x, card_y + 30, card_x + card_w, card_y + card_h + 60], radius=50, fill=(0, 0, 0, 220))
        c_shadow = c_shadow.filter(ImageFilter.GaussianBlur(35))
        base = Image.alpha_composite(base, c_shadow)

        # Rounded Mask
        mask = Image.new('L', (card_w, card_h), 0)
        m_draw = ImageDraw.Draw(mask)
        m_draw.rounded_rectangle([0, 0, card_w, card_h], radius=50, fill=255)

        hero_rgba = hero.convert('RGBA')
        base.paste(hero_rgba, (card_x, card_y), mask)

        # Double Gold & Cyan Border
        b_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        bl_draw = ImageDraw.Draw(b_layer)
        bl_draw.rounded_rectangle([card_x, card_y, card_x + card_w, card_y + card_h], radius=50, outline=(255, 215, 0, 240), width=8)
        bl_draw.rounded_rectangle([card_x + 12, card_y + 12, card_x + card_w - 12, card_y + card_h - 12], radius=42, outline=(0, 240, 255, 180), width=3)
        base = Image.alpha_composite(base, b_layer)

        # Floating Badge on Card Bottom
        badge_w, badge_h = 580, 84
        bx = card_x + (card_w - badge_w) // 2
        by = card_y + card_h - 115
        b_bg = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        bb_draw = ImageDraw.Draw(b_bg)
        bb_draw.rounded_rectangle([bx, by, bx + badge_w, by + badge_h], radius=42, fill=(18, 10, 36, 240), outline=(255, 215, 0), width=4)
        draw_gold_star(bb_draw, bx + 50, by + badge_h // 2, 20, 9)
        draw_gold_star(bb_draw, bx + badge_w - 50, by + badge_h // 2, 20, 9)
        base = Image.alpha_composite(base, b_bg)

    # 4. Typography Fonts (100% Pure Clean Render)
    font_bold = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 104)
    font_hero_name = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 136)
    font_pill = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 46)
    font_card_txt = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 44)
    font_desc = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 52)
    font_cta = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 50)

    draw = ImageDraw.Draw(base)

    # Bottom Photo Badge Text
    draw.text((bx + 95, by + 18), "OILA QAHRAMONI", fill=(255, 215, 0), font=font_card_txt)

    # Left Column Layout
    lx = 120

    # 1. VIP Pill Header: Gold badge with geometric crown & stars
    pill_w = 980
    pill_h = 88
    py = 115
    draw.rounded_rectangle([lx, py, lx + pill_w, py + pill_h], radius=44, fill=(35, 20, 65, 220), outline=(255, 215, 0), width=4)
    draw_gold_crown(draw, lx + 55, py + pill_h // 2, size=46)
    draw.text((lx + 100, py + 18), "2014 - 2026  •  12 YILLIK BAXTLI YO'L", fill=(255, 215, 0), font=font_pill)

    # 2. Headline: "HAPPY BIRTHDAY"
    draw.text((lx, py + 130), "HAPPY BIRTHDAY", fill=(255, 255, 255), font=font_bold)

    # 3. Big 3D Gold Name: "BEXRUZBEK 12!"
    name_str = "BEXRUZBEK 12!"
    ny = py + 265
    for ox, oy in [(-4,-4), (4,4), (-4,4), (4,-4), (0,6), (0,-6)]:
        draw.text((lx + ox, ny + oy), name_str, fill=(255, 60, 110), font=font_hero_name)
    draw.text((lx, ny), name_str, fill=(255, 215, 0), font=font_hero_name)

    # 4. Glassmorphic Description Card
    box_y = ny + 200
    box_w = 1220
    box_h = 270
    draw.rounded_rectangle([lx, box_y, lx + box_w, box_y + box_h], radius=32, fill=(25, 14, 52, 220), outline=(255, 255, 255, 45), width=3)
    
    # Gold accent line inside card
    draw.line([(lx + 40, box_y + 1), (lx + 380, box_y + 1)], fill=(255, 215, 0), width=5)

    draw.text((lx + 45, box_y + 35), "Bugun qahramonimiz 12 yoshga to'ldi!", fill=(255, 255, 255), font=font_desc)
    draw.text((lx + 45, box_y + 105), "3D Tort Shamini O'chiring va Dildan Tabriklang!", fill=(255, 117, 143), font=font_desc)
    draw.text((lx + 45, box_y + 175), "Musiqa, Omadli Karta, Sharlar O'yini & Galereya", fill=(0, 240, 255), font=font_desc)

    # 5. VIP CTA Button
    btn_y = box_y + 315
    btn_w = 760
    btn_h = 96
    draw.rounded_rectangle([lx, btn_y, lx + btn_w, btn_y + btn_h], radius=48, fill=(255, 77, 109), outline=(255, 215, 0), width=4)
    draw.text((lx + 55, btn_y + 20), "BAYRAMONA SAYTGA KIRISH  >>>", fill=(255, 255, 255), font=font_cta)

    # 6. Downscale with Lanczos for ultra-crisp Retina 1200 x 630 export
    final = base.convert('RGB').resize((1200, 630), Image.Resampling.LANCZOS)
    
    out_1 = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\banner_vip.jpg"
    out_2 = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\banner_bexruz.jpg"
    out_3 = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\og_preview.jpg"
    
    final.save(out_1, quality=98)
    final.save(out_2, quality=98)
    final.save(out_3, quality=98)
    
    print("Created ultimate flawless custom VIP birthday poster successfully!")

create_ultimate_custom_og_fixed()
