// T2Wiki page helpers: random article, highlight of the current section in the side TOC.
document.addEventListener("DOMContentLoaded", function () {
  "use strict";

  // "Random article" picks any page from the offline search index.
  document.querySelectorAll("[data-random]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      var idx = window.T2WIKI_INDEX;
      if (!idx || !idx.length) { return; }
      e.preventDefault();
      var base = a.getAttribute("href").replace(/search\.html$/, "");
      location.href = base + idx[Math.floor(Math.random() * idx.length)].u.replace(/^\.\.\//, "../");
    });
  });

  // Highlight the section being read in the sticky table of contents.
  var links = document.querySelectorAll(".toc-side a[href^='#']");
  if (!links.length || !("IntersectionObserver" in window)) { return; }
  var map = {};
  links.forEach(function (l) { map[l.getAttribute("href").slice(1)] = l; });
  var obs = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting && map[en.target.id]) {
        links.forEach(function (l) { l.classList.remove("cur"); });
        map[en.target.id].classList.add("cur");
      }
    });
  }, { rootMargin: "0px 0px -70% 0px" });
  document.querySelectorAll("main h2[id]").forEach(function (h) { obs.observe(h); });
});
