// Renders clip.html frame by frame (24 fps, 1080x1920) and pipes JPEGs into ffmpeg -> out/clip_silent.mp4
// Usage: node render_clip.js [startSec] [endSec] [out.mp4]   (or: node render_clip.js stills t1,t2,...)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path'), fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(__dirname, 'clip.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(800);
  const stage = await p.$('#stage');
  fs.mkdirSync(path.resolve(__dirname, 'out'), { recursive: true });
  if (process.argv[2] === 'stills') {
    for (const t of process.argv[3].split(',').map(Number)) {
      await p.evaluate(t => seek(t), t);
      await stage.screenshot({ path: path.resolve(__dirname, `out/still_${t}.jpg`), type: 'jpeg', quality: 88 });
    }
    await b.close(); return;
  }
  const total = await p.evaluate(() => TOTAL);
  const t0 = +(process.argv[2] || 0), t1 = Math.min(total, +(process.argv[3] || total));
  const out = path.resolve(__dirname, process.argv[4] || 'out/clip_silent.mp4');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '24', '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round((t1 - t0) * 24); const start = Date.now();
  for (let f = 0; f < n; f++) {
    await p.evaluate(t => seek(t), t0 + f / 24);
    const buf = await stage.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 240 === 0) console.log(`frame ${f}/${n}  ${((Date.now() - start) / 1000).toFixed(0)}s`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  await b.close(); console.log('done', out);
})();
