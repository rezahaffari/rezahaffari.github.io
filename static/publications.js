(function () {
  var q = document.getElementById("q"), count = document.getElementById("count");
  var papers = [].slice.call(document.querySelectorAll(".pubs > li"));
  var sections = [].slice.call(document.querySelectorAll(".year"));

  var areas = [].slice.call(document.querySelectorAll("#areas button")), clear = document.getElementById("clear");
  var chips = [].slice.call(document.querySelectorAll(".topics a")), names = {}, topic = "";
  areas.concat(chips).forEach(function (x) { names[x.dataset.topic] = x.textContent.trim(); });
  var tag = "", buttons = [].slice.call(document.querySelectorAll("#filters button"));

  function show() {
    var words = q.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    papers.forEach(function (li) {
      li.hidden = (topic && li.dataset.topics.split(" ").indexOf(topic) < 0) ||
        (tag && li.dataset.tags.split(" ").indexOf(tag) < 0) ||
        !words.every(function (w) { return li.dataset.search.indexOf(w) >= 0; });
      if (!li.hidden) n++;
    });
    sections.forEach(function (s) {
      s.hidden = !s.querySelector(".pubs > li:not([hidden])");
      document.querySelector('.years a[href="#' + s.id + '"]').hidden = s.hidden;
    });
    buttons.forEach(function (x) { x.setAttribute("aria-pressed", String(x.dataset.tag === tag)); });
    areas.forEach(function (x) { x.setAttribute("aria-pressed", String(x.dataset.topic === topic)); });
    chips.forEach(function (x) { x.classList.toggle("on", x.dataset.topic === topic); });
    clear.hidden = !(words.length || tag || topic);
    count.textContent = clear.hidden ? "" : n + (n === 1 ? " paper" : " papers") + (topic ? " on " + names[topic] : "");
  }
  function pick(id) {
    topic = topic === id ? "" : id;
    history.replaceState(null, "", location.pathname + (topic ? "?topic=" + topic : ""));
    show();
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("button, .topics a");
    if (!b) return;
    if (b.matches("#filters button")) {
      tag = b.dataset.tag;
      show();
    } else if (b === clear) {
      tag = q.value = "";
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
  var asked = new URLSearchParams(location.search).get("topic");
  if (names[asked]) topic = asked;
  show();
})();
