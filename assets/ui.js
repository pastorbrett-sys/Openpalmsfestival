/* Button micro-interactions for every page: a quick pop on click, and a loading spinner while a form sends. */
(function () {
  var SEL = ".op-btn,.op-btn-ink,button[type=submit],.op-start,a.op-pack[style*='background'],a.op-toportal[style*='background'],a.btn,.op-lang,#op-bar a,.op-gi-btn,.op-give-btn,.bar";
  var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var vi = function () { return document.documentElement.lang === "vi"; };
  var SENDING = /^(Sending…|Đang gửi…)$/;

  document.addEventListener("click", function (e) {
    if (still) return;
    var el = e.target.closest && e.target.closest(SEL);
    if (!el || el.disabled) return;
    el.classList.remove("op-popping"); void el.offsetWidth; el.classList.add("op-popping");
    setTimeout(function () { el.classList.remove("op-popping"); }, 450);
  }, true);

  // Forms that post and leave the page: show "Sending…" with a spinner until the next page loads.
  document.addEventListener("submit", function (e) {
    if (e.defaultPrevented) return;
    var btn = e.submitter || e.target.querySelector("button[type=submit]");
    if (!btn || btn.classList.contains("op-loading")) return;
    btn.setAttribute("data-op-label", btn.textContent);
    btn.textContent = vi() ? "Đang gửi…" : "Sending…";
    btn.classList.add("op-loading"); btn.setAttribute("aria-busy", "true");
  });
  // Coming back with the browser's back button: put the label back.
  window.addEventListener("pageshow", function () {
    [].forEach.call(document.querySelectorAll("[data-op-label]"), function (b) {
      b.textContent = b.getAttribute("data-op-label"); b.removeAttribute("data-op-label");
      b.classList.remove("op-loading"); b.removeAttribute("aria-busy");
    });
  });
  // Forms that send in the page (sponsors, vendor steps) already switch the label to "Sending…": add the spinner while it shows.
  function sync(b) {
    var on = b.disabled && SENDING.test(b.textContent.trim());
    b.classList.toggle("op-loading", on);
    if (on) b.setAttribute("aria-busy", "true"); else if (!b.hasAttribute("data-op-label")) b.removeAttribute("aria-busy");
  }
  new MutationObserver(function (list) {
    list.forEach(function (m) {
      var b = m.target.nodeType === 1 ? m.target : m.target.parentElement;
      b = b && b.closest && b.closest("button[type=submit]");
      if (b && !b.hasAttribute("data-op-label")) sync(b);
    });
  }).observe(document.documentElement, { subtree: true, attributes: true, attributeFilter: ["disabled"], childList: true, characterData: true });
})();
