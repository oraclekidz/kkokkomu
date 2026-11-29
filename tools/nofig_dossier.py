#!/usr/bin/env python3
"""Draw the 'no patent · trade secret' record card used by stories without a patent.

The card is an editorial graphic made by 꼬꼬무: aged record paper, a typed record
table of what the primary sources actually say, and a red rubber stamp. It is
deliberately a *document*, never a drawn patent figure.

    python3 tools/nofig_dossier.py
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "patents")

W, H = 1200, 1400

F_MONO = "/usr/share/fonts/pickle-hwp/NotoSansMonoCJKkr-Regular.otf"
F_SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
F_SERIF_KR = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"
F_SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F_SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"

INK = (46, 40, 34)
INK_SOFT = (99, 87, 72)
INK_FAINT = (140, 125, 105)
RULE = (150, 133, 108)
RED = (167, 47, 36)

CARDS = [
    {
        "file": "wd40-nopatent.png",
        "no": "REF. S30",
        "kicker": "특허 미출원 · 조성 영업비밀",
        "name": "WD-40",
        "name_size": 182,
        "sub": "Water Displacement — 40th attempt · 1953",
        "rows": [
            ("제조", "Rocket Chemical Company, San Diego"),
            ("완성", "1953년 · 판매 1958년"),
            ("특허", "없음 — 출원한 기록이 없다"),
            ("권리", "영업비밀 · 조성 비공개"),
            ("공개", "성분표와 배합표 모두 미공개"),
            ("보관", "원본 배합표 — 2018년 샌디에이고 금고"),
            ("근거", "WD-40 Company 연혁 · American University Law Review (2011)"),
        ],
        "note": ["특허번호를 적을 수 없는 편이다.", "도면 자리에 옮겨 적은 것은", "회사가 실제로 남긴 기록뿐이다."],
        "stamp_big": "TRADE SECRET",
        "stamp_small": "NO PATENT · 특허 없음",
    },
    {
        "file": "magstripe-nopatent.png",
        "no": "REF. C40",
        "kicker": "특허 미출원 · 기술공보로 공개",
        "name": "MAGNETIC STRIPE",
        "name_size": 92,
        "sub": "Identification Card · IBM · 1960",
        "rows": [
            ("발명", "Forrest C. Parry, IBM — 1960"),
            ("계기", "아내 도로시아의 다리미 — 열로 테이프를 붙였다"),
            ("특허", "없음 — 출원한 기록이 없다"),
            ("공개", "IBM Technical Disclosure Bulletin Vol. 3, No. 6 (1960. 11. 6), p. 8"),
            ("권리", "표준 — 1969 미국 · 1971 국제, IBM이 무상으로 주도"),
            ("결과", "카드 대신 카드 판독기 US 3,653,066 (1972)"),
            ("근거", "IBM History · Computer History Museum"),
        ],
        "note": ["특허번호를 적을 수 없는 세 번째 편이다.", "회사가 특허 대신 기술공보를 골랐고,", "그 선택이 카드를 세계의 표준으로 만들었다."],
        "stamp_big": "NO PATENT",
        "stamp_small": "기술공보 공개 · 1960",
    },
    {
        "file": "liquid-paper-nopatent.png",
        "no": "REF. C39",
        "kicker": "특허 미출원 · 상표만 남았다",
        "name": "LIQUID PAPER",
        "name_size": 126,
        "sub": "Mistake Out → Liquid Paper · 1951–1958",
        "rows": [
            ("발명", "Bette Nesmith Graham, Dallas"),
            ("완성", "1951년 · 회사 설립 1956년"),
            ("특허", "없음 — 출원료 400달러를 내지 못했다"),
            ("권리", "영업비밀 · 상표 1958년 등록"),
            ("공개", "조성 미공개 — 이름만 남았다"),
            ("결과", "1979년 질레트에 4,750만 달러"),
            ("근거", "USPTO Journeys of Innovation · Lemelson Center"),
        ],
        "note": ["특허번호를 적을 수 없는 두 번째 편이다.", "도면 자리에 남은 기록은 상표와 회사,", "그리고 매각 금액이다."],
        "stamp_big": "TRADE SECRET",
        "stamp_small": "NO PATENT · 특허 없음",
    },
]


# ---------------------------------------------------------------- paper texture
def paper(seed):
    rng = np.random.default_rng(seed)
    base = np.zeros((H, W, 3), np.float32)
    base[..., 0] = 246
    base[..., 1] = 239
    base[..., 2] = 223

    # large, soft mottling (aged stock)
    small = rng.normal(0, 1, (14, 12)).astype(np.float32)
    mot = Image.fromarray(((small - small.min()) / (np.ptp(small) + 1e-6) * 255).astype(np.uint8))
    mot = mot.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(18))
    mot = (np.asarray(mot, np.float32) / 255.0 - 0.5) * 13.0

    # fine grain
    grain = rng.normal(0, 2.6, (H, W)).astype(np.float32)

    # vignette: edges a little darker and warmer
    yy, xx = np.mgrid[0:H, 0:W]
    dx = (xx - W / 2) / (W / 2)
    dy = (yy - H / 2) / (H / 2)
    vig = 1.0 - 0.055 * (dx ** 2 + dy ** 2) ** 1.2
    vig = np.clip(vig, 0.88, 1.0)

    d = mot + grain
    for c, warm in ((0, 0.35), (1, 0.62), (2, 1.15)):
        base[..., c] = base[..., c] + d - (1.0 - vig) * 26 * warm * 0.55
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")

    # foxing spots
    spots = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(spots)
    for _ in range(16):
        cx, cy = rng.integers(0, W), rng.integers(0, H)
        r = rng.integers(6, 34)
        a = int(rng.integers(10, 26))
        sd.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], fill=a)
    spots = spots.filter(ImageFilter.GaussianBlur(7))
    fox = Image.new("RGB", (W, H), (176, 143, 96))
    img = Image.composite(fox, img, spots.point(lambda v: min(255, v * 2)))

    # one soft vertical crease, as if the sheet once sat in a file
    crease = Image.new("L", (W, H), 0)
    cd = ImageDraw.Draw(crease)
    cx = int(W * 0.615)
    cd.line([(cx, 60), (cx + 4, H - 60)], fill=15, width=3)
    cd.line([(cx + 7, 60), (cx + 8, H - 60)], fill=7, width=9)
    crease = crease.filter(ImageFilter.GaussianBlur(3))
    img = Image.composite(Image.new("RGB", (W, H), (208, 195, 172)), img,
                          crease.point(lambda v: min(200, v)))
    return img


# ---------------------------------------------------------------- text helpers
def font(path, size):
    return ImageFont.truetype(path, size)


def track(d, xy, text, fnt, fill, spacing=0.0, anchor="la"):
    """Draw text with letter spacing. anchor only 'la' / 'ra'."""
    if spacing == 0:
        d.text(xy, text, font=fnt, fill=fill, anchor=anchor)
        return
    total = sum(d.textlength(ch, font=fnt) + spacing for ch in text) - spacing
    if anchor == "ra":
        x = xy[0] - total
    elif anchor in ("ma", "ca"):
        x = xy[0] - total / 2
    else:
        x = xy[0]
    for ch in text:
        d.text((x, xy[1]), ch, font=fnt, fill=fill, anchor="la")
        x += d.textlength(ch, font=fnt) + spacing


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for ch in text:
        if d.textlength(cur + ch, font=fnt) > max_w and cur:
            lines.append(cur)
            cur = ch.lstrip() if ch == " " else ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- rubber stamp
def stamp(big, small, w=560, h=228, seed=7):
    rng = np.random.default_rng(seed)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rectangle([8, 8, w - 9, h - 9], outline=RED + (255,), width=6)
    d.rectangle([24, 24, w - 25, h - 25], outline=RED + (255,), width=2)

    size, spacing = 84, 6
    while True:
        f_big = font(F_SERIF_B, size)
        tw = sum(d.textlength(ch, font=f_big) + spacing for ch in big) - spacing
        if tw <= w - 110 or size < 40:
            break
        size -= 2
    f_small = font(F_MONO, 26)
    track(d, (w / 2 - spacing / 2, h * 0.27), big, f_big, RED + (255,), spacing=spacing, anchor="ma")
    sw = sum(d.textlength(ch, font=f_small) + 3 for ch in small) - 3
    track(d, ((w - sw) / 2, h * 0.70), small, f_small, RED + (255,), spacing=3)

    # uneven inking: alpha noise + tiny dry spots + slight blur
    a = np.asarray(layer, np.float32)
    noise = rng.normal(1.0, 0.16, (h, w)).astype(np.float32)
    noise = np.asarray(Image.fromarray(((noise - noise.min()) / np.ptp(noise) * 255).astype(np.uint8))
                       .filter(ImageFilter.GaussianBlur(1.1)), np.float32) / 255.0
    a[..., 3] *= np.clip(noise * 1.12 - 0.06, 0, 1) * 0.94
    layer = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    layer = layer.filter(ImageFilter.GaussianBlur(0.6))
    return layer.rotate(-9, resample=Image.BICUBIC, expand=True)


# ---------------------------------------------------------------- card
def draw_card(card, idx):
    img = paper(idx + 11)
    d = ImageDraw.Draw(img)
    L, R = 96, W - 96

    # printed frame
    d.rectangle([54, 54, W - 55, H - 55], outline=RULE, width=2)
    d.rectangle([62, 62, W - 63, H - 63], outline=INK_FAINT, width=1)

    # header
    f_head = font(F_MONO, 20)
    track(d, (L, 92), "CONFIDENTIAL FILE", f_head, INK_SOFT, spacing=5)
    track(d, (L + 292, 92), "기밀 보관 문서", font(F_SERIF_KR, 22), INK_SOFT, spacing=2)
    track(d, (R, 94), card["no"], f_head, INK_SOFT, spacing=4, anchor="ra")
    d.line([(L, 134), (R, 134)], fill=INK_SOFT, width=2)

    # kicker + name
    track(d, (L, 178), card["kicker"], font(F_SERIF_KR, 28), INK_SOFT, spacing=3)
    d.text((L - 4, 224), card["name"], font=font(F_SERIF_B, card["name_size"]), fill=INK)
    d.text((L, 224 + card["name_size"] * 0.98 + 14), card["sub"],
           font=font(F_SERIF_I, 33), fill=INK_SOFT)

    y = int(224 + card["name_size"] * 0.98 + 78)
    d.line([(L, y), (R, y)], fill=INK_FAINT, width=1)

    # record table
    y += 30
    f_label = font(F_MONO, 20)
    f_val = font(F_SERIF_KR, 26)
    label_w = 148
    for label, value in card["rows"]:
        track(d, (L, y + 6), label, f_label, INK_FAINT, spacing=2)
        lines = wrap(d, value, f_val, R - (L + label_w) - 10)
        ty = y
        for ln in lines:
            d.text((L + label_w, ty), ln, font=f_val, fill=INK)
            ty += 38
        y = max(y + 74, ty + 30)
        d.line([(L, y - 16), (R, y - 16)], fill=(196, 181, 158), width=1)

    # note block, bottom left
    ny = H - 300
    track(d, (L, ny), "NOTE", font(F_MONO, 17), INK_FAINT, spacing=4)
    for i, ln in enumerate(card["note"]):
        d.text((L, ny + 34 + i * 34), ln, font=font(F_SERIF_KR, 23), fill=INK_SOFT)

    # stamp over the lower right
    st = stamp(card["stamp_big"], card["stamp_small"])
    img = img.convert("RGBA")
    img.alpha_composite(st, (W - st.width - 74, H - st.height - 104))
    d = ImageDraw.Draw(img)

    # footer
    track(d, (L, H - 100), "꼬꼬무 기록 카드 · 원문 도면 없음 · 편집부 작성",
          font(F_MONO, 17), INK_FAINT, spacing=1)
    track(d, (R, H - 100), "PAGE 1 / 1", font(F_MONO, 17), INK_FAINT, spacing=2, anchor="ra")

    img = img.convert("RGB")
    out = os.path.join(OUT, card["file"])
    img.save(out)
    print("wrote", card["file"], img.size)


if __name__ == "__main__":
    for i, c in enumerate(CARDS):
        draw_card(c, i)
