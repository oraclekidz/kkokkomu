#!/usr/bin/env python3
"""Render the 12-18 batch from known patentimages PDF URLs."""
import os, subprocess
import pymupdf

SRC = "/workspace/patent_src"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

URLS = {
    "US2642679A": "https://patentimages.storage.googleapis.com/1b/00/e9/2fc63994e2145b/US2642679.pdf",
    "US1266589A": "https://patentimages.storage.googleapis.com/c1/87/7c/5a92b12307d4f2/US1266589.pdf",
    "US30446A": "https://patentimages.storage.googleapis.com/39/9c/2e/273c46ea0c0768/US30446.pdf",
    "US1065344A": "https://patentimages.storage.googleapis.com/9b/e0/bc/74b65eb9ae2300/US1065344.pdf",
    "US4136359A": "https://patentimages.storage.googleapis.com/26/30/59/a8597088fcfe51/US4136359.pdf",
    "US656062A": "https://patentimages.storage.googleapis.com/ac/37/18/66cf6f4774a2f5/US656062.pdf",
    "US1909537A": "https://patentimages.storage.googleapis.com/ba/89/ff/7bceb299f5eb90/US1909537.pdf",
    "US675761A": "https://patentimages.storage.googleapis.com/b8/6c/56/009bd890773f75/US675761.pdf",
    "US2770166A": "https://patentimages.storage.googleapis.com/94/8e/f6/4eb3fc0c901eab/US2770166.pdf",
}


def run(number):
    d = os.path.join(SRC, number)
    os.makedirs(d, exist_ok=True)
    pdf = os.path.join(d, number + ".pdf")
    if not os.path.exists(pdf) or os.path.getsize(pdf) < 20000:
        r = subprocess.run(["curl", "-sL", "-A", UA, "--max-time", "150", "-o", pdf,
                            "-w", "%{http_code} %{size_download}", URLS[number]],
                           capture_output=True, text=True)
        print(number, "pdf:", r.stdout.strip())
    doc = pymupdf.open(pdf)
    for i, page in enumerate(doc, 1):
        out = os.path.join(d, f"page-{i}.png")
        if not os.path.exists(out):
            page.get_pixmap(dpi=300, colorspace=pymupdf.csGRAY).save(out)
    print(number, "pages:", len(doc))


if __name__ == "__main__":
    for pn in (__import__("sys").argv[1:] or URLS):
        run(pn)
