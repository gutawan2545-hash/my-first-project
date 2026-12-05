// Renders the 4 sample frames of artdirection.html to out/sample_<code>.jpg at exactly 2160x3840 (4x the 540x960 design).
// usage: python3 build_artdir.py && node render_samples.js
const {chromium} = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const dir = __dirname, out = path.join(dir, 'out');
  fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 900, height: 1100}, deviceScaleFactor: 4});
  await p.goto('file://' + path.join(dir, 'artdirection.html'));
  await p.waitForTimeout(1500);
  const codes = await p.$$eval('.sample .code', els => els.map(e => e.textContent));
  const frames = await p.$$('.sample .frame svg');
  for (let i = 0; i < frames.length; i++) {
    await frames[i].evaluate(el => { el.style.width = '540px'; el.style.height = '960px'; el.style.borderRadius = '0'; el.style.boxShadow = 'none'; el.scrollIntoView(); });
    const bb = await frames[i].boundingBox();
    await p.screenshot({path: path.join(out, `sample_${codes[i]}.jpg`), type: 'jpeg', quality: 92,
                        clip: {x: Math.round(bb.x), y: Math.round(bb.y), width: 540, height: 960}});
  }
  await b.close();
  console.log('rendered', frames.length);
})();
