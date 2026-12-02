/* 꼬꼬무 · English edition — small interactions (menu, progress, quiz, share) */
(function () {
  "use strict";

  var doc = document;

  var toastEl = doc.getElementById("toast");
  var toastTimer = null;

  function toast(message) {
    if (!toastEl) return;
    toastEl.textContent = message;
    toastEl.classList.add("is-visible");
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () {
      toastEl.classList.remove("is-visible");
    }, 2400);
  }

  /* sticky header shadow */
  var header = doc.getElementById("siteHeader");
  if (header) {
    var onScrollHeader = function () {
      header.classList.toggle("is-stuck", window.scrollY > 6);
    };
    onScrollHeader();
    window.addEventListener("scroll", onScrollHeader, { passive: true });
  }

  /* mobile menu */
  var headerMain = doc.querySelector(".header-main");
  if (headerMain) {
    var menuBtn = doc.createElement("button");
    menuBtn.type = "button";
    menuBtn.className = "icon-btn js-menu-toggle";
    menuBtn.setAttribute("aria-label", "Open menu");
    menuBtn.setAttribute("aria-expanded", "false");
    menuBtn.setAttribute("aria-controls", "mobileMenu");
    menuBtn.innerHTML = '<span class="menu-bars" aria-hidden="true"><i></i><i></i><i></i></span>';
    (headerMain.querySelector(".header-tools") || headerMain).appendChild(menuBtn);

    var panel = doc.createElement("nav");
    panel.className = "mobile-menu";
    panel.id = "mobileMenu";
    panel.setAttribute("aria-label", "Mobile menu");
    panel.hidden = true;
    panel.innerHTML =
      '<a href="/en/">Stories</a>' +
      '<a href="/en/about">About</a>' +
      '<a href="/en/#library">Library</a>' +
      '<a href="/">한국어판 (Korean)</a>';
    headerMain.parentNode.insertBefore(panel, headerMain.nextSibling);

    var setMenu = function (open) {
      panel.hidden = !open;
      menuBtn.setAttribute("aria-expanded", String(open));
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    };

    menuBtn.addEventListener("click", function () { setMenu(panel.hidden); });
    panel.addEventListener("click", function (event) {
      if (event.target.closest("a")) setMenu(false);
    });
    doc.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && !panel.hidden) setMenu(false);
    });
  }

  /* reading progress */
  var bar = doc.getElementById("progressBar");
  if (bar) {
    var onScrollProgress = function () {
      var el = doc.documentElement;
      var max = el.scrollHeight - el.clientHeight;
      var ratio = max > 0 ? el.scrollTop / max : 0;
      bar.style.width = (Math.min(1, Math.max(0, ratio)) * 100).toFixed(2) + "%";
    };
    onScrollProgress();
    window.addEventListener("scroll", onScrollProgress, { passive: true });
    window.addEventListener("resize", onScrollProgress);
  }

  /* guess card */
  var guess = doc.querySelector("[data-guess]");
  if (guess) {
    var result = doc.getElementById("guessResult");
    var statusEl = doc.querySelector("[data-guess-status]");
    var statusBox = doc.querySelector("[data-guess-state]");
    var rightOpt = guess.querySelector('.guess__opt[data-correct="true"]');
    var rightKey = rightOpt
      ? (rightOpt.querySelector(".guess__opt-key") || {}).textContent || ""
      : "";

    guess.addEventListener("click", function (event) {
      var btn = event.target.closest(".guess__opt");
      if (!btn) return;
      var isRight = btn.getAttribute("data-correct") === "true";

      [].slice.call(guess.querySelectorAll(".guess__opt")).forEach(function (option) {
        if (option.getAttribute("data-correct") === "true") {
          option.setAttribute("data-state", "right");
        } else if (option === btn) {
          option.setAttribute("data-state", "wrong");
        }
      });

      if (statusEl) {
        statusEl.textContent = isRight
          ? "Correct"
          : "Not quite — the answer is " + (rightKey.trim() || "?");
      }
      if (statusBox) {
        statusBox.setAttribute("data-guess-state", isRight ? "right" : "wrong");
      }
      if (result) result.classList.add("is-open");
    });
  }

  /* sharing */
  function pageUrl() {
    return window.location.href.split("#")[0];
  }

  function copyLink() {
    var url = pageUrl();
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(url).then(function () {
        toast("Link copied");
      }, fallbackCopy);
    } else {
      fallbackCopy();
    }
  }

  function fallbackCopy() {
    try {
      var input = doc.createElement("textarea");
      input.value = pageUrl();
      input.setAttribute("readonly", "");
      input.style.position = "fixed";
      input.style.opacity = "0";
      doc.body.appendChild(input);
      input.select();
      doc.execCommand("copy");
      doc.body.removeChild(input);
      toast("Link copied");
    } catch (error) {
      toast("Copy the address from your browser bar");
    }
  }

  function shareNative() {
    if (navigator.share) {
      navigator
        .share({ title: doc.title, text: "꼬꼬무 · Patent stories, retold", url: pageUrl() })
        .catch(function () {});
      return;
    }
    copyLink();
  }

  var shareButton = doc.querySelector('[data-share="share"]');
  if (shareButton) shareButton.addEventListener("click", shareNative);

  var copyButton = doc.querySelector('[data-share="copy"]');
  if (copyButton) copyButton.addEventListener("click", copyLink);
})();
