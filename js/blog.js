/* Amazioo blog: reading progress, table of contents highlight, search and topic filter */
(function () {
  var bar = document.querySelector(".bprogress span"), art = document.querySelector(".bprose");
  if (bar) {
    var upd = function () {
      var top, h;
      if (art) { var r = art.getBoundingClientRect(); top = -r.top; h = r.height - innerHeight * 0.6; }
      else { top = scrollY; h = document.documentElement.scrollHeight - innerHeight; }
      bar.style.transform = "scaleX(" + Math.max(0, Math.min(1, h > 0 ? top / h : 0)) + ")";
    };
    addEventListener("scroll", upd, { passive: true }); addEventListener("resize", upd); upd();
  }
  var links = document.querySelectorAll(".btoc a");
  if (links.length && "IntersectionObserver" in window) {
    var map = {}; links.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting && map[x.target.id]) { links.forEach(function (a) { a.classList.remove("is-active"); }); map[x.target.id].classList.add("is-active"); } });
    }, { rootMargin: "-20% 0px -70% 0px" });
    document.querySelectorAll(".bprose h2[id]").forEach(function (h) { io.observe(h); });
  }
  var grid = document.getElementById("bgrid");
  if (!grid) return;
  var cards = grid.querySelectorAll(".bpost"), q = document.getElementById("bq"), cnt = document.getElementById("bcount"), empty = document.getElementById("bempty"), topic = "all";
  function apply() {
    var words = (q && q.value || "").toLowerCase().trim().split(/\s+/).filter(Boolean), n = 0;
    cards.forEach(function (c) {
      var ok = (topic === "all" || c.dataset.topic === topic) && words.every(function (w) { return c.dataset.text.indexOf(w) > -1; });
      c.hidden = !ok; if (ok) { n++; c.classList.add("in"); }
    });
    if (cnt) cnt.textContent = n; if (empty) empty.hidden = n > 0;
  }
  document.querySelectorAll(".bchip[data-filter]").forEach(function (ch) {
    ch.addEventListener("click", function (ev) {
      ev.preventDefault(); topic = ch.dataset.filter;
      document.querySelectorAll(".bchip").forEach(function (x) { x.classList.toggle("is-on", x === ch); });
      apply(); grid.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
  if (q) { q.addEventListener("input", function () { apply(); }); q.addEventListener("keydown", function (ev) { if (ev.key === "Enter") { ev.preventDefault(); grid.scrollIntoView({ behavior: "smooth" }); } }); }
})();
