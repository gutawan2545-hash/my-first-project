"""CSS and player/lighting script reused from the Santa review page (f-string escaped)."""
CSS = r'''
/* VOICE work: a studio pre-production review for the channel owner
   IDEA the animatic reel and production bible of a small 2D film, laid out like a studio review sheet
   PICTURE the playable 9:16 animatic, with subtitles, grain and watermark, in the first screen
   COLOUR one night palette: ink-blue ground #0d0f14 / panel #1b1f2b (house sheet colour), lavender accent #b18cff, subtitle yellow #ffd84a
   TYPE IBM Plex Sans Thai (house font, also all in-frame Thai) + Caveat for Latin handwriting
   LAYOUT laptop: player left, title + decisions right; phone: title, player, decisions, then sections stacked */
:root{{color-scheme:dark;--bg:#0d0f14;--panel:#1b1f2b;--panel2:#151924;--ink:#e3e5ee;--muted:#9a9fb6;--line:#2a2e3a;--acc:#b18cff;--yel:#ffd84a;--ok:#7fd6a6;--warn:#ffb36b}}
*{{box-sizing:border-box;min-width:0}}
html,body{{background:var(--bg);color:var(--ink)}}
body{{margin:0;font:16px/1.6 "IBM Plex Sans Thai","Noto Sans Thai",system-ui,sans-serif;overflow-x:clip}}
.band{{padding-block:clamp(28px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:1240px;margin:0 auto}}
h1{{font-size:clamp(32px,4.4vw,48px);line-height:1.1;letter-spacing:-.01em;margin:0 0 6px;font-weight:700}}
h2{{font-size:clamp(24px,2.6vw,32px);line-height:1.2;margin:0 0 6px;font-weight:700}}
h3{{font-size:17px;margin:0 0 8px;font-weight:500}}
.lede{{color:var(--muted);margin:0 0 18px;max-width:62ch}}
.sec-head{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:8px 24px;margin-bottom:20px}}
.sec-head p{{color:var(--muted);margin:0;max-width:70ch}}
.top{{display:grid;grid-template-columns:minmax(0,420px) minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:start}}
@media(max-width:860px){{.top{{grid-template-columns:minmax(0,1fr)}}.player{{max-width:420px;margin:0 auto;width:100%}}}}
.player{{display:grid;gap:10px}}
.mhead{{display:none}}
@media(max-width:860px){{.mhead{{display:block}}.dh{{display:none}}}}
.stage{{position:relative;aspect-ratio:9/16;background:#000;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px var(--line)}}
.slot{{position:absolute;inset:0;will-change:opacity,transform}}
.slot svg,.overlay{{position:absolute;inset:0;width:100%;height:100%;display:block}}
.overlay{{pointer-events:none;z-index:5}}
.subTH{{font:700 20px "IBM Plex Sans Thai",sans-serif;fill:var(--yel);paint-order:stroke;stroke:#140c18;stroke-width:5px;stroke-linejoin:round}}
.subEN{{font:500 13px Inter,sans-serif;fill:#fff;paint-order:stroke;stroke:#140c18;stroke-width:4px;stroke-linejoin:round}}
.controls{{display:flex;flex-wrap:wrap;align-items:center;gap:8px}}
.btn{{font:500 14px inherit;font-family:inherit;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:10px;min-height:40px;padding:6px 14px;cursor:pointer}}
.btn:hover{{border-color:var(--acc)}}.btn:focus-visible,.chip:focus-visible,.pass:focus-visible{{outline:2px solid var(--acc);outline-offset:2px}}
.btn[aria-pressed=true]{{background:#2a2346;border-color:var(--acc)}}
.btn.main{{background:var(--acc);color:#140c22;border-color:var(--acc);min-width:84px}}
.time{{font-variant-numeric:tabular-nums;color:var(--muted);font-size:14px;margin-left:auto}}
input[type=range]{{width:100%;accent-color:var(--acc);height:28px}}
.chips{{display:flex;flex-wrap:wrap;gap:6px}}
.chip{{font:500 13px Inter,sans-serif;width:34px;height:30px;border-radius:8px;border:1px solid var(--line);background:var(--panel2);color:var(--muted);cursor:pointer}}
.chip.on{{background:#2a2346;color:#fff;border-color:var(--acc)}}
.nowline{{font-size:14px;color:var(--muted);min-height:1.6em}}
.nowline b{{color:var(--ink);font-weight:500}}
.status{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:18px 0 22px}}
.st{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px 14px}}
.st b{{display:block;font-size:22px;line-height:1.2}}.st small{{color:var(--muted);font-size:13px}}
.ask{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 18px}}
.ask h3{{margin-bottom:10px}}
.ask ol{{margin:0;padding-left:1.3em;display:grid;gap:10px}}
.ask li small{{display:block;color:var(--muted);font-size:14px}}
.note{{font-size:14px;color:var(--muted);margin-top:14px}}
.alt{{background:var(--panel2)}}
.timing{{display:grid;gap:8px;margin-bottom:28px}}
.trow{{display:grid;grid-template-columns:minmax(0,260px) minmax(0,1fr) 88px;gap:14px;align-items:center;background:var(--panel);border-radius:10px;padding:10px 14px}}
.tname{{font-size:15px}}.tname small{{display:block;color:var(--muted);font-size:13px}}
.tbar{{height:12px;background:#262b3a;border-radius:6px;overflow:hidden}}.tbar i{{display:block;height:100%;border-radius:6px}}
.tbar i.ok{{background:var(--ok)}}.tbar i.tight{{background:var(--warn)}}
.tval{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}.tval small{{display:block;color:var(--muted);font-size:13px}}
@media(max-width:600px){{.trow{{grid-template-columns:minmax(0,1fr) 70px}}.tbar{{grid-column:1/-1;grid-row:2}}}}
.scroll{{overflow-x:auto}}
table{{width:100%;border-collapse:collapse;font-size:15px}}
th,td{{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}}
th{{color:var(--muted);font-weight:500;font-size:14px}}
.pill{{display:inline-block;font-size:13px;padding:2px 10px;border-radius:999px;white-space:nowrap}}
.p0{{background:#1f3a30;color:var(--ok)}}.p1{{background:#3d2a18;color:var(--warn)}}.p2{{background:#2a2346;color:#cdb8ff}}
@media(max-width:600px){{table{{font-size:14px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}}.stack td{{display:grid;grid-template-columns:72px minmax(0,1fr);gap:10px;border:0;padding:4px 0}}.stack td::before{{content:attr(data-l);color:var(--muted);font-size:13px}}}}
.vo{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px;margin-top:22px}}
.vo div{{background:var(--panel);border-radius:10px;padding:12px 14px;font-size:15px}}.vo b{{color:var(--yel);font-weight:500}}
.cs-grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}}
@media(max-width:900px){{.cs-grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
.cs{{margin:0;display:grid;gap:8px}}.cs svg{{width:100%;display:block;border-radius:10px;box-shadow:0 0 0 1px var(--line)}}
.cs figcaption{{font-size:14px;color:var(--muted)}}.cs figcaption b{{display:block;color:var(--ink);font-weight:500}}
.palette{{display:flex;flex-wrap:wrap;gap:8px 16px;font-size:13px;color:var(--muted);margin-top:16px}}
.palette span{{display:inline-flex;align-items:center;gap:6px}}.palette i{{width:16px;height:16px;border-radius:4px;box-shadow:0 0 0 1px var(--line)}}
.sb-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}}
.shot{{background:var(--panel);border-radius:14px;overflow:hidden;display:grid;grid-template-columns:150px minmax(0,1fr);gap:0}}
.shot .frame{{position:relative;background:#000}}
.shot svg{{width:100%;display:block}}
.guide{{display:none}}.show-guide .guide{{display:inline}}
.playshot{{position:absolute;left:6px;right:6px;bottom:6px;font:500 12px "IBM Plex Sans Thai",sans-serif;color:#fff;background:#120e1ccc;border:1px solid var(--acc);border-radius:8px;padding:4px;cursor:pointer}}
.meta{{padding:12px 14px}}.when{{margin:0 0 2px;font-size:13px;color:var(--acc)}}
.meta dl{{margin:0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 10px;font-size:13.5px;line-height:1.5}}
.meta dt{{color:var(--muted)}}.meta dd{{margin:0}}
@media(min-width:1100px){{.sb-grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}.shot{{grid-template-columns:200px minmax(0,1fr)}}}}
.strip{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px}}
@media(max-width:900px){{.strip{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
.cs-cell{{margin:0;display:grid;gap:8px}}
.cs-thumb{{aspect-ratio:9/16;border-radius:10px;overflow:hidden;position:relative}}
.cs-thumb svg{{position:absolute;inset:-6%;width:112%;height:112%;filter:blur(7px) saturate(1.15)}}
.cs-cell figcaption{{font-size:13.5px;color:var(--muted);display:grid;gap:6px}}.cs-cell b{{color:var(--ink);font-weight:500}}
.sw{{display:flex;gap:4px}}.sw i{{flex:1;height:14px;border-radius:3px}}
.light{{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:clamp(18px,4vw,48px);align-items:start}}
@media(max-width:860px){{.light{{grid-template-columns:minmax(0,1fr)}}.light .lframe{{max-width:380px;margin:0 auto;width:100%}}}}
.lframe{{position:relative;aspect-ratio:9/16;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px var(--line)}}
.lframe svg{{position:absolute;inset:0;width:100%;height:100%}}
.passes{{display:grid;gap:8px;margin:14px 0}}
.pass{{display:grid;grid-template-columns:44px minmax(0,1fr);gap:12px;align-items:center;text-align:left;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px;color:var(--ink);font:inherit;font-size:15px;cursor:pointer}}
.pass small{{display:block;color:var(--muted);font-size:13px}}
.pass .sw2{{width:40px;height:24px;border-radius:12px;background:#30354a;position:relative}}
.pass .sw2::after{{content:"";position:absolute;top:3px;left:3px;width:18px;height:18px;border-radius:50%;background:#8a8fa6;transition:left .15s}}
.pass[aria-pressed=true] .sw2{{background:var(--acc)}}.pass[aria-pressed=true] .sw2::after{{left:19px;background:#fff}}
.next{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}}
.next div{{background:var(--panel);border-radius:12px;padding:14px 16px;font-size:15px}}.next b{{display:block;margin-bottom:4px}}
.next .done{{border-left:3px solid var(--ok)}}.next .wait{{border-left:3px solid var(--acc)}}.next .later{{opacity:.75}}
footer{{color:var(--muted);font-size:13px}}
@media (prefers-reduced-motion:reduce){{svg *{{animation:none!important}}}}
{ANIM_CSS}
'''
JS = r'''<script>
{{
const SH={meta}, SUBS={subs}, TOTAL=60;
const $=s=>document.querySelector(s);
// storyboard frames: static at each shot's key time
document.querySelectorAll('.sbsvg').forEach(s=>{{OH.set(s,+s.dataset.key,{{still:1}});s.pauseAnimations&&s.pauseAnimations();s.classList.add('paused');}});
const src=id=>document.querySelector('.sbsvg[data-sid="'+id+'"]');
// colour script thumbs
document.querySelectorAll('.cs-thumb').forEach(d=>{{const c=src(d.dataset.from).cloneNode(true);c.removeAttribute('data-sid');c.classList.add('paused');c.querySelector('.guide')?.remove();d.appendChild(c);OH.set(c,+c.dataset.key,{{still:1}});}});
// animatic slots
const stage=$('#stage'), over=stage.querySelector('.overlay');
const slots=SH.map(s=>{{const d=document.createElement('div');d.className='slot';d.hidden=true;const c=src(s.id).cloneNode(true);c.classList.remove('sbsvg','paused');c.removeAttribute('data-sid');c.querySelector('.guide')?.remove();d.appendChild(c);stage.insertBefore(d,over);return {{d,svg:c}};}});
let T=0,playing=false,last=0,showSubs=true;
const fmt=t=>Math.floor(t/60)+':'+(t%60).toFixed(1).padStart(4,'0');
function trans(s){{const[k,v]=(s.trans||'cut').split(':');return {{k,d:+v||0}}}}
function subsAt(t){{
  const g=$('#subs');g.innerHTML='';if(!showSubs)return;
  const s=SUBS.find(x=>t>=x[0]&&t<x[1]);if(!s)return;
  const a=Math.min(1,(t-s[0])/.18,(s[1]-t)/.18);
  const th=s[2].split('|'),en=s[3].split('|');
  const h=th.length*27+6+en.length*17;let y=712-h/2+20;
  let out='';th.forEach(l=>{{out+='<text class="subTH" x="270" y="'+y+'" text-anchor="middle"></text>';y+=27}});y+=4;
  en.forEach(l=>{{out+='<text class="subEN" x="270" y="'+y+'" text-anchor="middle"></text>';y+=17}});
  g.innerHTML=out;g.setAttribute('opacity',a.toFixed(2));
  const ts=g.querySelectorAll('text');[...th,...en].forEach((l,i)=>ts[i].textContent=l);
}}
function render(){{
  let i=SH.findIndex(s=>T>=s.t0&&T<s.t1);if(i<0)i=SH.length-1;
  const s=SH[i],lt=T-s.t0,tr=trans(s);
  slots.forEach((x,j)=>{{if(j!==i&&j!==i-1){{x.d.hidden=true}}}});
  const cur=slots[i];cur.d.hidden=false;cur.d.style.zIndex=2;OH.set(cur.svg,lt);
  let p=tr.d?Math.min(1,lt/tr.d):1;const prev=i>0?slots[i-1]:null;
  cur.d.style.opacity=1;cur.d.style.transform='';cur.d.style.filter='';
  if(prev){{
    if(p<1&&tr.k!=='cut'){{prev.d.hidden=false;prev.d.style.zIndex=1;OH.set(prev.svg,SH[i-1].dur+lt);
      const e=OH.E.sine(p);
      if(tr.k==='dis'){{cur.d.style.opacity=e;prev.d.style.transform='';prev.d.style.filter='';prev.d.style.opacity=1}}
      if(tr.k==='whoosh'){{cur.d.style.opacity=e;cur.d.style.transform='scale('+(1.12-.12*e)+')';cur.d.style.filter='blur('+((1-e)*8).toFixed(1)+'px)';
        prev.d.style.transform='scale('+(1+.18*e)+')';prev.d.style.filter='blur('+(e*10).toFixed(1)+'px)';prev.d.style.opacity=1}}
      if(tr.k==='push'){{cur.d.style.opacity=e;prev.d.style.transform='scale('+(1+.9*e)+')';prev.d.style.filter='blur('+(e*6).toFixed(1)+'px)';prev.d.style.opacity=1-e}}
    }}else prev.d.hidden=true;
  }}
  $('#grainR').setAttribute('x',(-80+Math.random()*60).toFixed(0));$('#grainR').setAttribute('y',(-80+Math.random()*60).toFixed(0));
  subsAt(T);
  $('#time').textContent=fmt(T)+' / 1:00';$('#scrub').value=T;
  document.querySelectorAll('.chip').forEach((c,j)=>c.classList.toggle('on',j===i));
  $('#now').innerHTML='';const b=document.createElement('b');b.textContent='ช็อต '+(i+1)+' · ';$('#now').append(b,document.createTextNode(s.title));
}}
function loop(ts){{if(!playing)return;const dt=Math.min(.1,(ts-last)/1000);last=ts;T+=dt;if(T>=TOTAL){{T=TOTAL-0.001;setPlay(false)}}render();requestAnimationFrame(loop)}}
function setPlay(v){{playing=v;$('#play').textContent=v?'หยุด':'เล่น';if(v){{if(T>=TOTAL-0.01)T=0;last=performance.now();requestAnimationFrame(loop)}}}}
$('#play').onclick=()=>setPlay(!playing);
$('#restart').onclick=()=>{{T=0;render();setPlay(true)}};
$('#scrub').oninput=e=>{{T=+e.target.value;render()}};
$('#subsBtn').onclick=e=>{{showSubs=!showSubs;e.target.setAttribute('aria-pressed',showSubs);render()}};
$('#safeBtn').onclick=e=>{{const on=e.target.getAttribute('aria-pressed')!=='true';e.target.setAttribute('aria-pressed',on);$('#safe').setAttribute('display',on?'inline':'none')}};
document.querySelectorAll('.chip').forEach(c=>c.onclick=()=>{{T=+c.dataset.t+.001;render()}});
document.querySelectorAll('.playshot').forEach(c=>c.onclick=()=>{{T=+c.dataset.t+.001;render();$('#player').scrollIntoView({{behavior:'smooth',block:'start'}});setPlay(true)}});
$('#sbGuide').onclick=e=>{{const on=$('#sbgrid').classList.toggle('show-guide');e.target.setAttribute('aria-pressed',on);e.target.textContent=on?'ซ่อนพื้นที่ซับ':'แสดงพื้นที่ซับ'}};
document.addEventListener('keydown',e=>{{if(e.code==='Space'&&e.target===document.body){{e.preventDefault();setPlay(!playing)}}}});
render();
// lighting preview
const lf=$('#lframe');const L=src('s06a').cloneNode(true);L.removeAttribute('data-sid');L.classList.remove('sbsvg','paused');L.querySelector('.guide')?.remove();lf.appendChild(L);OH.set(L,4.2,{{still:1}});
const filtered=[...L.querySelectorAll('[filter^="url(#lit"]')].map(el=>[el,el.getAttribute('filter')]);
const PASSES=[
 ['key','แสงหลักและแสงสะท้อน','จันทร์จากหน้าต่าง ไฟเตาผิงนอกเฟรมขวา',()=>L.querySelectorAll('.pass-key')],
 ['rim','Rim light และ AO ของตัวละคร','ขอบฟ้าแยกซานต้าออกจากฉาก ขอบล่างรับแสงอุ่นจากเตา เงาจาง ๆ ตามซอก',null],
 ['contact','Contact shadow','เงานุ่มตรงจุดที่ของแตะพื้นหรือแตะกัน',()=>L.querySelectorAll('.pass-contact,.pass-shadow')],
 ['vol','Volumetric และฝุ่น','ลำแสงจันทร์กับฝุ่นลอยทั้งแบบคมและแบบเบลอ',()=>L.querySelectorAll('.pass-vol')],
 ['grade','Grade และเกรนฟิล์ม','ปรับโทนฟ้าเย็น ขอบภาพมืด และเม็ดเกรน',()=>L.querySelectorAll('.pass-grade')]];
const pbox=$('#passes');
PASSES.forEach(([k,n,d,f])=>{{const b=document.createElement('button');b.type='button';b.className='pass';b.setAttribute('aria-pressed','true');b.dataset.k=k;
  b.innerHTML='<span class="sw2"></span><span><span class="n"></span><small></small></span>';b.querySelector('.n').textContent=n;b.querySelector('small').textContent=d;
  b.onclick=()=>{{const on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);apply(k,on,f)}};pbox.appendChild(b)}});
function apply(k,on,f){{if(k==='rim'){{filtered.forEach(([el,v])=>on?el.setAttribute('filter',v):el.removeAttribute('filter'));return}}f().forEach(el=>el.setAttribute('display',on?'inline':'none'))}}
$('#allOff').onclick=()=>{{pbox.querySelectorAll('.pass').forEach(b=>{{b.setAttribute('aria-pressed','false');const P=PASSES.find(p=>p[0]===b.dataset.k);apply(P[0],false,P[3])}})}};
}}
'''
