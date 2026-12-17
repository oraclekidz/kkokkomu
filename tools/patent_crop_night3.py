#!/usr/bin/env python3
"""꼬꼬무 밤 추가 3차(S170~S174·C170~C174) 도면 크롭.

patent_figures_night3.json 규격대로 300dpi 원문 페이지에서 잘라 낸다.
원문은 tools 산하가 아니라 /workspace/patent_src/{특허번호}/page-N.png 에 있다.

    python3 tools/patent_crop_1219.py            # 전체
    python3 tools/patent_crop_1219.py s170 c174  # 지정 편만
"""
import json, os, sys
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "/workspace/patent_src"
OUT = os.path.join(ROOT, "assets", "patents")
SPEC = os.path.join(ROOT, "tools", "patent_figures_night3.json")


def trim(im, thresh=205, pad=0.015, min_count=3):
    a = np.array(im.convert("L"))
    ink = a < thresh
    rows = np.where(ink.sum(1) >= min_count)[0]
    cols = np.where(ink.sum(0) >= min_count)[0]
    if len(rows) == 0 or len(cols) == 0:
        return im
    y0, y1, x0, x1 = rows.min(), rows.max(), cols.min(), cols.max()
    px, py = int((x1 - x0) * pad), int((y1 - y0) * pad)
    return im.crop((max(0, x0 - px), max(0, y0 - py), min(im.width, x1 + px), min(im.height, y1 + py)))


def clean(im, white=246, black=60):
    a = np.array(im.convert("L")).astype(np.float32)
    a = np.clip((a - black) / (white - black) * 255.0, 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def build(spec):
    page_png = os.path.join(SRC, spec["patent"], f"page-{spec['page']}.png")
    im = Image.open(page_png).convert("L")
    W, H = im.size
    x0, y0, x1, y1 = spec["box"]
    crop = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    if spec.get("rotate"):
        crop = crop.rotate(spec["rotate"], expand=True)
    crop = trim(crop, thresh=spec.get("thresh", 205))
    crop = clean(crop)
    longest = spec.get("max_long", 1500)
    if max(crop.size) > longest:
        r = longest / max(crop.size)
        crop = crop.resize((round(crop.width * r), round(crop.height * r)), Image.LANCZOS)
    out = os.path.join(OUT, spec["file"])
    crop.save(out)
    print(f"{spec['story']:>4} {spec['patent']:>9} p{spec['page']} -> {spec['file']} {crop.size}")
    return crop.size


if __name__ == "__main__":
    specs = json.load(open(SPEC, encoding="utf-8"))
    want = set(sys.argv[1:])
    for s in specs:
        if want and s["story"] not in want:
            continue
        build(s)
