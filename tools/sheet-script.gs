// Open Palms: writes each website form submission into the matching tab.
// Paste into the "Open Palms Submissions" sheet: Extensions > Apps Script.

// Column headers the script keeps in row 1 of each tab.
const HEADERS = {
  "Mailing List": ["Submitted at", "Name", "Email", "City", "Status"],
};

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
  if ((p._honey || [""])[0] || !TABS[tab]) return ContentService.createTextOutput("skip");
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
