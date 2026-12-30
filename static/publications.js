(function () {
  var q = document.getElementById("q"), count = document.getElementById("count");
  var papers = [].slice.call(document.querySelectorAll(".pubs > li"));
  var sections = [].slice.call(document.querySelectorAll(".year"));

  var tag = "", buttons = [].slice.call(document.querySelectorAll("#filters button"));

  function show() {
    var words = q.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    papers.forEach(function (li) {
      li.hidden = (tag && li.dataset.tags.split(" ").indexOf(tag) < 0) ||
        !words.every(function (w) { return li.dataset.search.indexOf(w) >= 0; });
      if (!li.hidden) n++;
    });
    sections.forEach(function (s) {
      s.hidden = !s.querySelector(".pubs > li:not([hidden])");
      document.querySelector('.years a[href="#' + s.id + '"]').hidden = s.hidden;
    });
    count.textContent = words.length || tag ? n + (n === 1 ? " paper" : " papers") : "";
  }
  document.addEventListener("click", function (e) {
    var b = e.target;
    if (b.matches("#filters button")) {
      tag = b.dataset.tag;
      buttons.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      show();
    } else if (b.matches(".bib")) {
      var box = b.closest("li").querySelector(".bibtex");
      box.hidden = !box.hidden;
      b.setAttribute("aria-expanded", String(!box.hidden));
    } else if (b.matches(".copy")) {
      navigator.clipboard.writeText(b.nextElementSibling.textContent).then(function () {
        b.textContent = "Copied";
        setTimeout(function () { b.textContent = "Copy"; }, 1500);
      });
    }
  });
  q.addEventListener("input", show);
  document.getElementById("tools").hidden = false;
  show();
})();
