"""Builds clip.html: a single 540x960 stage driven by window.setT(T) for frame-exact rendering
(CSS animations are paused and seeked, so every frame is deterministic)."""
import json
from kit import DEFS
from shots import SHOTS
from css import ANIM_CSS
TL = json.load(open('timeline.json'))
B = {s['id']: s for s in SHOTS}
slots = ''.join(f'<div class="slot" hidden><svg viewBox="0 0 540 960" data-cam="{B[s["id"]]["cam"]}" data-dur="{s["dur"]}"><g clip-path="url(#frame)">{B[s["id"]]["body"]}</g></svg></div>' for s in TL['shots'])
page = f'''<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700&family=Inter:wght@500;600&family=Caveat:wght@500;600&display=swap" rel="stylesheet">
<style>html,body{{margin:0;background:#000}}#stage{{position:relative;width:540px;height:960px;overflow:hidden}}
.slot{{position:absolute;inset:0}}.slot svg,.overlay{{position:absolute;inset:0;width:100%;height:100%}}.overlay{{z-index:5}}
.subTH{{font:700 20px "IBM Plex Sans Thai",sans-serif;fill:#ffd84a;paint-order:stroke;stroke:#140c18;stroke-width:5px;stroke-linejoin:round}}
.subEN{{font:500 13px Inter,sans-serif;fill:#fff;paint-order:stroke;stroke:#140c18;stroke-width:4px;stroke-linejoin:round}}
{ANIM_CSS}</style>{DEFS}
<div id="stage">{slots}<svg class="overlay" viewBox="0 0 540 960"><rect id="grainR" x="-80" y="-80" width="700" height="1120" filter="url(#grain)" opacity=".06" style="mix-blend-mode:screen"/>
<g transform="translate(504,40) scale(.62)" opacity=".85"><ellipse rx="20" ry="15" fill="#7a1fff"/><path d="M -15,0 C -8,-8.5 8,-8.5 15,0 C 8,8.5 -8,8.5 -15,0 Z" fill="#05040a"/><circle r="4.2" fill="#d6b0ff"/></g><g id="subs"></g></svg></div>
<script>{open('anim.js').read()}</script>
<script>
const TL={json.dumps(TL, ensure_ascii=False)};
const slots=[...document.querySelectorAll('.slot')].map(d=>({{d,svg:d.querySelector('svg')}}));
function seek(svg,t){{for(const a of svg.getAnimations({{subtree:true}})){{a.pause();a.currentTime=t*1000}}}}
function subs(t){{const g=document.getElementById('subs');g.innerHTML='';const s=TL.subs.find(x=>t>=x[0]&&t<x[1]);if(!s)return;
 const a=Math.min(1,(t-s[0])/.15,(s[1]-t)/.15);const th=s[2].split('|'),en=s[3].split('|');const h=th.length*27+6+en.length*17;let y=712-h/2+20,o='';
 th.forEach(()=>{{o+='<text class="subTH" x="270" y="'+y+'" text-anchor="middle"></text>';y+=27}});y+=4;en.forEach(()=>{{o+='<text class="subEN" x="270" y="'+y+'" text-anchor="middle"></text>';y+=17}});
 g.innerHTML=o;g.setAttribute('opacity',a.toFixed(2));const ts=g.querySelectorAll('text');[...th,...en].forEach((l,i)=>ts[i].textContent=l)}}
let seed=1;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
window.setT=function(T,f){{
 const SH=TL.shots;let i=SH.findIndex(s=>T>=s.t0&&T<s.t1);if(i<0)i=SH.length-1;
 const s=SH[i],lt=T-s.t0,[k,v]=(s.trans||'cut').split(':'),d=+v||0;
 slots.forEach((x,j)=>{{if(j!==i&&j!==i-1)x.d.hidden=true}});
 const cur=slots[i];cur.d.hidden=false;cur.d.style.zIndex=2;cur.d.style.opacity=1;cur.d.style.transform='';cur.d.style.filter='';
 OH.set(cur.svg,lt);seek(cur.svg,T);
 const prev=i>0?slots[i-1]:null,p=d?Math.min(1,lt/d):1;
 if(prev){{if(p<1&&k!=='cut'){{prev.d.hidden=false;prev.d.style.zIndex=1;OH.set(prev.svg,SH[i-1].dur+lt);seek(prev.svg,T);const e=OH.E.sine(p);
   prev.d.style.opacity=1;prev.d.style.transform='';prev.d.style.filter='';
   if(k==='dis')cur.d.style.opacity=e;
   if(k==='whoosh'){{cur.d.style.opacity=e;cur.d.style.transform='scale('+(1.12-.12*e)+')';cur.d.style.filter='blur('+((1-e)*8).toFixed(1)+'px)';prev.d.style.transform='scale('+(1+.18*e)+')';prev.d.style.filter='blur('+(e*10).toFixed(1)+'px)'}}
   if(k==='push'){{cur.d.style.opacity=e;prev.d.style.transform='scale('+(1+.9*e)+')';prev.d.style.filter='blur('+(e*6).toFixed(1)+'px)';prev.d.style.opacity=1-e}}
 }}else prev.d.hidden=true}}
 seed=(f||0)+11;const g=document.getElementById('grainR');g.setAttribute('x',(-80+rnd()*60).toFixed(0));g.setAttribute('y',(-80+rnd()*60).toFixed(0));
 subs(T);
}};
</script>'''
open('clip.html', 'w').write(page); print('clip.html', len(page) // 1024, 'KB')
