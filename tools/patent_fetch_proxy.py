#!/usr/bin/env python3
"""Fetch patent PDFs while patents.google.com blocks this host.

Route: Wayback Machine snapshot of the Google Patents page (the archived HTML keeps the
patentimages PDF link) -> download the PDF from patentimages -> render pages at 300 dpi.

    python3 tools/patent_fetch_proxy.py US2487400A US31128A ...
"""
import os, re, sys, subprocess, time, json

SRC = "/workspace/patent_src"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"


def curl(url, out=None, timeout=120):
    cmd = ["curl", "-sL", "-A", UA, "--max-time", str(timeout)]
    if out:
        cmd += ["-o", out, "-w", "%{http_code} %{size_download}"]
    cmd.append(url)
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.stdout.strip()


def find_pdf(number):
    """Wayback snapshot of the Google Patents page -> patentimages PDF url."""
    html_path = os.path.join(SRC, number, "page.html")
    os.makedirs(os.path.dirname(html_path), exist_ok=True)
    if not os.path.exists(html_path) or os.path.getsize(html_path) < 5000:
        url = f"http://web.archive.org/web/2025/https://patents.google.com/patent/{number}/en"
        st = curl(url, html_path, timeout=150)
        print(f"  wayback: {st}")
        time.sleep(1)
    html = open(html_path, encoding="utf-8", errors="ignore").read()
    pdfs = re.findall(r"https://patentimages[^\"' ]+\.pdf", html)
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    return (pdfs[0] if pdfs else None), (title.group(1).strip() if title else "")


def fetch(number):
    d = os.path.join(SRC, number)
    os.makedirs(d, exist_ok=True)
    pdf_url, title = find_pdf(number)
    info = {"number": number, "title": title, "pdf": pdf_url}
    json.dump(info, open(os.path.join(d, "info.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if not pdf_url:
        print(number, "NO PDF")
        return d, info
    pdf_path = os.path.join(d, number + ".pdf")
    if not os.path.exists(pdf_path) or os.path.getsize(pdf_path) < 20000:
        st = curl(pdf_url, pdf_path)
        print(number, "pdf:", st, "|", title[:60])
    return d, info


def render(d, number):
    import pymupdf
    pdf_path = os.path.join(d, number + ".pdf")
    if not os.path.exists(pdf_path):
        return 0
    doc = pymupdf.open(pdf_path)
    for i, page in enumerate(doc, 1):
        out = os.path.join(d, f"page-{i}.png")
        if os.path.exists(out):
            continue
        pix = page.get_pixmap(dpi=300, colorspace=pymupdf.csGRAY)
        pix.save(out)
    return len(doc)


if __name__ == "__main__":
    for pn in sys.argv[1:]:
        d, info = fetch(pn)
        print(pn, "pages:", render(d, pn))
