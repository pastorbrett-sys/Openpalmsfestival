// Copies each form submission into the Open Palms Submissions Google Sheet,
// alongside the email FormSubmit sends. Set SHEET_URL to the Apps Script web app URL.
(function () {
  var SHEET_URL = "https://script.google.com/macros/s/AKfycbyg2j4bFVGlCJl_n3ehdnAGTfOciFARRFby9a60g0WEM_NPLtwaW3TOLReIbJOEGahn/exec";
  if (!SHEET_URL) return;
  document.addEventListener("submit", function (ev) {
    var f = ev.target;
    var tab = f && f.getAttribute("data-sheet");
    if (!tab) return;
    try {
      var data = new URLSearchParams();
      new FormData(f).forEach(function (v, k) {
        if (typeof v === "string") data.append(k, v);
        else if (v && v.name) data.append(k, "(file sent by email) " + v.name);
      });
      data.append("_sheet", tab);
      navigator.sendBeacon(SHEET_URL, data);
    } catch (e) {}
  }, true);
})();

// Focus ring: each field you click into gets the next brand colour
// (blue, turquoise, dark yellow), skipping any colour too close to the background it sits on.
(function () {
  var COLORS = ["#4FA9E3", "#1FB8A6", "#E8A900"];
  var i = -1;
  var st = document.createElement("style");
  st.textContent = "input:focus,select:focus,textarea:focus{outline:3px solid var(--op-focus,#4FA9E3) !important;outline-offset:2px;transition:outline-color .15s ease}";
  document.head.appendChild(st);
  function bgOf(el) {
    for (var n = el.parentElement; n; n = n.parentElement) {
      var c = getComputedStyle(n).backgroundColor;
      if (c && c !== "transparent" && !/rgba\(.*,\s*0\)$/.test(c)) return c;
    }
    return "";
  }
  function close(hex, bg) {
    var m = bg.match(/\d+/g); if (!m) return false;
    var d = Math.abs(parseInt(hex.slice(1, 3), 16) - m[0]) + Math.abs(parseInt(hex.slice(3, 5), 16) - m[1]) + Math.abs(parseInt(hex.slice(5, 7), 16) - m[2]);
    return d < 160;
  }
  document.addEventListener("focusin", function (ev) {
    var el = ev.target;
    if (!el || !/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName) || el.type === "hidden") return;
    var bg = bgOf(el);
    do { i = (i + 1) % COLORS.length; } while (close(COLORS[i], bg));
    el.style.setProperty("--op-focus", COLORS[i]);
  });
})();
