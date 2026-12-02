// Open Palms: writes each website form submission into the matching tab.
// Paste into the "Open Palms Submissions" sheet: Extensions > Apps Script.

// Column headers the script keeps in row 1 of each tab.
const HEADERS = {
  "Mailing List": ["Submitted at", "Name", "Email", "City", "Status"],
};

// Vendor portal steps all land in one tab, one row per step submitted.
const CHECKLIST = "Vendor Checklist";
const CHECKLIST_HEADERS = ["Submitted at", "Vendor code", "Business", "Step", "Name", "Email", "Details", "Reviewed"];
const CHECKLIST_FIXED = ["vendor_code", "business", "step", "name", "email"];

const TABS = {
  "Mailing List": ["name", "email", "city"],
  "Artists": ["artist_name", "contact_name", "email", "instagram", "genre", "based_in", "listen_link", "about", "watching_instagram"],
  "Vendors": ["business", "name", "email", "category", "link", "phone", "details"],
  "Sponsors": ["company", "name", "email", "phone", "website", "interest", "message"],
  "Volunteers": ["name", "email", "instagram_or_whatsapp", "based_in", "areas", "languages", "about"],
};

function doPost(e) {
  const p = e.parameters || {};
  const tab = (p._sheet || [""])[0];
  if ((p._honey || [""])[0]) return ContentService.createTextOutput("skip");
  if (tab === CHECKLIST) return checklist(p);
  if (!TABS[tab]) return ContentService.createTextOutput("skip");
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const ss = SpreadsheetApp.getActive();
    let sheet = ss.getSheetByName(tab);
    if (!sheet && tab === "Mailing List") {
      sheet = ss.getSheetByName("Be first to know");
      if (sheet) sheet.setName("Mailing List");
    }
    if (HEADERS[tab]) sheet.getRange(1, 1, 1, HEADERS[tab].length).setValues([HEADERS[tab]]);
    const row = [new Date()].concat(TABS[tab].map(function (f) {
      return String((p[f] || []).join(", ")).slice(0, 2000);
    }));
    sheet.appendRow(row);
  } finally {
    lock.releaseLock();
  }
  return ContentService.createTextOutput("ok");
}

function checklist(p) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const ss = SpreadsheetApp.getActive();
    let sheet = ss.getSheetByName(CHECKLIST);
    if (!sheet) {
      sheet = ss.insertSheet(CHECKLIST);
      sheet.getRange(1, 1, 1, CHECKLIST_HEADERS.length).setValues([CHECKLIST_HEADERS])
        .setFontWeight("bold").setBackground("#4FA9E3");
      sheet.setFrozenRows(1);
      sheet.setColumnWidth(7, 520);
    }
    const val = function (k) { return String((p[k] || []).join(", ")); };
    const details = Object.keys(p).filter(function (k) {
      return k.charAt(0) !== "_" && CHECKLIST_FIXED.indexOf(k) < 0 && val(k);
    }).map(function (k) { return k.replace(/_/g, " ") + ": " + val(k); }).join("\n");
    const row = [new Date()].concat(CHECKLIST_FIXED.map(val), [details.slice(0, 5000), ""]);
    sheet.appendRow(row);
    sheet.getRange(sheet.getLastRow(), 7).setWrap(true);
  } finally {
    lock.releaseLock();
  }
  return ContentService.createTextOutput("ok");
}
