// node zoom.js <out.png> <css selector> [scale] : close look at one element of character-sheet.html
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: +(process.argv[4] || 2) });
  await p.goto('file://' + __dirname + '/character-sheet.html');
  await p.waitForTimeout(500);
  await (await p.$(process.argv[3])).screenshot({ path: process.argv[2] });
  await b.close();
})();
