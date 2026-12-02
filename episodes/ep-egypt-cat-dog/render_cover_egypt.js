// Renders cover_egypt.html to ../../out/cover_egypt.png at 1080x1920
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  fs.mkdirSync(require('path').resolve(__dirname,'../../out'), { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/cover_egypt.html');
  await p.waitForFunction(() => document.body.dataset.ready === '1', null, { timeout: 15000 });
  const over = await p.evaluate(() => document.body.dataset.overflow || '');
  if (over) console.log('WARNING: title overflows right margin:', over);
  await (await p.$('#cover')).screenshot({ path: require('path').resolve(__dirname,'../../out/cover_egypt.png') });
  const fam = await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.weight).join(', '));
  console.log('fonts:', fam || 'fallback');
  await b.close();
})();
