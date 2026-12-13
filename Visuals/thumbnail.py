#!/usr/bin/env python3
"""يبني صورة مصغرة 1280×720 من صورة خلفية وعنوان.

الاستخدام:
    python thumbnail.py --background photo.jpg --title "عنوان قصير" --out thumb.png
    python thumbnail.py --background photo.jpg --title "عنوان" --font /path/Arabic-Bold.ttf

إن كان arabic-reshaper و python-bidi مثبتين، تُوصل الحروف العربية تلقائياً.
"""

import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

WIDTH, HEIGHT = 1280, 720
MAX_LINES = 3


def shape_arabic(text: str) -> str:
    """يوصل الحروف العربية ويعالج اتجاه النص إن كانت المكتبتان مثبتتين."""
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
    except ImportError:
        print("تنبيه: arabic-reshaper و python-bidi غير مثبتين، قد تظهر الحروف منفصلة.")
        print("للتثبيت: pip install arabic-reshaper python-bidi")
        return text
    return get_display(arabic_reshaper.reshape(text))


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    if path and os.path.exists(path):
        return ImageFont.truetype(path, size)
    print("تنبيه: لم أجد ملف خط عربي. استخدم --font لتمرير مسار خط .ttf")
    return ImageFont.load_default()


def wrap(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int):
    words = text.split()
    lines, current = [], ""
    for word in words:
        candidate = (current + " " + word).strip()
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description="بناء مصغرة 1280×720")
    parser.add_argument("--background", required=True, help="صورة الخلفية")
    parser.add_argument("--title", required=True, help="العنوان، ثلاث كلمات أفضل")
    parser.add_argument("--out", default="thumb.png", help="ملف الخرج")
    parser.add_argument("--font", default="", help="مسار خط عربي .ttf")
    parser.add_argument("--size", type=int, default=96, help="حجم الخط")
    args = parser.parse_args()

    if not os.path.exists(args.background):
        sys.exit(f"صورة الخلفية غير موجودة: {args.background}")

    image = Image.open(args.background).convert("RGB")

    # قصّ من المنتصف لملء المقاس دون تشويه
    scale = max(WIDTH / image.width, HEIGHT / image.height)
    image = image.resize((int(image.width * scale) + 1, int(image.height * scale) + 1), Image.LANCZOS)
    left = (image.width - WIDTH) // 2
    top = (image.height - HEIGHT) // 2
    image = image.crop((left, top, left + WIDTH, top + HEIGHT))

    # تعتيم خفيف ليقف النص واضحاً
    image = ImageEnhance.Brightness(image).enhance(0.55)

    draw = ImageDraw.Draw(image)
    font = load_font(args.font, args.size)
    text = shape_arabic(args.title)
    lines = wrap(draw, text, font, int(WIDTH * 0.86))[:MAX_LINES]

    line_height = int(args.size * 1.35)
    total_height = line_height * len(lines)
    y = (HEIGHT - total_height) // 2

    for line in lines:
        line_width = draw.textlength(line, font=font)
        x = (WIDTH - line_width) / 2
        draw.text((x + 3, y + 3), line, font=font, fill=(0, 0, 0))
        draw.text((x, y), line, font=font, fill=(255, 255, 255))
        y += line_height

    image.save(args.out)
    print(f"تم: {args.out} بمقاس {WIDTH}×{HEIGHT}")
    print("افتحها على الهاتف قبل النشر. إن لم تُقرأ من مسافة ذراع، كبّر الخط أو قصّر العنوان.")


if __name__ == "__main__":
    main()
