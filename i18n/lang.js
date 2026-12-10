/* DE/EN switch. German is the page source; English comes from i18n/en.json (embedded by build.sh as #i18n-en),
   matched per text node (whitespace collapsed). Elements with data-l="de"/"en" carry both languages themselves
   (the dated news lines) and are shown or hidden by CSS. Choice: ?lang=en|de, then the stored choice, else German. */
(function(){
  "use strict";
  var data = document.getElementById("i18n-en");
  if(!data) return;
  var EN = JSON.parse(data.textContent);
  var ATTRS = ["title", "aria-label"];
  var saved = [], titleDe = document.title;
  function norm(t){ return t.replace(/\s+/g, " ").trim(); }
  function nodes(){
    var out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {acceptNode: function(n){
      var p = n.parentElement;
      return p && n.nodeValue.trim() && !p.closest("script,style,[data-l],#langsw") ? 1 : 2;
    }}), n;
    while((n = w.nextNode())) out.push(n);
    return out;
  }
  function setLang(l){
    saved.forEach(function(s){ s.attr ? s.el.setAttribute(s.attr, s.v) : (s.el.nodeValue = s.v); });
    saved = [];
    if(l === "en"){
      nodes().forEach(function(n){
        var v = EN[norm(n.nodeValue)];
        if(v === undefined) return;
        var m = n.nodeValue.match(/^(\s*)[\s\S]*?(\s*)$/);
        saved.push({el: n, v: n.nodeValue}); n.nodeValue = m[1] + v + m[2];
      });
      document.querySelectorAll("[title],[aria-label]").forEach(function(el){
        if(el.id === "langsw") return;
        ATTRS.forEach(function(a){
          var v = el.hasAttribute(a) && EN[norm(el.getAttribute(a))];
          if(v){ saved.push({el: el, attr: a, v: el.getAttribute(a)}); el.setAttribute(a, v); }
        });
      });
    }
    document.title = l === "en" ? (EN[norm(titleDe)] || titleDe) : titleDe;
    document.documentElement.lang = l;
    document.querySelectorAll('a[href^="ki-ziele.html"]').forEach(function(a){ a.setAttribute("href", l === "en" ? "ki-ziele.html?lang=en" : "ki-ziele.html"); });
    var b = document.getElementById("langsw");
    if(b){ b.textContent = l === "en" ? "DE" : "EN"; b.setAttribute("aria-label", l === "en" ? "Auf Deutsch lesen" : "Read in English"); }
  }
  var q = new URLSearchParams(location.search).get("lang"), l = q;
  if(l !== "en" && l !== "de"){ try { l = localStorage.getItem("roadmap-lang"); } catch(e){} }
  setLang(l === "en" ? "en" : "de");
  var b = document.getElementById("langsw");
  if(b) b.addEventListener("click", function(){
    var nl = document.documentElement.lang === "en" ? "de" : "en";
    setLang(nl);
    try { localStorage.setItem("roadmap-lang", nl); } catch(e){}
    var u = new URL(location.href); u.searchParams.set("lang", nl); history.replaceState(null, "", u);
  });
})();
