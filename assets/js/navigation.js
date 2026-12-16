/* navigation.js: sticky header, mobile menu, accessible Services drop-down. */
(function () {
  "use strict";
  function init() {
    var header = document.querySelector(".site-header");
    var toggle = document.querySelector(".nav-toggle");
    var nav = document.getElementById("main-nav");
    var mq = window.matchMedia("(max-width: 1023px)");

    function onScroll() { header.classList.toggle("is-scrolled", window.scrollY > 10); }
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });

    function setOpen(open) {
      toggle.setAttribute("aria-expanded", String(open));
      nav.classList.toggle("is-open", open);
      document.body.classList.toggle("nav-open", open);
    }
    toggle.addEventListener("click", function () { setOpen(toggle.getAttribute("aria-expanded") !== "true"); });

    document.querySelectorAll(".has-dropdown").forEach(function (li) {
      var btn = li.querySelector(".dd-toggle");
      btn.addEventListener("click", function (e) {
        e.stopPropagation();
        var open = btn.getAttribute("aria-expanded") !== "true";
        btn.setAttribute("aria-expanded", String(open));
        li.classList.toggle("is-open", open);
      });
      li.addEventListener("mouseenter", function () { if (!mq.matches) { li.classList.add("is-open"); btn.setAttribute("aria-expanded", "true"); } });
      li.addEventListener("mouseleave", function () { if (!mq.matches) { li.classList.remove("is-open"); btn.setAttribute("aria-expanded", "false"); } });
      li.addEventListener("focusout", function (e) {
        if (!mq.matches && !li.contains(e.relatedTarget)) { li.classList.remove("is-open"); btn.setAttribute("aria-expanded", "false"); }
      });
    });

    document.addEventListener("click", function (e) {
      if (!mq.matches) document.querySelectorAll(".has-dropdown.is-open").forEach(function (li) {
        if (!li.contains(e.target)) { li.classList.remove("is-open"); li.querySelector(".dd-toggle").setAttribute("aria-expanded", "false"); }
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      if (nav.classList.contains("is-open")) { setOpen(false); toggle.focus(); }
      document.querySelectorAll(".has-dropdown.is-open").forEach(function (li) {
        li.classList.remove("is-open"); li.querySelector(".dd-toggle").setAttribute("aria-expanded", "false");
      });
    });
    nav.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { if (mq.matches && a.getAttribute("href").indexOf("#") === -1) setOpen(false); });
    });
    mq.addEventListener ? mq.addEventListener("change", function () { setOpen(false); }) : null;
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
