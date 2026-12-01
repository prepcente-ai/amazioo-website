(function () {
  "use strict";
  var WA_NUMBER = "923026170166";
  var services = window.AMAZIOO_SERVICES || [];
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Icons ---------- */
  var P = {
    amazon: '<path d="M4 15c4.5 3 11.5 3 16 0"/><path d="M17 13l3 2-1 3.5"/><path d="M7 4h10v7H7z"/>',
    shield: '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    store: '<path d="M4 9l1.5-5h13L20 9"/><path d="M4 9h16v2a3 3 0 0 1-5.3 2 3 3 0 0 1-5.4 0A3 3 0 0 1 4 11z"/><path d="M5 13v7h14v-7"/>',
    badge: '<circle cx="12" cy="9" r="5"/><path d="M9 13.5L8 21l4-2 4 2-1-7.5"/>',
    megaphone: '<path d="M4 10v4h3l8 4V6L7 10z"/><path d="M18 9a4 4 0 0 1 0 6"/>',
    pen: '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
    building: '<path d="M4 21V5l8-2v18"/><path d="M12 9h8v12"/><path d="M7 8h2M7 12h2M7 16h2M15 13h2M15 17h2"/>',
    receipt: '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
    truck: '<path d="M3 6h11v10H3z"/><path d="M14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
    pin: '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    phone: '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'
  };
  function icon(name) {
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (P[name] || P.store) + "</svg>";
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  /* ---------- Render services, dropdown, footer ---------- */
  var grid = document.getElementById("svcGrid");
  var select = document.getElementById("qservice");
  var foot = document.getElementById("footSvc");
  if (grid) {
    grid.innerHTML = services.map(function (s) {
      return '<article class="svc reveal' + (s.featured ? " svc--featured" : "") + '" id="svc-' + s.id + '">' +
        '<div class="svc__top"><span class="svc__icon">' + icon(s.icon) + '</span><span class="svc__num">' + esc(s.num) + "</span></div>" +
        '<span class="svc__tag">' + esc(s.tag) + "</span>" +
        "<h3>" + esc(s.title) + "</h3>" +
        '<p class="svc__desc">' + esc(s.desc) + "</p>" +
        '<ul class="svc__items">' + s.items.map(function (i) { return "<li>" + esc(i) + "</li>"; }).join("") + "</ul>" +
        '<div class="svc__cta"><span>Free consultation</span><a href="#quote" class="btn ' + (s.featured ? "btn--light" : "btn--dark") + ' svc__quote" data-service="' + s.id + '">Get quote</a></div>' +
        "</article>";
    }).join("");
  }
  if (select) {
    select.innerHTML = '<option value="">Choose a service</option>' +
      services.map(function (s) { return '<option value="' + s.id + '">' + esc(s.title) + "</option>"; }).join("") +
      '<option value="other">Something else</option>';
  }
  if (foot) {
    foot.innerHTML = services.map(function (s) { return '<li><a href="#svc-' + s.id + '">' + esc(s.title) + "</a></li>"; }).join("");
  }

  /* Any "Get quote" button with data-service pre-selects that service */
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-service]");
    if (!b || !select) return;
    select.value = b.getAttribute("data-service");
    var form = document.getElementById("qform");
    setTimeout(function () {
      form.classList.remove("flash"); void form.offsetWidth; form.classList.add("flash");
      var first = form.querySelector('input[name="name"]');
      if (first && !first.value) first.focus({ preventScroll: true });
    }, 650);
  });

  /* ---------- Quote form → WhatsApp ---------- */
  var form = document.getElementById("qform");
  var err = document.getElementById("qerr");
  if (form) {
    form.addEventListener("input", function () { err.textContent = ""; });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var name = (d.get("name") || "").trim(), phone = (d.get("phone") || "").trim();
      if (!name) { err.textContent = "Please enter your name."; return; }
      if (!phone) { err.textContent = "Please enter your phone or WhatsApp number."; return; }
      var svc = services.find(function (s) { return s.id === d.get("service"); });
      var lines = [
        "Hi Amazioo, I'd like a quote.",
        "Name: " + name,
        "Phone: " + phone,
        d.get("email") ? "Email: " + d.get("email") : "",
        "Service: " + (svc ? svc.title : (d.get("service") === "other" ? "Something else" : "Not sure yet")),
        d.get("message") ? "Message: " + d.get("message") : ""
      ].filter(Boolean).join("\n");
      window.open("https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(lines), "_blank", "noopener");
    });
  }

  /* ---------- Header + mobile menu ---------- */
  var nav = document.getElementById("nav");
  var burger = document.getElementById("burger");
  var mmenu = document.getElementById("mmenu");
  function setMenu(open) {
    burger.setAttribute("aria-expanded", open);
    mmenu.classList.toggle("is-open", open);
    mmenu.setAttribute("aria-hidden", !open);
    document.body.style.overflow = open ? "hidden" : "";
    nav.classList.toggle("is-solid", open || isLightZone());
  }
  burger.addEventListener("click", function () { setMenu(!mmenu.classList.contains("is-open")); });
  mmenu.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });

  var darkZones = Array.prototype.slice.call(document.querySelectorAll(".hero, .marquee, .expand, .bts, .quote, .footer"));
  function isLightZone() {
    var y = 40;
    for (var i = 0; i < darkZones.length; i++) {
      var r = darkZones[i].getBoundingClientRect();
      if (r.top <= y && r.bottom >= y) return false;
    }
    return true;
  }

  /* ---------- Scroll-driven sections ---------- */
  var expand = document.getElementById("expand");
  var bts = document.querySelector(".bts");
  function progress(el) {
    var r = el.getBoundingClientRect();
    var total = r.height - window.innerHeight;
    return Math.min(1, Math.max(0, -r.top / total));
  }
  var ticking = false;
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      if (!mmenu.classList.contains("is-open")) nav.classList.toggle("is-solid", isLightZone());
      if (expand) expand.style.setProperty("--p", progress(expand).toFixed(3));
      if (bts) {
        var t = Math.min(1, progress(bts) * 1.6);
        bts.style.setProperty("--t", (1 - Math.pow(1 - t, 3)).toFixed(3));
      }
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();

  /* ---------- Reveal + counters ---------- */
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      en.target.classList.add("in");
      io.unobserve(en.target);
      var c = en.target.querySelector("[data-count]");
      if (c) countUp(c);
    });
  }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
  document.querySelectorAll(".reveal").forEach(function (el, i) {
    el.style.transitionDelay = ((i % 4) * 0.08) + "s";
    io.observe(el);
  });
  function countUp(el) {
    var end = +el.getAttribute("data-count"), suf = el.getAttribute("data-suffix") || "", t0 = null;
    if (reduce) { el.textContent = end + suf; return; }
    function step(ts) {
      if (!t0) t0 = ts;
      var k = Math.min(1, (ts - t0) / 1400);
      el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))) + suf;
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  /* ---------- Calculator ---------- */
  var ids = ["price", "cost", "fees", "ads", "units"];
  var money = function (n) { return (n < 0 ? "-$" : "$") + Math.abs(Math.round(n)).toLocaleString(); };
  function calc() {
    var v = {};
    ids.forEach(function (id) { v[id] = +document.getElementById(id).value; });
    document.getElementById("o-price").textContent = "$" + v.price;
    document.getElementById("o-cost").textContent = "$" + v.cost;
    document.getElementById("o-fees").textContent = v.fees + "%";
    document.getElementById("o-ads").textContent = v.ads + "%";
    document.getElementById("o-units").textContent = v.units.toLocaleString();
    var unit = v.price - v.cost - v.price * (v.fees + v.ads) / 100;
    var rev = v.price * v.units;
    document.getElementById("r-unit").textContent = (unit < 0 ? "-$" : "$") + Math.abs(unit).toFixed(2);
    document.getElementById("r-rev").textContent = money(rev);
    document.getElementById("r-profit").textContent = money(unit * v.units);
    document.getElementById("r-margin").textContent = Math.round(unit / v.price * 100) + "%";
  }
  ids.forEach(function (id) { var el = document.getElementById(id); if (el) el.addEventListener("input", calc); });
  if (document.getElementById("price")) calc();

  /* ---------- Hero network background ---------- */
  var cv = document.getElementById("net");
  if (cv) {
    var x = cv.getContext("2d"), W, H, DPR = Math.min(window.devicePixelRatio || 1, 2);
    var tags = ["Amazon", "Walmart", "eBay", "Etsy", "Shopify", "TikTok Shop", "LLC", "VAT", "3PL", "PPC"];
    var pts = [], mouse = { x: -9999, y: -9999 }, visible = true;
    function fit() {
      W = cv.clientWidth; H = cv.clientHeight;
      cv.width = W * DPR; cv.height = H * DPR; x.setTransform(DPR, 0, 0, DPR, 0, 0);
      var n = Math.round(Math.min(90, Math.max(36, W * H / 16000)));
      pts = [];
      for (var i = 0; i < n; i++) {
        pts.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .35, vy: (Math.random() - .5) * .35,
          t: i < tags.length && W > 640 ? tags[i] : null, sq: i >= tags.length && i % 7 === 0 });
      }
    }
    fit(); window.addEventListener("resize", fit);
    var hero = document.querySelector(".hero");
    hero.addEventListener("mousemove", function (e) { var r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
    hero.addEventListener("mouseleave", function () { mouse.x = mouse.y = -9999; });
    new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) requestAnimationFrame(draw); }).observe(cv);
    function orb(cx, cy, r, c) {
      var g = x.createRadialGradient(cx, cy, 0, cx, cy, r);
      g.addColorStop(0, c); g.addColorStop(1, "rgba(0,0,0,0)");
      x.fillStyle = g; x.fillRect(0, 0, W, H);
    }
    var LINK = 120, PULL = 160;
    function draw(ts) {
      if (!visible) return;
      var t = (ts || 0) / 1000;
      x.fillStyle = "#07070f"; x.fillRect(0, 0, W, H);
      x.globalCompositeOperation = "lighter";
      orb(W * .28 + Math.sin(t * .4) * 70, H * .45 + Math.cos(t * .3) * 50, Math.max(W, H) * .38, "rgba(46,111,192,.42)");
      orb(W * .74 + Math.cos(t * .35) * 70, H * .55 + Math.sin(t * .45) * 50, Math.max(W, H) * .34, "rgba(91,184,232,.30)");
      orb(W * .5 + Math.sin(t * .25) * 90, H * .18, Math.max(W, H) * .24, "rgba(61,79,196,.32)");
      x.globalCompositeOperation = "source-over";
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i];
        if (!reduce) { p.x += p.vx; p.y += p.vy; }
        if (p.x < 0 || p.x > W) p.vx *= -1;
        if (p.y < 0 || p.y > H) p.vy *= -1;
        var dm = Math.hypot(mouse.x - p.x, mouse.y - p.y);
        if (dm < PULL) { p.x += (mouse.x - p.x) * .012; p.y += (mouse.y - p.y) * .012; }
      }
      x.lineWidth = .7;
      for (i = 0; i < pts.length; i++) for (var j = i + 1; j < pts.length; j++) {
        var d = Math.hypot(pts[i].x - pts[j].x, pts[i].y - pts[j].y);
        if (d < LINK) { x.strokeStyle = "rgba(133,190,240," + ((1 - d / LINK) * .32) + ")"; x.beginPath(); x.moveTo(pts[i].x, pts[i].y); x.lineTo(pts[j].x, pts[j].y); x.stroke(); }
      }
      x.font = "600 11px 'Plus Jakarta Sans', sans-serif"; x.textAlign = "center";
      for (i = 0; i < pts.length; i++) {
        p = pts[i];
        var dmm = Math.hypot(mouse.x - p.x, mouse.y - p.y);
        if (dmm < PULL) { x.strokeStyle = "rgba(255,255,255," + ((1 - dmm / PULL) * .45) + ")"; x.beginPath(); x.moveTo(p.x, p.y); x.lineTo(mouse.x, mouse.y); x.stroke(); }
        if (p.t) {
          var tw = x.measureText(p.t).width + 18;
          x.fillStyle = "rgba(255,255,255,.07)"; x.strokeStyle = "rgba(91,184,232,.45)";
          x.beginPath(); if (x.roundRect) x.roundRect(p.x - tw / 2, p.y - 11, tw, 22, 11); else x.rect(p.x - tw / 2, p.y - 11, tw, 22);
          x.fill(); x.stroke();
          x.fillStyle = "rgba(255,255,255,.88)"; x.fillText(p.t, p.x, p.y + 4);
        } else if (p.sq) {
          x.fillStyle = "rgba(91,184,232,.85)"; x.fillRect(p.x - 3.5, p.y - 3.5, 7, 7);
        } else {
          x.fillStyle = "rgba(190,220,250,.85)"; x.beginPath(); x.arc(p.x, p.y, 1.7, 0, 7); x.fill();
        }
      }
      if (!reduce) requestAnimationFrame(draw);
    }
    requestAnimationFrame(draw);
  }

  /* ---------- Small globe in "Why" card ---------- */
  var gc = document.getElementById("globe");
  if (gc) {
    var g = gc.getContext("2d"), gOn = false;
    var marks = [[31.6, 74.2, "PK"], [38.9, -94.7, "US"], [52.3, -1.9, "UK"], [25.2, 55.3, "UAE"], [51.2, 10.4, "DE"]];
    new IntersectionObserver(function (en) { gOn = en[0].isIntersecting; if (gOn) requestAnimationFrame(globe); }).observe(gc);
    function globe(ts) {
      if (!gOn) return;
      var t = (ts || 0) / 1000, w = 260, h = 160, R = 66, cx = w / 2, cy = h / 2, rot = t * 18;
      g.clearRect(0, 0, w, h);
      for (var la = -80; la <= 80; la += 10) for (var lo = 0; lo < 360; lo += 8) {
        var a = (lo + rot) * Math.PI / 180, b = la * Math.PI / 180, z = Math.cos(b) * Math.cos(a);
        if (z < 0) continue;
        g.fillStyle = "rgba(133,183,235," + (.15 + z * .6) + ")";
        g.fillRect(cx + R * Math.cos(b) * Math.sin(a), cy - R * Math.sin(b), 1.4, 1.4);
      }
      g.font = "600 9px 'JetBrains Mono', monospace"; g.textAlign = "center";
      marks.forEach(function (m) {
        var a = (m[1] + rot) * Math.PI / 180, b = m[0] * Math.PI / 180, z = Math.cos(b) * Math.cos(a);
        if (z < 0) return;
        var px = cx + R * Math.cos(b) * Math.sin(a), py = cy - R * Math.sin(b);
        g.fillStyle = "rgba(91,184,232,.25)"; g.beginPath(); g.arc(px, py, 7 + Math.sin(t * 3) * 2, 0, 7); g.fill();
        g.fillStyle = "#5BB8E8"; g.beginPath(); g.arc(px, py, 3, 0, 7); g.fill();
        g.fillStyle = "#fff"; g.fillText(m[2], px, py - 10);
      });
      if (!reduce) requestAnimationFrame(globe);
    }
  }

  var yr = document.getElementById("yr");
  if (yr) yr.textContent = new Date().getFullYear();
})();
