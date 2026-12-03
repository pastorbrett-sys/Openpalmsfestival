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

/* Animated favicon: the open hand waves hello and the tile cycles pink, yellow, turquoise (half a second each).
   Chrome, Edge and Firefox show it; Safari keeps the still icon. Background tabs run it slower. */
(function () {
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var c = document.createElement("canvas");
  if (!c.getContext || !window.Path2D) return;
  c.width = c.height = 64;
  var x = c.getContext("2d");
  var hand = new Path2D("M30 58V30a5 5 0 0 1 10 0v22M40 50V22a5 5 0 0 1 10 0v28M50 50V26a5 5 0 0 1 10 0v26M60 52V36a5 5 0 0 1 10 0v24c0 16-10 26-24 26h-4c-10 0-16-6-20-14l-8-14a5 5 0 0 1 8-5l6 7");
  var colors = ["#FF4F93", "#FFD23F", "#1EC8C0"];
  var angles = [0, 10, 18, 10, -6, -12, -6, 10, 18, 10, 0];
  var cache = {};
  function frame(ci, ai) {
    var k = ci + ":" + ai;
    if (cache[k]) return cache[k];
    x.clearRect(0, 0, 64, 64);
    x.save(); x.scale(.64, .64);
    x.fillStyle = colors[ci];
    x.beginPath(); if (x.roundRect) x.roundRect(0, 0, 100, 100, 22); else x.rect(0, 0, 100, 100); x.fill();
    x.translate(50, 86); x.rotate(angles[ai] * Math.PI / 180); x.translate(-48, -88);
    x.strokeStyle = "#161412"; x.lineWidth = 8; x.lineCap = "round"; x.lineJoin = "round";
    x.stroke(hand); x.restore();
    return (cache[k] = c.toDataURL("image/png"));
  }
  var links = Array.prototype.slice.call(document.querySelectorAll("link[rel~='icon']")).filter(function (l) { return !/apple/.test(l.rel); });
  if (!links.length) { var l = document.createElement("link"); l.rel = "icon"; document.head.appendChild(l); links = [l]; }
  var last = "";
  function set(u) { if (u === last) return; last = u; links.forEach(function (l) { l.type = "image/png"; l.href = u; }); }
  var start = Date.now(), ai = 0, restUntil = start + 500;
  function tick() {
    var now = Date.now(), ci = Math.floor((now - start) / 500) % colors.length;
    if (now >= restUntil) { ai++; if (ai >= angles.length) { ai = 0; restUntil = now + 500; } }
    set(frame(ci, ai));
    setTimeout(tick, 70);
  }
  tick();
})();
