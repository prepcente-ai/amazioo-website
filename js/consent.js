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
  var c = get();
  if(c === "yes") loadGA(); else if(c !== "no") show();
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("[data-cookie-settings]");
    if(a){ e.preventDefault(); set(""); show(); }
  });
})();
