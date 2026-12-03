#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""구조 감사 — 42편(공개분 포함) 전 이야기의 퀴즈·연표·용어 팁·본문 분량을 점검한다.

    python3 tools/audit_stories.py            # 전체 148편 표
    python3 tools/audit_stories.py --open     # 오늘(KST)까지 공개된 편만
"""
import os, sys, re, glob, importlib.util, datetime

try:
    from zoneinfo import ZoneInfo
    TODAY = datetime.datetime.now(ZoneInfo("Asia/Seoul")).date().isoformat()
except ImportError:
    TODAY = (datetime.datetime.utcnow() + datetime.timedelta(hours=9)).date().isoformat()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")


def load_all():
    out = []
    for path in sorted(glob.glob(os.path.join(DATA, "*.py"))):
        name = os.path.basename(path)[:-3]
        if name.startswith("__"):
            continue
        spec = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        out.extend(m.STORIES)
    return out


def body_text(st):
    parts = []
    for act in st.get("acts") or []:
        parts.append(act.get("title", ""))
        parts.extend(act.get("paras") or [])
        q = act.get("quote")
        if q:
            parts.extend(q)
    return "\n".join(parts)


def total_text(st):
    parts = [st.get("title", ""), st.get("deck", ""), st.get("excerpt", ""), st.get("lede", ""), body_text(st)]
    parts.extend(list(st.get("tail") or ()))
    return "\n".join(parts)


def main():
    only_open = "--open" in sys.argv
    stories = load_all()
    stories.sort(key=lambda s: s["no"] if s["cat"] == "brand" else 1000 + s["no"])
    rows = []
    for st in stories:
        pub = st.get("date", TODAY) <= TODAY
        if only_open and not pub:
            continue
        quizzes = [a for a in (st.get("acts") or []) if a.get("quiz")]
        tls = [a for a in (st.get("acts") or []) if a.get("timeline")]
        tips = [a for a in (st.get("acts") or []) if a.get("tip")]
        if st["id"] == "s1":
            # S1 본문은 story.html에 직접 쓰여 있다.
            raw = open(os.path.join(ROOT, "story.html"), encoding="utf-8").read()
            seg = raw[raw.find('<header class="article-head">'):raw.find('<div class="tail">')]
            plain = re.sub(r"(?s)<[^>]+>", " ", seg)
            body_chars = len(re.sub(r"\s+", " ", plain).strip())
            has_quiz = 'class="guess"' in raw
            has_tl = 'class="timeline"' in raw
            has_tip = "tipbox" in raw
        else:
            body_chars = len(total_text(st))
            has_quiz, has_tl, has_tip = bool(quizzes), bool(tls), bool(tips)
        rows.append({
            "id": st["id"], "label": st["label"], "date": st.get("date", ""), "pub": pub,
            "quiz": has_quiz, "tl": has_tl, "tip": has_tip, "chars": body_chars,
            "acts": len(st.get("acts") or []), "title": st["title"],
        })

    print(f"{'ID':5} {'date':11} {'pub':3} {'quiz':4} {'tl':3} {'tip':4} {'chars':6} acts  title")
    missq, misst, mistip, short = [], [], [], []
    for r in rows:
        print(f"{r['label']:5} {r['date']:11} {'Y' if r['pub'] else '-':3} "
              f"{'Y' if r['quiz'] else 'X':4} {'Y' if r['tl'] else 'X':3} {'Y' if r['tip'] else 'X':4} "
              f"{r['chars']:6} {r['acts']:4}  {r['title'][:44]}")
        if not r["quiz"]:
            missq.append(r["label"])
        if not r["tl"]:
            misst.append(r["label"])
        if not r["tip"]:
            mistip.append(r["label"])
        if r["pub"] and r["chars"] < 1500:
            short.append((r["label"], r["chars"]))

    print("\ntotal stories:", len(stories), "| open:", sum(1 for r in rows if r["pub"]))
    print("missing quiz :", len(missq), " ".join(missq))
    print("missing time :", len(misst), " ".join(misst))
    print("missing tip  :", len(mistip), " ".join(mistip))
    print("short (<1500):", len(short), short)


if __name__ == "__main__":
    main()
