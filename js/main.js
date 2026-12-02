(function () {
  "use strict";
  var WA_NUMBER = "13072076782";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var DPR = Math.min(window.devicePixelRatio || 1, 2);
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.min(b, Math.max(a, v)); };

  /* ---------- Header + mobile menu ---------- */
  var nav = $("#nav"), burger = $("#burger"), mmenu = $("#mmenu");
  var darkZones = $$(".hero, .phero, .marquee, .panel, .gallery, .quote, .footer");
  function overDark(y) {
    y = y == null ? 40 : y;
    for (var i = 0; i < darkZones.length; i++) {
      var r = darkZones[i].getBoundingClientRect();
      if (r.top <= y && r.bottom >= y) return true;
    }
    return false;
  }
  var aiBox = document.getElementById("ai");
  function setMenu(open) {
    burger.setAttribute("aria-expanded", open);
    mmenu.classList.toggle("is-open", open);
    mmenu.setAttribute("aria-hidden", !open);
    document.body.style.overflow = open ? "hidden" : "";
    nav.classList.toggle("is-solid", open || !overDark());
  }
  burger.addEventListener("click", function () { setMenu(!mmenu.classList.contains("is-open")); });
  mmenu.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });

  /* ---------- Statement: split words ---------- */
  var stmt = $("#stmt"), words = [];
  if (stmt) {
    var HL = /^(Amazon|marketplaces,|companies,|taxes|stock,|growing\.)$/;
    stmt.innerHTML = stmt.textContent.trim().split(/\s+/).map(function (w) {
      return '<span class="w' + (HL.test(w) ? " hl" : "") + '">' + w + "</span>";
    }).join(" ");
    words = $$(".w", stmt);
  }

  /* ---------- Scroll-driven effects ---------- */
  var statement = $("#statement"), gallery = $("#gallery");
  var stacks = $$(".stack__list");
  function progress(el) {
    var r = el.getBoundingClientRect(), total = r.height - window.innerHeight;
    return clamp(-r.top / total, 0, 1);
  }
  var ticking = false;
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      if (!mmenu.classList.contains("is-open")) nav.classList.toggle("is-solid", !overDark());
      if (aiBox) aiBox.classList.toggle("on-light", !overDark(window.innerHeight - 40));
      if (statement && words.length) {
        var on = Math.round(clamp(progress(statement) * 1.25, 0, 1) * words.length);
        for (var i = 0; i < words.length; i++) words[i].classList.toggle("on", reduce || i < on);
      }
      if (gallery) gallery.style.setProperty("--g", progress(gallery).toFixed(3));
      stacks.forEach(function (list) {
        var items = list.children;
        for (var i = 0; i < items.length - 1; i++) {
          var card = items[i].firstElementChild;
          var a = items[i].getBoundingClientRect(), b = items[i + 1].getBoundingClientRect();
          var cover = clamp((a.bottom - b.top) / a.height, 0, 1);
          card.style.transform = "scale(" + (1 - cover * 0.06).toFixed(3) + ")";
          card.style.filter = "brightness(" + (1 - cover * 0.08).toFixed(3) + ")";
        }
      });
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
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
  $$(".svc-grid").forEach(function (g) {
    $$(".svc", g).forEach(function (c, i) { c.classList.add(["from-left", "from-bottom", "from-right"][i % 3]); });
  });
  $$(".reveal").forEach(function (el, i) { el.style.transitionDelay = ((i % 3) * 0.08) + "s"; io.observe(el); });
  var counterIO = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      var el = en.target;
      if (en.isIntersecting) countUp(el);
      else { el._run = (el._run || 0) + 1; el.textContent = "0" + (el.getAttribute("data-suffix") || ""); }
    });
  }, { threshold: 0.4 });
  $$("[data-count]").forEach(function (el) { counterIO.observe(el); });
  function countUp(el) {
    if (el.classList.contains("ph")) return;
    var run = el._run = (el._run || 0) + 1;
    var end = +el.getAttribute("data-count"), suf = el.getAttribute("data-suffix") || "", t0 = null;
    if (reduce) { el.textContent = end + suf; return; }
    (function step(ts) {
      if (run !== el._run) return;
      if (!t0) t0 = ts;
      var k = Math.min(1, (ts - t0) / (end >= 1000 ? 2600 : 1800));
      var e = k === 1 ? 1 : 1 - Math.pow(2, -10 * k);
      el.textContent = Math.round(end * e).toLocaleString("en-US") + suf;
      if (k < 1) requestAnimationFrame(step);
    })(performance.now());
  }

  /* ---------- Quote forms → WhatsApp ---------- */
  var params = new URLSearchParams(location.search);
  $$(".qform").forEach(function (form) {
    var sel = form.querySelector("select[name=service]"), err = form.querySelector(".qform__err");
    var pre = params.get("service");
    if (pre && sel && sel.querySelector('option[value="' + pre.replace(/[^a-z0-9-]/gi, "") + '"]')) {
      sel.value = pre;
      setTimeout(function () { form.classList.add("flash"); }, 600);
    }
    form.addEventListener("input", function () { err.textContent = ""; });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var name = (d.get("name") || "").trim(), phone = (d.get("phone") || "").trim();
      if (!name) { err.textContent = "Please enter your name."; return; }
      if (!phone) { err.textContent = "Please enter your phone or WhatsApp number."; return; }
      var svcText = sel && sel.value ? sel.options[sel.selectedIndex].text : "Not sure yet";
      var msg = ["Hi Amazioo, I'd like a quote.", "Name: " + name, "Phone: " + phone,
        d.get("email") ? "Email: " + d.get("email") : "", "Service: " + svcText,
        d.get("investment") ? "Investment budget: " + d.get("investment") : "",
        d.get("consult") ? "Wants a consultation on how to invest: Yes" : "",
        d.get("message") ? "Message: " + d.get("message") : ""].filter(Boolean).join("\n");
      if (window.AMZ_LOG) {
        var tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (er) {}
        try { fetch(window.AMZ_LOG, { method: "POST", mode: "no-cors", keepalive: true, headers: { "Content-Type": "text/plain;charset=utf-8" },
          body: JSON.stringify({ type: "quote", session: "FORM", name: name, email: d.get("email") || "", phone: phone, topic: svcText,
            investment: d.get("investment") || "", consult: d.get("consult") ? "Yes" : "No", text: d.get("message") || "",
            page: location.pathname.replace(/^\//, "") || "index.html", tz: tz, lang: navigator.language || "",
            device: /Mobi|Android|iPhone/i.test(navigator.userAgent) ? "Mobile" : "Desktop" }) }); } catch (er) {}
      }
      window.open("https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(msg), "_blank", "noopener");
    });
  });

  /* ---------- Services page: highlight current category ---------- */
  var catLinks = $$(".catnav a");
  if (catLinks.length) {
    var cio = new IntersectionObserver(function (en) {
      en.forEach(function (x) {
        if (!x.isIntersecting) return;
        catLinks.forEach(function (a) {
          var on = a.getAttribute("href") === "#" + x.target.id;
          a.classList.toggle("on", on);
          if (on && a.scrollIntoView) a.parentNode.scrollTo({ left: a.offsetLeft - 20, behavior: "smooth" });
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    $$(".svc-cat").forEach(function (s) { cio.observe(s); });
  }

  /* ---------- Calculator ---------- */
  if ($("#price")) {
    var ids = ["price", "cost", "fees", "ads", "units"];
    var money = function (n) { return (n < 0 ? "-$" : "$") + Math.abs(Math.round(n)).toLocaleString(); };
    var calc = function () {
      var v = {};
      ids.forEach(function (id) { v[id] = +$("#" + id).value; });
      $("#o-price").textContent = "$" + v.price;
      $("#o-cost").textContent = "$" + v.cost;
      $("#o-fees").textContent = v.fees + "%";
      $("#o-ads").textContent = v.ads + "%";
      $("#o-units").textContent = v.units.toLocaleString();
      var unit = v.price - v.cost - v.price * (v.fees + v.ads) / 100;
      $("#r-unit").textContent = (unit < 0 ? "-$" : "$") + Math.abs(unit).toFixed(2);
      $("#r-rev").textContent = money(v.price * v.units);
      $("#r-profit").textContent = money(unit * v.units);
      $("#r-margin").textContent = Math.round(unit / v.price * 100) + "%";
    };
    ids.forEach(function (id) { $("#" + id).addEventListener("input", calc); });
    calc();
  }

  /* ---------- Network background (hero + page heroes) ---------- */
  $$(".net").forEach(function (cv) {
    var x = cv.getContext("2d"), W, H, pts = [], mouse = { x: -9999, y: -9999 }, visible = true;
    var tags = ["Amazon", "Private Label", "PPC", "Brand Registry", "Trademark", "Walmart", "Wholesale", "TikTok Shop", "Brand Approval", "LLC", "VAT", "3PL", "Shopify", "eBay", "Reinstatement", "Etsy"];
    function fit() {
      W = cv.clientWidth; H = cv.clientHeight;
      cv.width = W * DPR; cv.height = H * DPR; x.setTransform(DPR, 0, 0, DPR, 0, 0);
      var n = Math.round(clamp(W * H / 10500, 45, 150)), nt = W > 900 ? tags.length : W > 600 ? 9 : 6;
      pts = []; zoneCalc();
      for (var i = 0; i < n; i++) { var sx, sy, tries = 0; do { sx = Math.random() * W; sy = Math.random() * H; } while (inZone(sx, sy) && ++tries < 40);
        pts.push({ x: sx, y: sy, vx: (Math.random() - .5) * .5, vy: (Math.random() - .5) * .5,
        t: i < nt ? tags[i] : null, sq: i >= nt && i % 6 === 0 }); }
    }
    /* clean zone: keep dots, lines and tags away from the hero text */
    var Z = null, inner = cv.parentNode.querySelector(".hero__inner,.phero__inner");
    function zoneCalc() {
      if (!inner) { Z = null; return; }
      var c = cv.getBoundingClientRect(), l = 1e9, t = 1e9, r = -1e9, b = -1e9, kids = inner.children;
      for (var k = 0; k < kids.length; k++) { var q = kids[k].getBoundingClientRect(); if (!q.width) continue;
        l = Math.min(l, q.left); t = Math.min(t, q.top); r = Math.max(r, q.right); b = Math.max(b, q.bottom); }
      if (r < l) { Z = null; return; }
      var pad = W > 700 ? 44 : 18;
      Z = { l: l - c.left - pad, t: t - c.top - pad, r: r - c.left + pad, b: b - c.top + pad };
    }
    function inZone(px, py, m) { m = m || 0; return Z && px > Z.l - m && px < Z.r + m && py > Z.t - m && py < Z.b + m; }
    function crossZone(ax, ay, bx, by) {
      if (!Z) return false;
      var t0 = 0, t1 = 1, dx = bx - ax, dy = by - ay, P = [-dx, dx, -dy, dy], Q = [ax - Z.l, Z.r - ax, ay - Z.t, Z.b - ay];
      for (var k = 0; k < 4; k++) { if (P[k] === 0) { if (Q[k] < 0) return false; } else { var u = Q[k] / P[k]; if (P[k] < 0) { if (u > t1) return false; if (u > t0) t0 = u; } else { if (u < t0) return false; if (u < t1) t1 = u; } } }
      return true;
    }
    var zt = 0;
    fit(); window.addEventListener("resize", fit);
    var host = cv.parentNode;
    host.addEventListener("mousemove", function (e) { var r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
    host.addEventListener("mouseleave", function () { mouse.x = mouse.y = -9999; });
    var touchT;
    var onTouch = function (e) {
      var p = e.touches[0]; if (!p) return;
      var r = cv.getBoundingClientRect(); mouse.x = p.clientX - r.left; mouse.y = p.clientY - r.top;
      clearTimeout(touchT); touchT = setTimeout(function () { mouse.x = mouse.y = -9999; }, 1800);
    };
    host.addEventListener("touchstart", onTouch, { passive: true });
    host.addEventListener("touchmove", onTouch, { passive: true });
    new IntersectionObserver(function (en) { var was = visible; visible = en[0].isIntersecting; if (visible && !was) requestAnimationFrame(draw); }).observe(cv);
    function orb(cx, cy, r, c) { var g = x.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, c); g.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g; x.fillRect(0, 0, W, H); }
    var LINK = 115, PULL = 170;
    function draw(ts) {
      if (!visible) return;
      var t = (ts || 0) / 1000, M = Math.max(W, H);
      x.fillStyle = "#07070f"; x.fillRect(0, 0, W, H);
      x.globalCompositeOperation = "lighter";
      orb(W * .28 + Math.sin(t * .4) * 70, H * .45 + Math.cos(t * .3) * 50, M * .38, "rgba(46,111,192,.42)");
      orb(W * .74 + Math.cos(t * .35) * 70, H * .55 + Math.sin(t * .45) * 50, M * .34, "rgba(91,184,232,.30)");
      orb(W * .5 + Math.sin(t * .25) * 90, H * .18, M * .24, "rgba(61,79,196,.32)");
      x.globalCompositeOperation = "source-over";
      var i, j, p, d;
      if (++zt % 30 === 1) zoneCalc();
      for (i = 0; i < pts.length; i++) {
        p = pts[i]; var ox = p.x, oy = p.y, m = p.t ? 50 : 4;
        if (!reduce) { p.x += p.vx; p.y += p.vy; }
        if (p.x < 0 || p.x > W) p.vx *= -1;
        if (p.y < 0 || p.y > H) p.vy *= -1;
        if (Math.hypot(mouse.x - p.x, mouse.y - p.y) < PULL && !inZone(mouse.x, mouse.y)) { p.x += (mouse.x - p.x) * .012; p.y += (mouse.y - p.y) * .012; }
        if (inZone(p.x, p.y, m)) {
          if (!inZone(ox, oy, m)) { if (!inZone(p.x, oy, m)) p.vy *= -1; else p.vx *= -1; p.x = ox; p.y = oy; }
          else { /* already inside (e.g. after resize): drift out the nearest way */
            var dl = p.x - Z.l, dr = Z.r - p.x, dt = p.y - Z.t, db = Z.b - p.y, mn = Math.min(dl, dr, dt, db);
            if (mn === dl) p.x -= 2; else if (mn === dr) p.x += 2; else if (mn === dt) p.y -= 2; else p.y += 2; }
        }
      }
      x.lineWidth = .7;
      for (i = 0; i < pts.length; i++) for (j = i + 1; j < pts.length; j++) {
        d = Math.hypot(pts[i].x - pts[j].x, pts[i].y - pts[j].y);
        if (d < LINK && !crossZone(pts[i].x, pts[i].y, pts[j].x, pts[j].y)) { x.strokeStyle = "rgba(133,190,240," + ((1 - d / LINK) * .32) + ")"; x.beginPath(); x.moveTo(pts[i].x, pts[i].y); x.lineTo(pts[j].x, pts[j].y); x.stroke(); }
      }
      x.font = "600 11px 'Plus Jakarta Sans', sans-serif"; x.textAlign = "center";
      for (i = 0; i < pts.length; i++) {
        p = pts[i]; d = Math.hypot(mouse.x - p.x, mouse.y - p.y);
        if (d < PULL && !inZone(mouse.x, mouse.y) && !crossZone(p.x, p.y, mouse.x, mouse.y)) { x.strokeStyle = "rgba(255,255,255," + ((1 - d / PULL) * .45) + ")"; x.beginPath(); x.moveTo(p.x, p.y); x.lineTo(mouse.x, mouse.y); x.stroke(); }
        if (p.t) {
          var tw = x.measureText(p.t).width + 18;
          x.fillStyle = "rgba(255,255,255,.07)"; x.strokeStyle = "rgba(91,184,232,.45)";
          x.beginPath(); if (x.roundRect) x.roundRect(p.x - tw / 2, p.y - 11, tw, 22, 11); else x.rect(p.x - tw / 2, p.y - 11, tw, 22);
          x.fill(); x.stroke(); x.fillStyle = "rgba(255,255,255,.88)"; x.fillText(p.t, p.x, p.y + 4);
        } else if (p.sq) { x.fillStyle = "rgba(91,184,232,.85)"; x.fillRect(p.x - 3.5, p.y - 3.5, 7, 7); }
        else { x.fillStyle = "rgba(190,220,250,.85)"; x.beginPath(); x.arc(p.x, p.y, 1.7, 0, 7); x.fill(); }
      }
      if (!reduce) requestAnimationFrame(draw);
    }
    requestAnimationFrame(draw);
  });

  /* ---------- Crisp globe with office + 3PL markers ---------- */
  $$(".globe").forEach(function (gc) {
    var g = gc.getContext("2d"), on = false, w, h;
    var marks = [[38.9, -94.7, "USA"], [52.3, -1.9, "UK"], [31.6, 74.2, "PK"], [25.2, 55.3, "UAE"], [51.2, 10.4, "DE"]];
    function fit() { w = gc.clientWidth; h = gc.clientHeight; gc.width = w * DPR; gc.height = h * DPR; g.setTransform(DPR, 0, 0, DPR, 0, 0); }
    fit(); window.addEventListener("resize", fit);
    new IntersectionObserver(function (en) { var was = on; on = en[0].isIntersecting; if (on && !was) requestAnimationFrame(draw); }).observe(gc);
    function proj(lat, lon, rot, R, cx, cy) {
      var a = (lon + rot) * Math.PI / 180, b = lat * Math.PI / 180;
      return { x: cx + R * Math.cos(b) * Math.sin(a), y: cy - R * Math.sin(b) * 0.98, z: Math.cos(b) * Math.cos(a) };
    }
    function draw(ts) {
      if (!on) return;
      var t = (ts || 0) / 1000, R = Math.min(w, h) * .42, cx = w / 2, cy = h / 2, rot = -20 - t * 12;
      g.clearRect(0, 0, w, h);
      var grd = g.createRadialGradient(cx - R * .3, cy - R * .3, R * .1, cx, cy, R);
      grd.addColorStop(0, "rgba(46,111,192,.35)"); grd.addColorStop(1, "rgba(46,111,192,.05)");
      g.fillStyle = grd; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill();
      g.strokeStyle = "rgba(91,184,232,.35)"; g.lineWidth = 1; g.stroke();
      for (var la = -75; la <= 75; la += 7.5) for (var lo = 0; lo < 360; lo += 6) {
        var p = proj(la, lo, rot, R, cx, cy);
        if (p.z < 0) continue;
        g.fillStyle = "rgba(160,205,245," + (.12 + p.z * .55) + ")";
        g.beginPath(); g.arc(p.x, p.y, .9 + p.z * .5, 0, 7); g.fill();
      }
      var vis = marks.map(function (m) { return { m: m, p: proj(m[0], m[1], rot, R, cx, cy) }; });
      g.lineWidth = 1.4;
      for (var i = 0; i < vis.length - 1; i++) {
        var A = vis[i].p, B = vis[i + 1].p;
        if (A.z < 0 || B.z < 0) continue;
        var mx = (A.x + B.x) / 2, my = (A.y + B.y) / 2 - Math.hypot(A.x - B.x, A.y - B.y) * .35;
        g.strokeStyle = "rgba(91,184,232,.7)"; g.setLineDash([4, 4]); g.lineDashOffset = -t * 20;
        g.beginPath(); g.moveTo(A.x, A.y); g.quadraticCurveTo(mx, my, B.x, B.y); g.stroke(); g.setLineDash([]);
      }
      g.font = "600 11px 'Plus Jakarta Sans', sans-serif"; g.textAlign = "center";
      vis.forEach(function (v) {
        if (v.p.z < 0) return;
        var pulse = 8 + Math.sin(t * 3) * 3;
        g.fillStyle = "rgba(91,184,232,.22)"; g.beginPath(); g.arc(v.p.x, v.p.y, pulse, 0, 7); g.fill();
        g.fillStyle = "#5BB8E8"; g.beginPath(); g.arc(v.p.x, v.p.y, 3.5, 0, 7); g.fill();
        var tw = g.measureText(v.m[2]).width + 12;
        g.fillStyle = "rgba(7,7,15,.85)"; g.beginPath(); if (g.roundRect) g.roundRect(v.p.x - tw / 2, v.p.y - 27, tw, 17, 8); else g.rect(v.p.x - tw / 2, v.p.y - 27, tw, 17); g.fill();
        g.fillStyle = "#fff"; g.fillText(v.m[2], v.p.x, v.p.y - 15);
      });
      if (!reduce) requestAnimationFrame(draw);
    }
    requestAnimationFrame(draw);
  });

  /* ---------- Background bubbles: rise from behind the page where the pointer goes ---------- */
  if (!reduce) {
    var fx = document.createElement("canvas");
    fx.className = "bgfx"; fx.setAttribute("aria-hidden", "true");
    document.body.insertBefore(fx, document.body.firstChild);
    var fc = fx.getContext("2d"), FW, FH, bubbles = [], lx = null, ly = null, running = false;
    var fitFx = function () { FW = innerWidth; FH = innerHeight; fx.width = FW * DPR; fx.height = FH * DPR; fc.setTransform(DPR, 0, 0, DPR, 0, 0); };
    fitFx(); window.addEventListener("resize", fitFx);
    function spawnAt(cx, cy, force) {
      if (force || lx === null || Math.hypot(cx - lx, cy - ly) > 46) {
        lx = cx; ly = cy;
        bubbles.push({ x: lx + (Math.random() - .5) * 30, y: ly + 50 + Math.random() * 30, r: 30 + Math.random() * 25,
          R: 110 + Math.random() * 90, life: 0, max: 1500 + Math.random() * 700, drift: (Math.random() - .5) * 20 });
        if (bubbles.length > 40) bubbles.shift();
        if (!running) { running = true; requestAnimationFrame(tick); }
      }
    }
    document.addEventListener("pointermove", function (e) { if (e.pointerType === "mouse") spawnAt(e.clientX, e.clientY); }, { passive: true });
    document.addEventListener("touchstart", function (e) { var p = e.touches[0]; if (p) { spawnAt(p.clientX, p.clientY, true); spawnAt(p.clientX + 20, p.clientY - 10, true); } }, { passive: true });
    document.addEventListener("touchmove", function (e) { var p = e.touches[0]; if (p) spawnAt(p.clientX, p.clientY); }, { passive: true });
    var prev = 0;
    function tick(ts) {
      var dt = prev ? Math.min(50, ts - prev) : 16; prev = ts;
      fc.clearRect(0, 0, FW, FH);
      bubbles = bubbles.filter(function (b) { return (b.life += dt) < b.max; });
      bubbles.forEach(function (b) {
        var k = b.life / b.max, ease = 1 - Math.pow(1 - k, 3);
        var r = b.r + (b.R - b.r) * ease, y = b.y - 70 * ease, x = b.x + b.drift * ease;
        var a = Math.sin(Math.PI * Math.min(1, k * 1.15)) * 0.42;
        var g = fc.createRadialGradient(x, y, 0, x, y, r);
        g.addColorStop(0, "rgba(91,184,232," + a + ")");
        g.addColorStop(.55, "rgba(91,184,232," + (a * .45) + ")");
        g.addColorStop(1, "rgba(91,184,232,0)");
        fc.fillStyle = g; fc.beginPath(); fc.arc(x, y, r, 0, 7); fc.fill();
      });
      if (bubbles.length) requestAnimationFrame(tick); else { running = false; prev = 0; }
    }
  }

  /* ---------- Touch screens: hover effects while scrolling or tapping ---------- */
  if (!window.matchMedia("(hover: hover)").matches) {
    var hoverables = $$(".svc, .office, .value, .dept, .guide-card, .orbit-points li, .about-home__mv div, .mv__card, .stat, .wcard");
    var mid = new IntersectionObserver(function (en) {
      en.forEach(function (x) { x.target.classList.toggle("is-active", x.isIntersecting); });
    }, { rootMargin: "-42% 0px -42% 0px" });
    hoverables.forEach(function (el) { mid.observe(el); });
    document.addEventListener("touchstart", function (e) {
      var el = e.target.closest(".svc, .office, .value, .arrow, .btn, .logo");
      if (!el) return;
      el.classList.add("is-tap");
      setTimeout(function () { el.classList.remove("is-tap"); }, 900);
    }, { passive: true });
  }

  var yr = $("#yr");
  if (yr) yr.textContent = new Date().getFullYear();
})();
