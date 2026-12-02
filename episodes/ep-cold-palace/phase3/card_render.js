const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const C=JSON.parse(fs.readFileSync('card.json','utf8'));const scale=+process.argv[2]||2;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:scale});
await p.goto('file://'+path.resolve('pages/card.html'),{waitUntil:'networkidle'}).catch(()=>{});await p.evaluate(()=>document.fonts.ready);
const f0=Math.round(C.t0*30),f1=Math.round((C.t0+C.dur)*30);
for(let f=f0;f<f1;f++){await p.evaluate(T=>window.setT(T),f/30);await p.screenshot({path:'frames/'+String(f).padStart(5,'0')+'.jpg',type:'jpeg',quality:88,clip:{x:0,y:0,width:540,height:960}});}
console.log('card',f1-f0);await b.close();})();
