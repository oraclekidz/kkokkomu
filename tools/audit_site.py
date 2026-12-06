#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""전수 점검 — 특허 번호 ↔ 링크 일치, 깨진 이미지·내부 링크, 본문 분량, 애드센스 형식.

    python3 tools/audit_site.py            # data/*.py 전체(예약본 포함) + 정적 파일 점검
    python3 tools/audit_site.py --open     # 오늘(KST)까지 공개된 편만 본문 분량 점검
    python3 tools/audit_site.py --fix-size # 그림 w·h를 실제 파일 크기로 맞춘다(직접 수정은 안 함, 목록만)

종료 코드: 문제 0건이면 0, 한 건이라도 있으면 1.
"""
import os, re, sys, glob, importlib.util, datetime
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
ASSETS = os.path.join(ROOT, "assets", "patents")
try:
    from zoneinfo import ZoneInfo
    TODAY = datetime.datetime.now(ZoneInfo("Asia/Seoul")).date().isoformat()
except ImportError:
    TODAY = (datetime.datetime.utcnow() + datetime.timedelta(hours=9)).date().isoformat()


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


NOPAT = re.compile(r"미출원|영업비밀|원문 미확보|기술공보|Letters Patent|GB 1 |특허 없음")


def base(num):
    """'US 6,809,490 B2' -> 'US6809490' / 'USD183626'. 콤마·공백·종류코드 제거."""
    s = re.sub(r"[\s,.\-]", "", (num or "")).upper()
    s = re.sub(r"\([^)]*\)", "", s)
    m = re.match(r"^([A-Z]{2})([0-9D][0-9A-Z]*)$", s)
    if not m:
        return s
    cc, rest = m.groups()
    m2 = re.match(r"^(D?)(\d+)([A-Z][0-9]?)?$", rest)
    if m2:
        return cc + m2.group(1) + m2.group(2)
    return cc + rest


NUM_RE = re.compile(r"\b(US|KR|GB|EP|JP|DE|CH|WO|AU|CA|FR|NL)\s?([0-9D][0-9,.\-]{0,15})(?:\s?([A-Z][0-9]?))?\b")


def numbers_in(text):
    """본문·사료 제목에서 특허번호처럼 보이는 토큰을 모아 정규화한다.

    반환: (국가코드까지 붙인 번호, 숫자만 남긴 번호) 두 집합.
    'US D 48,160'(디자인)과 '제157,124호'처럼 국가코드가 붙지 않은 표기도 잡는다.
    """
    full, digits_only = set(), set()
    t = text or ""
    for m in re.finditer(r"\b(US|KR|GB|EP|JP|DE|CH|WO|AU|CA|FR|NL)\s?(D)?\s?([0-9][0-9,.]{0,16})", t):
        cc, d, num = m.group(1), m.group(2), m.group(3).rstrip(".,-")
        digits = re.sub(r"[^0-9]", "", num)
        if not digits:
            continue
        full.add(cc + ("D" if d else "") + digits)
        digits_only.add(digits)
    for m in re.finditer(r"\b([0-9]{1,3}(?:,[0-9]{3})+|[0-9]{4,7})\b", t):
        d = re.sub(r"[^0-9]", "", m.group(1))
        if d:
            digits_only.add(d)
    return full, digits_only


def body_plain(st):
    parts = []
    for act in st.get("acts") or []:
        parts.append(act.get("title", ""))
        parts.extend(act.get("paras") or [])
        q = act.get("quote")
        if q:
            parts.extend([x for x in q if isinstance(x, str)])
    text = "\n".join(parts)
    return len(re.sub(r"\s+", "", text)), text


def prose_len(st):
    """제목·부제·요약·리드·본문·꼬리말을 합진 순수 본문 길이(공백 제외)."""
    parts = [st.get("title", ""), st.get("deck", ""), st.get("excerpt", ""), st.get("lede", "")]
    for act in st.get("acts") or []:
        parts.append(act.get("title", ""))
        parts.extend(act.get("paras") or [])
        q = act.get("quote")
        if q:
            parts.extend([x for x in q if isinstance(x, str)])
    parts.extend([x for x in (st.get("tail") or ()) if isinstance(x, str)])
    return len(re.sub(r"\s", "", "\n".join(parts)))


def story_text_all(st):
    parts = [st.get("title", ""), st.get("short", ""), st.get("deck", ""), st.get("excerpt", ""),
             st.get("lede", ""), st.get("ptitle", ""), st.get("inventor", ""), st.get("desc", ""),
             st.get("ogdesc", ""), st.get("byline_src", "")]
    for act in st.get("acts") or []:
        parts.append(act.get("title", ""))
        parts.extend(act.get("paras") or [])
        q = act.get("quote")
        if q:
            parts.extend([x for x in q if isinstance(x, str)])
        t = act.get("tip")
        if isinstance(t, dict):
            parts.extend([t.get("title", "")] + list(t.get("paras") or []))
        tl = act.get("timeline")
        if isinstance(tl, dict):
            parts.append(tl.get("title", ""))
            for it in tl.get("items") or []:
                parts.extend([it.get("h", ""), it.get("p", "")])
    parts.extend(list(st.get("tail") or ()))
    for row in st.get("sources") or []:
        parts.append(row[0] if row else "")
    fig = st.get("fig") or {}
    parts.extend([fig.get("alt", ""), fig.get("cap", ""), fig.get("cardcap", "")])
    return "\n".join(p for p in parts if isinstance(p, str))


def main():
    only_open = "--open" in sys.argv
    stories = load_all()
    stories.sort(key=lambda s: (s["cat"] != "brand", s["no"]))
    problems, warns = [], []

    # ---------- 1. 특허 번호 ↔ 외부 링크 번호 ----------
    for st in stories:
        sid = st["id"]
        if sid == "s1":
            continue  # S1 사료 링크는 story.html에 직접 들어 있다
        text = story_text_all(st)
        mentioned, mentioned_digits = numbers_in(text)
        m_decl, d_decl = numbers_in(st.get("patent", ""))
        mentioned |= m_decl
        mentioned_digits |= d_decl
        urls = [row[1] for row in (st.get("sources") or []) if len(row) >= 2 and row[1]]
        url_nums = {}
        for u in urls:
            m = re.search(r"patents\.google\.com/patent/([A-Za-z0-9,]+)", u)
            if m:
                url_nums[base(m.group(1))] = u
        # 본문에 없는 특허로 걸린 링크 = 번호 불일치 의심
        for b, u in url_nums.items():
            if b in mentioned:
                continue
            digits = re.sub(r"[^0-9]", "", b)
            if digits and digits in mentioned_digits:
                continue
            problems.append(f"[특허번호 불일치] {sid}: 본문에 없는 번호 링크 {u}")
        # 표기한 특허번호에 링크가 있는지
        declared = [p.strip() for p in re.split(r"[·/]", st.get("patent", "")) if p.strip()]
        kipris = any(("kipris" in u.lower() or "kipo.go.kr" in u.lower()) for u in urls)
        for d in declared:
            if NOPAT.search(d) or not re.match(r"^[A-Z]{2}", d.strip()):
                continue
            b = base(d)
            if b in url_nums:
                continue
            digits = re.sub(r"[^0-9]", "", b)
            if any(re.sub(r"[^0-9]", "", x) == digits for x in url_nums):
                continue
            if b.startswith("KR") and kipris:
                continue  # KIPRIS 링크는 등록번호 검색으로 열린다
            other = [u for u in urls if digits and digits in re.sub(r"[^0-9]", "", u)]
            if other:
                continue
            problems.append(f"[특허번호 링크 없음] {sid}: 표기 '{d}' 에 해당하는 원문 링크가 sources에 없음")

    # ---------- 2. 제목·부제·도면 파일명에 적힌 번호가 대표 특허와 같은지 ----------
    for st in stories:
        sid = st["id"]
        declared = {base(p) for p in re.split(r"[·/]", st.get("patent", "")) if p.strip()}
        if sid == "s1" or not any(re.match(r"^[A-Z]{2}", d) for d in declared):
            continue
        head, _ = numbers_in(st.get("deck", "") + "\n" + st.get("ptitle", ""))
        for b in head:
            digs = re.sub(r"[^0-9]", "", b)
            if digs and digs not in {re.sub(r"[^0-9]", "", d) for d in declared}:
                problems.append(f"[부제 번호 불일치] {sid}: 부제·명칭에 {b}, 대표 표기는 {sorted(declared)}")
        img = (st.get("fig") or {}).get("img") or ""
        m = re.match(r"^([a-z]{2})0*([0-9]+)D?-", img.lower())
        decl_digits = {re.sub(r"[^0-9]", "", d).lstrip("0") for d in declared}
        if m:
            digs = m.group(2)
            _, story_digits = numbers_in(story_text_all(st))
            if not any(digs == d or d.endswith(digs) for d in decl_digits) and digs not in story_digits:
                problems.append(f"[도면 파일명 불일치] {sid}: {img} ≠ 표기 {st.get('patent')}")

    # ---------- 2-1. 그림 파일 · 메타 ----------
    for st in stories:
        sid = st["id"]
        fig = st.get("fig") or {}
        img = fig.get("img")
        if not img:
            problems.append(f"[그림 없음] {sid}: fig.img 비어 있음")
            continue
        p = os.path.join(ASSETS, img)
        if not os.path.exists(p):
            problems.append(f"[깨진 이미지] {sid}: {img} 파일 없음")
            continue
        from PIL import Image
        w, h = Image.open(p).size
        if fig.get("w") and fig.get("h") and (w, h) != (fig["w"], fig["h"]):
            problems.append(f"[이미지 크기 불일치] {sid}: 파일 {w}x{h} ≠ data {fig['w']}x{fig['h']} ({img})")
        for k in ("alt", "cap", "tag", "left", "cardcap"):
            if not fig.get(k):
                problems.append(f"[그림 메타 누락] {sid}: fig.{k}")
        src = (fig.get("src") or "").strip()
        if fig.get("tag") in ("NO DRAWING", "NO PATENT") and (not src or src.startswith("Google Patents")):
            problems.append(f"[캡션 출처 오류] {sid}: 도면 없음인데 src='{src}'")

    # ---------- 3. 본문 분량 ----------
    #  '순수 본문' = 제목·부제·요약·리드·본문·꼬리말(퀴즈·연표·용어 팁·사료·저자 박스 제외), 공백 제외.
    for st in stories:
        if only_open and st.get("date", TODAY) > TODAY:
            continue
        if st["id"] == "s1":
            raw = open(os.path.join(ROOT, "story.html"), encoding="utf-8").read()
            seg = raw[raw.find('<header class="article-head">'):raw.find('<div class="tail">')]
            n = len(re.sub(r"\s", "", re.sub(r"(?s)<[^>]+>", " ", seg)))
        else:
            n = prose_len(st)
        if n < 1500:
            problems.append(f"[본문 1,500자 미만] {st['id']} ({st.get('date','')}): 공백 제외 {n}자")

    # ---------- 4. 정적 파일 ----------
    required = ["index.html", "about.html", "contact.html", "privacy.html", "terms.html",
                "ads.txt", "robots.txt", "sitemap.xml", "404.html", "story.html"]
    for f in required:
        if not os.path.exists(os.path.join(ROOT, f)):
            problems.append(f"[정적 파일 없음] {f}")
    ads_p = os.path.join(ROOT, "ads.txt")
    if os.path.exists(ads_p) and "google.com, pub-" not in open(ads_p, encoding="utf-8").read():
        problems.append("[ads.txt] 애드센스 게시자 줄 없음")
    robots_p = os.path.join(ROOT, "robots.txt")
    if os.path.exists(robots_p):
        robots = open(robots_p, encoding="utf-8").read()
        if "Sitemap:" not in robots:
            warns.append("[robots.txt] Sitemap 줄 없음")
        if re.search(r"Disallow:\s*/stories", robots):
            problems.append("[robots.txt] stories 차단")

    sm_path = os.path.join(ROOT, "sitemap.xml")
    sitemap_urls = []
    if os.path.exists(sm_path):
        try:
            tree = ET.parse(sm_path)
            ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            sitemap_urls = [e.text.strip() for e in tree.getroot().findall(".//s:loc", ns)]
        except Exception as e:
            problems.append(f"[sitemap.xml] XML 파싱 실패: {e}")
    for u in sitemap_urls:
        path = u.replace("https://rarasister.com", "")
        if path in ("", "/"):
            continue
        cand = os.path.join(ROOT, path.lstrip("/"))
        if path.endswith("/"):
            cand = os.path.join(cand, "index.html")
        if not os.path.exists(cand) and not os.path.exists(cand + ".html"):
            problems.append(f"[sitemap 깨진 URL] {u}")

    # ---------- 5. 공개 페이지 HTML ----------
    pages = {os.path.basename(p)[:-5]: p for p in glob.glob(os.path.join(ROOT, "stories", "*.html"))}
    pub = [s for s in stories if s.get("date", TODAY) <= TODAY]
    for st in pub:
        sid = st["id"]
        page = os.path.join(ROOT, "story.html") if sid == "s1" else pages.get(sid)
        if not page:
            problems.append(f"[공개 페이지 없음] {sid}")
            continue
        src = open(page, encoding="utf-8").read()
        if "ca-pub-1557846616100836" not in src:
            problems.append(f"[애드센스 코드 없음] {sid}")
        for u in sorted(set(re.findall(r'(?:src|href)="(/[^"#?]+)"', src))):
            if u.startswith("/assets/"):
                if not os.path.exists(os.path.join(ROOT, u.lstrip("/"))):
                    problems.append(f"[페이지 깨진 이미지] {sid}: {u}")
            elif u.startswith("/stories/") or u in ("/about", "/contact", "/privacy", "/terms"):
                b = u.rstrip("/").lstrip("/")
                if not (os.path.exists(os.path.join(ROOT, b + ".html"))
                        or os.path.exists(os.path.join(ROOT, b, "index.html"))):
                    problems.append(f"[깨진 내부 링크] {sid}: {u}")
        m = re.search(r"<title>(.*?)</title>", src, re.S)
        if not m or len(m.group(1).strip()) < 5:
            problems.append(f"[title 이상] {sid}")
        if 'rel="canonical"' not in src:
            problems.append(f"[canonical 없음] {sid}")
        og = re.search(r'property="og:image" content="([^"]+)"', src)
        if not og:
            problems.append(f"[og:image 없음] {sid}")
        elif og.group(1).startswith("https://rarasister.com/assets/"):
            if not os.path.exists(os.path.join(ROOT, og.group(1).replace("https://rarasister.com/", ""))):
                problems.append(f"[og:image 깨짐] {sid}: {og.group(1)}")

    story_urls = [u for u in sitemap_urls if "/stories/" in u or u.endswith("/story")]
    if story_urls and len(story_urls) != len(pub):
        warns.append(f"[사이트맵 편수] stories URL {len(story_urls)}개 vs 공개 {len(pub)}편")

    print(f"data/*.py 편수: {len(stories)} (공개 {len(pub)} / 예약 {len(stories)-len(pub)})")
    print(f"sitemap URL {len(sitemap_urls)} · 공개 페이지 {len(pages)+1}")
    print(f"문제 {len(problems)}건, 참고 {len(warns)}건")
    for p in problems:
        print("  ✗", p)
    for w in warns:
        print("  ·", w)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
