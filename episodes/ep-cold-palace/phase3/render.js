// node render.js [scale] [shots...]  -> frames/NNNNN.jpg (global frame numbers, 30 fps)
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path');
const TL=JSON.parse(fs.readFileSync('timeline.json','utf8'));
const scale=+process.argv[2]||2; const only=process.argv.slice(3).map(Number);
const shots=TL.shots.filter(s=>!only.length||only.includes(s.n));
fs.mkdirSync('frames',{recursive:true});
(async()=>{const b=await chromium.launch();
 const work=async(queue)=>{const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:scale});
  while(queue.length){const s=queue.shift(); const f0=Math.round(s.t0*30), f1=Math.round(s.t1*30);
   await p.goto('file://'+path.resolve('pages/'+String(s.n).padStart(2,'0')+'.html'),{waitUntil:'networkidle'}).catch(()=>{});
   await p.evaluate(()=>document.fonts.ready);
   for(let f=f0;f<f1;f++){await p.evaluate(T=>window.setT(T),f/30);
     await p.screenshot({path:'frames/'+String(f).padStart(5,'0')+'.jpg',type:'jpeg',quality:88,clip:{x:0,y:0,width:540,height:960}});}
   console.log('shot',s.n,f1-f0,'frames');}
  await p.close();};
 const q=[...shots]; await Promise.all([work(q),work(q),work(q),work(q)]); await b.close();})();
