/* The language menu at the bottom of the left column (a native select): the
   help remembers the language you read in, in this browser only (localStorage
   key acme-help-lang, the page's language code; no cookie, nothing is sent).
   Every page stores its own language when it opens, and picking another one
   stores that before the page opens in it. The bare help address uses what is
   stored (a small script in the head of the English home page, see
   overrides-zensical/main.html). A blocked storage only means nothing is
   remembered. */
(function () {
  var KEY = "acme-help-lang";
  function store(code) {
    try {
      if (code) window.localStorage.setItem(KEY, code);
    } catch (e) {}
  }
  function reset(select) {
    for (var i = 0; i < select.options.length; i++) {
      if (select.options[i].defaultSelected) {
        select.selectedIndex = i;
        return;
      }
    }
  }
  function start() {
    store(document.documentElement.getAttribute("lang"));
    var select = document.querySelector("[data-acme-lang]");
    if (!select) return;
    select.addEventListener("change", function () {
      var option = select.options[select.selectedIndex];
      if (!option || !option.value) return;
      store(option.getAttribute("data-lang"));
      window.location.assign(option.value);
    });
    window.addEventListener("pageshow", function () {
      reset(select);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
