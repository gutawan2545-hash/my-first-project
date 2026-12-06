// node render_layers.js -> layers/img_XX.png (picture, 2160x3840) + layers/sub_XX.png (subtitle only, transparent)
const {chromium} = require('playwright'); const fs = require('fs');
(async () => {
  fs.mkdirSync('layers', {recursive: true});
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 600, height: 1000}, deviceScaleFactor: 4});
  await p.goto('file://' + __dirname + '/frames.html'); await p.waitForTimeout(1500);
  await p.addStyleTag({content: '/*m*/'});
  await p.evaluate(() => { document.querySelector('style:last-of-type').id = 'mode'; });
  const setMode = css => p.evaluate(c => { document.getElementById('mode').textContent = c; }, css);
  const n = await p.$$eval('svg.f', s => s.length);
  for (let i = 0; i < n; i++) {
    const id = String(i).padStart(2, '0');
    const s = (await p.$$('svg.f'))[i];
    await setMode('.sub{display:none}');
    await s.screenshot({path: `layers/img_${id}.png`});
    const has = await s.evaluate(e => !!e.querySelector(':scope > .sub'));
    if (has) {
      await setMode('svg.f > *:not(.sub){display:none}');
      await s.screenshot({path: `layers/sub_${id}.png`, omitBackground: true});
    }
    process.stdout.write(id + ' ');
  }
  await setMode('');
  await b.close(); console.log('done');
})();
