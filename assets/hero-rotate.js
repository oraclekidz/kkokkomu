/* 표지 이야기 순환 — 접속할 때마다 다른 이야기를 골라 히어로 카드를 채운다.
   서버(build_site.py)가 그려 둔 완성된 히어로 HTML은 그대로 두고, 이 스크립트가
   #heroStories 목록에서 지난번과 다른 한 편을 골라 덮어쓴다. 그래서
   자바스크립트가 없거나 목록을 못 읽어도 표지 카드는 언제나 온전한 한 편으로 남는다.
   같은 탭에서 연달아 접속할 때 같은 이야기가 또 나오지 않도록 sessionStorage에
   마지막 id를 적어 둔다(sessionStorage를 막은 브라우저에서도 조용히 동작). */
(function () {
  "use strict";

  var KEY = "kkokkomu:hero:last";

  function pick(list, avoid) {
    var pool = list.filter(function (s) { return s && s.id && s.id !== avoid; });
    if (!pool.length) pool = list;
    return pool[Math.floor(Math.random() * pool.length)];
  }

  function paint() {
    var hero = document.querySelector('.hero[data-hero]');
    var data = document.getElementById("heroStories");
    if (!hero || !data) return;

    var list;
    try { list = JSON.parse(data.textContent || "[]"); } catch (err) { return; }
    if (!Array.isArray(list) || list.length < 2) return;

    var last = null;
    try { last = window.sessionStorage.getItem(KEY); } catch (err) { last = null; }
    if (!last) last = hero.getAttribute("data-id");   /* 서버가 그려 둔 편 */

    var s = pick(list, last);
    if (!s) return;

    function set(name, value) {
      if (value == null) return;
      var el = hero.querySelector('[data-hero-part="' + name + '"]');
      if (el) el.textContent = value;
    }

    set("no", s.no);
    set("kicker", s.kicker);
    set("title", s.title);
    set("deck", s.deck);
    set("patent", s.patent);
    set("minutes", "읽기 " + s.minutes + "분");
    set("date", s.kdate);
    set("tag", s.tag);
    set("cap", s.cap);

    var link = hero.querySelector('[data-hero-part="link"]');
    if (link && s.url) link.setAttribute("href", s.url);

    var img = hero.querySelector('[data-hero-part="img"]');
    if (img && s.img) {
      if (s.w) img.setAttribute("width", s.w);
      if (s.h) img.setAttribute("height", s.h);
      img.alt = s.alt || "";
      img.src = s.img;             /* 이전 그림은 새 그림이 준비될 때까지 그대로 남는다 */
    }

    /* app.js의 카테고리 필터·검색이 지금 화면의 표지와 같은지 맞춰 둔다 */
    hero.setAttribute("data-id", s.id);
    hero.setAttribute("data-cat", s.cat || "");
    hero.setAttribute("data-title", [s.short, s.patent, s.ptitle].join(" ").trim());

    try { window.sessionStorage.setItem(KEY, s.id); } catch (err) { /* 저장 못 해도 동작 */ }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", paint);
  } else {
    paint();
  }
})();
