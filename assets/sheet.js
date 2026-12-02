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
      var data = new URLSearchParams(new FormData(f));
      data.append("_sheet", tab);
      navigator.sendBeacon(SHEET_URL, data);
    } catch (e) {}
  }, true);
})();
