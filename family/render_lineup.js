// Render lineup.html to out/lineup-4k.png (3840x2160) and a 1x check image.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const scale = parseFloat(process.argv[2] || '2');
  const out = process.argv[3] || path.join(__dirname, 'out', 'lineup-4k.png');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: scale });
  await p.goto('file://' + path.join(__dirname, 'lineup.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  await (await p.$('#lineup')).screenshot({ path: out });
  await b.close();
  console.log('saved', out);
})();
