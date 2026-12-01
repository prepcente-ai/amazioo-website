/* Amazioo assistant: answers from the site's own services, FAQs and company
   details (window.AMZ_KB, built by build.py). No server needed. Anything it
   can't answer is handed to the team on WhatsApp. */
(function () {
  "use strict";
  var KB = window.AMZ_KB || { services: [], faqs: [] };
  var WA = "13072076782";
  var R = window.AMZ_ROOT || "";
  var root = document.getElementById("ai");
  if (!root) return;
  var launch = document.querySelector(".ai__launch");
  var form = root.querySelector(".ai__bar"), input = root.querySelector(".ai__input");
  var send = root.querySelector(".ai__send"), msgs = root.querySelector(".ai__msgs");
  var started = false, lastQ = "", asked = 0, topics = [];
  var LOG = window.AMZ_LOG || "";
  var ss = { get: function (k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } },
             set: function (k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} } };
  var SID = ss.get("amz-sid") || ("S" + Date.now().toString(36).slice(-5) + Math.random().toString(36).slice(2, 6)).toUpperCase();
  ss.set("amz-sid", SID);
  function log(type, data) {
    if (!LOG) return;
    var tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) {}
    var body = JSON.stringify(Object.assign({ type: type, session: SID, page: location.pathname.replace(/^\//, "") || "index.html",
      tz: tz, lang: navigator.language || "", device: /Mobi|Android|iPhone/i.test(navigator.userAgent) ? "Mobile" : "Desktop" }, data));
    try { fetch(LOG, { method: "POST", mode: "no-cors", keepalive: true, headers: { "Content-Type": "text/plain;charset=utf-8" }, body: body }); } catch (e) {}
  }
  function leadForm() {
    return '<form class="ai__lead" novalidate><b>Want a free quote or a call back?</b><span>Share your details and our team will contact you.</span>' +
      '<input name="name" placeholder="Your name" autocomplete="name" required>' +
      '<input name="email" type="email" placeholder="Email" autocomplete="email" required>' +
      '<input name="phone" type="tel" placeholder="WhatsApp number" autocomplete="tel" required>' +
      '<label class="ai__consent"><input type="checkbox" name="ok"> I agree that Amazioo may contact me and save these details (<a href="' + R + 'privacy.html" target="_blank">Privacy Policy</a>).</label>' +
      '<p class="ai__err" role="alert"></p><div class="ai__lead-btns"><button type="submit">Send details</button><button type="button" class="ai__skip">Skip</button></div></form>';
  }
  function maybeAskLead(force) {
    if (ss.get("amz-lead") === "done") return;
    if (!force && ss.get("amz-lead") === "skip") return;
    if (msgs.querySelector(".ai__lead")) return;
    setTimeout(function () { add(leadForm(), "bot"); }, 700);
  }

  var store = { get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
                set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };
  if (store.get("amz-ai-min") === "1") root.classList.add("min");

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function norm(s) { return " " + s.toLowerCase().replace(/[^a-z0-9+ ]+/g, " ").replace(/\s+/g, " ").trim() + " "; }
  function has(t, words) { for (var i = 0; i < words.length; i++) if (t.indexOf(" " + words[i] + " ") > -1 || (words[i].length > 4 && t.indexOf(words[i]) > -1)) return true; return false; }
  var STOP = " a an the is are am i you we my me to of for and or in on at it do does can could how what which who where when why with your our this that be have has please kya hai ka ki ke ko se mein main hain ho aap hum ".split(" ");

  function waLink(text) { return "https://wa.me/" + WA + "?text=" + encodeURIComponent(text || "Hi Amazioo, I have a question."); }
  function chips(list) { return '<div class="ai__chips">' + list.join("") + "</div>"; }
  function quoteChip(s) { return '<a href="' + R + 'contact.html?service=' + encodeURIComponent(s.id) + '">Get quote: ' + esc(s.title) + "</a>"; }
  function waChip(q) { return '<a class="wa" href="' + waLink(q ? "Hi Amazioo, " + q : "") + '" target="_blank" rel="noopener">Chat on WhatsApp</a>'; }
  function ask(label, q) { return '<button type="button" data-q="' + esc(q || label) + '">' + esc(label) + "</button>"; }

  function scoreService(t, s) {
    var score = 0;
    (s.kw || []).forEach(function (k) { if (has(t, [k])) score += k.indexOf(" ") > -1 ? 4 : 3; });
    norm(s.title).split(" ").forEach(function (w) { if (w.length > 3 && STOP.indexOf(w) < 0 && t.indexOf(" " + w) > -1) score += 1; });
    return score;
  }
  function scoreFaq(t, f) {
    var words = norm(f.q).split(" ").filter(function (w) { return w.length > 3 && STOP.indexOf(w) < 0; });
    var hit = words.filter(function (w) { return t.indexOf(w) > -1; }).length;
    return words.length ? hit / words.length : 0;
  }

  function answer(q) {
    var t = norm(q);
    if (has(t, ["hi", "hello", "hey", "salam", "assalam", "aoa", "asalam", "salaam"]) && t.trim().split(" ").length <= 4)
      return { topic: "Greeting", text: "Hi! I'm the Amazioo assistant. Ask me about our services, prices, offices, or anything about selling on Amazon and other marketplaces.",
        chips: [ask("What services do you offer?"), ask("My account is suspended"), ask("I want to start selling"), waChip()] };
    if (has(t, ["price", "prices", "pricing", "cost", "costs", "fee", "fees", "charges", "charge", "kitna", "kitne", "qeemat", "rate", "rates", "package", "packages"])) {
      var sp = rank(t)[0];
      return { topic: "Price" + (sp ? " · " + sp.title : ""), lead: true, text: "Every service is priced separately, so you only pay for what you need." + (sp ? " Tell us a little about your business and we'll send a clear price for <b>" + esc(sp.title) + "</b>." : " Pick a service and we'll send you a clear price, usually the same day on WhatsApp."),
        chips: [sp ? quoteChip(sp) : '<a href="' + R + 'contact.html">Get a quote</a>', waChip(q)] };
    }
    if (has(t, ["contact", "phone", "number", "call", "whatsapp", "rabta", "email", "reach", "talk"]) && !has(t, ["consultation"]))
      return { topic: "Contact details", text: "You can reach us on WhatsApp or call our US line on <b>+1 307-207-6782</b>, or email <b>info@amazioo.com</b>. For a quote, the fastest way is the form on our contact page.",
        chips: ['<a href="tel:+13072076782">Call +1 307-207-6782</a>', '<a href="mailto:info@amazioo.com">Email us</a>', waChip(), '<a href="' + R + 'contact.html">Contact page</a>'] };
    if (has(t, ["office", "offices", "address", "located", "location", "where", "kahan", "country", "countries"]) && !has(t, ["us address", "physical address", "3pl", "warehouse"]))
      return { topic: "Office locations", text: "We have three offices:<br><b>USA</b>: 11506 W 165th Terrace, Overland Park, Kansas 66221<br><b>UK</b>: 97 Throckmorton Road, Redditch, England, B98 7RL<br><b>Pakistan</b>: Main Market, WAPDA Town, Gujranwala",
        chips: ['<a href="' + R + 'contact.html#offices">See offices</a>', waChip()] };
    if (has(t, ["services", "service", "offer", "provide", "what do you do", "kya karte", "help with"]) && rank(t).length === 0) {
      var cats = []; KB.services.forEach(function (s) { if (cats.indexOf(s.cat) < 0) cats.push(s.cat); });
      return { topic: "All services", text: "We offer " + KB.services.length + " services in " + cats.length + " areas: " + cats.map(esc).join(", ") + ". Each has its own quote.",
        chips: ['<a href="' + R + 'services.html">See all services</a>', ask("Amazon account management"), ask("LLC and bank account"), ask("3PL warehouses")] };
    }
    if (has(t, ["who are you", "about", "amazioo", "company", "owner", "founder", "umar"]))
      return { topic: "About Amazioo", text: "Amazioo Limited helps ecommerce sellers grow: Amazon account management, other marketplaces, brand approvals and reinstatement, US LLC and UK LTD, banking, tax and 3PL. Founded by Umar Farooq, with offices in the USA, the UK and Pakistan. Grow better, grow together.",
        chips: ['<a href="' + R + 'services.html">Our services</a>', waChip()] };
    if (has(t, ["start", "begin", "beginner", "new seller", "shuru", "newbie", "first time"]) && !has(t, ["llc", "ltd"]))
      return { topic: "Getting started", lead: true, text: "Great, most sellers start like this: 1) register a company (US LLC or UK LTD), 2) open a bank account, 3) set up your Amazon account, 4) pick your model: Private Label, Wholesale or Online Arbitrage. A free one-to-one call is the best first step.",
        chips: [quoteChip(find("one-to-one-call")), quoteChip(find("us-llc")), waChip(q)].filter(Boolean) };

    var svc = rank(t);
    var faq = KB.faqs.map(function (f) { return { f: f, s: scoreFaq(t, f) }; }).sort(function (a, b) { return b.s - a.s; })[0];
    if (svc.length) {
      var top = svc[0], more = svc.slice(1, 3);
      var text = "<b>" + esc(top.title) + "</b>: " + esc(top.desc);
      if (faq && faq.s >= 0.5) text += "<br><br>" + esc(faq.f.a);
      var c = [quoteChip(top)];
      more.forEach(function (m) { c.push(ask(m.title)); });
      c.push(waChip(q));
      return { topic: top.title + " (" + top.cat + ")", text: text, chips: c };
    }
    if (faq && faq.s >= 0.34) return { topic: "FAQ: " + faq.f.q, text: esc(faq.f.a), chips: ['<a href="' + R + 'contact.html">Get a quote</a>', waChip(q)] };
    if (has(t, ["thanks", "thank", "shukriya", "ok", "okay", "great"]))
      return { topic: "Thanks", text: "You're welcome! If you need anything else, I'm here, or message the team on WhatsApp.", chips: [waChip()] };
    return { topic: "Not answered (needs team reply)", text: "I'm not sure about that one. Our team can answer it properly on WhatsApp, usually quickly.",
      chips: [waChip(q), '<a href="' + R + 'services.html">Browse services</a>'] };
  }
  function find(id) { for (var i = 0; i < KB.services.length; i++) if (KB.services[i].id === id) return KB.services[i]; return null; }
  function rank(t) {
    return KB.services.map(function (s) { return { s: s, v: scoreService(t, s) }; })
      .filter(function (x) { return x.v >= 3; }).sort(function (a, b) { return b.v - a.v; }).map(function (x) { return x.s; });
  }

  function add(html, who) {
    var d = document.createElement("div");
    d.className = "ai__msg ai__msg--" + who; d.innerHTML = html;
    msgs.appendChild(d); msgs.scrollTop = msgs.scrollHeight; return d;
  }
  function reply(q) {
    var typing = add('<span class="ai__typing"><i></i><i></i><i></i></span>', "bot");
    setTimeout(function () {
      var a = answer(q);
      typing.innerHTML = a.text + (a.chips && a.chips.length ? chips(a.chips) : "");
      msgs.scrollTop = msgs.scrollHeight;
      asked++;
      if (a.topic && topics.indexOf(a.topic) < 0) topics.push(a.topic);
      log("question", { text: q, topic: a.topic || "" });
      if (asked === 1 || a.lead) maybeAskLead(!!a.lead);
    }, 450 + Math.min(700, q.length * 12));
  }
  function open() {
    root.classList.add("open");
    if (!started) {
      started = true;
      add("Hi! 👋 I'm the Amazioo assistant. Ask me anything about our services, prices or offices." +
        chips([ask("What services do you offer?"), ask("My Amazon account is suspended"), ask("How do I open a US LLC?"), ask("Where are your offices?")]), "bot");
    }
  }
  function close() { root.classList.remove("open"); }
  function submit(q) {
    q = (q || "").trim(); if (!q) return;
    open(); lastQ = q;
    add(esc(q), "me");
    input.value = ""; send.disabled = true;
    reply(q);
  }

  input.addEventListener("focus", open);
  input.addEventListener("input", function () { send.disabled = !input.value.trim(); });
  form.addEventListener("submit", function (e) { e.preventDefault(); submit(input.value); });
  msgs.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-q]"); if (b) submit(b.getAttribute("data-q"));
    var sk = e.target.closest(".ai__skip");
    if (sk) { ss.set("amz-lead", "skip"); var f = sk.closest(".ai__msg"); if (f) f.remove(); add("No problem! Ask me anything else, or message our team on WhatsApp anytime.", "bot"); }
  });
  msgs.addEventListener("submit", function (e) {
    var f = e.target.closest(".ai__lead"); if (!f) return;
    e.preventDefault();
    var err = f.querySelector(".ai__err"), v = function (n) { return (f.elements[n].value || "").trim(); };
    if (!v("name")) { err.textContent = "Please enter your name."; return; }
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v("email"))) { err.textContent = "Please enter a valid email."; return; }
    if (v("phone").replace(/\D/g, "").length < 7) { err.textContent = "Please enter your WhatsApp number."; return; }
    if (!f.elements.ok.checked) { err.textContent = "Please tick the box so we can contact you."; return; }
    log("lead", { name: v("name"), email: v("email"), phone: v("phone"), text: "Lead from chat. Questions asked: " + asked, topic: topics.join(" | ") });
    ss.set("amz-lead", "done");
    var box = f.closest(".ai__msg");
    box.innerHTML = "Thanks, <b>" + esc(v("name").split(" ")[0]) + "</b>! Our team will contact you soon." + chips([waChip(), '<a href="' + R + 'contact.html">Get a full quote</a>']);
  });
  msgs.addEventListener("input", function (e) { var f = e.target.closest(".ai__lead"); if (f) f.querySelector(".ai__err").textContent = ""; });
  root.querySelector(".ai__close").addEventListener("click", close);
  root.querySelector(".ai__min").addEventListener("click", function () { close(); root.classList.add("min"); store.set("amz-ai-min", "1"); });
  if (launch) launch.addEventListener("click", function () { root.classList.remove("min"); store.set("amz-ai-min", "0"); input.focus(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
  document.addEventListener("click", function (e) { if (root.classList.contains("open") && !root.contains(e.target) && !e.target.closest(".ai__launch")) close(); });
})();
