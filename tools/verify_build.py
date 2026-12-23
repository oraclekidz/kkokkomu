#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""빌드 산출물 검증 — 깨진 이미지·링크, 퀴즈/연표 마크업, 발행 편수를 센다."""
import os, re, glob, sys, importlib.util, datetime, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
try:
    from zoneinfo import ZoneInfo
    TODAY = datetime.datetime.now(ZoneInfo("Asia/Seoul")).date().isoformat()
except ImportError:
    TODAY = (datetime.datetime.utcnow() + datetime.timedelta(hours=9)).date().isoformat()


sys.path.insert(0, os.path.join(ROOT, "tools"))
from build_site import PUBLISH_UNTIL  # noqa: E402
TODAY = min(TODAY, PUBLISH_UNTIL)


def stories():
    out = {}
    for path in sorted(glob.glob(os.path.join(DATA, "*.py"))):
        name = os.path.basename(path)[:-3]
        if name.startswith("__"):
            continue
        spec = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for s in m.STORIES:
            out.setdefault(s["id"], s)
    return out


def main():
    st = stories()
    print("stories in data:", len(st))
    pub = [s for s in st.values() if s.get("date", TODAY) <= TODAY]
    fut = [s for s in st.values() if s.get("date", TODAY) > TODAY]
    print("published:", len(pub), "| future:", len(fut))

    # 1. figure files
    missing_img = []
    for s in st.values():
        f = s.get("fig") or {}
        img = f.get("img")
        if img and not os.path.exists(os.path.join(ROOT, "assets", "patents", img)):
            missing_img.append((s["id"], img))
    print("missing figure files:", len(missing_img), missing_img[:5])

    # 2. published pages present + markup
    pages = {os.path.basename(p)[:-5]: p for p in glob.glob(os.path.join(ROOT, "stories", "*.html"))}
    no_page, no_quiz, no_tl, img_tags_missing = [], [], [], []
    for s in pub:
        sid = s["id"]
        if sid == "s1":
            p = os.path.join(ROOT, "story.html")
        else:
            p = pages.get(sid)
        if not p:
            no_page.append(sid); continue
        html = open(p, encoding="utf-8").read()
        if 'class="guess"' not in html: no_quiz.append(sid)
        if 'class="timeline"' not in html: no_tl.append(sid)
        for src in re.findall(r'src="(/assets/[^"]+)"', html):
            fp = os.path.join(ROOT, src.lstrip("/"))
            if not os.path.exists(fp):
                img_tags_missing.append((sid, src))
    print("published pages:", len(pub) - len(no_page), "| no page:", no_page)
    print("pages without quiz:", no_quiz)
    print("pages without timeline:", no_tl)
    print("broken <img> src:", len(set(img_tags_missing)), list(set(img_tags_missing))[:5])

    # 3. internal links in published pages
    broken = []
    known = set(pages) | {""}
    for s in pub:
        p = os.path.join(ROOT, "story.html") if s["id"] == "s1" else pages[s["id"]]
        html = open(p, encoding="utf-8").read()
        for href in re.findall(r'href="([^"]+)"', html):
            if href.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            path = href.split("#")[0].split("?")[0]
            if path in ("", "/"): continue
            if path.startswith("/stories/"):
                sid = path[len("/stories/"):].strip("/")
                if sid not in known: broken.append((s["id"], href))
            elif path == "/story":
                continue
            elif path.endswith(".html") or "/" not in path.strip("/"):
                fp = os.path.join(ROOT, path.lstrip("/"))
                if not os.path.exists(fp) and not os.path.exists(fp + ".html"):
                    broken.append((s["id"], href))
            else:
                fp = os.path.join(ROOT, path.lstrip("/"))
                if not os.path.exists(fp): broken.append((s["id"], href))
    print("broken internal links:", len(broken), broken[:8])

    # 4. story length among published
    short = []
    for s in pub:
        n = 0
        for k in ("title", "deck", "excerpt", "lede"):
            n += len(s.get(k, ""))
        for a in s.get("acts") or []:
            n += len(a.get("title", "")) + sum(len(p) for p in a.get("paras") or [])
        short.append((n, s["id"]))
    short.sort()
    print("shortest published:", short[:3])

    # 퀴즈·연표는 필요한 글에만 넣는다 — 없어도 문제로 세지 않는다.
    ok = not (missing_img or no_page or img_tags_missing or broken)
    print("RESULT:", "OK" if ok else "ISSUES")


if __name__ == "__main__":
    main()
