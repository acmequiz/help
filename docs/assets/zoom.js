/* Click a screenshot to see it enlarged. Every picture in a page (.md-content
   img) is put inside a button, with a short visible hint under it; pressing it
   (a click, a tap, Enter or Space) opens the picture at its full size in a
   dialog over the page. The dialog scrolls when the picture is bigger than the
   window, and on a phone the picture can also be pinch-zoomed. Esc, the Close
   button and a click outside the picture close it, and the focus goes back to
   the picture. The picture's alt text is the label of both the button and the
   dialog. The look is in extra.css (the .acme-zoom rules). No dependency.
   Loaded by tools/build.py's extra_javascript. */
(function () {
  if (typeof HTMLDialogElement === "undefined" || typeof HTMLDialogElement.prototype.showModal !== "function") return;

  var es = (document.documentElement.lang || "").indexOf("es") === 0;
  var words = es
    ? { click: "Haga clic para ampliar", tap: "Toque para ampliar", close: "Cerrar" }
    : { click: "Click to enlarge", tap: "Tap to enlarge", close: "Close" };

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text) node.textContent = text;
    return node;
  }

  function open(img, opener) {
    var alt = img.getAttribute("alt") || "";
    var dialog = el("dialog", "acme-zoom-dialog");
    dialog.setAttribute("aria-label", alt);

    var bar = el("div", "acme-zoom-bar");
    var caption = el("p", "acme-zoom-caption", alt);
    var close = el("button", "acme-zoom-close", "×");
    close.type = "button";
    close.setAttribute("aria-label", words.close);
    close.title = words.close;
    bar.appendChild(caption);
    bar.appendChild(close);

    var scroll = el("div", "acme-zoom-scroll");
    var big = el("img", "acme-zoom-img");
    big.alt = alt;
    big.src = img.currentSrc || img.src;
    scroll.appendChild(big);

    dialog.appendChild(bar);
    dialog.appendChild(scroll);
    document.body.appendChild(dialog);
    document.documentElement.classList.add("acme-zoom-open");

    // A click on the Close button, or anywhere that is not the picture or the
    // caption bar (the dim area around it), closes. Esc closes by itself.
    dialog.addEventListener("click", function (event) {
      if (event.target === big || event.target === caption || event.target === bar) return;
      dialog.close();
    });
    dialog.addEventListener("close", function () {
      document.documentElement.classList.remove("acme-zoom-open");
      dialog.remove();
      if (opener && opener.isConnected) opener.focus({ preventScroll: true });
    });
    window.addEventListener("popstate", function leave() {
      window.removeEventListener("popstate", leave);
      if (dialog.open) dialog.close();
    });

    dialog.showModal();
    close.focus({ preventScroll: true });
  }

  function wrap(img) {
    var button = el("button", "acme-zoom");
    button.type = "button";
    button.setAttribute("aria-label", img.getAttribute("alt") || "");
    button.setAttribute("aria-haspopup", "dialog");
    img.parentNode.insertBefore(button, img);
    button.appendChild(img);
    var hint = el("span", "acme-zoom-hint");
    hint.setAttribute("aria-hidden", "true");
    hint.appendChild(el("span", "acme-zoom-click", words.click));
    hint.appendChild(el("span", "acme-zoom-tap", words.tap));
    button.appendChild(hint);
    button.addEventListener("click", function () { open(img, button); });
  }

  function scan() {
    var imgs = document.querySelectorAll(".md-content img");
    for (var i = 0; i < imgs.length; i++) {
      var img = imgs[i];
      if (img.closest(".acme-zoom, a, button, .twemoji")) continue;
      wrap(img);
    }
  }

  var queued = false;
  function later() {
    if (queued) return;
    queued = true;
    requestAnimationFrame(function () { queued = false; scan(); });
  }

  function start() {
    scan();
    // A page the theme swaps in without a full load brings new pictures.
    new MutationObserver(later).observe(document.body, { childList: true, subtree: true });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
