// node shot.js <outdir> : screenshots every section of character-sheet.html for checking
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  await p.goto('file://' + __dirname + '/character-sheet.html');
  await p.waitForTimeout(800);
  const secs = await p.$$('section');
  let i = 0;
  for (const s of secs) { await s.screenshot({ path: process.argv[2] + '/s' + (i++) + '.png' }); }
  await b.close();
})();
