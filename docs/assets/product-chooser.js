/* The product chooser at the top of the left column (a native select): picking
   a product opens that product's first page. The page you are on keeps its own
   product selected: when the browser brings the page back from its history
   with the select left on another product, it is set back. */
(function () {
  function reset(select) {
    for (var i = 0; i < select.options.length; i++) {
      if (select.options[i].defaultSelected) {
        select.selectedIndex = i;
        return;
      }
    }
  }
  function start() {
    var select = document.querySelector("[data-acme-chooser]");
    if (!select) return;
    select.addEventListener("change", function () {
      if (select.value) window.location.assign(select.value);
    });
    window.addEventListener("pageshow", function () {
      reset(select);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
