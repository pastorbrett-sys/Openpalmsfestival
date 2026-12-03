// Open Palms: writes each website form submission into the matching tab.
// Paste into the "Open Palms Submissions" sheet: Extensions > Apps Script.

// Column headers the script keeps in row 1 of each tab.
const HEADERS = {
  "Mailing List": ["Submitted at", "Name", "Email", "City", "Status"],
  "Vendors": ["Submitted at", "Business name", "Name", "Email", "What they sell", "Socials and website", "Phone or WhatsApp", "Details"],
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

// Every data tab has a title (row 1) and instructions (row 2) above the table; column headers sit on row HR.
const HR = 4;
const TAB_INFO = {
  "Mailing List": ["Mailing list", [
    "People who tapped Keep me posted on the website.",
    "New sign-ups appear at the bottom by themselves."]],
  "Vendors": ["Vendors", [
    "New applications land here as New. They get a confirmation email automatically.",
    "To decide: click their row, then Open Palms menu > Accept, Waitlist or Decline. It asks before emailing.",
    "Accept emails them their private portal link.",
    "Met someone in person? Open Palms menu > Invite a vendor.",
    "Status, Vendor code, Portal link and Steps done fill in by themselves. Don't edit the code or link."]],
  "Vendor Checklist": ["Vendor checklist", [
    "One row for each step a vendor finishes in their portal.",
    "Their files are emailed to festival@.",
    "Read each step, then type an x in Reviewed.",
    "Steps done on the Vendors tab updates by itself."]],
  "Artists": ["Artists", [
    "Artist applications.",
    "We reach out by Instagram DM. Use the last columns to track who you've contacted."]],
  "Sponsors": ["Sponsors", [
    "Sponsor enquiries.",
    "Reply from festival@ and use the last columns to track each conversation."]],
  "Volunteers": ["Volunteers", [
    "Volunteer sign-ups.",
    "Use the last columns to track who you've placed and where."]],
};
const NOTE_KEEP = ["Don't rename this tab or change the column headers. The website writes to them by name.",
  "Full guide: Open Palms menu > How to use this sheet."];
function tabNote(name) { return TAB_INFO[name][1].concat(NOTE_KEEP).map(function (l) { return "•  " + l; }).join("\n"); }

// Adds the title and instructions above each tab's table, once. Safe to run any time.
function setupTabs() {
  const ss = SpreadsheetApp.getActive();
  Object.keys(TAB_INFO).forEach(function (name) {
    const sh = ss.getSheetByName(name);
    if (!sh) return;
    if (String(sh.getRange(1, 1).getValue()) === TAB_INFO[name][0]) {      // already set up: refresh the note if it changed
      if (String(sh.getRange(2, 1).getValue()) !== tabNote(name)) decorateTab(sh, name);
      lockTop(sh);
      return;
    }
    if (String(sh.getRange(1, 1).getValue()) !== "Submitted at") return;     // unexpected layout: leave it alone
    sh.insertRowsBefore(1, HR - 1);
    decorateTab(sh, name);
  });
}

function decorateTab(sh, name) {
  const all = Math.max(sh.getLastColumn(), 8), box = Math.min(all, 5);
  sh.getRange(1, 1, 3, all).breakApart().setBackground(null).setFontColor("#161412").setFontWeight("normal").setValue("");
  sh.getRange(1, 1, 1, box).merge().setValue(TAB_INFO[name][0]).setFontSize(18).setFontWeight("bold").setVerticalAlignment("middle");
  const lines = TAB_INFO[name][1].length + NOTE_KEEP.length;
  sh.getRange(2, 1, 1, box).merge().setValue(tabNote(name)).setWrap(true).setFontSize(11)
    .setVerticalAlignment("middle").setBackground("#F1EADB");
  sh.setRowHeight(1, 40); sh.setRowHeight(2, 22 * lines + 16); sh.setRowHeight(3, 10);
  sh.setFrozenRows(HR);
  lockTop(sh);
}

// Keeps the title and instructions from being changed by accident: editing them shows a warning first.
function lockTop(sh) {
  const has = sh.getProtections(SpreadsheetApp.ProtectionType.RANGE).some(function (pr) { return pr.getDescription() === "Open Palms instructions"; });
  if (has) return;
  sh.getRange(1, 1, HR - 1, sh.getMaxColumns()).protect().setDescription("Open Palms instructions").setWarningOnly(true);
}

const TEAM_EMAIL = "festival@thetravelingchurch.com";

function doPost(e) {
  // Vendor checklist forms post JSON (fields + uploaded files) straight here, no FormSubmit.
  if (e.postData && e.postData.contents && e.postData.contents.charAt(0) === "{") {
    const body = JSON.parse(e.postData.contents);
    const f = body.fields || {};
    if ((f._honey || [""])[0]) return ContentService.createTextOutput("skip");
    return checklist(f, body.files || []);
  }
  try { setupTabs(); } catch (err) { console.error(err); }
  const p = e.parameters || {};
  const tab = (p._sheet || [""])[0];
  // Phone and WhatsApp arrive as separate fields; they share one column in the sheet.
  const first = function (k) { return (p[k] || [""])[0]; };
  if ((tab === "Vendors" || tab === "Sponsors") && (first("whatsapp") || first("zalo"))) {
    p.phone = [[first("phone"), first("whatsapp") ? "WhatsApp: " + first("whatsapp") : "", first("zalo") ? "Zalo: " + first("zalo") : ""]
      .filter(String).join("\n")];
  }
  if (tab === "Volunteers" && !first("instagram_or_whatsapp")) {
    p.instagram_or_whatsapp = [[["phone", "Phone"], ["whatsapp", "WhatsApp"], ["zalo", "Zalo"], ["instagram", "Instagram"]]
      .filter(function (f) { return first(f[0]); }).map(function (f) { return f[1] + ": " + first(f[0]); }).join("\n")];
  }
  if (tab === "Vendors" && p.dietary && p.dietary.length) {
    // Dietary options share the "What they sell" column.
    p.category = [first("category") + " · " + p.dietary.join(", ")];
  }
  if (tab === "Vendors" && !(p.link || [""])[0]) {
    // Vendor socials arrive as separate fields; they share one column in the sheet.
    p.link = [["facebook", "tiktok", "instagram", "website"].filter(function (k) { return (p[k] || [""])[0]; })
      .map(function (k) { return { facebook: "Facebook", tiktok: "TikTok", instagram: "Instagram", website: "Website" }[k] + ": " + p[k][0]; }).join("\n")];
  }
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
    if (HEADERS[tab]) sheet.getRange(HR, 1, 1, HEADERS[tab].length).setValues([HEADERS[tab]]);
    const row = [new Date()].concat(TABS[tab].map(function (f) {
      return String((p[f] || []).join(", ")).slice(0, 2000);
    }));
    sheet.appendRow(row);
    if (tab === "Vendors") { try { afterApplication(p); } catch (err) { console.error(err); } }
    if (tab === "Sponsors") { try { afterSponsor(p); } catch (err) { console.error(err); } }
  } finally {
    lock.releaseLock();
  }
  try { toListmonk(tab, p); } catch (err) { console.error(err); }
  return ContentService.createTextOutput("ok");
}

function checklist(p, files) {
  try { setupTabs(); } catch (err) { console.error(err); }
  files = files || [];
  files.forEach(function (fl) { (p[fl.field] = p[fl.field] || []).push("(file emailed) " + fl.name); });
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const ss = SpreadsheetApp.getActive();
    let sheet = ss.getSheetByName(CHECKLIST);
    if (!sheet) {
      sheet = ss.insertSheet(CHECKLIST);
      sheet.getRange(HR, 1, 1, CHECKLIST_HEADERS.length).setValues([CHECKLIST_HEADERS])
        .setFontWeight("bold").setBackground("#4FA9E3");
      sheet.setFrozenRows(HR);
      decorateTab(sheet, CHECKLIST);
      sheet.setColumnWidth(7, 520);
    }
    const val = function (k) { return String((p[k] || []).join(", ")); };
    const details = Object.keys(p).filter(function (k) {
      return k.charAt(0) !== "_" && CHECKLIST_FIXED.indexOf(k) < 0 && val(k);
    }).map(function (k) { return k.replace(/_/g, " ") + ": " + val(k); }).join("\n");
    const row = [new Date()].concat(CHECKLIST_FIXED.map(val), [details.slice(0, 5000), ""]);
    sheet.appendRow(row);
    sheet.getRange(sheet.getLastRow(), 7).setWrap(true);
    try { notifyTeam(p, files); } catch (err) { console.error(err); }
    try { afterStep(p); } catch (err) { console.error(err); }
  } finally {
    lock.releaseLock();
  }
  return ContentService.createTextOutput("ok");
}

// ---------------------------------------------------------------- vendor automation
const SITE = "https://openpalmsfestival.com/";
const MAIL = { name: "Open Palms Festival", replyTo: "festival@thetravelingchurch.com" };
const FESTIVAL = "Da Nang 2027";
const STEP_KEYS = ["terms", "menu", "documents", "booth", "payment", "wristbands"];
const STEP_NAMES = {
  terms: ["Đọc và ký", "Read and sign"], menu: ["Thực đơn và giá", "Menu and prices"],
  documents: ["Giấy tờ", "Documents"], booth: ["Nhu cầu gian hàng", "Booth needs"],
  payment: ["Thanh toán phí gian hàng", "Pay your booth fee"], wristbands: ["Thanh toán bằng vòng tay", "Wristband payments"],
};

// Finds a header on row 1 of a tab, adding it at the end if it isn't there. Returns the 1-based column.
function col(sheet, name) {
  const last = Math.max(sheet.getLastColumn(), 1);
  const heads = sheet.getRange(HR, 1, 1, last).getValues()[0];
  const i = heads.indexOf(name);
  if (i > -1) return i + 1;
  sheet.getRange(HR, last + 1).setValue(name).setFontWeight("bold");
  return last + 1;
}

function esc(s) { return String(s || "").replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

// One bilingual email: Vietnamese first, then English.
function send(to, subject, vi, en) {
  if (!to) return;
  const wrap = function (body) { return '<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5;color:#161412;max-width:560px">' + body + "</div>"; };
  const html = wrap(vi) + '<hr style="border:0;border-top:2px dashed #161412;margin:28px 0">' + wrap(en) +
    '<p style="font-family:Arial,sans-serif;font-size:13px;color:#555;margin-top:28px">Open Palms Festival · Da Nang · ' +
    '<a href="' + SITE + '">openpalmsfestival.com</a> · festival@thetravelingchurch.com</p>';
  MailApp.sendEmail({ to: to, subject: subject, htmlBody: html, name: MAIL.name, replyTo: MAIL.replyTo });
}

function btn(href, label) {
  return '<p><a href="' + href + '" style="display:inline-block;background:#161412;color:#F1EADB;padding:12px 20px;text-decoration:none;font-weight:bold;letter-spacing:1px">' + label + "</a></p>";
}

function portalLink(code, business) {
  return SITE + "vendor-portal.html?v=" + encodeURIComponent(code) + "&n=" + encodeURIComponent(business);
}

function stepsDone(code) {
  const sh = SpreadsheetApp.getActive().getSheetByName(CHECKLIST);
  if (!sh || !code || sh.getLastRow() <= HR) return [];
  const rows = sh.getRange(HR + 1, 2, sh.getLastRow() - HR, 3).getValues(); // code, business, step
  const done = [];
  rows.forEach(function (r) { if (String(r[0]) === String(code) && STEP_KEYS.indexOf(r[2]) > -1 && done.indexOf(r[2]) < 0) done.push(r[2]); });
  return STEP_KEYS.filter(function (k) { return done.indexOf(k) > -1; });
}

function missingList(done) {
  const left = STEP_KEYS.filter(function (k) { return done.indexOf(k) < 0; });
  return {
    vi: "<ul>" + left.map(function (k) { return "<li>" + STEP_NAMES[k][0] + "</li>"; }).join("") + "</ul>",
    en: "<ul>" + left.map(function (k) { return "<li>" + STEP_NAMES[k][1] + "</li>"; }).join("") + "</ul>",
    count: left.length,
  };
}

// Called from doPost after a vendor application row is added.
function afterApplication(p) {
  const sh = SpreadsheetApp.getActive().getSheetByName("Vendors");
  const r = sh.getLastRow();
  sh.getRange(r, col(sh, "Status")).setValue("New");
  sh.getRange(r, col(sh, "Festival")).setValue(FESTIVAL);
  col(sh, "Vendor code"); col(sh, "Portal link"); col(sh, "Steps done");
  const name = esc((p.name || [""])[0]), biz = esc((p.business || [""])[0]);
  send((p.email || [""])[0], "Open Palms: đã nhận đơn đăng ký / application received",
    "<p>Chào " + name + ",</p><p>Cảm ơn bạn đã đăng ký gian hàng <b>" + biz + "</b> tại Open Palms. Chúng tôi sẽ xem xét và phản hồi trong vòng 5 ngày.</p>" +
    "<p>Trong lúc chờ, bạn có thể đọc cẩm nang gian hàng:</p>" + btn(SITE + "vendor-pack.html?lang=vi", "Cẩm nang gian hàng"),
    "<p>Hi " + name + ",</p><p>Thanks for applying to sell at Open Palms with <b>" + biz + "</b>. We'll review it and get back to you within 5 days.</p>" +
    "<p>In the meantime, here's the vendor pack:</p>" + btn(SITE + "vendor-pack.html", "Read the vendor pack"));
}

// Called from checklist() after a step row is added.
function afterStep(p) {
  const code = (p.vendor_code || [""])[0], biz = (p.business || [""])[0], step = (p.step || [""])[0];
  const done = stepsDone(code), left = missingList(done);
  const sh = SpreadsheetApp.getActive().getSheetByName("Vendors");
  if (sh && code && sh.getLastRow() > HR) {
    const cCode = col(sh, "Vendor code"), cSteps = col(sh, "Steps done"), cStatus = col(sh, "Status");
    const codes = sh.getRange(HR + 1, cCode, sh.getLastRow() - HR, 1).getValues();
    for (let i = 0; i < codes.length; i++) {
      if (String(codes[i][0]) === String(code)) {
        sh.getRange(i + HR + 1, cSteps).setValue(done.length + "/6: " + done.join(", "));
        const st = String(sh.getRange(i + HR + 1, cStatus).getValue());
        if (["Invited", "Checklist in progress", ""].indexOf(st) > -1) sh.getRange(i + HR + 1, cStatus).setValue(left.count ? "Checklist in progress" : "Checklist done");
        break;
      }
    }
  }
  if (!STEP_NAMES[step]) return;
  const link = portalLink(code, biz), name = esc((p.name || [""])[0]);
  const viLeft = left.count ? "<p>Còn lại:</p>" + left.vi : "<p><b>Bạn đã hoàn thành tất cả các bước.</b> Chúng tôi sẽ gửi vị trí gian hàng khoảng một tháng trước lễ hội.</p>";
  const enLeft = left.count ? "<p>Still to do:</p>" + left.en : "<p><b>You've finished every step.</b> We'll send your booth spot about a month before the festival.</p>";
  send((p.email || [""])[0], "Open Palms: " + STEP_NAMES[step][0] + " / " + STEP_NAMES[step][1] + " ✓",
    "<p>Chào " + name + ",</p><p>Chúng tôi đã nhận <b>" + STEP_NAMES[step][0] + "</b> cho " + esc(biz) + ". Chúng tôi sẽ xem và liên hệ nếu cần thêm thông tin.</p>" + viLeft + btn(link + "&lang=vi", "Mở cổng gian hàng"),
    "<p>Hi " + name + ",</p><p>We've got your <b>" + STEP_NAMES[step][1] + "</b> for " + esc(biz) + ". We'll check it and reach out if we need anything.</p>" + enLeft + btn(link, "Open your vendor portal"));
}

// The portal asks which steps are done, so progress shows on any device.
function doGet(e) {
  const code = (e && e.parameter && e.parameter.v) || "";
  const out = JSON.stringify({ done: code ? stepsDone(code) : [] });
  return ContentService.createTextOutput(out).setMimeType(ContentService.MimeType.JSON);
}

// ---------------------------------------------------------------- team menu in the sheet
function onOpen() {
  try { setupTabs(); } catch (err) { console.error(err); }
  try { buildGuide(false); } catch (err) { console.error(err); }
  SpreadsheetApp.getUi().createMenu("Open Palms")
    .addItem("How to use this sheet", "showGuide")
    .addSeparator()
    .addItem("Invite a vendor (approved in person)", "inviteVendor")
    .addSeparator()
    .addItem("Accept selected vendors", "acceptVendors")
    .addItem("Waitlist selected vendors", "waitlistVendors")
    .addItem("Decline selected vendors", "declineVendors")
    .addSeparator()
    .addItem("Remind vendors with missing steps", "remindVendors")
    .addToUi();
}

function selectedVendorRows() {
  const ss = SpreadsheetApp.getActive(), sh = ss.getActiveSheet(), ui = SpreadsheetApp.getUi();
  if (sh.getName() !== "Vendors") { ui.alert("Go to the Vendors tab and select the vendors' rows first."); return null; }
  const rows = [];
  sh.getActiveRangeList().getRanges().forEach(function (rg) {
    for (let r = rg.getRow(); r < rg.getRow() + rg.getNumRows(); r++) if (r > HR && rows.indexOf(r) < 0) rows.push(r);
  });
  if (!rows.length) { ui.alert("Select at least one vendor row (not the header)."); return null; }
  return { sh: sh, rows: rows };
}

function vendorAt(sh, r) {
  const v = sh.getRange(r, 1, 1, 8).getValues()[0];
  return { business: String(v[1]), name: String(v[2]), email: String(v[3]) };
}

function confirmSend(what, rows, sh) {
  const names = rows.map(function (r) { return "• " + vendorAt(sh, r).business; }).join("\n");
  const ui = SpreadsheetApp.getUi();
  return ui.alert(what + " " + rows.length + " vendor(s) and email them?", names, ui.ButtonSet.YES_NO) === ui.Button.YES;
}

function acceptVendors() {
  const s = selectedVendorRows(); if (!s) return;
  if (!confirmSend("Accept", s.rows, s.sh)) return;
  const cCode = col(s.sh, "Vendor code"), cLink = col(s.sh, "Portal link"), cStatus = col(s.sh, "Status"), cFest = col(s.sh, "Festival");
  col(s.sh, "Steps done");
  s.rows.forEach(function (r) {
    const v = vendorAt(s.sh, r);
    let code = String(s.sh.getRange(r, cCode).getValue());
    if (!code) { code = "DN-" + Utilities.getUuid().replace(/-/g, "").slice(0, 6).toUpperCase(); s.sh.getRange(r, cCode).setValue(code); }
    const link = portalLink(code, v.business);
    s.sh.getRange(r, cLink).setValue(link);
    s.sh.getRange(r, cStatus).setValue("Invited");
    if (!s.sh.getRange(r, cFest).getValue()) s.sh.getRange(r, cFest).setValue(FESTIVAL);
    acceptEmail(v, link);
  });
  SpreadsheetApp.getUi().alert("Done. " + s.rows.length + " vendor(s) accepted and emailed. Their portal links are in the Portal link column.");
}

function waitlistVendors() {
  const s = selectedVendorRows(); if (!s) return;
  if (!confirmSend("Waitlist", s.rows, s.sh)) return;
  const cStatus = col(s.sh, "Status");
  s.rows.forEach(function (r) {
    const v = vendorAt(s.sh, r);
    s.sh.getRange(r, cStatus).setValue("Waitlist");
    send(v.email, "Open Palms: danh sách chờ / waitlist",
      "<p>Chào " + esc(v.name) + ",</p><p>Cảm ơn <b>" + esc(v.business) + "</b> đã đăng ký. Hiện các vị trí cho loại hàng của bạn đã đủ, nên chúng tôi đưa bạn vào danh sách chờ. Nếu có chỗ trống, chúng tôi sẽ liên hệ ngay.</p>",
      "<p>Hi " + esc(v.name) + ",</p><p>Thanks for applying with <b>" + esc(v.business) + "</b>. The spots for what you sell are full for now, so we've put you on the waitlist. If a spot opens, you'll hear from us first.</p>");
  });
  SpreadsheetApp.getUi().alert("Done. " + s.rows.length + " vendor(s) waitlisted and emailed.");
}

function declineVendors() {
  const s = selectedVendorRows(); if (!s) return;
  if (!confirmSend("Decline", s.rows, s.sh)) return;
  const cStatus = col(s.sh, "Status");
  s.rows.forEach(function (r) {
    const v = vendorAt(s.sh, r);
    s.sh.getRange(r, cStatus).setValue("Declined");
    send(v.email, "Open Palms: kết quả đăng ký / your application",
      "<p>Chào " + esc(v.name) + ",</p><p>Cảm ơn <b>" + esc(v.business) + "</b> đã đăng ký. Lần này chúng tôi chưa thể dành chỗ cho bạn, vì số gian hàng có hạn. Chúng tôi rất mong bạn đăng ký lại ở lễ hội sau.</p>",
      "<p>Hi " + esc(v.name) + ",</p><p>Thank you for applying with <b>" + esc(v.business) + "</b>. We can't offer you a spot this time, as space is limited. We'd love you to apply again next year.</p>");
  });
  SpreadsheetApp.getUi().alert("Done. " + s.rows.length + " vendor(s) declined and emailed.");
}

function remindVendors() {
  const sh = SpreadsheetApp.getActive().getSheetByName("Vendors"), ui = SpreadsheetApp.getUi();
  if (!sh || sh.getLastRow() <= HR) { ui.alert("No vendors yet."); return; }
  const cCode = col(sh, "Vendor code"), cStatus = col(sh, "Status");
  const due = [];
  for (let r = HR + 1; r <= sh.getLastRow(); r++) {
    const st = String(sh.getRange(r, cStatus).getValue()), code = String(sh.getRange(r, cCode).getValue());
    if (code && (st === "Invited" || st === "Checklist in progress")) {
      const left = missingList(stepsDone(code));
      if (left.count) due.push({ r: r, code: code, left: left });
    }
  }
  if (!due.length) { ui.alert("Everyone accepted is up to date. No reminders to send."); return; }
  const names = due.map(function (d) { return "• " + vendorAt(sh, d.r).business + " (" + d.left.count + " left)"; }).join("\n");
  if (ui.alert("Send reminders to " + due.length + " vendor(s)?", names, ui.ButtonSet.YES_NO) !== ui.Button.YES) return;
  due.forEach(function (d) {
    const v = vendorAt(sh, d.r), link = portalLink(d.code, v.business);
    send(v.email, "Open Palms: còn " + d.left.count + " bước / " + d.left.count + " steps left",
      "<p>Chào " + esc(v.name) + ",</p><p>Nhắc nhẹ: <b>" + esc(v.business) + "</b> còn vài bước cần hoàn thành:</p>" + d.left.vi + btn(link + "&lang=vi", "Mở cổng gian hàng"),
      "<p>Hi " + esc(v.name) + ",</p><p>A quick reminder: <b>" + esc(v.business) + "</b> still has a few steps to finish:</p>" + d.left.en + btn(link, "Open your vendor portal"));
  });
  ui.alert("Done. " + due.length + " reminder(s) sent.");
}

// Emails the team every checklist step, with the vendor's files attached.
function notifyTeam(p, files) {
  const v = function (k) { return String((p[k] || []).join(", ")); };
  const step = v("step"), biz = v("business") || "(no business name)";
  const rows = Object.keys(p).filter(function (k) { return k.charAt(0) !== "_" && v(k); }).map(function (k) {
    return '<tr><td style="padding:6px 10px;border:1px solid #ccc;font-weight:bold;vertical-align:top">' + esc(k.replace(/_/g, " ")) +
      '</td><td style="padding:6px 10px;border:1px solid #ccc;white-space:pre-wrap">' + esc(v(k)) + "</td></tr>";
  }).join("");
  const attachments = files.map(function (fl) {
    return Utilities.newBlob(Utilities.base64Decode(fl.data), fl.type || "application/octet-stream", fl.name);
  });
  const opts = {
    to: TEAM_EMAIL, subject: "Vendor checklist: " + step + " (" + biz + ")", name: MAIL.name,
    htmlBody: '<p style="font-family:Arial,sans-serif">' + esc(biz) + " sent <b>" + esc(step) + "</b>. It's also in the Vendor Checklist tab.</p>" +
      '<table style="font-family:Arial,sans-serif;font-size:14px;border-collapse:collapse">' + rows + "</table>",
    attachments: attachments,
  };
  if (v("email")) opts.replyTo = v("email");
  MailApp.sendEmail(opts);
}

function acceptEmail(v, link) {
  send(v.email, "Open Palms: bạn đã được chọn! / You're in!",
      "<p>Chào " + esc(v.name) + ",</p><p>Chúc mừng! <b>" + esc(v.business) + "</b> đã được chọn bán hàng tại Open Palms Đà Nẵng.</p>" +
      "<p>Bước tiếp theo: mở cổng gian hàng riêng của bạn và hoàn thành 6 bước (ký điều khoản, thực đơn, giấy tờ, nhu cầu gian hàng, thanh toán, vòng tay). Hãy giữ đường dẫn này, đây là trang riêng của bạn.</p>" +
      btn(link + "&lang=vi", "Mở cổng gian hàng") + '<p>Cẩm nang gian hàng: <a href="' + SITE + 'vendor-pack.html?lang=vi">' + SITE + "vendor-pack.html</a></p>",
      "<p>Hi " + esc(v.name) + ",</p><p>Good news: <b>" + esc(v.business) + "</b> is in. You're selling at Open Palms Da Nang.</p>" +
      "<p>Next, open your private vendor portal and work through the 6 steps: sign the terms, menu, documents, booth needs, payment and wristbands. Keep this link; it's your own page.</p>" +
      btn(link, "Open your vendor portal") + '<p>Vendor pack: <a href="' + SITE + 'vendor-pack.html">' + SITE + "vendor-pack.html</a></p>");
}

// For vendors approved in person: no application needed. Asks for their details,
// adds them to the Vendors tab, makes their portal link and (if an email is given) sends it.
function inviteVendor() {
  const ui = SpreadsheetApp.getUi();
  const ask = function (q, hint) {
    const r = ui.prompt("Invite a vendor", q + (hint ? "\n\n" + hint : ""), ui.ButtonSet.OK_CANCEL);
    return r.getSelectedButton() === ui.Button.OK ? r.getResponseText().trim() : null;
  };
  const business = ask("Business name"); if (!business) return;
  const name = ask("Contact name"); if (name === null) return;
  const email = ask("Their email", "Leave it blank to just get the link and send it yourself (Zalo, WhatsApp…)."); if (email === null) return;
  const what = ask("What they sell", "For example: Food and drink, Makers and merch."); if (what === null) return;
  const sh = SpreadsheetApp.getActive().getSheetByName("Vendors");
  sh.appendRow([new Date(), business, name, email, what, "", "", "Invited in person"]);
  const r = sh.getLastRow();
  const code = "DN-" + Utilities.getUuid().replace(/-/g, "").slice(0, 6).toUpperCase();
  const link = portalLink(code, business);
  sh.getRange(r, col(sh, "Vendor code")).setValue(code);
  sh.getRange(r, col(sh, "Portal link")).setValue(link);
  sh.getRange(r, col(sh, "Status")).setValue("Invited");
  sh.getRange(r, col(sh, "Festival")).setValue(FESTIVAL);
  col(sh, "Steps done");
  if (email) acceptEmail({ business: business, name: name, email: email }, link);
  ui.alert(business + " is in.", (email ? "Their portal link was emailed to " + email + ".\n\n" : "") + "Portal link (also saved in the sheet):\n" + link, ui.ButtonSet.OK);
}

// ---------------------------------------------------------------- "How to use" tab
const GUIDE = "How to use";
const GUIDE_ROWS = [
  ["# Open Palms Submissions: how to use"],
  ["Every form on openpalmsfestival.com fills this sheet by itself. You only act where it says YOU."],
  [""],
  ["# The tabs"],
  ["Mailing List: people who tapped \"Keep me posted\"."],
  ["Vendors: vendor applications, plus everyone you accept or invite. Status shows where each one is."],
  ["Vendor Checklist: one row for every step a vendor finishes in their portal."],
  ["Artists, Sponsors, Volunteers: their applications."],
  [""],
  ["# A vendor applies"],
  ["1. They land in Vendors as New and get a confirmation email automatically."],
  ["2. YOU: click their row (or several), then Open Palms menu > Accept, Waitlist or Decline. It asks before sending anything."],
  ["3. Accept makes their vendor code and private portal link, saves both in the row, and emails them the link."],
  [""],
  ["# You approved someone in person"],
  ["YOU: Open Palms menu > Invite a vendor. Type their business, name, email and what they sell."],
  ["Leave the email blank to just get the link on screen and send it yourself on Zalo or WhatsApp."],
  [""],
  ["# A vendor works through their checklist"],
  ["Each step adds a row to Vendor Checklist, emails festival@ with any files attached, and emails the vendor what's left."],
  ["Their Steps done column in Vendors updates by itself (for example 3/6). All six done = Checklist done."],
  ["YOU: read each step, then type an x in the Reviewed column. Reply to the vendor if something needs fixing."],
  [""],
  ["# Reminders"],
  ["YOU: Open Palms menu > Remind vendors with missing steps. It lists who gets one before sending."],
  [""],
  ["# Please don't"],
  ["Rename tabs or change the column headers: the website writes to them by name."],
  ["Delete or edit Vendor code or Portal link: they tie each vendor to their steps."],
  [""],
  ["# Good to know"],
  ["The Open Palms menu appears a few seconds after the sheet opens. The first time you use it, Google asks you to allow it."],
  ["Times are Vietnam time. Emails go out from your account as Open Palms Festival; replies go to festival@."],
  ["Full process: https://claude.ai/artifact/PCeH5exqVXnP3vQsmAZG3L"],
];

function buildGuide(force) {
  const ss = SpreadsheetApp.getActive();
  let sh = ss.getSheetByName(GUIDE);
  if (sh && !force) return sh;
  if (!sh) sh = ss.insertSheet(GUIDE, 0);
  sh.clear();
  sh.getRange(1, 1, GUIDE_ROWS.length, 1).setValues(GUIDE_ROWS.map(function (r) { return [String(r[0]).replace(/^# /, "")]; }));
  sh.setColumnWidth(1, 900);
  sh.getRange(1, 1, GUIDE_ROWS.length, 1).setWrap(true).setVerticalAlignment("middle").setFontSize(11);
  GUIDE_ROWS.forEach(function (r, i) {
    if (String(r[0]).indexOf("# ") === 0) sh.getRange(i + 1, 1).setFontWeight("bold").setFontSize(i === 0 ? 16 : 13).setBackground(i === 0 ? "#FFD23F" : "#F1EADB");
  });
  sh.setTabColor("#161412");
  sh.hideColumns(2, sh.getMaxColumns() - 1);
  sh.setFrozenRows(1);
  return sh;
}

function showGuide() {
  const sh = buildGuide(false);
  SpreadsheetApp.getActive().setActiveSheet(sh);
}

// BEGIN generated by render_email_assets.py
const EMAIL_IMG = {"en--headline": [328, 86], "vi--headline": [456, 86], "en--headline-plain": [195, 86], "vi--headline-plain": [268, 86], "en--your-package": [191, 42], "vi--your-package": [167, 42], "en--next": [256, 42], "vi--next": [200, 42], "en--step1": [164, 34], "vi--step1": [192, 34], "en--step2": [318, 34], "vi--step2": [289, 34], "en--step3": [230, 34], "vi--step3": [214, 34], "en--button": [216, 33], "vi--button": [190, 33], "en--submitted": [212, 32], "vi--submitted": [126, 32], "en--received": [194, 32], "vi--received": [186, 32], "en--item-tour-title": [213, 36], "vi--item-tour-title": [337, 36], "en--item-presenting": [313, 36], "vi--item-presenting": [326, 36], "en--item-stage": [154, 36], "vi--item-stage": [194, 36], "en--item-pavilion": [274, 36], "vi--item-pavilion": [262, 36], "en--item-arch": [171, 36], "vi--item-arch": [127, 36], "en--item-wristbands": [138, 36], "vi--item-wristbands": [106, 36], "en--item-water": [172, 36], "vi--item-water": [127, 36], "en--item-shade": [277, 36], "vi--item-shade": [159, 36], "en--item-charging": [235, 36], "vi--item-charging": [207, 36], "en--item-booth": [196, 36], "vi--item-booth": [192, 36], "en--item-screen": [206, 36], "vi--item-screen": [383, 36], "en--item-sunset": [171, 36], "vi--item-sunset": [271, 36], "en--item-interviews": [259, 36], "vi--item-interviews": [274, 36], "en--item-social": [219, 36], "vi--item-social": [280, 36], "en--item-web": [263, 36], "vi--item-web": [207, 36], "en--item-wall": [160, 36], "vi--item-wall": [250, 36]};
const EMAIL_ITEMS = {"Tour title partner": ["tour-title", "Đối tác danh hiệu toàn chuyến"], "Da Nang presenting partner": ["presenting", "Đối tác giới thiệu tại Đà Nẵng"], "Stage naming": ["stage", "Đặt tên sân khấu"], "Prayer Pavilion partner": ["pavilion", "Đối tác Nhà cầu nguyện"], "Entrance arch": ["arch", "Cổng chào"], "Wristbands": ["wristbands", "Vòng tay"], "Water stations": ["water", "Trạm nước"], "Shade and cooling zones": ["shade", "Khu bóng mát"], "Phone charging tent": ["charging", "Lều sạc điện thoại"], "Activation booth": ["booth", "Gian trải nghiệm"], "Stage screen spot": ["screen", "Quảng cáo trên màn hình sân khấu"], "Sunset moment": ["sunset", "Khoảnh khắc hoàng hôn"], "Artist interview series": ["interviews", "Chuỗi phỏng vấn nghệ sĩ"], "Social post bundle": ["social", "Gói bài đăng mạng xã hội"], "Website and newsletter": ["web", "Website và bản tin"], "Sponsor wall": ["wall", "Bức tường nhà tài trợ"]};
// END generated

// Sponsors get a branded confirmation with the package they picked, in the language they used on the page.
function afterSponsor(p) {
  const v = function (k) { return String((p[k] || [""])[0] || ""); };
  try { notifyTeamSponsor(p); } catch (err) { console.error(err); }
  const to = v("email");
  if (!to) return;
  const lang = v("lang") === "vi" ? "vi" : "en";
  const items = v("interest").split(",").map(function (x) { return x.trim(); }).filter(String);
  const subject = lang === "vi"
    ? (items.length ? "Đã gửi gói! Gói tài trợ Open Palms của bạn đã đến tay chúng tôi" : "Đã nhận yêu cầu! Open Palms đã nhận yêu cầu tài trợ của bạn")
    : (items.length ? "Package submitted! Your Open Palms sponsorship is in." : "Enquiry received! We've got your Open Palms enquiry.");
  MailApp.sendEmail({ to: to, name: MAIL.name, replyTo: MAIL.replyTo, subject: subject,
    htmlBody: sponsorEmailHtml(v("name"), v("company"), items, lang) });
}

// Who sponsors deal with. Fill in the name (and an email or phone) and it shows in the confirmation email.
const SPONSOR_CONTACT = { name: "", contact: "" };

function sponsorEmailHtml(name, company, items, lang) {
  lang = lang === "vi" ? "vi" : "en";
  const vi = lang === "vi";
  const INK = "#161412", PAPER = "#F1EADB", TURQ = "#1FB8A6", YEL = "#FFD23F", PINK = "#FF4F93", BLUE = "#4FA9E3";
  const BODY = "font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.5;color:" + INK + ";";
  const FALLBACK = "font-family:Oswald,'Arial Narrow',Impact,Arial,sans-serif;font-weight:700;text-transform:uppercase;color:" + INK + ";";
  // display type is pre-rendered (festival font + texture); alt text keeps it readable if images are off
  const img = function (slug, alt, scale) {
    const sz = EMAIL_IMG[lang + "--" + slug];
    if (!sz) return '<span style="' + FALLBACK + '">' + esc(alt) + '</span>';
    const k = scale || 1, w = Math.round(sz[0] * k), h = Math.round(sz[1] * k);
    return '<img src="' + SITE + 'assets/email/' + lang + '/' + slug + '.png" width="' + w + '" height="' + h + '" alt="' + esc(alt) +
      '" style="display:block;border:0;width:' + w + 'px;max-width:100%;height:auto;' + FALLBACK + 'font-size:' + Math.round(h * .6) + 'px">';
  };
  const T = vi ? {
    tag: "Đã gửi gói!", tagPlain: "Đã nhận yêu cầu!", head: "Chọn đỉnh quá!", headPlain: "Đã nhận!",
    sub: "Bãi biển rộng lắm. Và tên bạn sắp có mặt trên đó.", subPlain: "Yêu cầu của bạn đã đến tay chúng tôi.",
    pkg: "Gói của bạn", next: "Tiếp theo là gì",
    s1: ["Chúng tôi xem qua", "Đội ngũ kiểm tra những vị trí bạn chọn và những gì còn trống."],
    s2: ["Người phụ trách liên hệ bạn", (SPONSOR_CONTACT.name ? esc(SPONSOR_CONTACT.name) + " sẽ sớm liên hệ" : "Họ sẽ sớm liên hệ") + ", trong vòng 2 ngày làm việc, kèm báo giá dành riêng cho gói của bạn."],
    s3: ["Trao đổi và chốt gói", "Mọi vị trí đều ghi rõ bằng văn bản, để bạn biết chính xác mình nhận được gì."],
    contact: "Người phụ trách của bạn", reply: "Muốn thêm hoặc đổi vị trí? Chỉ cần trả lời email này.",
    button: "Xem tất cả vị trí", hi: "Chào", foot: "Lễ hội âm nhạc vì hòa bình giữa các tôn giáo · Đà Nẵng · Mùa hè 2027",
  } : {
    tag: "Package submitted!", tagPlain: "Enquiry received!", head: "Nice picks.", headPlain: "Got it.",
    sub: "The beach is big. Your name is about to be on it.", subPlain: "Your enquiry just landed with us.",
    pkg: "Your package", next: "What happens next",
    s1: ["We look it over", "Our team checks what you picked and what’s still open."],
    s2: ["Your point person reaches out", (SPONSOR_CONTACT.name ? esc(SPONSOR_CONTACT.name) + " will be in touch soon" : "They’ll be in touch soon") + ", within 2 business days, with pricing tailored to your package."],
    s3: ["We talk, you lock it in", "Every placement goes in writing, so you know exactly what you get."],
    contact: "Your point person", reply: "Want to add or swap something? Just reply to this email.",
    button: "See all placements", hi: "Hi", foot: "A music festival for peace between religions · Da Nang · Summer 2027",
  };
  const first = esc(String(name || "").trim().split(" ")[0]);
  const colors = [YEL, TURQ, PINK, BLUE];
  const picks = items.map(function (x, i) {
    const known = EMAIL_ITEMS[x];
    const label = known ? img("item-" + known[0], vi ? known[1] : x) : '<span style="' + FALLBACK + 'font-size:19px">' + esc(x) + '</span>';
    return '<tr><td style="padding:0 0 10px 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:3px solid ' + INK + '" bgcolor="' + colors[i % 4] + '">' +
      '<tr><td style="padding:8px 10px;background:' + colors[i % 4] + '">' + label + '</td>' +
      '<td align="right" width="40" style="padding:8px 16px;background:' + colors[i % 4] + ';' + FALLBACK + 'font-size:20px">&#10003;</td></tr></table></td></tr>';
  }).join("");
  const step = function (n, color, slug, s) {
    return '<tr><td width="44" valign="top" style="padding:0 14px 16px 0"><div style="width:40px;height:40px;line-height:40px;text-align:center;border:3px solid ' + INK + ';background:' + color + ';' + FALLBACK + 'font-size:20px">' + n + '</div></td>' +
      '<td valign="top" style="padding:0 0 16px 0;' + BODY + '">' + img(slug, s[0]) + '<div style="padding:0 0 0 8px">' + s[1] + '</div></td></tr>';
  };
  const half = function (slug, alt) { return img(slug, alt); };
  return '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"></head><body style="margin:0;padding:0;background:' + PAPER + '">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="' + PAPER + '" style="background:' + PAPER + '"><tr><td align="center" style="padding:28px 12px">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px">' +
    '<tr><td style="padding:0 0 18px 0"><img src="' + SITE + 'assets/logo-black.png" alt="Open Palms" height="44" style="display:block;height:44px;width:auto;border:0"></td></tr>' +
    // hero: turquoise with halftone dots, textured headline
    '<tr><td bgcolor="' + TURQ + '" background="' + SITE + 'assets/email/dots.png" style="background:' + TURQ + ' url(' + SITE + 'assets/email/dots.png) repeat;border:3px solid ' + INK + ';padding:28px 22px 30px">' +
    '<table role="presentation" cellpadding="0" cellspacing="0" style="margin:0 0 0 6px"><tr><td bgcolor="' + INK + '" style="background:' + INK + ';padding:4px 8px">' +
      img(items.length ? "submitted" : "received", items.length ? T.tag : T.tagPlain) + '</td></tr></table>' +
    '<div style="margin:14px 0 6px">' + half(items.length ? "headline" : "headline-plain", items.length ? T.head : T.headPlain) + '</div>' +
    '<div style="' + BODY + 'font-size:18px;padding:0 0 0 8px">' + (first ? T.hi + " " + first + ". " : "") + (items.length ? T.sub : T.subPlain) + '</div></td></tr>' +
    // body
    '<tr><td bgcolor="#FFFFFF" style="background:#FFFFFF;border:3px solid ' + INK + ';border-top:0;padding:26px 22px">' +
    (items.length ? '<div style="margin:0 0 12px">' + half("your-package", T.pkg) + (company ? '<div style="' + BODY + 'font-size:14px;padding:0 0 0 8px;color:#555">' + esc(company) + '</div>' : '') + '</div>' +
      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' + picks + '</table>' : '') +
    '<div style="margin:20px 0 14px">' + half("next", T.next) + '</div>' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' +
    step(1, PINK, "step1", T.s1) + step(2, YEL, "step2", T.s2) + step(3, BLUE, "step3", T.s3) + '</table>' +
    (SPONSOR_CONTACT.name ? '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:4px 0 18px;border:3px solid ' + INK + '" bgcolor="' + PAPER + '"><tr><td style="padding:14px 16px;background:' + PAPER + ';' + BODY + '">' +
      '<span style="font-size:12px;letter-spacing:2px;text-transform:uppercase;font-weight:700">' + T.contact + '</span><br><b style="font-size:18px">' + esc(SPONSOR_CONTACT.name) + '</b>' +
      (SPONSOR_CONTACT.contact ? '<br>' + esc(SPONSOR_CONTACT.contact) : '') + '</td></tr></table>' : '') +
    '<p style="' + BODY + 'margin:6px 0 22px">' + T.reply + '</p>' +
    '<a href="' + SITE + 'sponsors.html' + (vi ? '?lang=vi' : '') + '" style="display:inline-block;background:' + INK + ';text-decoration:none;padding:10px 16px">' + half("button", T.button) + '</a>' +
    '</td></tr>' +
    '<tr><td style="padding:18px 4px;' + BODY + 'font-size:13px;color:#555">Open Palms &middot; ' + T.foot + '<br>' +
    '<a href="' + SITE + (vi ? '?lang=vi' : '') + '" style="color:' + INK + '">openpalmsfestival.com</a> &middot; festival@thetravelingchurch.com</td></tr>' +
    '</table></td></tr></table></body></html>';
}

// The team gets every sponsor package at festival@ (replaces the FormSubmit email).
function notifyTeamSponsor(p) {
  const v = function (k) { return String((p[k] || []).join(", ")); };
  const rows = ["company", "name", "email", "phone", "whatsapp", "zalo", "website", "interest", "message", "lang"].filter(function (k) { return v(k); }).map(function (k) {
    return '<tr><td style="padding:6px 10px;border:1px solid #ccc;font-weight:bold;vertical-align:top">' + esc(k === "interest" ? "picked" : k) +
      '</td><td style="padding:6px 10px;border:1px solid #ccc;white-space:pre-wrap">' + esc(v(k)) + "</td></tr>";
  }).join("");
  const opts = { to: TEAM_EMAIL, name: MAIL.name, subject: "New sponsor package: " + (v("company") || v("name") || "(no name)"),
    htmlBody: '<p style="font-family:Arial,sans-serif">A sponsor sent a package. It\'s also in the Sponsors tab.</p><table style="font-family:Arial,sans-serif;font-size:14px;border-collapse:collapse">' + rows + "</table>" };
  if (v("email")) opts.replyTo = v("email");
  MailApp.sendEmail(opts);
}

// ---- Listmonk: welcome email (E8) and language tag for every sign-up ----
// The website also adds each sign-up to its Listmonk list directly; this keeps working without it.
// Needs two Script properties (Project Settings > Script properties): LISTMONK_USER and LISTMONK_TOKEN,
// from an API user made in Listmonk (Users > New, type API).
const LISTMONK = {
  url: "https://wonderful-hawk.pikapod.net",
  lists: { "Mailing List": [1], "Artists": [3], "Vendors": [4], "Sponsors": [6], "Volunteers": [5] },
  welcome: { "Mailing List": { en: 6, vi: 7 } }, // E8 Welcome templates by language, sent once per person
  from: "Open Palms <news@openpalmsfestival.com>"
};

function lmFetch(path, method, body) {
  const pr = PropertiesService.getScriptProperties();
  const user = pr.getProperty("LISTMONK_USER"), token = pr.getProperty("LISTMONK_TOKEN");
  if (!user || !token) throw new Error("Listmonk login is not set in Script properties");
  const opts = { method: method, contentType: "application/json", muteHttpExceptions: true,
    headers: { Authorization: "token " + user + ":" + token } };
  if (body) opts.payload = JSON.stringify(body);
  const res = UrlFetchApp.fetch(LISTMONK.url + path, opts);
  let data = null;
  try { data = JSON.parse(res.getContentText()).data; } catch (e) {}
  return { code: res.getResponseCode(), data: data };
}

function lmFind(email) {
  const q = lmFetch("/api/subscribers?per_page=1&query=" +
    encodeURIComponent("subscribers.email = '" + email.replace(/'/g, "''") + "'"), "get");
  return q.data && q.data.results && q.data.results[0];
}

function toListmonk(tab, p) {
  const lists = LISTMONK.lists[tab];
  if (!lists) return;
  const v = function (k) { return String((p[k] || [""])[0] || "").trim(); };
  const email = v("email").toLowerCase();
  if (!email || email.indexOf("@") < 1) return;
  const name = v("name") || v("contact_name") || v("artist_name") || v("company") || v("business") || email.split("@")[0];
  const extra = { lang: v("lang") || v("_lang") || "en" };
  extra["source_" + tab.toLowerCase().replace(/\s+/g, "_")] = true;
  lmFetch("/api/subscribers", "post", { email: email, name: name, status: "enabled", lists: lists,
    attribs: extra, preconfirm_subscriptions: true });
  const sub = lmFind(email);
  if (!sub) throw new Error("Listmonk: subscriber not found after sign-up");
  const attribs = Object.assign({}, sub.attribs || {}, extra);
  const tpl = (LISTMONK.welcome[tab] || {})[extra.lang === "vi" ? "vi" : "en"];
  if (tpl && !attribs.welcomed) {
    const tx = lmFetch("/api/tx", "post", { subscriber_email: email, template_id: tpl, from_email: LISTMONK.from, content_type: "html" });
    if (tx.code === 200) attribs.welcomed = true;
  }
  const ids = (sub.lists || []).filter(function (l) { return l.subscription_status !== "unsubscribed"; })
    .map(function (l) { return l.id; });
  lists.forEach(function (id) { if (ids.indexOf(id) < 0) ids.push(id); });
  lmFetch("/api/subscribers/" + sub.id, "put", { email: sub.email, name: sub.name || name, status: sub.status,
    lists: ids, attribs: attribs, preconfirm_subscriptions: true });
}

// Run from the editor to check the Listmonk connection. It only reads.
function testListmonk() {
  const r = lmFetch("/api/lists?per_page=all", "get");
  Logger.log(r.code === 200 ? "Connected. Lists: " + r.data.results.map(function (l) { return l.name; }).join(", ") : "Not connected: " + r.code);
}
