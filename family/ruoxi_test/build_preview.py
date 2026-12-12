"""preview.html: the six Ruoxi motion tests, animated from the cut-out drawing frames."""
import base64, os
HERE = os.path.dirname(os.path.abspath(__file__))
names = ["neutral", "blink", "look_side", "smile", "surprised", "mouth_closed", "mouth_open", "mouth_mid", "mouth_o"]
imgs = {n: "data:image/png;base64," + base64.b64encode(open(os.path.join(HERE, "assets", f"ruoxi_{n}.png"), "rb").read()).decode() for n in names}
js_imgs = ",".join(f'"{k}":"{v}"' for k, v in imgs.items())
tests = [
    ("idle", "1. ยืนท่าปกติ", "หายใจเบา ๆ ตัวขยับขึ้นลงจากปลายเท้า"),
    ("blink", "2. กะพริบตา", "ใช้ตาปิดจากภาพต้นฉบับ ภาพที่ 2"),
    ("look", "3. หันมองข้างเล็กน้อย", "ใช้ตาเหลือบจากภาพต้นฉบับ ภาพที่ 3"),
    ("smile", "4. ยิ้ม", "ตาและปากจากภาพต้นฉบับ ภาพที่ 4"),
    ("shock", "5. ตกใจ", "ตาและปากจากภาพที่ 5 ตัวสะดุ้งเล็กน้อย"),
    ("talk", "6. ขยับปากพูด", "สลับปาก 4 แบบ: ปิด กลาง เปิด โอ"),
]
cards = "".join(f'<figure><div class="st"><img id="{k}" alt="{t}"></div><figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for k, t, d in tests)
html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ruoxi motion test</title>
<meta name="claude:search" content="A technical animation test of one hand-drawn 2D cartoon character, a young woman with long dark hair, a big red bow, a cream Christmas sweater and a burgundy skirt. Six looping panels show her standing, blinking, glancing sideways, smiling, looking surprised and talking, all animated by swapping eyes and mouths taken from the original drawings.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Mali:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light;--bg:#f7e9e3;--ink:#3b2f3a;--mut:#7c6878;--card:#fbf1ec;--ac:#843c49}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Mali,system-ui,sans-serif}}
main{{max-width:1240px;margin:0 auto;padding:28px 16px 48px}}
h1{{font-size:clamp(28px,4vw,42px);line-height:1.1;margin:0 0 6px}}
.sub{{color:var(--mut);margin:0 0 22px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:14px}}
figure{{margin:0;background:var(--card);border-radius:14px;padding:14px 10px 12px;box-shadow:0 1px 0 #e6cfc8}}
.st{{height:clamp(300px,42vw,460px);display:flex;align-items:flex-end;justify-content:center}}
.st img{{height:100%;width:auto;transform-origin:50% 100%;will-change:transform}}
figcaption{{display:grid;gap:2px;margin-top:10px;font-size:14px}}
figcaption b{{font-size:16px;color:var(--ac)}} figcaption span{{color:var(--mut)}}
.note{{margin-top:28px;max-width:70ch;font-size:15px;color:var(--ink)}}
.note h2{{font-size:20px;margin:0 0 6px}} .note li{{margin:4px 0}}
@media (prefers-reduced-motion:reduce){{.st img{{transform:none!important}}}}
</style></head><body><main>
<h1>รั่วซี 林若曦 · ทดสอบการเคลื่อนไหว</h1>
<p class="sub">ทุกพิกเซลมาจากภาพวาดต้นฉบับที่ส่งมา ไม่ได้วาดใหม่ ใช้ภาพที่ 1 เป็นตัวหลัก แล้วสลับเฉพาะตาและปากจากภาพอื่น โดยวางให้ตรงกับแนวแก้มและคาง</p>
<section class="grid">{cards}</section>
<section class="note"><h2>ข้อจำกัดของ asset ชุดนี้</h2><ul>
<li>ตัวละครในภาพต้นฉบับสูงราว 690 พิกเซล พอสำหรับภาพเต็มตัวที่ 1080p แต่ถ้าซูมเข้าหน้าหรือทำ 4K จะไม่คม</li>
<li>มีท่าตัวท่าเดียว แขนจึงยังขยับไม่ได้ (ยกเว้นท่าผายมือในภาพที่ 6 ที่ใช้เป็นอีกท่าได้)</li>
</ul></section>
</main>
<script>{{
const I={{{js_imgs}}};
const el=k=>document.getElementById(k);
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
for(const k of Object.values(I)){{const p=new Image();p.src=k;}}
const set=(k,n)=>{{const e=el(k);if(e.dataset.f!==n){{e.src=I[n];e.dataset.f=n;}}}};
const talk=['mouth_closed','mouth_mid','mouth_open','mouth_mid','mouth_o','mouth_mid','mouth_open','mouth_closed','mouth_mid','mouth_open','mouth_open','mouth_mid','mouth_closed','mouth_closed','mouth_o','mouth_mid','mouth_open','mouth_mid','mouth_closed'];
function frame(t){{
  const s=t/1000, br=Math.sin(s*2*Math.PI/3.2);
  const breathe=reduce?'':`scaleY(${{1+0.005*br}})`;
  set('idle','neutral'); el('idle').style.transform=breathe;
  const b=s%2.6; set('blink',b>2.2&&b<2.34?'blink':'neutral'); el('blink').style.transform=breathe;
  const l=s%4.2; set('look',l>1.2&&l<3.2?'look_side':(l>3.9&&l<4.03?'blink':'neutral')); el('look').style.transform=breathe;
  const m=s%4.4; set('smile',m>1.2&&m<3.8?'smile':'neutral'); el('smile').style.transform=breathe;
  const k=s%4.6; set('shock',k>1.4&&k<3.6?'surprised':'neutral');
  const j=(k>1.4&&k<1.62&&!reduce)?-6*Math.sin((k-1.4)/0.22*Math.PI):0;
  el('shock').style.transform=`translateY(${{j}}px) ${{breathe}}`;
  const p=s%4.0; set('talk',p<2.4?talk[Math.floor(p*8)%talk.length]:(p>3.4&&p<3.53?'blink':'mouth_closed')); el('talk').style.transform=breathe;
  requestAnimationFrame(frame);
}}
requestAnimationFrame(frame);
}}</script></body></html>"""
open(os.path.join(HERE, "preview.html"), "w").write(html)
print(len(html)//1024, "KB")
