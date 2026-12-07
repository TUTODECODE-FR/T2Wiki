// T2Wiki offline search: filters window.T2WIKI_INDEX (loaded from search-index.js).
document.addEventListener("DOMContentLoaded", function () {
  "use strict";
  var params = new URLSearchParams(location.search);
  var q = (params.get("q") || "").trim();
  var input = document.querySelector(".search input");
  if (input) { input.value = q; }
  var list = document.getElementById("results");
  var count = document.getElementById("count");
  if (!list || !window.T2WIKI_INDEX) { return; }

  function fold(s) {
    return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  function render(query) {
    list.textContent = "";
    var terms = fold(query).split(/\s+/).filter(Boolean);
    if (!terms.length) { count.textContent = ""; return; }
    var hits = window.T2WIKI_INDEX.map(function (p) {
      var title = fold(p.t), body = fold(p.s + " " + p.k), score = 0;
      for (var i = 0; i < terms.length; i++) {
        if (title.indexOf(terms[i]) !== -1) { score += 3; }
        else if (body.indexOf(terms[i]) !== -1) { score += 1; }
        else { return null; }
      }
      return { p: p, score: score };
    }).filter(Boolean).sort(function (a, b) { return b.score - a.score; });

    count.textContent = hits.length + " " + count.getAttribute("data-label");
    hits.forEach(function (h) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = h.p.u;
      a.textContent = h.p.t;
      var meta = document.createElement("span");
      meta.className = "meta";
      meta.textContent = h.p.c;
      var p = document.createElement("p");
      p.textContent = h.p.s;
      li.append(a, meta, p);
      list.appendChild(li);
    });
  }

  render(q);
  if (input) {
    input.addEventListener("input", function () {
      render(input.value);
      history.replaceState(null, "", "?q=" + encodeURIComponent(input.value));
    });
  }
});
