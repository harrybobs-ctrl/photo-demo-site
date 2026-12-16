/* main.js: picks the customer (tenant), fills in their business details,
   SEO tags and schema, and runs small page behaviours. */
(function () {
  "use strict";
  var CFG = window.SITE_CONFIG || { tenants: {} };
  var PAGE = window.PAGE || {};
  var STORE_KEY = "demoTenant";

  /* ---------- 1. Resolve tenant ---------- */
  function resolveTenant() {
    var id = null, explicit = false;
    try {
      var qs = new URLSearchParams(location.search);
      id = qs.get("c") || qs.get("client") || qs.get("demo");
      if (id) { id = id.toLowerCase().trim(); explicit = true; }
    } catch (e) {}
    if (id && CFG.tenants[id]) {
      try { localStorage.setItem(STORE_KEY, id); } catch (e) {}
    } else if (id) {
      id = null; // unknown demo ID in the link: show the default tenant
    } else {
      try {
        var saved = localStorage.getItem(STORE_KEY);
        if (saved && CFG.tenants[saved]) { id = saved; explicit = true; } else { id = null; }
      } catch (e) { id = null; }
    }
    if (!id) { id = CFG.defaultTenant; explicit = false; }
    return { id: id, explicit: explicit, data: CFG.tenants[id] || {} };
  }
  var T = resolveTenant();
  var D = T.data;
  window.TENANT = T;

  var digits = function (s) { return String(s || "").replace(/[^\d]/g, ""); };
  var VALUES = {
    biz: D.businessName, city: D.city, state: D.state, photographer: D.photographerName,
    phone: D.phone, email: D.email, address: D.address, tagline: D.tagline,
    founded: D.foundedYear, reviews: D.reviews,
    years: D.stats && D.stats.years, rating: D.stats && D.stats.rating,
    families: D.stats && D.stats.families, shoots: D.stats && D.stats.shoots
  };
  function fill(tpl) {
    return String(tpl || "").replace(/\{(\w+)\}/g, function (m, k) { return VALUES[k] != null ? VALUES[k] : m; });
  }
  function waLink(msg) {
    var n = digits(D.whatsapp || D.phone);
    return "https://wa.me/" + n + (msg ? "?text=" + encodeURIComponent(msg) : "");
  }
  window.SITE = { fill: fill, waLink: waLink, tenant: T };

  /* ---------- 2. Bind text ---------- */
  function bindText(root) {
    root.querySelectorAll("[data-cfg]").forEach(function (el) {
      var v = VALUES[el.getAttribute("data-cfg")];
      if (v != null && v !== "") el.textContent = v;
    });
    var initials = String(D.businessName || "").split(/\s+/).filter(Boolean).slice(0, 2)
      .map(function (w) { return w.charAt(0).toUpperCase(); }).join("");
    root.querySelectorAll("[data-cfg-initials]").forEach(function (el) {
      if (D.logo) {
        el.innerHTML = "";
        var im = document.createElement("img");
        im.src = D.logo; im.alt = ""; el.appendChild(im); el.classList.add("has-logo");
      } else el.textContent = initials;
    });
    root.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
  }

  /* ---------- 3. Bind links ---------- */
  function bindLinks(root) {
    var map = {
      tel: "tel:" + String(D.phone || "").replace(/\s+/g, ""),
      mailto: "mailto:" + (D.email || ""),
      maps: D.googleMapsUrl || ("https://maps.google.com/?q=" + encodeURIComponent(D.address || "")),
      facebook: D.facebook, instagram: D.instagram, youtube: D.youtube, pinterest: D.pinterest
    };
    root.querySelectorAll("[data-link]").forEach(function (a) {
      var k = a.getAttribute("data-link");
      var href = k === "whatsapp" ? waLink(a.getAttribute("data-wa-msg") || ("Hi " + (D.businessName || "") + "! I'd like to book a photoshoot.")) : map[k];
      if (href) { a.href = href; a.hidden = false; }
      else if (["facebook", "instagram", "youtube", "pinterest"].indexOf(k) > -1) { a.hidden = true; a.remove(); }
    });
  }

  /* ---------- 4. Lists: hours, areas, map ---------- */
  function bindLists(root) {
    root.querySelectorAll("[data-hours]").forEach(function (dl) {
      dl.innerHTML = "";
      (D.hours || []).forEach(function (h) {
        var dt = document.createElement("dt"); dt.textContent = h[0];
        var dd = document.createElement("dd"); dd.textContent = h[1];
        dl.appendChild(dt); dl.appendChild(dd);
      });
    });
    root.querySelectorAll("[data-areas]").forEach(function (ul) {
      ul.innerHTML = "";
      (D.areasServed || []).forEach(function (a) {
        var li = document.createElement("li"); li.textContent = a; ul.appendChild(li);
      });
    });
    root.querySelectorAll("iframe[data-map]").forEach(function (f) {
      f.src = "https://maps.google.com/maps?q=" + encodeURIComponent(D.address || D.city || "") + "&z=15&output=embed";
    });
  }

  /* ---------- 5. Keep the tenant on internal links ---------- */
  function keepTenantOnLinks(root) {
    if (!T.explicit) return;
    root.querySelectorAll("a[href]").forEach(function (a) {
      var h = a.getAttribute("href");
      if (!h || /^(https?:|mailto:|tel:|#|javascript:)/i.test(h) || a.hasAttribute("data-link")) return;
      var hashIdx = h.indexOf("#");
      var hash = hashIdx > -1 ? h.slice(hashIdx) : "";
      var base = hashIdx > -1 ? h.slice(0, hashIdx) : h;
      if (/[?&]c=/.test(base)) return;
      a.setAttribute("href", base + (base.indexOf("?") > -1 ? "&" : "?") + "c=" + encodeURIComponent(T.id) + hash);
    });
  }

  /* ---------- 6. SEO: title, meta, canonical, OG, schema ---------- */
  function setMeta(sel, attr, val) {
    var el = document.querySelector(sel);
    if (el && val) el.setAttribute(attr, val);
  }
  function seo() {
    var base = (CFG.siteUrl || "").replace(/\/?$/, "/");
    if (PAGE.title) document.title = fill(PAGE.title);
    var desc = fill(PAGE.desc);
    var url = base + (PAGE.path || "");
    setMeta('meta[name="description"]', "content", desc);
    setMeta('link[rel="canonical"]', "href", url);
    setMeta('meta[property="og:title"]', "content", document.title);
    setMeta('meta[property="og:description"]', "content", desc);
    setMeta('meta[property="og:url"]', "content", url);
    setMeta('meta[property="og:site_name"]', "content", D.businessName);
    setMeta('meta[name="twitter:title"]', "content", document.title);
    setMeta('meta[name="twitter:description"]', "content", desc);
    if (D.shareImage) {
      setMeta('meta[property="og:image"]', "content", D.shareImage);
      setMeta('meta[name="twitter:image"]', "content", D.shareImage);
    }

    var sameAs = [D.facebook, D.instagram, D.youtube, D.pinterest].filter(Boolean);
    var graph = [{
      "@type": ["LocalBusiness", "ProfessionalService"],
      "@id": base + "#business",
      name: D.businessName, description: D.tagline, url: base,
      telephone: D.phone, email: D.email,
      image: "https://images.unsplash.com/photo-" + (PAGE.image || "") + "?auto=format&fit=crop&w=1200&q=80",
      founder: D.photographerName ? { "@type": "Person", name: D.photographerName } : undefined,
      address: { "@type": "PostalAddress", streetAddress: D.address, addressLocality: D.city, addressRegion: D.state, addressCountry: "IN" },
      areaServed: (D.areasServed || []).map(function (a) { return { "@type": "Place", name: a + ", " + D.city }; }),
      hasMap: D.googleMapsUrl, sameAs: sameAs, priceRange: "₹₹",
      aggregateRating: D.stats ? { "@type": "AggregateRating", ratingValue: D.stats.rating, bestRating: "5", reviewCount: digits(D.reviews) } : undefined
    }];
    if (PAGE.crumbs && PAGE.crumbs.length > 1) {
      graph.push({
        "@type": "BreadcrumbList",
        itemListElement: PAGE.crumbs.map(function (c, i) {
          return { "@type": "ListItem", position: i + 1, name: fill(c[0]), item: base + c[1] };
        })
      });
    }
    if (PAGE.type === "service" && PAGE.crumbs) {
      graph.push({ "@type": "Service", name: fill(PAGE.crumbs[PAGE.crumbs.length - 1][0]) + " in " + D.city, provider: { "@id": base + "#business" }, areaServed: D.city, url: url });
    }
    if (PAGE.faq && PAGE.faq.length && document.querySelector(".faq-item")) {
      graph.push({
        "@type": "FAQPage",
        mainEntity: PAGE.faq.map(function (f) {
          return { "@type": "Question", name: fill(f[0]), acceptedAnswer: { "@type": "Answer", text: fill(f[1]) } };
        })
      });
    }
    var s = document.createElement("script");
    s.type = "application/ld+json";
    s.textContent = JSON.stringify({ "@context": "https://schema.org", "@graph": graph });
    document.head.appendChild(s);
  }

  /* ---------- 7. Booking form → WhatsApp ---------- */
  function forms() {
    document.querySelectorAll("form[data-booking]").forEach(function (f) {
      f.addEventListener("submit", function (e) {
        e.preventDefault();
        var note = f.querySelector(".form-note");
        var bad = Array.prototype.filter.call(f.querySelectorAll("[required]"), function (i) { return !i.checkValidity(); });
        f.querySelectorAll(".field").forEach(function (x) { x.classList.remove("has-error"); });
        if (bad.length) {
          bad.forEach(function (i) { i.closest(".field").classList.add("has-error"); });
          note.textContent = "Please fill in the highlighted fields.";
          bad[0].focus();
          return;
        }
        var v = function (n) { return (f.elements[n] && f.elements[n].value || "").trim(); };
        var msg = "Hi " + D.businessName + "! New booking enquiry:\n" +
          "Name: " + v("name") + "\nPhone: " + v("phone") + "\nEmail: " + v("email") +
          (v("service") ? "\nService: " + v("service") : "") + (v("date") ? "\nPreferred date: " + v("date") : "") +
          "\nMessage: " + v("message");
        note.textContent = "Opening WhatsApp…";
        window.open(waLink(msg), "_blank", "noopener");
      });
    });
  }

  /* ---------- 8. Reveal on scroll + counters ---------- */
  function reveal() {
    var els = document.querySelectorAll(".reveal");
    if (!("IntersectionObserver" in window) || window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      els.forEach(function (e) { e.classList.add("is-visible"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("is-visible");
          en.target.querySelectorAll("[data-count]").forEach(countUp);
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    els.forEach(function (e) { io.observe(e); });
  }
  function countUp(el) {
    var txt = el.textContent, m = txt.match(/^([\d.,]+)(.*)$/);
    if (!m) return;
    var target = parseFloat(m[1].replace(/,/g, "")), dec = (m[1].split(".")[1] || "").length, suffix = m[2], t0 = null;
    function step(ts) {
      if (!t0) t0 = ts;
      var p = Math.min((ts - t0) / 1400, 1), e = 1 - Math.pow(1 - p, 3);
      el.textContent = (target * e).toFixed(dec) + suffix;
      if (p < 1) requestAnimationFrame(step); else el.textContent = txt;
    }
    requestAnimationFrame(step);
  }

  /* ---------- 9. Hero slideshow ---------- */
  function hero() {
    var slides = document.querySelectorAll(".hero-slide");
    if (slides.length < 2 || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var i = 0;
    setInterval(function () {
      slides[i].classList.remove("is-active");
      i = (i + 1) % slides.length;
      slides[i].classList.add("is-active");
    }, 5500);
  }

  function init() {
    bindText(document);
    bindLinks(document);
    bindLists(document);
    keepTenantOnLinks(document);
    seo();
    forms();
    reveal();
    hero();
    document.documentElement.classList.add("cfg-ready");
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
