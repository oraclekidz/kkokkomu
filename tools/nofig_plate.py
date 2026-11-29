#!/usr/bin/env python3
"""Draw the 'no original drawing' plate used by stories without a patent figure.

    python3 tools/nofig_plate.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "patents")
SERIF = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"

PLATES = [
    ("wd40-nopatent.png", "특허 미출원", "영업비밀", "이 제품은 특허로 등록된 적이 없다. 조성표는 공개되지 않았다."),
    ("us558393-nodraw.png", "원문 도면 미수록", "1896년 등록 원문", "공개된 원문 PDF에 도면면이 포함되어 있지 않다."),
    ("liquid-paper-nopatent.png", "특허 미출원", "조성 영업비밀", "수정액의 배합은 특허로 공개되지 않았다. 상표만 남았다."),
]


def plate(file, kicker, title, note, w=1200, h=1400):
    im = Image.new("L", (w, h), 251)
    d = ImageDraw.Draw(im)
    ink = 40
    # double rule frame
    d.rectangle([36, 36, w - 37, h - 37], outline=120, width=1)
    d.rectangle([46, 46, w - 47, h - 47], outline=190, width=1)
    f_kick = ImageFont.truetype(SANS, 24)
    f_title = ImageFont.truetype(SERIF, 62)
    f_note = ImageFont.truetype(SANS, 26)

    def center(text, font, y, fill=ink):
        tw = d.textlength(text, font=font)
        d.text(((w - tw) / 2, y), text, font=font, fill=fill)

    center(" ".join(kicker), f_kick, 300, fill=110)
    center(title, f_title, 560, fill=ink)
    # short rule under the title
    d.line([(w / 2 - 70, 700), (w / 2 + 70, 700)], fill=150, width=2)
    # wrap note
    words = note.split(" ")
    lines, cur = [], ""
    for word in words:
        t = (cur + " " + word).strip()
        if d.textlength(t, font=f_note) > w - 260:
            lines.append(cur)
            cur = word
        else:
            cur = t
    if cur:
        lines.append(cur)
    y = 770
    for line in lines:
        center(line, f_note, y, fill=95)
        y += 40
    center("꼬꼬무 · 특허 이야기", ImageFont.truetype(SANS, 20), h - 150, fill=150)
    im.save(os.path.join(OUT, file))
    print("wrote", file, im.size)


if __name__ == "__main__":
    for p in PLATES:
        plate(*p)
