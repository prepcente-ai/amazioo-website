// Amazioo chat logger: receives questions and leads from the website chat
// and writes them to the "Amazioo Chat Leads" Google Sheet.
const SHEET_ID = '1BWj6-GLN7A1Xpy8Q3skqZE9YR4JjOgcKORwUSMpB_7w';
const TAB = 'Chat Leads';
const HEAD = ['Time', 'Session', 'Type', 'Name', 'Email', 'WhatsApp', 'Question / message',
  'Searching for (topic)', 'Page', 'Timezone', 'Language', 'Device'];

function sheet_() {
  const ss = SpreadsheetApp.openById(SHEET_ID);
  let sh = ss.getSheetByName(TAB);
  if (!sh) { sh = ss.getSheets()[0]; sh.setName(TAB); }
  if (sh.getLastRow() === 0) {
    sh.appendRow(HEAD);
    sh.getRange(1, 1, 1, HEAD.length).setFontWeight('bold').setBackground('#07070f').setFontColor('#ffffff');
    sh.setFrozenRows(1);
    [160, 110, 80, 150, 210, 150, 360, 260, 200, 140, 90, 90].forEach(function (w, i) { sh.setColumnWidth(i + 1, w); });
  }
  return sh;
}

function setup() {
  SpreadsheetApp.openById(SHEET_ID).rename('Amazioo Chat Leads');
  sheet_();
}

function clean_(v) {
  return String(v == null ? '' : v).slice(0, 600).replace(/^[=+\-@]/, "'$&");
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const d = JSON.parse(e.postData.contents);
    const sh = sheet_();
    if (d.type === 'lead') {
      const n = sh.getLastRow();
      if (n > 1) {
        const sessions = sh.getRange(2, 2, n - 1, 1).getValues();
        for (let i = 0; i < sessions.length; i++) {
          if (sessions[i][0] === d.session) {
            sh.getRange(i + 2, 4, 1, 3).setValues([[clean_(d.name), clean_(d.email), clean_(d.phone)]]);
          }
        }
      }
    }
    sh.appendRow([new Date(), clean_(d.session), clean_(d.type), clean_(d.name), clean_(d.email), clean_(d.phone),
      clean_(d.text), clean_(d.topic), clean_(d.page), clean_(d.tz), clean_(d.lang), clean_(d.device)]);
    if (d.type === 'lead') sh.getRange(sh.getLastRow(), 1, 1, HEAD.length).setBackground('#dcfce7');
    return ContentService.createTextOutput('ok');
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return ContentService.createTextOutput('Amazioo chat logger is running');
}
