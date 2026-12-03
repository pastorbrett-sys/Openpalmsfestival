/* Button micro-interactions for every page: pop + confetti on click, breathing button while a form sends. */
(function () {
  var SEL = ".op-btn,.op-btn-ink,button[type=submit],.op-start,a.op-pack[style*='background'],a.op-toportal[style*='background'],a.btn,.op-lang,#op-bar a,.op-gi-btn,.op-give-btn,.bar,.op-item";
  var COLORS = ["#FFD23F", "#FF4F93", "#1FB8A6", "#4FA9E3", "#F1EADB"];
  var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function burst(x, y) {
    for (var i = 0; i < 9; i++) {
      var b = document.createElement("span"), a = (Math.PI * 2 * i) / 9 + Math.random() * 0.5, d = 34 + Math.random() * 30;
      b.className = "op-bit";
      b.style.left = x + "px"; b.style.top = y + "px"; b.style.background = COLORS[i % COLORS.length];
      if (i % 3 === 0) b.style.borderRadius = "50%";
      b.style.setProperty("--dx", Math.cos(a) * d + "px");
      b.style.setProperty("--dy", Math.sin(a) * d + "px");
      b.style.setProperty("--r", (Math.random() * 300 - 150) + "deg");
      document.body.appendChild(b);
      setTimeout(function (n) { n.remove(); }.bind(null, b), 650);
    }
  }
  document.addEventListener("pointerdown", function (e) {
    if (still || e.button !== 0) return;
    var el = e.target.closest && e.target.closest(SEL);
    if (!el || el.disabled) return;
    burst(e.clientX, e.clientY);
  }, true);
  document.addEventListener("click", function (e) {
    if (still) return;
    var el = e.target.closest && e.target.closest(SEL);
    if (!el || el.disabled || el.classList.contains("op-item")) return;
    el.classList.remove("op-popping"); void el.offsetWidth; el.classList.add("op-popping");
    setTimeout(function () { el.classList.remove("op-popping"); }, 450);
  }, true);
  document.addEventListener("submit", function (e) {
    var btn = e.target.querySelector("button[type=submit]");
    if (btn && !still) btn.classList.add("op-sending");
    setTimeout(function () { if (btn) btn.classList.remove("op-sending"); }, 8000);
  }, true);
})();
