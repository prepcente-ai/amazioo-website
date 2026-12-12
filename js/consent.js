/* Cookie consent + Google Analytics 4. GA loads only after the visitor clicks Accept. */
(function(){
  var ID = window.AMZ_GA || "";
  var KEY = "amz-consent";
  function get(){ try{ return localStorage.getItem(KEY); }catch(e){ return null; } }
  function set(v){ try{ localStorage.setItem(KEY, v); }catch(e){} }
  function loadGA(){
    if(!ID || window.__amzGA) return; window.__amzGA = 1;
    var s = document.createElement("script"); s.async = 1;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function(){ dataLayer.push(arguments); };
    gtag("js", new Date());
    gtag("config", ID, { anonymize_ip: true });
  }
  var bar;
  function hide(){ if(bar){ bar.remove(); bar = null; } }
  function show(){
    if(bar || !ID) return;
    bar = document.createElement("div");
    bar.className = "ck"; bar.setAttribute("role","dialog"); bar.setAttribute("aria-label","Cookie choice");
    bar.innerHTML = '<p>We use Google Analytics cookies to see how visitors use this site, only if you allow it. <a href="' + (window.AMZ_ROOT||"") + 'privacy.html#cookies">Privacy Policy</a></p>' +
      '<div class="ck__btns"><button type="button" class="ck__no">Reject</button><button type="button" class="ck__yes">Accept</button></div>';
    document.body.appendChild(bar);
    bar.querySelector(".ck__yes").onclick = function(){ set("yes"); hide(); loadGA(); };
    bar.querySelector(".ck__no").onclick = function(){ set("no"); hide(); };
  }

  /* Lead tracking: sends events only when GA is loaded (visitor clicked Accept). No names, phones or emails are sent. */
  function track(name, params){ try{ if(window.__amzGA && window.gtag) gtag("event", name, params || {}); }catch(e){} }
  function pageName(){ return location.pathname.replace(/^\//, "") || "index.html"; }
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a[href]");
    if(!a) return;
    var h = a.getAttribute("href") || "";
    if(/wa\.me\//.test(h)) track("whatsapp_click", { page: pageName(), link_text: (a.textContent||"").trim().slice(0,40) });
    else if(/^mailto:/.test(h)) track("email_click", { page: pageName() });
    else if(/^tel:/.test(h)) track("phone_click", { page: pageName() });
    else if(/contact\.html/.test(h)) track("quote_button_click", { page: pageName(), service: (h.split("service=")[1]||"").split("&")[0] });
  }, true);
  document.addEventListener("submit", function(e){
    var f = e.target; if(!f || !f.classList || !f.classList.contains("qform")) return;
    var sel = f.querySelector("select[name=service]");
    track("generate_lead", { page: pageName(), service: sel && sel.value ? sel.value : "not-sure", method: "quote_form" });
  }, true);
  var c = get();
  if(c === "yes") loadGA(); else if(c !== "no") show();
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("[data-cookie-settings]");
    if(a){ e.preventDefault(); set(""); show(); }
  });
})();
