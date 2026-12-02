#!/usr/bin/env python3
"""Build story pages (stories/*.html), the index card list, sitemap.xml and the
search index for 꼬꼬무 — publishing only the stories whose KST date has arrived.

    python3 tools/build_site.py                  # publish everything dated <= today (KST)
    python3 tools/build_site.py --include-future # build every story (local verification)

Story source lives in data/*.py, the page shell in tools/story_template.html, so the
whole build runs inside the repository (GitHub Actions, Cloudflare Workers builds).
"""
import os, re, sys, html, json, importlib.util, datetime, urllib.parse

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)                    # repository root
DATA = os.path.join(ROOT, "data")
TPL = open(os.path.join(TOOLS, "story_template.html"), encoding="utf-8").read()

# ---------------------------------------------------------------- English edition
EN_DIR = os.path.join(TOOLS, "en")
EN_TPL_PATH = os.path.join(EN_DIR, "en_page_template.html")
EN_HOME_PATH = os.path.join(EN_DIR, "en_home_template.html")
EN_ABOUT_PATH = os.path.join(EN_DIR, "en_about_template.html")
EN_AUTHOR = "Rarasister"
EN_AUTHOR_ROLE = "10 years in patent practice"
EN_AUTHOR_BIO = ("Reads the specifications and drawings published on USPTO, KIPRIS, EPO and "
                 "Google Patents, and records the moment a company or an invention turned.")


def today_kst():
    if ZoneInfo is not None:
        return datetime.datetime.now(ZoneInfo("Asia/Seoul")).date().isoformat()
    return (datetime.datetime.utcnow() + datetime.timedelta(hours=9)).date().isoformat()


TODAY = today_kst()

SITE = "https://rarasister.com"
AUTHOR = "라라시스터"
AUTHOR_ROLE = "특허 관련 업무 10년 경력"
AUTHOR_BIO = ("USPTO·KIPRIS·EPO·Google Patents에 공개된 특허 원문과 도면을 직접 읽고, "
              "기업과 발명의 결정적 순간을 기록합니다.")
MASTHEAD = "ARCHIVE · SINCE 2026. 11"          # 사이트 전체에 같은 마스트헤드 표기
FALLBACK_OG = SITE + "/assets/og-story.png"


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.STORIES


def load_en():
    """English edition source (tools/en/en_stories.py) — empty when absent."""
    path = os.path.join(EN_DIR, "en_stories.py")
    if not os.path.exists(path):
        return []
    spec = importlib.util.spec_from_file_location("en_stories", path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.EN_STORIES


EN_STORIES = load_en()
EN_BY_ID = {s["id"]: s for s in EN_STORIES}


def en_url(sid):
    return f"/en/stories/{sid}"


def e(s):
    return html.escape(s, quote=True)


def clean_url(href):
    """stories/s16.html -> stories/s16 ; story.html -> story (the Worker serves clean URLs)."""
    if href == "story.html":
        return "story"
    if href.startswith("stories/") and href.endswith(".html"):
        return href[:-5]
    return href


# ---------------------------------------------------------------- search index
def plain_text(markup):
    """Visible text of an HTML fragment: drops script/style/svg, tags, entities."""
    s = re.sub(r"(?is)<(script|style|svg)\b.*?</\1\s*>\s*", " ", markup)
    s = re.sub(r"(?is)<!--.*?-->", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"[\u00a0\u200b]", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def story_text(st):
    """Everything a reader can read in one story, as plain text."""
    parts = [st.get(k, "") for k in ("title", "short", "deck", "excerpt", "desc",
                                      "ptitle", "inventor", "catname", "crumb", "label", "patent")]
    parts.append(st.get("lede", ""))
    for act in st.get("acts") or []:
        parts.append(act.get("title", ""))
        parts.extend(act.get("paras") or [])
        tl = act.get("timeline")
        if tl:
            parts.extend([tl.get("title", ""), tl.get("sub", "")])
            for it in tl.get("items") or []:
                parts.extend([it.get("year", ""), it.get("tag", ""), it.get("h", ""), it.get("p", "")])
        tip = act.get("tip")
        if tip:
            parts.extend([tip.get("label", ""), tip.get("h", "")])
            parts.extend(tip.get("paras") or [])
        qz = act.get("quiz")
        if qz:
            parts.append(qz.get("q", ""))
            parts.extend(qz.get("opts") or [])
            parts.append(plain_text(qz.get("answer", "")))
    quote = st.get("quote")
    if quote:
        parts.extend(list(quote))
    for src in st.get("sources") or []:
        parts.extend([src[0], src[2] if len(src) > 2 else ""])
    parts.extend(list(st.get("tail") or ("", "")))
    return "\n".join(p for p in parts if p)


def page_article_text(path):
    """Body text of a hand-written story page (S1 lives in story.html)."""
    raw = open(path, encoding="utf-8").read()
    a = raw.find('<header class="article-head">')
    b = raw.find('<div class="tail">')
    seg = raw[a:b] if a != -1 and b != -1 else raw
    return plain_text(seg)


def patent_key(value):
    return re.sub(r"[^0-9a-z]", "", (value or "").lower())


def build_search_index(stories, today=TODAY):
    """assets/search-index.js — full text of every published story, no fetch needed."""
    items = []
    for st in stories:
        text = story_text(st)
        if st["id"] == "s1":
            # S1's article body is hand-written in story.html, not in data/*.py
            text = text + "\n" + page_article_text(os.path.join(ROOT, "story.html"))
        text = re.sub(r"\s+", " ", text).strip()
        items.append({
            "id": st["id"],
            "no": st["no"],
            "label": st["label"],
            "slug": st["id"],
            "url": st["url"],
            "title": st["title"],
            "subtitle": st["short"],
            "cat": st["cat"],
            "catLabel": st["catname"],
            "patent": st["patent"],
            "patentKey": patent_key(st["patent"]),
            "date": st.get("date", today),
            "minutes": st["minutes"],
            "text": text,
        })
    body = json.dumps(items, ensure_ascii=False, separators=(",", ":"))
    js = ("/* generated by tools/build_site.py — do not edit by hand */\n"
          "window.KKOKKOMU_SEARCH_BUILT = \"%s\";\n"
          "window.KKOKKOMU_SEARCH = %s;\n") % (today, body)
    out = os.path.join(ROOT, "assets", "search-index.js")
    open(out, "w", encoding="utf-8").write(js)
    print("search index:", len(items), "stories,", len(js), "bytes")


def kdate(iso):
    """2026-11-03 -> 2026. 11. 03"""
    y, m, d = iso.split("-")
    return f"{y}. {int(m)}. {int(d):02d}"


def og_image(st):
    """Social card image: the story's own patent plate when it has one."""
    f = st.get("fig") or {}
    if f.get("img"):
        return (f"{SITE}/assets/patents/{f['img']}", f.get("w"), f.get("h"))
    return (FALLBACK_OG, 1200, 630)


def hreflang_block(ko_href, en_href=None, xdefault=None):
    """Alternate-language links. Only pages that have an English twin carry them,
    so a Korean page never points at an English page that does not exist."""
    out = [f'<link rel="alternate" hreflang="ko" href="{ko_href}">']
    if en_href:
        out.append(f'<link rel="alternate" hreflang="en" href="{en_href}">')
        out.append(f'<link rel="alternate" hreflang="x-default" href="{xdefault or ko_href}">')
    return "\n".join(out)


def head(st, url, img):
    d = st.get("date", TODAY)
    canon = f"{SITE}{url}" if url.startswith("/") else f"{SITE}/{clean_url(url)}"
    ld = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": st["title"], "description": st["desc"], "inLanguage": "ko-KR",
        "datePublished": d,
        "author": {"@type": "Person", "name": AUTHOR, "description": AUTHOR_ROLE,
                   "url": f"{SITE}/about#author"},
        "publisher": {"@type": "Organization", "name": "꼬꼬무 · 특허 이야기",
                      "url": SITE + "/"},
        "mainEntityOfPage": canon,
        "about": {"@type": "Patent", "name": st["ptitle"], "identifier": st["patent"]},
    }
    ogimg, ow, oh = og_image(st)
    en_alt = SITE + en_url(st["id"]) if st["id"] in EN_BY_ID else None
    return f"""<title>{e(st['label'])}. {e(st['title'])} — 꼬꼬무</title>""" + f"""
<meta name="description" content="{e(st['desc'])}">
<meta name="theme-color" content="#faf9f6">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{canon}">
{hreflang_block(canon, en_alt)}
<meta property="og:type" content="article">
<meta property="og:site_name" content="꼬꼬무 · 특허 이야기">
<meta property="og:title" content="{e(st['title'])}">
<meta property="og:description" content="{e(st['ogdesc'])}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="ko_KR">
<meta property="article:published_time" content="{d}T19:00:00+09:00">
<meta property="article:section" content="{e(st['catname'])}">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:image" content="{ogimg}">
<meta property="og:image:width" content="{ow}">
<meta property="og:image:height" content="{oh}">
<meta property="og:image:alt" content="{e(st['title'])} — 꼬꼬무">
<meta name="twitter:image" content="{ogimg}">""" + f"""
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23141413'/%3E%3Ccircle cx='30' cy='29' r='13' fill='none' stroke='%23FAF9F6' stroke-width='3'/%3E%3Ccircle cx='45' cy='44' r='4.5' fill='%23B0492D'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Nanum+Myeongjo:wght@400;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.css">
<link rel="stylesheet" href="/assets/styles.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>"""


def byline(text):
    """The site signs every piece as 라라시스터; older copy still says 꼬꼬무 편집부."""
    return (text or "").replace("꼬꼬무 편집부", AUTHOR)


def article_head(st):
    d = st.get("date", TODAY)
    return f"""      <header class="article-head">
        <div class="article-head__meta">
          <span class="kicker kicker--plain">{e(st['catname'])}</span>
          <span class="dot" aria-hidden="true"></span>
          <span class="badge">{e(st['patent'])}</span>
          <span class="dot" aria-hidden="true"></span>
          <span>읽기 {st['minutes']}분</span>
          <span class="meta-date"><span class="dot" aria-hidden="true"></span><time datetime="{d}">{kdate(d)}</time></span>
        </div>
        <h1 class="article-title">{st['title']}</h1>
        <p class="article-deck">{st['deck']}</p>
        <div class="article-byline">
          <strong>{AUTHOR}</strong>
          <span aria-hidden="true">·</span>
          <span>{AUTHOR_ROLE}</span>
          <span aria-hidden="true">·</span>
          <span>사료 대조 — {e(st['byline_src'])}</span>
        </div>
      </header>"""


def figure(st):
    f = st["fig"]
    if f.get("img"):
        w, h = f["w"], f["h"]
        style = f' style="max-width:{f["maxw"]}px"' if f.get("maxw") else ""
        inner = (f'          <img class="plate__img" src="/assets/patents/{f["img"]}" alt="{e(f["alt"])}" '
                 f'width="{w}" height="{h}"{style} decoding="async">')
    else:
        inner = f'          <svg class="plate__svg" viewBox="0 0 120 120" role="img" aria-label="{e(f["alt"])}"><use href="#{f["svg"]}"/></svg>'
    return f"""      <figure class="article-figure plate plate--real">
        <div class="plate__frame">
          <span class="plate__tag">{e(f['tag'])}</span>
          <span class="plate__tag plate__tag--left">{e(f['left'])}</span>
{inner}
          <span class="plate__corner plate__corner--tl" aria-hidden="true"></span>
          <span class="plate__corner plate__corner--tr" aria-hidden="true"></span>
          <span class="plate__corner plate__corner--bl" aria-hidden="true"></span>
          <span class="plate__corner plate__corner--br" aria-hidden="true"></span>
        </div>
        <figcaption>
          <span>{f['cap']}</span>
          <span>{f.get('src', 'Google Patents 원문 도면' if f.get('img') else '꼬꼬무 도해 · 원문 도면 없음')}</span>
        </figcaption>
      </figure>"""


def timeline(tl):
    items = []
    for it in tl["items"]:
        cls = " timeline__item--key" if it.get("key") else ""
        items.append(f"""              <li class="timeline__item{cls}">
                <div class="timeline__year">{it['year']}<small>{it['tag']}</small></div>
                <div class="timeline__dot" aria-hidden="true"><i></i></div>
                <div class="timeline__body">
                  <h4>{it['h']}</h4>
                  <p>{it['p']}</p>
                </div>
              </li>""")
    return f"""
          <div class="timeline">
            <div class="timeline__head">
              <h3 class="timeline__title">{tl['title']}</h3>
              <span class="timeline__sub">{tl['sub']}</span>
            </div>
            <ol class="timeline__items">
{chr(10).join(items)}
            </ol>
          </div>"""


def quiz(q):
    opts, answer = [], None
    for i, o in enumerate(q["opts"]):
        key = "ABCD"[i]
        correct = "true" if i == q["correct"] else "false"
        if i == q["correct"]:
            answer = key
        opts.append(f"""                <button class="guess__opt" type="button" data-correct="{correct}">
                  <span class="guess__opt-key" aria-hidden="true">{key}</span>
                  <span>{o}</span>
                </button>""")
    return f"""
          <aside class="guess" aria-labelledby="guessQ">
            <div class="guess__inner">
              <p class="guess__label"><span>잠깐, 추측해 보세요</span><span>Spoiler</span></p>
              <h3 class="guess__q" id="guessQ">{q['q']}</h3>
              <div class="guess__options" data-guess>
{chr(10).join(opts)}
              </div>
              <div class="guess__result" id="guessResult" aria-live="polite">
                <div>
                  <div class="guess__answer">
                    <p class="guess__status" data-guess-state="right"><svg aria-hidden="true"><use href="#i-check"/></svg><span data-guess-status>정답입니다</span></p>
                    <p data-guess-text>{q['answer']}</p>
                  </div>
                </div>
              </div>
            </div>
          </aside>"""


def tipbox(t):
    paras = "".join(f"\n            <p>{p}</p>" for p in t["paras"])
    return f"""
          <aside class="tipbox">
            <p class="tipbox__label"><svg aria-hidden="true"><use href="#i-book"/></svg>{t.get('label', '용어 팁')}</p>
            <h3>{t['h']}</h3>{paras}
          </aside>"""


def prose(st):
    out = [f'        <p class="lede">{st["lede"]}</p>']
    for act in st["acts"]:
        out.append(f"""
        <section class="act">
          <div class="act__label"><span class="act__no">Act {act['no']}</span><span class="act__rule" aria-hidden="true"></span></div>
          <h2 class="act__title">{act['title']}</h2>""")
        for p in act["paras"]:
            out.append(f"          <p>{p}</p>")
        if act.get("timeline"):
            out.append(timeline(act["timeline"]))
        if act.get("tip"):
            out.append(tipbox(act["tip"]))
        if act.get("quiz"):
            out.append(quiz(act["quiz"]))
        out.append("        </section>")
        if act.get("quote"):
            out.append(f"""
        <blockquote class="pullquote">
          <p>{act['quote'][0]}</p>
          <cite>— {byline(act['quote'][1])}</cite>
        </blockquote>""")
    return "      <div class=\"prose\" id=\"articleBody\">\n" + "\n".join(out) + "\n\n"


PATENT_NO = re.compile(
    r"\b(?:US|EP|KR|WO|JP|DE|GB|CN|CH|FR|CA|AU|TW|NL|SE|DK|IT|AT|BE|FI|NO|ES|RU|BR|IN|MX)"
    r"\s?[A-Z]{0,2}\s?\d[\d,.\-/ ]{1,18}\d(?:\s?[A-Z]\d?)?")


def patent_search_url(number):
    q = re.sub(r"\s+", " ", number).strip(" ,.-")
    return "https://patents.google.com/?q=" + urllib.parse.quote_plus(q)


def linkify_patents(text):
    """Source rows without a URL: make the patent number itself reach Google Patents."""
    out, last = [], 0
    for m in PATENT_NO.finditer(text):
        num = m.group(0)
        if sum(ch.isdigit() for ch in num) < 3:      # 「US 2」 같은 일반 숫자는 건너뜀
            continue
        out.append(text[last:m.start()])
        out.append(f'<a href="{patent_search_url(num)}" target="_blank" rel="noopener">{e(num)}</a>')
        last = m.end()
    out.append(text[last:])
    return "".join(out)


def author_box():
    return f"""        <section class="author-card" aria-labelledby="authorTitle">
          <p class="author-card__label" id="authorTitle">글쓴이</p>
          <p class="author-card__name">{AUTHOR}<span>{AUTHOR_ROLE}</span></p>
          <p class="author-card__text">{AUTHOR_BIO} <a href="/about#author">소개 보기</a></p>
        </section>"""


def sources(st):
    lis = []
    for s in st["sources"]:
        if s[1]:
            lis.append(f'            <li><a href="{s[1]}" target="_blank" rel="noopener">{s[0]}</a> — {s[2]}</li>')
        else:
            lis.append(f'            <li>{linkify_patents(s[0])} — {linkify_patents(s[2])}</li>')
    return f"""        <section class="sources" aria-labelledby="sourcesTitle">
          <h2 id="sourcesTitle">사료</h2>
          <ul>
{chr(10).join(lis)}
          </ul>
        </section>"""


def tail(st, nxt, next_published=True):
    if next_published:
        nf = nxt["fig"]
        if nf.get("img"):
            thumb = f'<img src="/assets/patents/{nf["img"]}" alt="" width="{nf["w"]}" height="{nf["h"]}" loading="lazy" decoding="async">'
        else:
            thumb = f'<svg viewBox="0 0 120 120" aria-hidden="true"><use href="#{nf["svg"]}"/></svg>'
        card = f"""          <a class="next-card" href="{nxt['url']}">
            <div>
              <p class="next-card__eyebrow">다음 이야기 · {nxt['label']}</p>
              <p class="next-card__title">{nxt['short']}</p>
              <p class="next-card__meta"><span class="badge">{nxt['patent']}</span><span>{nxt['minutes']}분</span></p>
            </div>
            <div class="next-card__thumb" aria-hidden="true">{thumb}</div>
          </a>"""
    else:
        card = f"""          <a class="next-card next-card--upcoming" href="/#stories">
            <div>
              <p class="next-card__eyebrow">다음 이야기 · {kdate(nxt['date'])} 공개</p>
              <p class="next-card__title">매일 저녁 7~10시에 한 편씩 이어집니다</p>
              <p class="next-card__meta"><span>지난 이야기 전체 보기</span></p>
            </div>
            <div class="next-card__thumb" aria-hidden="true"><svg viewBox="0 0 120 120" aria-hidden="true"><use href="#i-book"/></svg></div>
          </a>"""
    return f"""        <div class="tail">
          <p class="tail__label">꼬리 질문</p>
          <h2 class="tail__q">{st['tail'][0]}</h2>
          <p class="tail__text">{st['tail'][1]}</p>

{card}

          <div class="share-row">
            <span class="share-row__label">공유</span>
            <button class="share-btn share-btn--kakao" type="button" data-share="kakao">
              <svg aria-hidden="true"><use href="#i-kakao"/></svg>카카오톡으로 보내기
            </button>
            <button class="share-btn" type="button" data-share="copy">
              <svg aria-hidden="true"><use href="#i-link"/></svg>링크 복사
            </button>
          </div>
        </div>"""


def related(st, others):
    items = []
    for o in others:
        items.append(f"""          <a class="related__item" href="{o['url']}">
            <p class="related__cat">{o['catname']} · {o['label']}</p>
            <h3 class="related__title">{o['short']}</h3>
            <p class="related__meta">{o['patent']} · {o['minutes']}분</p>
          </a>""")
    return f"""      <section class="related" aria-labelledby="relatedTitle">
        <div class="section-head">
          <h2 class="section-head__title" id="relatedTitle">꼬리를 무는 다른 이야기</h2>
          <p class="section-head__sub">Brand Secrets · Curios</p>
        </div>
        <div class="related__grid">
{chr(10).join(items)}
        </div>
      </section>"""


def card(st):
    f = st["fig"]
    d = st.get("date", TODAY)
    if f.get("img"):
        thumb = (f'              <img src="/assets/patents/{f["img"]}" alt="" width="{f["w"]}" height="{f["h"]}" '
                 f'loading="lazy" decoding="async" title="{e(st["patent"] + " " + st["ptitle"])}">')
    else:
        thumb = f'              <svg viewBox="0 0 120 120"><use href="#{f["svg"]}"/></svg>'
    data_title = f"{st['short']} {st['patent']} {st['ptitle']}"
    href = st["url"]
    return f"""        <article class="story-card js-story" data-id="{st['id']}" data-cat="{st['cat']}" data-title="{e(data_title)}">
          <a class="story-card__link" href="{href}">
            <div class="story-card__body">
              <div class="story-card__eyebrow">
                <span class="story-card__index">{st['label']}</span>
                <span class="kicker">{st['catname']}</span>
              </div>
              <h3 class="story-card__title"><span class="u">{st['short']}</span></h3>
              <p class="story-card__excerpt">{st['excerpt']}</p>
              <div class="story-card__meta">
                <span class="badge">{e(st['patent'])}</span>
                <span class="dot" aria-hidden="true"></span>
                <span>{st['minutes']}분</span>
                <span class="meta-date"><span class="dot" aria-hidden="true"></span><time class="num" datetime="{d}">{kdate(d)}</time></span>
              </div>
            </div>
            <div class="story-card__thumb" aria-hidden="true">
{thumb}
              <span class="plate__tag">{e(f['tag'])}</span>
              <span class="story-card__figcap">{f['cardcap']}</span>
            </div>
          </a>
        </article>"""


NAVER_VERIFICATION = '<meta name="naver-site-verification" content="3dda8648f768c88a477e0ca9cb12a982b6ed4b07">'


def ensure_naver_verification(idx):
    """Keep the Naver Search Advisor site-verification tag in index.html's <head>.

    The daily build rewrites index.html in place; this guard restores the tag if the
    page ever arrives without it (regenerated or replaced), so verification survives.
    """
    if "naver-site-verification" in idx:
        return idx
    anchor = '<meta name="robots" content="index, follow">'
    if anchor in idx:
        return idx.replace(anchor, anchor + "\n" + NAVER_VERIFICATION, 1)
    if "<head>" in idx:
        return idx.replace("<head>", "<head>\n" + NAVER_VERIFICATION, 1)
    return idx


def en_date(iso):
    """2026-11-01 -> 1 Nov 2026"""
    y, m, d = iso.split("-")
    return f"{int(d)} {['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(m)-1]} {y}"


def en_og_image(st):
    f = st.get("fig") or {}
    if f.get("img"):
        return (f"{SITE}/assets/patents/{f['img']}", f.get("w"), f.get("h"))
    return (FALLBACK_OG, 1200, 630)


def en_head(st, ko_url):
    """Head for one English story: canonical, alternates back to Korean, OG, JSON-LD."""
    url = en_url(st["id"])
    canon = SITE + url
    ko_canon = SITE + ko_url
    d = st.get("date", TODAY)
    ld = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": st["title"], "description": st["desc"], "inLanguage": "en",
        "datePublished": d,
        "author": {"@type": "Person", "name": EN_AUTHOR, "description": EN_AUTHOR_ROLE,
                   "url": f"{SITE}/en/about#author"},
        "publisher": {"@type": "Organization", "name": "꼬꼬무 · Patent stories, retold",
                      "url": SITE + "/en/"},
        "mainEntityOfPage": canon,
        "about": {"@type": "Patent", "name": st["ptitle"], "identifier": st.get("patent", "")},
        "translationOfWork": {"@type": "Article", "url": ko_canon, "inLanguage": "ko"},
    }
    ogimg, ow, oh = en_og_image(st)
    return f"""<title>{e(st['label'])}. {e(st['title'])} — 꼬꼬무 · Patent stories</title>
<meta name="description" content="{e(st['desc'])}">
<meta name="theme-color" content="#faf9f6">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{canon}">
{hreflang_block(ko_canon, canon, ko_canon)}
<meta property="og:type" content="article">
<meta property="og:site_name" content="꼬꼬무 · Patent stories, retold">
<meta property="og:title" content="{e(st['title'])}">
<meta property="og:description" content="{e(st['ogdesc'])}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="ko_KR">
<meta property="article:published_time" content="{d}T19:00:00+09:00">
<meta property="article:section" content="{e(st['cat'])}">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:image" content="{ogimg}">
<meta property="og:image:width" content="{ow}">
<meta property="og:image:height" content="{oh}">
<meta property="og:image:alt" content="{e(st['title'])} — 꼬꼬무">
<meta name="twitter:image" content="{ogimg}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23141413'/%3E%3Ccircle cx='30' cy='29' r='13' fill='none' stroke='%23FAF9F6' stroke-width='3'/%3E%3Ccircle cx='45' cy='44' r='4.5' fill='%23B0492D'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Source+Serif+4:ital,opsz,wght@0,8..60,300..700;1,8..60,300..700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css">
<link rel="stylesheet" href="/assets/en.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>"""


def en_home_head(live, total_ko):
    canon = SITE + "/en/"
    ld = {
        "@context": "https://schema.org", "@type": "CollectionPage", "name": "꼬꼬무 · English edition",
        "url": canon, "inLanguage": "en",
        "description": "Selected patent stories in English from the Korean archive of 꼬꼬무.",
    }
    return f"""<title>꼬꼬무 · Patent stories, retold — English edition</title>
<meta name="description" content="Selected stories from a Korean editorial magazine about patents: the cup sleeve Starbucks designed around, the LEGO brick, slide to unlock, Amazon's one-click, Netflix's adaptive streaming.">
<meta name="theme-color" content="#faf9f6">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{canon}">
{hreflang_block(SITE + '/', canon, SITE + '/')}
<meta property="og:type" content="website">
<meta property="og:site_name" content="꼬꼬무 · Patent stories, retold">
<meta property="og:title" content="꼬꼬무 · Patent stories, retold — English edition">
<meta property="og:description" content="The small patent under the thing you use every day. {len(live)} selected stories from a Korean patent-story magazine.">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:image" content="{FALLBACK_OG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:image" content="{FALLBACK_OG}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23141413'/%3E%3Ccircle cx='30' cy='29' r='13' fill='none' stroke='%23FAF9F6' stroke-width='3'/%3E%3Ccircle cx='45' cy='44' r='4.5' fill='%23B0492D'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Source+Serif+4:ital,opsz,wght@0,8..60,300..700;1,8..60,300..700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css">
<link rel="stylesheet" href="/assets/en.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>"""


def en_about_head():
    canon = SITE + "/en/about"
    return f"""<title>About — 꼬꼬무 · Patent stories, retold</title>
<meta name="description" content="꼬꼬무 is a Korean editorial magazine about patents. Its English edition carries selected stories, each with a note from the patent desk by Rarasister, ten years in patent practice.">
<meta name="theme-color" content="#faf9f6">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{canon}">
{hreflang_block(SITE + '/about', canon, SITE + '/about')}
<meta property="og:type" content="website">
<meta property="og:site_name" content="꼬꼬무 · Patent stories, retold">
<meta property="og:title" content="About — 꼬꼬무 · Patent stories, retold">
<meta property="og:description" content="We write the small invention that made a brand.">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="en_US">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23141413'/%3E%3Ccircle cx='30' cy='29' r='13' fill='none' stroke='%23FAF9F6' stroke-width='3'/%3E%3Ccircle cx='45' cy='44' r='4.5' fill='%23B0492D'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Source+Serif+4:ital,opsz,wght@0,8..60,300..700;1,8..60,300..700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css">
<link rel="stylesheet" href="/assets/en.css">"""


def en_article_head(st):
    d = st.get("date", TODAY)
    return f"""      <header class="article-head">
        <div class="article-head__meta">
          <span class="kicker kicker--plain">{e(st['cat'])}</span>
          <span class="dot" aria-hidden="true"></span>
          <span class="badge">{e(st.get('patent', ''))}</span>
          <span class="dot" aria-hidden="true"></span>
          <span>{st['minutes']} min read</span>
          <span class="meta-date"><span class="dot" aria-hidden="true"></span><time datetime="{d}">{en_date(d)}</time></span>
        </div>
        <h1 class="article-title">{st['title']}</h1>
        <p class="article-deck">{st['deck']}</p>
        <div class="article-byline">
          <strong>{EN_AUTHOR}</strong>
          <span aria-hidden="true">·</span>
          <span>{EN_AUTHOR_ROLE}</span>
          <span aria-hidden="true">·</span>
          <span>Sources checked — {e(st['byline_src'])}</span>
        </div>
      </header>"""


def en_figure(st):
    f = st["fig"]
    w, h = f["w"], f["h"]
    style = f' style="max-width:{f["maxw"]}px"' if f.get("maxw") else ""
    inner = (f'          <img class="plate__img" src="/assets/patents/{f["img"]}" alt="{e(f["alt"])}" '
             f'width="{w}" height="{h}"{style} decoding="async">')
    return f"""      <figure class="article-figure plate plate--real">
        <div class="plate__frame">
          <span class="plate__tag">{e(f['tag'])}</span>
          <span class="plate__tag plate__tag--left">{e(f['left'])}</span>
{inner}
          <span class="plate__corner plate__corner--tl" aria-hidden="true"></span>
          <span class="plate__corner plate__corner--tr" aria-hidden="true"></span>
          <span class="plate__corner plate__corner--bl" aria-hidden="true"></span>
          <span class="plate__corner plate__corner--br" aria-hidden="true"></span>
        </div>
        <figcaption>
          <span>{f['cap']}</span>
          <span>{f.get('src', 'Original drawing · Google Patents')}</span>
        </figcaption>
      </figure>"""


def en_timeline(tl):
    items = []
    for it in tl["items"]:
        cls = " timeline__item--key" if it.get("key") else ""
        items.append(f"""              <li class="timeline__item{cls}">
                <div class="timeline__year">{it['year']}<small>{it['tag']}</small></div>
                <div class="timeline__dot" aria-hidden="true"><i></i></div>
                <div class="timeline__body">
                  <h4>{it['h']}</h4>
                  <p>{it['p']}</p>
                </div>
              </li>""")
    return f"""
          <div class="timeline">
            <div class="timeline__head">
              <h3 class="timeline__title">{tl['title']}</h3>
              <span class="timeline__sub">{tl['sub']}</span>
            </div>
            <ol class="timeline__items">
{chr(10).join(items)}
            </ol>
          </div>"""


def en_quiz(q):
    opts = []
    for i, o in enumerate(q["opts"]):
        key = "ABCD"[i]
        correct = "true" if i == q["correct"] else "false"
        opts.append(f"""                <button class="guess__opt" type="button" data-correct="{correct}">
                  <span class="guess__opt-key" aria-hidden="true">{key}</span>
                  <span>{o}</span>
                </button>""")
    return f"""
          <aside class="guess" aria-labelledby="guessQ">
            <div class="guess__inner">
              <p class="guess__label"><span>Take a guess first</span><span>Spoiler</span></p>
              <h3 class="guess__q" id="guessQ">{q['q']}</h3>
              <div class="guess__options" data-guess>
{chr(10).join(opts)}
              </div>
              <div class="guess__result" id="guessResult" aria-live="polite">
                <div>
                  <div class="guess__answer">
                    <p class="guess__status" data-guess-state="right"><svg aria-hidden="true"><use href="#i-check"/></svg><span data-guess-status>Correct</span></p>
                    <p data-guess-text>{q['answer']}</p>
                  </div>
                </div>
              </div>
            </div>
          </aside>"""


def en_tipbox(t):
    paras = "".join(f"\n            <p>{p}</p>" for p in t["paras"])
    return f"""
          <aside class="tipbox">
            <p class="tipbox__label"><svg aria-hidden="true"><use href="#i-book"/></svg>{t.get('label', 'Plain terms')}</p>
            <h3>{t['h']}</h3>{paras}
          </aside>"""


def en_desknote(note):
    paras = "".join(f"\n            <p>{p}</p>" for p in note["paras"])
    return f"""
          <aside class="tipbox desknote">
            <p class="tipbox__label"><svg aria-hidden="true"><use href="#i-desk"/></svg>From the patent desk · {EN_AUTHOR}</p>
            <h3>{note['h']}</h3>{paras}
          </aside>"""


def en_prose(st):
    out = [f'        <p class="lede">{st["lede"]}</p>']
    for act in st["acts"]:
        out.append(f"""
        <section class="act">
          <div class="act__label"><span class="act__no">Act {act['no']}</span><span class="act__rule" aria-hidden="true"></span></div>
          <h2 class="act__title">{act['title']}</h2>""")
        for p in act["paras"]:
            out.append(f"          <p>{p}</p>")
        if act.get("timeline"):
            out.append(en_timeline(act["timeline"]))
        if act.get("tip"):
            out.append(en_tipbox(act["tip"]))
        if act.get("quiz"):
            out.append(en_quiz(act["quiz"]))
        out.append("        </section>")
        note = st.get("note")
        if note and note.get("after") == act["no"]:
            out.append(en_desknote(note))
    quote = st.get("quote")
    if quote:
        out.append(f"""
        <blockquote class="pullquote">
          <p>{quote[0]}</p>
          <cite>{quote[1]}</cite>
        </blockquote>""")
    return '      <div class="prose" id="articleBody">\n' + "\n".join(out) + "\n\n"


def en_author():
    return f"""        <section class="author-card" aria-labelledby="authorTitle">
          <p class="author-card__label" id="authorTitle">Written by</p>
          <p class="author-card__name">{EN_AUTHOR}<span>{EN_AUTHOR_ROLE}</span></p>
          <p class="author-card__text">{EN_AUTHOR_BIO} <a href="/en/about#author">About the author</a></p>
        </section>"""


def en_sources(st):
    lis = []
    for s in st["sources"]:
        if s[1]:
            lis.append(f'            <li><a href="{s[1]}" target="_blank" rel="noopener">{s[0]}</a> — {s[2]}</li>')
        else:
            lis.append(f'            <li>{linkify_patents(s[0])} — {linkify_patents(s[2])}</li>')
    return f"""        <section class="sources" aria-labelledby="sourcesTitle">
          <h2 id="sourcesTitle">Sources</h2>
          <ul>
{chr(10).join(lis)}
          </ul>
        </section>"""


def en_tail(st, nxt):
    nf = nxt["fig"]
    if nf.get("img"):
        thumb = (f'<img src="/assets/patents/{nf["img"]}" alt="" width="{nf["w"]}" '
                 f'height="{nf["h"]}" loading="lazy" decoding="async">')
    else:
        thumb = ''
    return f"""        <div class="tail">
          <p class="tail__label">Tail question</p>
          <h2 class="tail__q">{st['tail'][0]}</h2>
          <p class="tail__text">{st['tail'][1]}</p>

          <a class="next-card" href="{en_url(nxt['id'])}">
            <div>
              <p class="next-card__eyebrow">Next story · {nxt['label']}</p>
              <p class="next-card__title">{nxt['short']}</p>
              <p class="next-card__meta"><span class="badge">{e(nxt.get('patent', ''))}</span><span>{nxt['minutes']} min</span></p>
            </div>
            <div class="next-card__thumb" aria-hidden="true">{thumb}</div>
          </a>

          <div class="share-row">
            <span class="share-row__label">Share</span>
            <button class="share-btn" type="button" data-share="share">
              <svg aria-hidden="true"><use href="#i-share"/></svg>Share this story
            </button>
            <button class="share-btn" type="button" data-share="copy">
              <svg aria-hidden="true"><use href="#i-link"/></svg>Copy link
            </button>
          </div>
        </div>"""


def en_related(st, others):
    items = []
    for o in others:
        items.append(f"""          <a class="related__item" href="{en_url(o['id'])}">
            <p class="related__cat">{o['cat']} · {o['label']}</p>
            <h3 class="related__title">{o['short']}</h3>
            <p class="related__meta">{e(o.get('patent', ''))} · {o['minutes']} min</p>
          </a>""")
    return f"""      <section class="related" aria-labelledby="relatedTitle">
        <div class="section-head">
          <h2 class="section-head__title" id="relatedTitle">Stories that pull another behind them</h2>
          <p class="section-head__sub">English edition · selected</p>
        </div>
        <div class="related__grid">
{chr(10).join(items)}
        </div>
      </section>"""


def en_card(st):
    f = st["fig"]
    thumb = (f'          <img src="/assets/patents/{f["img"]}" alt="" width="{f["w"]}" '
             f'height="{f["h"]}" loading="lazy" decoding="async">') if f.get("img") else ""
    return f"""        <a class="en-card" href="{en_url(st['id'])}">
          <span class="en-card__thumb">{thumb}</span>
          <div class="en-card__body">
            <p class="en-card__eyebrow"><span>{st['label']}</span><span class="badge">{e(st.get('patent', ''))}</span><span>{st['minutes']} min</span></p>
            <h3 class="en-card__title">{st['title']}</h3>
            <p class="en-card__deck">{st['deck']}</p>
            <p class="en-card__meta">{st['ptitle']} · {e(st.get('inventor', ''))}</p>
          </div>
        </a>"""


def build_english(korean_stories):
    """Build /en/ from tools/en — only for stories already published in Korean.

    Runs on every build, so the daily publish job regenerates the English
    edition too and can never leave a stale or prematurely published page.
    """
    if not EN_STORIES:
        return []
    pub = {s["id"]: s for s in korean_stories}
    out_dir = os.path.join(ROOT, "en")
    story_dir = os.path.join(out_dir, "stories")
    os.makedirs(story_dir, exist_ok=True)

    live = [s for s in EN_STORIES if s["id"] in pub]
    for s in live:                       # patent number and Korean address come from data/*.py
        s["patent"] = pub[s["id"]]["patent"]
        s["ko_url"] = pub[s["id"]]["url"]
    for s in EN_STORIES:
        if s["id"] not in pub:
            p = os.path.join(story_dir, s["id"] + ".html")
            if os.path.exists(p):
                os.remove(p)
                print("held back English page:", s["id"])

    tpl = open(EN_TPL_PATH, encoding="utf-8").read()
    for i, s in enumerate(live):
        others = [live[(i + k) % len(live)] for k in (1, 2, 3)]
        others = [o for o in others if o["id"] != s["id"]][:3]
        nxt = live[(i + 1) % len(live)] if len(live) > 1 else s
        page = tpl
        page = page.replace("{{head}}", en_head(s, s["ko_url"]))
        page = page.replace("{{kr_url}}", s["ko_url"])
        page = page.replace("{{crumb}}", f'<span aria-current="page">{s["label"]} · {s["crumb"]}</span>')
        page = page.replace("{{article_head}}", en_article_head(s))
        page = page.replace("{{figure}}", en_figure(s))
        page = page.replace("{{prose}}", en_prose(s))
        page = page.replace("{{author}}", en_author())
        page = page.replace("{{sources}}", en_sources(s))
        page = page.replace("{{tail}}", en_tail(s, nxt))
        page = page.replace("{{related}}", en_related(s, others))
        page = page.replace("{{footer_current}}", f'<li><a href="{en_url(s["id"])}">{s["label"]} · {s["crumb"]}</a></li>')
        open(os.path.join(story_dir, s["id"] + ".html"), "w", encoding="utf-8").write(page)

    home = open(EN_HOME_PATH, encoding="utf-8").read()
    home = home.replace("{{head}}", en_home_head(live, len(korean_stories)))
    home = home.replace("{{cards}}", "\n".join(en_card(s) for s in live))
    home = home.replace("{{count}}", str(len(live)))
    home = home.replace("{{total}}", str(len(korean_stories)))
    open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(home)

    about = open(EN_ABOUT_PATH, encoding="utf-8").read().replace("{{head}}", en_about_head())
    open(os.path.join(out_dir, "about.html"), "w", encoding="utf-8").write(about)

    print("english edition:", len(live), "stories + home + about")
    return live


def main():
    global TODAY
    flags = [a for a in sys.argv[1:] if a.startswith("-")]
    files = [a for a in sys.argv[1:] if not a.startswith("-")]
    include_future = "--include-future" in flags or "--all" in flags
    for a in flags:
        if a.startswith("--today="):
            TODAY = a.split("=", 1)[1]

    paths = files or sorted(os.path.join(DATA, f) for f in os.listdir(DATA) if f.endswith(".py"))
    allst = []
    for f in paths:
        allst += load(f)
    seen = set()
    story_list = []
    for s in allst:
        if s["id"] in seen:
            continue                      # a story defined twice: first file wins
        seen.add(s["id"])
        s.setdefault("date", TODAY)
        s["href"] = "story.html" if s["id"] == "s1" else f"stories/{s['id']}.html"   # file on disk
        s["url"] = "/story" if s["id"] == "s1" else f"/stories/{s['id']}"           # address served
        story_list.append(s)

    def key(s):
        return (0 if s["cat"] == "brand" else 1, s["no"])

    story_list.sort(key=key)
    stories = [s for s in story_list if include_future or s["date"] <= TODAY]
    pub_ids = {s["id"] for s in stories}
    hidden = [s for s in story_list if s["id"] not in pub_ids]
    print(f"today(KST) {TODAY} · publish {len(stories)} of {len(story_list)} stories"
          + (" (future included)" if include_future else f" · holding {len(hidden)}"))

    os.makedirs(os.path.join(ROOT, "stories"), exist_ok=True)
    built = 0
    for i, s in enumerate(stories):
        if s["id"] == "s1":
            continue  # hand-built page stays
        others = [stories[(i + k) % len(stories)] for k in (1, 2, 3)]
        others = [o for o in others if o["id"] != s["id"]][:3]
        pos = story_list.index(s)
        nxt = story_list[(pos + 1) % len(story_list)]
        nxt_published = nxt["id"] in pub_ids
        page = TPL
        d = s.get("date", TODAY)
        page = page.replace("{{issue}}", MASTHEAD)
        page = page.replace("{{head}}", head(s, s["url"], None))
        page = page.replace("{{crumb}}", f'<span aria-current="page">{s["label"]} · {s["crumb"]}</span>')
        page = page.replace('<a href="/#stories">브랜드 비화</a>', f'<a href="/#stories">{s["catname"]}</a>')
        page = page.replace("{{article_head}}", article_head(s))
        page = page.replace("{{figure}}", figure(s))
        page = page.replace("{{prose}}", prose(s))
        page = page.replace("{{author}}", author_box())
        page = page.replace("{{sources}}", sources(s))
        page = page.replace("{{tail}}", tail(s, nxt, nxt_published))
        page = page.replace("{{related}}", related(s, others))
        page = page.replace("{{footer_current}}", f'<li><a href="{s["url"]}">{s["label"]} · {s["crumb"]}</a></li>')
        out = os.path.join(ROOT, "stories", s["id"] + ".html")
        open(out, "w", encoding="utf-8").write(page)
        built += 1
    print("built pages:", built)

    # a story that has not been published yet must not leave a page behind
    for s in hidden:
        p = os.path.join(ROOT, "stories", s["id"] + ".html")
        if os.path.exists(p):
            os.remove(p)
            print("held back page:", s["id"])

    # ---- index story list ----
    idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    start = idx.index('      <div class="story-list" id="storyList" aria-live="polite">')
    end = idx.index('      </div>\n    </div>\n  </section>', start)
    newlist = '      <div class="story-list" id="storyList" aria-live="polite">\n' + "\n\n".join(card(s) for s in stories) + \
              '\n\n        <p class="story-list__empty" id="storyEmpty" hidden>조건에 맞는 이야기가 아직 없습니다. <button type="button" class="link-quiet js-reset" style="margin-left:6px">전체 보기</button></p>\n'
    idx = idx[:start] + newlist + idx[end:]
    nb = sum(1 for s in stories if s["cat"] == "brand")
    nc = sum(1 for s in stories if s["cat"] == "curio")
    idx = re.sub(r'<button class="chip" type="button" data-filter="all"[^>]*>전체 <span class="chip__count">\d+</span>',
                 f'<button class="chip" type="button" data-filter="all" aria-pressed="true">전체 <span class="chip__count">{nb+nc:02d}</span>', idx)
    idx = re.sub(r'(data-filter="brand"[^>]*>브랜드 비화 <span class="chip__count">)\d+',
                 lambda m: m.group(1) + f"{nb:02d}", idx)
    idx = re.sub(r'(data-filter="curio"[^>]*>기발한 특허 <span class="chip__count">)\d+',
                 lambda m: m.group(1) + f"{nc:02d}", idx)
    idx = idx.replace('S1 완결 샘플 · 나머지는 원고 준비 중', f'전 {nb+nc}편 · 5분 완결')
    idx = re.sub(r'전 \d+편 · 5분 완결', f'전 {nb+nc}편 · 5분 완결', idx)
    # hero strip: the running count and its two axes, always the published numbers
    idx = re.sub(r'(<dt>연재</dt>\s*<dd>)\d+(<small>)[^<]*(</small></dd>)',
                 lambda m: (m.group(1) + str(nb + nc) + m.group(2)
                            + f"편 · 비화 {nb} · 특허 {nc}" + m.group(3)), idx)
    # masthead keeps one honest label instead of a fixed issue date
    idx = re.sub(r'<p class="masthead__issue num">[^<]*</p>',
                 f'<p class="masthead__issue num">{MASTHEAD}</p>', idx)
    idx = ensure_naver_verification(idx)

    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(idx)
    print("index cards:", len(stories))

    # ---- search index (full text of every published story) ----
    build_search_index(stories)

    # ---- English edition (selected stories; built from tools/en every run) ----
    en_live = build_english(stories)
    en_ids = {s["id"] for s in en_live}

    # ---- sitemap ----
    def alts(ko_loc, en_loc):
        return (f'<xhtml:link rel="alternate" hreflang="ko" href="{ko_loc}"/>'
                f'<xhtml:link rel="alternate" hreflang="en" href="{en_loc}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{ko_loc}"/>')

    urls = [f'<url><loc>{SITE}/</loc><lastmod>{TODAY}</lastmod><changefreq>daily</changefreq><priority>1.0</priority></url>']
    for s in stories:
        loc = SITE + s["url"]
        link = alts(loc, SITE + en_url(s["id"])) if s["id"] in en_ids else ""
        urls.append(f'<url><loc>{loc}</loc><lastmod>{s.get("date", TODAY)}</lastmod>'
                    f'<changefreq>monthly</changefreq><priority>0.9</priority>{link}</url>')
    for p in ("about", "contact", "privacy", "terms"):
        link = alts(SITE + "/about", SITE + "/en/about") if p == "about" else ""
        urls.append(f'<url><loc>{SITE}/{p}</loc><lastmod>{TODAY}</lastmod><changefreq>yearly</changefreq><priority>0.4</priority>{link}</url>')
    # English edition
    urls.append(f'<url><loc>{SITE}/en/</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>0.8</priority>'
                f'{alts(SITE + "/", SITE + "/en/")}</url>')
    for s in en_live:
        loc = SITE + en_url(s["id"])
        ko = SITE + s["ko_url"]
        urls.append(f'<url><loc>{loc}</loc><lastmod>{s.get("date", TODAY)}</lastmod>'
                    f'<changefreq>monthly</changefreq><priority>0.8</priority>{alts(ko, loc)}</url>')
    urls.append(f'<url><loc>{SITE}/en/about</loc><lastmod>{TODAY}</lastmod><changefreq>yearly</changefreq><priority>0.4</priority>'
                f'{alts(SITE + "/about", SITE + "/en/about")}</url>')
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n  ' + "\n  ".join(urls) + "\n</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    print("sitemap urls:", len(urls))


if __name__ == "__main__":
    main()
