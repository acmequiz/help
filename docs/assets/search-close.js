/* The search dialog's close button shows a magnifier, so on a phone (where
   the dialog fills the screen) nothing reads as "close". Zensical draws the
   dialog in a shadow root, which page CSS can't reach: this adds a style there
   that shows the word Close (Cerrar in Spanish) at the right of the search
   box instead. It also darkens the small path line under each result (Question
   Editor / For editors / ...), whose own 45% is under 4.5:1 on both looks.
   Loaded by tools/build.py's extra_javascript. */
(function () {
  var es = (document.documentElement.lang || "").indexOf("es") === 0;
  var word = es ? "Cerrar" : "Close";
  var css =
    // The path under a result (the theme gives it 45% of the text color).
    "menu[id$='-path']{color:rgb(var(--color-foreground)/.7)}" +
    "@media screen and (max-width: 59.984375em) {" +
    "button[aria-label='Close search']{order:9;width:auto;min-width:0;padding:0 .75rem;" +
    "font-size:15px;font-weight:600;color:rgb(var(--color-foreground))}" +
    "button[aria-label='Close search'] svg{display:none}" +
    // Its hover layer, always shown, so it looks like a button.
    "button[aria-label='Close search']::before{opacity:1;transform:scale(1)}" +
    // Above the button's own hover layer (::before, positioned, z-index 0).
    "button[aria-label='Close search']::after{content:'" + word + "';position:relative;z-index:1}" +
    "}";

  function patch(root) {
    if (!root || root.querySelector("style[data-acme-close]")) return;
    var style = document.createElement("style");
    style.setAttribute("data-acme-close", "");
    style.textContent = css;
    root.appendChild(style);
  }

  function scan() {
    var kids = document.body ? document.body.children : [];
    for (var i = 0; i < kids.length; i++) if (kids[i].shadowRoot) patch(kids[i].shadowRoot);
  }

  function start() {
    scan();
    new MutationObserver(scan).observe(document.body, { childList: true });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
