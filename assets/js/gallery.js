/* gallery.js: category tabs and a keyboard/touch friendly lightbox. */
(function () {
  "use strict";
  function init() {
    document.querySelectorAll(".tabs").forEach(function (tabs) {
      var grid = tabs.nextElementSibling;
      var buttons = tabs.querySelectorAll("[data-filter]");
      function apply(cat) {
        buttons.forEach(function (b) {
          var on = b.getAttribute("data-filter") === cat;
          b.classList.toggle("is-active", on); b.setAttribute("aria-selected", String(on));
        });
        grid.querySelectorAll(".g-item").forEach(function (it) { it.hidden = it.getAttribute("data-cat") !== cat; });
      }
      buttons.forEach(function (b) { b.addEventListener("click", function () { apply(b.getAttribute("data-filter")); }); });
      if (buttons[0]) apply(buttons[0].getAttribute("data-filter"));
    });

    var lb = document.getElementById("lightbox");
    if (!lb) return;
    var img = lb.querySelector("img"), cap = lb.querySelector("figcaption"), list = [], idx = 0, lastFocus = null;
    function show(i) {
      idx = (i + list.length) % list.length;
      var a = list[idx];
      img.src = a.getAttribute("href");
      img.alt = a.getAttribute("data-caption") || "";
      cap.textContent = img.alt;
    }
    function open(a) {
      var grid = a.closest("[data-gallery]");
      list = Array.prototype.filter.call(grid.querySelectorAll(".g-item"), function (x) { return !x.hidden; });
      lastFocus = a;
      show(list.indexOf(a));
      lb.hidden = false;
      document.body.classList.add("lb-open");
      lb.querySelector(".lb-close").focus();
    }
    function close() { lb.hidden = true; document.body.classList.remove("lb-open"); img.src = ""; if (lastFocus) lastFocus.focus(); }
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest(".g-item");
      if (a) { e.preventDefault(); open(a); }
    });
    lb.querySelector(".lb-close").addEventListener("click", close);
    lb.querySelector(".lb-prev").addEventListener("click", function () { show(idx - 1); });
    lb.querySelector(".lb-next").addEventListener("click", function () { show(idx + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (lb.hidden) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "ArrowRight") show(idx + 1);
    });
    var x0 = null;
    lb.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 40) show(idx + (dx < 0 ? 1 : -1));
      x0 = null;
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
