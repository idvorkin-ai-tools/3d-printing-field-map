// Page selector: turns the unit/chapter eyebrow on each chapter page into a
// jump-to-page dropdown. The label stays as written; a transparent native
// <select> sits over it, so phones get the system picker and keyboards work.
// Template from the field-map skill: copy to the site root as nav.js and fill PAGES.
// Canonical live copy: technical-ai-safety-field-map/nav.js.
(function () {
  // Fill from the index cards: [group label, [[path from site root, option label], ...]].
  // The first group is the home page. Example from the TAS map:
  var PAGES = [["Start here", [["index.html", "Home · what do you want to do?"]]], ["The pages", [["the-printer.html", "The P2S, part by part"], ["file-to-print.html", "From a file to a finished print"], ["which-way-up.html", "Which way up, and supports"], ["strong-fast-pretty.html", "Strong, fast or pretty"], ["first-layer.html", "First layer: sticking and letting go"], ["when-it-goes-wrong.html", "When it goes wrong"], ["several-colors.html", "Several colors, and the waste"], ["make-a-model.html", "Making your own model"], ["mechanisms.html", "Mechanisms: parts that move"], ["real-life.html", "In real life: two raccoons"], ["finishing.html", "Gluing, sanding, painting, fitting"], ["care.html", "Care and safety"], ["on-the-bench.html", "On the bench: lessons and wishes"]]]];

  var root = new URL('.', document.currentScript.src);
  function init() {
    var box = document.querySelector('main .eyebrow .box');
    if (!box) return;
    var here = location.pathname.replace(/\/$/, '/index.html');
    var sel = document.createElement('select');
    sel.className = 'page-select';
    sel.setAttribute('aria-label', 'Jump to page');
    var current = null;
    PAGES.forEach(function (g) {
      var og = document.createElement('optgroup');
      og.label = g[0];
      g[1].forEach(function (p) {
        var o = new Option(p[1], new URL(p[0], root).href);
        if (new URL(p[0], root).pathname === here) { o.selected = true; current = o.value; }
        og.appendChild(o);
      });
      sel.appendChild(og);
    });
    if (!current) return; // page not in the list: leave the eyebrow alone
    sel.addEventListener('change', function () { if (sel.value !== current) location.href = sel.value; });
    // Back/forward restores the changed value from the bfcache; put it back.
    addEventListener('pageshow', function () { sel.value = current; });
    box.classList.add('page-pick');
    // Comments mode (annotate.js) comments on selected text, so there only the caret opens the
    // list and the label stays selectable. ponytail: read once at load; toggling comments
    // mid-page keeps the old hit area until reload.
    var annot = /[?&]annotate=(1|true|on)\b/.test(location.search);
    try { annot = annot || (localStorage.getItem('blogAnnotate') === '1' && !/[?&]annotate=(0|false|off)\b/.test(location.search)); } catch (e) {}
    if (annot) box.classList.add('page-pick-caret');
    box.appendChild(sel);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
