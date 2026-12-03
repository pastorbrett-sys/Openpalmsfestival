// Copies each form submission into the Open Palms Submissions Google Sheet,
// alongside the email FormSubmit sends. Set SHEET_URL to the Apps Script web app URL.
// Adds each sign-up to the matching Listmonk email list (Listmonk's public subscribe form, no key needed).
(function () {
  var LISTMONK = "https://wonderful-hawk.pikapod.net/subscription/form";
  var LISTS = {
    "Mailing List": "f5141591-ecda-40e7-975d-04c92ab9335b",
    "Artists": "a460e4bb-ce02-4b4a-9291-30b53d3d7a44",
    "Vendors": "8ca3753c-196f-4c03-862f-31a256360e0b",
    "Sponsors": "6e549bd3-415b-41a9-b2e1-0c8cc66a2cdd",
    "Volunteers": "fa41837d-01d7-4e32-b2cb-586b07d1d007"
  };
  window.opListmonk = function (tab, form) {
    try {
      var list = LISTS[tab];
      var fd = new FormData(form);
      if (!list || fd.get("_honey")) return;
      var email = String(fd.get("email") || "").trim();
      if (email.indexOf("@") < 1) return;
      var name = String(fd.get("name") || fd.get("contact_name") || fd.get("artist_name") || fd.get("company") || fd.get("business") || "").trim();
      var data = new URLSearchParams();
      data.append("email", email);
      data.append("name", name || email.split("@")[0]);
      data.append("l", list);
      data.append("nonce", "");
      navigator.sendBeacon(LISTMONK, data);
    } catch (e) {}
  };
  document.addEventListener("submit", function (ev) {
    var f = ev.target;
    var tab = f && f.getAttribute("data-sheet");
    if (tab) window.opListmonk(tab, f);
  }, true);
})();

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
      data.append("_lang", (window.opLang && window.opLang()) || document.documentElement.lang || "en");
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
  st.textContent = "input:focus,select:focus,textarea:focus{outline:3px solid var(--op-focus,#4FA9E3) !important;outline-offset:2px;transition:outline-color .15s ease}" +
    "select{-webkit-appearance:none;-moz-appearance:none;appearance:none;padding-right:48px !important;" +
    "background-image:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='9' viewBox='0 0 14 9'%3E%3Cpath d='M1.5 1.5l5.5 5.5 5.5-5.5' fill='none' stroke='%23161412' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E\") !important;" +
    "background-repeat:no-repeat !important;background-position:right 18px center !important;background-size:14px 9px !important}";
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
