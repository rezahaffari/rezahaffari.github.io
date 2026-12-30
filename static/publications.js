(function () {
  var q = document.getElementById("q"), count = document.getElementById("count");
  var papers = [].slice.call(document.querySelectorAll(".pubs > li"));
  var sections = [].slice.call(document.querySelectorAll(".year"));

  var areas = [].slice.call(document.querySelectorAll("#areas button")), clear = document.getElementById("clear");
  var chips = [].slice.call(document.querySelectorAll(".topics a")), names = {}, topic = "", author = "";
  areas.concat(chips).forEach(function (x) { names[x.dataset.topic] = x.textContent.trim(); });

  function authors(li) {
    return li.firstElementChild.textContent.toLowerCase().replace(/\.\s*$/, "").split(/\s*,\s*/);
  }
  function show() {
    var words = q.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    papers.forEach(function (li) {
      li.hidden = (author && authors(li).indexOf(author.toLowerCase()) < 0) ||
        (topic && li.dataset.topics.split(" ").indexOf(topic) < 0) ||
        !words.every(function (w) { return li.dataset.search.indexOf(w) >= 0; });
      if (!li.hidden) n++;
    });
    sections.forEach(function (s) {
      s.hidden = !s.querySelector(".pubs > li:not([hidden])");
      document.querySelector('.years a[href="#' + s.id + '"]').hidden = s.hidden;
    });
    areas.forEach(function (x) { x.setAttribute("aria-pressed", String(x.dataset.topic === topic)); });
    chips.forEach(function (x) { x.classList.toggle("on", x.dataset.topic === topic); });
    clear.hidden = !(words.length || topic || author);
    count.textContent = clear.hidden ? "" : n + (n === 1 ? " paper" : " papers") + (author ? " by " + author : "") + (topic ? " on " + names[topic] : "");
  }
  function pick(id) {
    topic = topic === id ? "" : id;
    var p = new URLSearchParams();
    if (author) p.set("author", author);
    if (topic) p.set("topic", topic);
    history.replaceState(null, "", location.pathname + (String(p) ? "?" + p : ""));
    show();
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("button, .topics a");
    if (!b) return;
    if (b === clear) {
      q.value = author = "";
      pick("");
    } else if (b.matches("#areas button")) {
      pick(b.dataset.topic);
    } else if (b.matches(".topics a")) {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      var li = b.closest("li");
      pick(b.dataset.topic);
      if (topic) document.getElementById("tools").scrollIntoView();
      else li.scrollIntoView({ block: "center" });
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
  var params = new URLSearchParams(location.search), asked = params.get("topic");
  author = params.get("author") || "";
  if (!papers.some(function (li) { return authors(li).indexOf(author.toLowerCase()) >= 0; })) author = "";
  if (names[asked]) topic = asked;
  show();
})();
