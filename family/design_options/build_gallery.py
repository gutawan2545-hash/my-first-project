"""Build gallery.html — compare the five native-SVG design options for Ruoxi.
Run: python3 build_gallery.py"""
import html, os
from ruoxi_vector import build, OPTIONS, EXPRS, EXPR_TH, GROUND, CX

HERE = os.path.dirname(os.path.abspath(__file__))


def svg(inner, vb="0 0 300 600", cls="", extra_attr=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" class="{cls}" {extra_attr}>{inner}</svg>'


def head_vb(S, pad=40):
    h = S["head"]
    x = CX - h["rx"] - pad
    y = h["cy"] - h["top"] - pad - 6
    w = (h["rx"] + pad) * 2
    return f"{x:.0f} {y:.0f} {w:.0f} {w:.0f}"


def palette(S):
    keys = [("skin", "ผิว"), ("skin_sh", "ผิวเงา"), ("hair", "ผม"), ("sweater", "เสื้อ"), ("pattern", "ลายเสื้อ"),
            ("skirt", "กระโปรง"), ("bow", "โบว์"), ("ink", "เส้น")]
    return "".join(f'<li><i style="background:{S[k]}"></i><span>{t}<br><code>{S[k]}</code></span></li>' for k, t in keys)


def section(key):
    S = OPTIONS[key]
    h = S["head"]
    inner, geo, piv = build(key, f"o{key}f")
    full_markup = svg(inner + geo, cls="art full", extra_attr=f'data-src="{key}"')
    close, _, _ = build(key, f"o{key}c")
    sil, _, _ = build(key, f"o{key}s")
    con, geo2, _ = build(key, f"o{key}g")
    exprs = []
    for e in EXPRS:
        inn, _, _ = build(key, f"o{key}x{e}", expr=e)
        exprs.append(f'<figure class="ex">{svg(inn, head_vb(S, 30), "art")}<figcaption>{EXPR_TH[e]}</figcaption></figure>')
    top = h["cy"] - h["top"] - 12
    heads = (GROUND - top) / (h["top"] + h["bot"])
    src_inner, src_geo, _ = build(key, f"src{key}")
    source = html.escape(svg(src_inner, extra_attr='width="300" height="600"'))
    n_pieces = inner.count('class="piece"')
    n_joints = inner.count('class="rig"')
    return f"""
<section class="opt" id="option-{key.lower()}">
  <header><span class="letter">{key}</span><div><h2>{S['title']}</h2><p>{S['th']}</p>
  <p class="stats">สูง {heads:.1f} หัว · เส้นขอบ {('ไม่มี (ใช้สีเงาของชิ้นเป็นขอบ)' if S['outline']=='self' else f"{S['sw']} px สี {S['ink']}")} · {n_pieces} ชิ้นส่วน · {n_joints} จุดหมุน</p></div></header>
  <div class="views">
    <figure class="v-full"><div class="panel">{full_markup}</div><figcaption>เต็มตัว</figcaption></figure>
    <figure><div class="panel">{svg(close + geo.replace('class="geo"', 'class="geo"'), head_vb(S), "art")}</div><figcaption>ใบหน้า</figcaption></figure>
    <figure><div class="panel">{svg(sil, cls="art sil")}</div><figcaption>Silhouette</figcaption></figure>
    <figure><div class="panel">{svg('<g opacity="0.22">' + con + '</g>' + geo2.replace('class="geo"', 'class="geo on"'), cls="art")}</div><figcaption>โครงสร้างเรขาคณิตและจุดหมุน</figcaption></figure>
  </div>
  <h3>สีหน้า</h3><div class="exprs">{''.join(exprs)}</div>
  <div class="two">
    <div><h3>ชิ้นส่วน Vector แยก</h3><div class="parts" data-for="{key}"></div></div>
    <div><h3>ชุดสี</h3><ul class="pal">{palette(S)}</ul>
      <details><summary>SVG source (ท่าปกติ)</summary><button type="button" class="copy" data-k="{key}">Copy</button><pre id="src-{key}">{source}</pre></details></div>
  </div>
</section>"""


def build_page():
    compare = []
    for k, S in OPTIONS.items():
        inner, geo, _ = build(k, f"cmp{k}")
        compare.append(f'<a href="#option-{k.lower()}" class="cmp"><div class="panel">{svg(inner + geo, cls="art")}</div><b>{k}</b><span>{S["title"]}</span></a>')
    sections = "".join(section(k) for k in OPTIONS)
    page = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ruoxi design options</title>
<meta name="claude:search" content="A character design gallery comparing five vector cartoon versions of one girl with long dark hair, a red bow, a cream sweater and a burgundy skirt. Each option shows a full body view, face close-up, silhouette, construction lines with joint pivots, exploded parts, colour palette, five facial expressions and its SVG source, with a toggle for the construction overlay.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Mali:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f6ebe5,#1f1519);--ink:light-dark(#2b1d24,#f2e6ea);--mut:light-dark(#7a6670,#bfa9b2);--card:light-dark(#fffaf7,#2b1e24);--line:light-dark(#ead7cf,#3d2a32);--ac:light-dark(#8e1b3a,#e2708c);--art:#f8ece6}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Mali,system-ui,sans-serif;overflow-x:clip}}
main{{max-width:1240px;margin:0 auto;padding:24px 16px 64px}}
h1{{font-size:clamp(30px,4.4vw,46px);line-height:1.08;margin:0 0 8px}}
.lead{{color:var(--mut);max-width:70ch;margin:0 0 16px}}
.bar{{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 0;display:flex;flex-wrap:wrap;gap:10px;align-items:center;border-bottom:1px solid var(--line)}}
button{{font:inherit;font-weight:600;min-height:44px;padding:0 16px;border-radius:22px;border:2px solid var(--ac);background:transparent;color:var(--ac);cursor:pointer}}
button[aria-pressed=true]{{background:var(--ac);color:#fff}}
button:focus-visible,a:focus-visible{{outline:3px solid var(--ac);outline-offset:2px}}
.bar a{{color:var(--ink);text-decoration:none;padding:8px 10px;border-radius:8px;font-weight:600}}
.bar a:hover{{background:var(--card)}}
.compare{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin:18px 0 8px}}
@media(max-width:760px){{.compare{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
.cmp{{text-decoration:none;color:var(--ink);display:grid;gap:2px}} .cmp b{{color:var(--ac);font-size:20px}} .cmp span{{font-size:13px;color:var(--mut)}}
.panel{{background:var(--art);border-radius:14px;overflow:hidden}}
.art{{display:block;width:100%;height:auto}}
.geo{{display:none}} .geo.on, body.show-geo .geo{{display:inline}}
.sil *{{fill:#3a2433!important;stroke:#3a2433!important}} .sil .geo{{display:none!important}}
.opt{{margin-top:44px;padding-top:24px;border-top:2px solid var(--line)}}
.opt header{{display:flex;gap:16px;align-items:flex-start}}
.letter{{flex:none;width:56px;height:56px;border-radius:16px;background:var(--ac);color:#fff;display:grid;place-items:center;font-size:30px;font-weight:700}}
h2{{margin:0;font-size:clamp(22px,3vw,30px);line-height:1.15}} .opt header p{{margin:4px 0 0;max-width:75ch}}
.stats{{color:var(--mut);font-size:14px}}
h3{{font-size:17px;margin:22px 0 8px}}
.views{{display:grid;grid-template-columns:1.25fr 1fr 1fr 1fr;gap:12px;margin-top:16px;align-items:start}}
@media(max-width:860px){{.views{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
figure{{margin:0}} figcaption{{font-size:14px;color:var(--mut);margin-top:6px}}
.exprs{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}}
.ex .art{{background:var(--art);border-radius:12px}}
.two{{display:grid;grid-template-columns:1.4fr 1fr;gap:20px}}
@media(max-width:860px){{.two{{grid-template-columns:1fr}}}}
.parts{{display:grid;grid-template-columns:repeat(auto-fill,minmax(78px,1fr));gap:8px}}
.parts figure{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:6px}}
.parts svg{{display:block;width:100%;height:64px}} .parts figcaption{{font-size:12px;margin-top:2px;line-height:1.3}}
.pal{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}}
.pal li{{display:flex;gap:8px;align-items:center;font-size:13px}} .pal i{{flex:none;width:34px;height:34px;border-radius:9px;border:1px solid var(--line)}}
code{{font-size:12px;color:var(--mut);overflow-wrap:anywhere}}
details{{margin-top:16px}} summary{{cursor:pointer;font-weight:600;min-height:32px}}
pre{{max-height:320px;overflow:auto;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px;font-size:11px;white-space:pre-wrap;overflow-wrap:anywhere}}
.copy{{margin:6px 0}}
.note{{margin-top:48px;max-width:75ch}} .note li{{margin:4px 0}}
</style></head><body><main>
<h1>รั่วซี 林若曦 · Character Design 5 แบบ</h1>
<p class="lead">ทุกตัวสร้างจาก SVG ล้วน ไม่มีภาพ raster ใช้โครงกระดูกและจุดหมุนชุดเดียวกัน แต่ต่างกันที่รูปหัว สัดส่วน ดวงตา น้ำหนักเส้น และระดับรายละเอียด กดปุ่มด้านล่างเพื่อดูเส้นโครงสร้างที่ใช้สร้างแต่ละชิ้น</p>
<div class="bar"><button type="button" id="geo" aria-pressed="false">แสดงเส้นโครงสร้าง</button>
{''.join(f'<a href="#option-{k.lower()}">{k}</a>' for k in OPTIONS)}</div>
<div class="compare">{''.join(compare)}</div>
{sections}
<section class="note"><h3>ข้อจำกัดที่ควรรู้</h3><ul>
<li>ทั้ง 5 แบบเป็นการลดทอนจากภาพต้นฉบับ จึงไม่มีพื้นผิวงานวาด ลายดินสอ หรือรายละเอียดเส้นผมเหมือนต้นฉบับ</li>
<li>ทุกแบบยังเป็นท่ายืนหน้าตรงท่าเดียว เมื่อเลือกแบบแล้ว ขั้นต่อไปจะทำมุมหันข้าง ท่าเดิน นั่ง โบกมือ และระบบปากตามเสียง</li>
<li>ข้อมูลช่อง Tokiwa Chinese ผมไม่ได้เปิดดูคลิปจริง จึงใช้หลักทั่วไปของคลิปสอนภาษา คือรูปทรงอ่านง่าย รายละเอียดน้อย และสีไม่แย่งกับตัวหนังสือ</li>
</ul></section>
</main>
<script>{{
const b=document.getElementById('geo');
b.addEventListener('click',()=>{{const on=document.body.classList.toggle('show-geo');b.setAttribute('aria-pressed',on);b.textContent=on?'ซ่อนเส้นโครงสร้าง':'แสดงเส้นโครงสร้าง';}});
for(const box of document.querySelectorAll('.parts')){{
  const src=document.querySelector(`svg[data-src="${{box.dataset.for}}"]`);
  for(const p of src.querySelectorAll('.piece')){{
    const fig=document.createElement('figure');
    const s=document.createElementNS('http://www.w3.org/2000/svg','svg');
    const c=p.cloneNode(true);c.removeAttribute('id');
    for(const n of c.querySelectorAll('[id]'))n.removeAttribute('id');
    s.appendChild(c);fig.appendChild(s);
    const cap=document.createElement('figcaption');cap.textContent=p.dataset.name;fig.appendChild(cap);
    box.appendChild(fig);
    const bb=c.getBBox(),pad=4;
    s.setAttribute('viewBox',`${{bb.x-pad}} ${{bb.y-pad}} ${{bb.width+pad*2}} ${{bb.height+pad*2}}`);
  }}
}}
for(const btn of document.querySelectorAll('.copy')){{
  btn.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById('src-'+btn.dataset.k).textContent);btn.textContent='Copied';}}catch(e){{btn.textContent='Copy ไม่ได้';}}setTimeout(()=>btn.textContent='Copy',1500);}});
}}
}}</script></body></html>"""
    open(os.path.join(HERE, "gallery.html"), "w").write(page)
    print("gallery.html", len(page) // 1024, "KB")


if __name__ == "__main__":
    build_page()
