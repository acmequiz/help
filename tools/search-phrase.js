// ACME Help search: a typed phrase finds the place where it appears first.
//
// tools/build.py copies this file into each language's search worker (the theme's
// assets/javascripts/workers/search.<hash>.min.js) at four places (see
// tools/searchpatch.py); nothing else of the theme's search changes. The build also
// adds each section's bold labels to search.json (`labels`), because the index
// itself keeps only the words of a page. The theme's
// search finds every page section that holds all the typed words, ranked by the
// field a word was found in. Words that sit apart on a page rank like words that
// sit together, so a label from the screen ("Words in its questions") came after
// pages that only held "words" and "questions". This puts the sections that hold
// the typed words in a row, in this order, ahead of the rest (the theme's own
// order is kept inside each step):
//   0  the section's own heading is exactly the typed words, or a bold label that
//      is exactly the typed words is explained right there (the label, then a colon:
//      "**Available from**: the day ...")
//   1  a bold label that is exactly the typed words, mentioned in passing
//   2  the typed words are in a bold label or in the heading
//   3  the typed words are in the path above the section (app, group, page)
//   4  the typed words are in the section's text
//   5  the words are only found apart (the theme's order)
// "In" means next to each other and in order; the last typed word may be the start
// of a word, so a half-typed phrase works. Quotes and punctuation do not matter.
// Bold on a help page is a label from the app's screen and nothing else
// (CLAUDE.md), so a bold span is a screen label here.
//
// `load` takes the index as the worker is sent it. The two plugin objects are listed in
// the worker's plugin list: `first` before the theme's own plugins (it reads the typed
// text before they turn it into a parse tree), `second` after the order plugin and before the pagination plugin (so the
// order is set before the first ten are cut). `take` is also called by the build's
// test (tools/test_search.py) through node, with a made-up index.
var acmePhrase = (function () {
  var docs = []; // per document: { title, text, path, labels } as the index holds them
  var typed = ""; // the last typed text

  function split(s) {
    return s.normalize("NFKD").toLowerCase().split(/[^\p{L}\p{M}\p{N}]+/u).filter(Boolean);
  }

  function plain(html) {
    return html
      .replace(/<[^>]*>/g, " ")
      .replace(/&(amp|lt|gt|quot|apos|#39|nbsp);/g, function (m, e) {
        return { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", "#39": "'", nbsp: " " }[e];
      });
  }

  // Where the words q sit in the words hay, next to each other and in order; the last
  // one may be the start of a word. exact: the last one must be the whole word, and
  // hay must hold nothing else.
  function holds(hay, q, exact) {
    var n = q.length;
    if (exact) {
      if (hay.length !== n) return false;
      for (var i = 0; i < n; i++) if (hay[i] !== q[i]) return false;
      return true;
    }
    for (var s = 0; s + n <= hay.length; s++) {
      var k = 0;
      while (k < n - 1 && hay[s + k] === q[k]) k++;
      if (k === n - 1 && hay[s + k].indexOf(q[n - 1]) === 0) return true;
    }
    return false;
  }

  function any(list, q, exact, defines) {
    for (var i = 0; i < list.length; i++) {
      var b = list[i], words = b.words || b;
      if (defines && !b.defines) continue;
      if (holds(words, q, exact)) return true;
    }
    return false;
  }

  function step(doc, q) {
    var d = docs[doc];
    if (!d) return 5;
    if (!d.parsed) {
      d.parsed = true;
      d.titleWords = split(d.title);
      d.pathWords = d.path.map(split);
      d.boldWords = (d.labels || []).map(function (l) { return { words: split(l[0]), defines: l[1] === 1 }; });
      d.textWords = split(plain(d.text));
    }
    if (holds(d.titleWords, q, true) || any(d.boldWords, q, true, true)) return 0;
    if (any(d.boldWords, q, true)) return 1;
    if (holds(d.titleWords, q, false) || any(d.boldWords, q, false)) return 2;
    if (any(d.pathWords, q, false)) return 3;
    if (holds(d.textWords, q, false)) return 4;
    return 5;
  }

  // items: the result's items ({ id, ... }); sorted in place, stable.
  function take(items, text) {
    var q = split(text);
    if (!q.length) return;
    var keyed = items.map(function (it, i) { return { it: it, i: i, s: step(it.id, q) }; });
    keyed.sort(function (a, b) { return a.s - b.s || a.i - b.i; });
    for (var i = 0; i < keyed.length; i++) items[i] = keyed[i].it;
  }

  return {
    take: take,
    // The index the worker was sent ({title, text, path, labels} per document); returned as it is.
    load: function (items) {
      docs = items.map(function (it) { return { title: it.title || "", text: it.text || "", path: it.path || [], labels: it.labels }; });
      return items;
    },
    first: {
      name: "acme-phrase-input",
      onTextQuery: function (query) {
        typed = typeof query.input === "string" ? query.input : "";
      },
    },
    second: {
      name: "acme-phrase-order",
      onTextResult: function (result) {
        take(result.items, typed);
      },
    },
  };
})();
