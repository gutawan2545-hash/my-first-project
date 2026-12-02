// node render.js out_dir file1.svg [file2.svg ...]  -> out_dir/<name>.jpg (1080x1920)
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{const [out,...files]=process.argv.slice(2); fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch(); const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
for(const f of files){const svg=fs.readFileSync(f,'utf8');
await p.setContent('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;600;700&family=Inter:wght@500;600&display=swap"><style>html,body{margin:0;background:#000}svg{display:block}</style>'+svg,{waitUntil:'networkidle'}).catch(()=>{});
await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(out,path.basename(f).replace(/\.svg$/,'.jpg')),type:'jpeg',quality:86,clip:{x:0,y:0,width:540,height:960}});}
await b.close();})();
