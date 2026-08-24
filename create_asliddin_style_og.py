import os
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def create_asliddin_style_og():
    # 2x High-res: 2400 x 1260 (downsampled to 1200 x 630 for pixel perfection)
    W, H = 2400, 1260
    base = Image.new('RGBA', (W, H), (253, 251, 247, 255))
    draw = ImageDraw.Draw(base)

    # 1. Warm Minimalist Notebook Grid Background
    grid_size = 48
    grid_color = (235, 230, 220, 255)
    for x in range(0, W, grid_size):
        draw.line([(x, 0), (x, H)], fill=grid_color, width=2)
    for y in range(0, H, grid_size):
        draw.line([(0, y), (W, y)], fill=grid_color, width=2)

    # 2. Bottom Colorful Rainbow Stripe Bar (like in reference)
    stripe_h = 50
    colors = [
        (255, 107, 107), # Coral Red
        (255, 179, 71),  # Orange
        (255, 221, 89),  # Yellow
        (75, 207, 250),  # Cyan Blue
        (38, 222, 129),  # Mint Green
        (165, 94, 234),  # Purple
        (253, 121, 168)  # Pink
    ]
    seg_w = W / len(colors)
    for i, c in enumerate(colors):
        draw.rectangle([int(i * seg_w), H - stripe_h, int((i + 1) * seg_w), H], fill=c)

    # 3. Typography Fonts
    font_paths = [
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\tahomabd.ttf"
    ]
    def get_font(size):
        for p in font_paths:
            if os.path.exists(p):
                try: return ImageFont.truetype(p, size)
                except: pass
        return ImageFont.load_default()

    font_top = get_font(52)
    font_letter = get_font(108)
    font_badge = get_font(72)
    font_date = get_font(46)

    # 4. Left Content Layout
    lx = 140

    # Top Red Subtitle: "TUG'ILGAN KUNING BILAN!"
    draw.text((lx, 240), "TUG'ILGAN KUNING BILAN!", fill=(225, 60, 60), font=font_top)

    # Colorful Letter Blocks for "BEXRUZBEK"
    name = "BEXRUZBEK"
    letter_colors = [
        (255, 107, 107), # B - Red
        (75, 207, 250),  # E - Cyan
        (255, 204, 0),   # X - Yellow
        (46, 213, 115),  # R - Green
        (156, 136, 255), # U - Purple
        (255, 121, 168), # Z - Pink
        (55, 66, 250),   # B - Blue
        (0, 210, 211),   # E - Mint
        (255, 159, 26)   # K - Orange
    ]

    block_w = 110
    block_h = 135
    block_gap = 14
    block_y = 350

    for i, char in enumerate(name):
        bx = lx + i * (block_w + block_gap)
        c = letter_colors[i % len(letter_colors)]
        
        # Soft shadow behind block
        draw.rounded_rectangle([bx + 4, block_y + 4, bx + block_w + 4, block_y + block_h + 4], radius=16, fill=(210, 205, 195))
        # Letter block background
        draw.rounded_rectangle([bx, block_y, bx + block_w, block_y + block_h], radius=16, fill=c)
        
        # White letter in center
        bbox = font_letter.getbbox(char)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        tx = bx + (block_w - tw) // 2
        ty = block_y + (block_h - th) // 2 - 12
        draw.text((tx, ty), char, fill=(255, 255, 255), font=font_letter)

    # "12 YOSH" Yellow Badge (Like in Asliddin reference)
    badge_x = lx
    badge_y = 560
    badge_w = 340
    badge_h = 105

    # Badge shadow & box
    draw.rounded_rectangle([badge_x + 4, badge_y + 4, badge_x + badge_w + 4, badge_y + badge_h + 4], radius=14, fill=(210, 200, 180))
    draw.rounded_rectangle([badge_x, badge_y, badge_x + badge_w, badge_y + badge_h], radius=14, fill=(255, 209, 102), outline=(40, 40, 40), width=4)
    
    b_text = "12 YOSH"
    b_bbox = font_badge.getbbox(b_text)
    b_tw = b_bbox[2] - b_bbox[0]
    b_th = b_bbox[3] - b_bbox[1]
    draw.text((badge_x + (badge_w - b_tw) // 2, badge_y + (badge_h - b_th) // 2 - 10), b_text, fill=(30, 30, 30), font=font_badge)

    # Date and Subtitle: "7-sentyabr  |  Bexruzbek 12 yosh to'yi"
    draw.text((lx, 740), "7-sentyabr   |   Bexruzbek 12 yosh to'yi", fill=(100, 100, 100), font=font_date)

    # 5. Right Side: Classic Polaroid Photo Frame of Bexruzbek
    photo_path = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\photo_2026-08-24_21-22-34.jpg"
    if os.path.exists(photo_path):
        p_img = Image.open(photo_path).convert('RGB')
        
        # Polaroid frame dimensions
        pol_w, pol_h = 760, 940
        inner_w, inner_h = 680, 720
        
        polaroid = Image.new('RGBA', (pol_w, pol_h), (255, 255, 255, 255))
        p_draw = ImageDraw.Draw(polaroid)
        
        # Crop & fit Bexruzbek photo inside polaroid
        aspect = p_img.width / p_img.height
        target_asp = inner_w / inner_h
        if aspect > target_asp:
            nw = int(p_img.height * target_asp)
            left = (p_img.width - nw) // 2
            p_img = p_img.crop((left, 0, left + nw, p_img.height))
        else:
            nh = int(p_img.width / target_asp)
            top = (p_img.height - nh) // 2
            p_img = p_img.crop((0, top, p_img.width, top + nh))
        
        p_img = p_img.resize((inner_w, inner_h), Image.Resampling.LANCZOS)
        polaroid.paste(p_img, (40, 40))
        
        # Polaroid thin inner border
        p_draw.rectangle([40, 40, 40 + inner_w, 40 + inner_h], outline=(220, 220, 220), width=2)
        # Polaroid outer border
        p_draw.rectangle([0, 0, pol_w - 1, pol_h - 1], outline=(210, 205, 195), width=3)

        # Rotate Polaroid slightly (2.5 degrees) for natural photorealistic look
        rotated_pol = polaroid.rotate(-2.5, expand=True, resample=Image.Resampling.BICUBIC)

        # Polaroid Shadow
        shadow = Image.new('RGBA', rotated_pol.size, (0, 0, 0, 0))
        sh_draw = ImageDraw.Draw(shadow)
        sh_draw.rectangle([20, 20, rotated_pol.width - 20, rotated_pol.height - 20], fill=(0, 0, 0, 90))
        shadow = shadow.filter(ImageFilter.GaussianBlur(25))

        px = W - rotated_pol.width - 100
        py = (H - rotated_pol.height) // 2 - 20

        base.paste(shadow, (px + 10, py + 15), shadow)
        base.paste(rotated_pol, (px, py), rotated_pol)

    # 6. Downscale to exact 1200 x 630 with Lanczos
    final_img = base.convert('RGB').resize((1200, 630), Image.Resampling.LANCZOS)
    out_path = r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\images\og_preview.jpg"
    final_img.save(out_path, quality=98)
    print("Generated Asliddin-reference matching banner successfully:", out_path)

create_asliddin_style_og()
