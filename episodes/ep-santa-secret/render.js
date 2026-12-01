// node render.js W K : renders frames f where f % W == K into fr/NNNNN.jpg (1080x1920 @24fps)
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [W, K] = [+(process.argv[2] || 1), +(process.argv[3] || 0)];
  const TL = JSON.parse(fs.readFileSync('timeline.json')); const N = Math.round(TL.total * 24);
  fs.mkdirSync('fr', { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  p.on('pageerror', e => console.log('PAGE ERROR', e.message));
  await p.goto('file://' + process.cwd() + '/clip.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1500);
  for (let f = K; f < N; f += W) {
    const out = `fr/${String(f).padStart(5, '0')}.jpg`; if (fs.existsSync(out)) continue;
    await p.evaluate(([t, f]) => window.setT(t, f), [f / 24, f]);
    await p.screenshot({ path: out, type: 'jpeg', quality: 92, clip: { x: 0, y: 0, width: 540, height: 960 } });
    if (f % 120 === K) console.log('worker', K, 'frame', f, '/', N);
  }
  await b.close();
})();
