const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto('file://'+__dirname+'/preview.html');await p.waitForTimeout(1800);
await p.screenshot({path:process.argv[2],fullPage:true});
const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.waitForTimeout(500);console.log('errors',errs);await b.close();})();
