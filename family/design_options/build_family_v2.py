"""Builds family_v2.html: Phase 02 review page (lineup, before/after, Ruoxi skirt close-up, Delta x3, clothing details)."""
import family_v2 as V
import lin_family as LF
import ruoxi_vector as RV

CACHE = {}


def after(key, p=None):
    fn = dict((k, fn) for k, *_, fn in V.CHARS)[key]
    return fn(p or f"{key}a{len(CACHE)}")


def before(key, p):
    if key == "ruoxi":
        return RV.build("A", p)[0]
    C = dict((k, c) for k, _, _, _, c in LF.CHARS)[key]
    return LF.render(p, C) if C != "cat" else LF.delta(p)


n = [0]


def svg(inner, vb, cls=""):
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" class="{cls}">{inner}</svg>'


def uid(k):
    n[0] += 1
    return f"{k}{n[0]}"


# 1. lineup
SP = 185
items = []
for i, (key, zh, py, th, fn) in enumerate(V.CHARS):
    x = i * SP - 60
    items.append(f'<ellipse cx="{x+150}" cy="582" rx="{58 if key=="delta" else 60}" ry="7" fill="#000" opacity="0.07"/>'
                 f'<g transform="translate({x} 0)">{fn(uid(key))}</g>'
                 f'<text x="{x+150}" y="618" text-anchor="middle" class="zh">{zh}</text>'
                 f'<text x="{x+150}" y="638" text-anchor="middle" class="py">{py} · {th}</text>')
W = SP * 5 + 180
lineup = svg(f'<line x1="0" y1="580" x2="{W}" y2="580" stroke="#e8e1db" stroke-width="1.5"/>' + "".join(items), f"0 110 {W} 545", "lineup")

# 2. before / after
ba = []
for key, zh, py, th, fn in V.CHARS[:5]:
    ba.append(f'<div class="ba"><h3>{zh} · {th}</h3><div class="pair">'
              f'<figure>{svg(before(key, uid(key+"b")), "40 130 220 460")}<figcaption>Before</figcaption></figure>'
              f'<figure>{svg(fn(uid(key+"a")), "40 130 220 460")}<figcaption>After</figcaption></figure></div></div>')

# 3. Ruoxi skirt close-up
skirt = (f'<div class="pair wide"><figure>{svg(before("ruoxi", uid("rb")), "62 380 176 130")}<figcaption>Before — ทรงสี่เหลี่ยมคางหมู ขอบแข็ง</figcaption></figure>'
         f'<figure>{svg(after("ruoxi", uid("ra")), "62 380 176 130")}<figcaption>After — A-line เอวสูง สะโพกพอดี บานเล็กน้อย เหนือเข่า</figcaption></figure></div>')

# 4. Delta x3
dnotes = {
    "A": ("Option A — ขี้เกียจ (Lazy Sitter)", "นั่งก้นจม พุงกลมยื่น เปลือกตาปรือครึ่ง ยิ้มมุมปากแบบพอใจในชีวิต หางอวบพันมาข้างหน้าเท้า ลำตัวกว้างที่สุดในสามแบบ"),
    "B": ("Option B — ขี้สงสัย (Curious)", "เอียงหัว หูตั้งชันขึ้น ตาโตเหลือบมองขึ้น ปากเผยอเป็นรูปตัว o ยกอุ้งเท้าหน้าข้างหนึ่งขึ้นเหมือนจะเขี่ย หางชูโค้งเป็นตะขอ"),
    "C": ("Option C — ขี้เล่น (Playful)", "ตาโตสดใส แลบลิ้นนิด ๆ (blep) หัวเอียงเล็กน้อย หางสะบัดเป็นคลื่นขึ้นด้านหลัง ตัวป้อมแน่น พร้อมกระโจนเล่น"),
}
cats = ""
for o in "ABC":
    t, d = dnotes[o]
    cats += (f'<div class="cat"><figure>{svg(V.delta(o, uid("d"+o)), "40 410 220 180")}</figure>'
             f'<figure class="sm">{svg(V.delta(o, uid("e"+o)), "90 410 120 100")}</figure><h3>{t}</h3><p>{d}</p></div>')

# 5. clothing detail close-ups
det = [
    ("dad", "คุณพ่อ — คาร์ดิแกนผ้าถัก", "58 285 184 150", "ลายถักแนวตั้ง ขอบสาบกระดุม กระเป๋าปะ ชายเสื้อและปลายแขนจั๊มยางยืด รอยพับที่พุงและข้อศอก ไหล่โค้งแบบแขนต่อเย็บ"),
    ("dad", "คุณพ่อ — กางเกงทรงตรงกับโลฟเฟอร์", "70 470 160 115", "รอยพับที่เข่า ปลายขากางเกงย่นเล็กน้อยทับรองเท้า รองเท้าหัวมนมีตะเข็บหน้าและสายคาด"),
    ("mom", "คุณแม่ — คาร์ดิแกนเชอร์รีไวน์ เอวธรรมชาติ", "70 300 160 120", "เข้ารูปช่วงเอวแบบโค้ง ชายบานนิดเดียว คอวีเห็นเสื้อด้านในสีครีมกับสร้อยจี้ กระดุมทอง"),
    ("mom", "คุณแม่ — กระโปรง A-line ยาว กับบัลเลต์แฟลต", "62 385 176 200", "ผ้าทิ้งตัวเป็นแผ่นเงาเรียวแทนเส้นจีบแข็ง ชายกระโปรงเป็นคลื่นนุ่ม ๆ รองเท้าบัลเลต์แฟลตเปิดหลังเท้าและมีโบว์เล็ก"),
    ("bro", "พี่ชาย — ฮู้ดดี้ทรง Relaxed", "52 270 196 165", "ไหล่ตก แขนเสื้อหลวม ฮู้ดพับนอนรอบคอเป็นชิ้นเดียวกับตัวเสื้อ เชือกฮู้ด กระเป๋าจิงโจ้มีช่องสอดมือโค้ง ตะเข็บประ"),
    ("bro", "พี่ชาย — ยีนส์ทรงตรงกับสนีกเกอร์", "70 470 160 115", "ตะเข็บข้างแบบประ รอยพับเข่า ปลายขากองบนรองเท้า สนีกเกอร์มีพื้นยาง หัวรองเท้า เชือก และแถบข้าง"),
    ("ruoxi", "รั่วซี — เสื้อไหมพรมนุ่มกับปลายผมพลิ้ว", "55 318 190 150", "ไหล่โค้ง ลายแถบโค้งตามลำตัว ชายเสื้อจั๊มโค้งพักบนขอบเอวกระโปรง ปลายผมเป็นปอยเรียวแตกปลายแทนการตัดตรง"),
    ("kid", "น้องชาย — เสื้อยืดหลวม กางเกงขาสั้น สนีกเกอร์", "72 360 156 225", "เสื้อยืดหลวมมีรอยย่นที่ชาย แขนสั้นปลายเรียบ กางเกงขาสั้นพับปลาย สนีกเกอร์แดงพื้นหนาสีขาว ผมเป็นปอยกลมไม่แหลม"),
]
details = "".join(f'<figure class="det">{svg(after(k, uid(k+"d")), vb)}<figcaption><b>{t}</b><br>{d}</figcaption></figure>' for k, t, vb, d in det)


def sw(name, pal):
    return (f'<div class="sw"><span>{name}</span>' + "".join(f'<i style="background:{pal[k]}" title="{lbl}"></i>' for k, lbl in (("l", "light"), ("b", "base"), ("s", "shadow"), ("d", "fold")) if k in pal) + "</div>")


swatches = "".join(sw(n_, V.PAL[k]) for n_, k in (("พ่อ คาร์ดิแกน", "d_cardi"), ("พ่อ กางเกง", "d_pants"), ("แม่ คาร์ดิแกน", "m_cardi"), ("แม่ กระโปรง", "m_skirt"),
                                                  ("พี่ ฮู้ดดี้", "b_hood"), ("พี่ ยีนส์", "b_jeans"), ("รั่วซี เสื้อ", "r_sweater"), ("รั่วซี กระโปรง", "r_skirt"),
                                                  ("น้อง เสื้อยืด", "k_tee"), ("น้อง กางเกง", "k_shorts")))

html = f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="claude:search" content="Lin family phase 02 refinement: lineup, before and after clothing, Ruoxi A-line skirt, three Delta cat options, clothing cel shading details">
<title>Lin Family — Phase 02 Refinement</title>
<style>
body{{margin:0;background:#fff;color:#2b2027;font-family:"IBM Plex Sans Thai","Noto Sans Thai",system-ui,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:28px 20px 56px}}
h1{{font-size:22px;margin:0 0 4px;color:#8e1f3e}} p.sub{{margin:0 0 18px;color:#6b5b62;font-size:14px;line-height:1.6}}
h2{{font-size:17px;margin:40px 0 12px;color:#8e1f3e;border-top:1px solid #efe6e0;padding-top:22px}}
h3{{font-size:14px;margin:0 0 6px}}
svg{{display:block;width:100%;height:auto}}
.zh{{font:700 17px "Noto Sans SC",system-ui,sans-serif;fill:#2b2027}} .py{{font:12px system-ui,sans-serif;fill:#8a7a80}}
figure{{margin:0}} figcaption{{font-size:12.5px;color:#6b5b62;text-align:center;margin-top:4px;line-height:1.55}}
.bagrid{{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}}
.ba .pair{{display:grid;grid-template-columns:1fr 1fr;gap:4px}} .ba figure svg{{background:#fbf8f5;border-radius:10px}}
.pair.wide{{display:grid;grid-template-columns:1fr 1fr;gap:16px}} .pair.wide svg{{background:#fbf8f5;border-radius:12px}}
.cats{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}} .cat svg{{background:#fbf8f5;border-radius:12px}}
.cat figure.sm{{width:55%;margin:8px auto}} .cat p{{font-size:13px;line-height:1.6;color:#4a3d43;margin:0}}
.dets{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}} .det svg{{background:#fbf8f5;border-radius:12px}} .det figcaption{{text-align:left}}
.sws{{display:flex;flex-wrap:wrap;gap:10px 18px;font-size:12px;color:#6b5b62;margin-top:6px}} .sw{{display:flex;align-items:center;gap:3px}} .sw span{{margin-right:4px}}
.sw i{{display:inline-block;width:18px;height:18px;border-radius:4px;border:1px solid #0001}}
ul{{font-size:13.5px;line-height:1.7;padding-left:18px}}
</style></head><body><main>
<h1>ครอบครัวหลิน · Phase 02 Family Character Refinement</h1>
<p class="sub">Native SVG ทั้งหมด รูปทรงที่มองเห็นเป็น Custom Bézier (จุดควบคุมแปลงเป็นเส้นโค้งต่อเนื่อง) ส่วนข้อต่อและแคปซูลใช้เป็นโครงกระดูกภายในสำหรับ rig เท่านั้น ·
แสงเงาเป็น Graphic Cel Shading ซ้อนแผ่นสีแบน (ขอบสว่างซ้ายบน · สีหลัก · แถบเงาขวาล่าง · แผ่นรอยพับ) ไม่มีไล่เฉดบนเสื้อผ้า ไม่มีผิวมัน ·
ใบหน้าที่อนุมัติเบื้องต้นไม่ได้แก้ (ยกเว้นทรงผมน้องชายให้ไม่แหลม และปลายผมรั่วซีให้พลิ้ว) · แมวในภาพรวมเป็น Option A ชั่วคราว รอเลือก</p>

<h2>1 · Family Character Lineup (ปรับปรุง)</h2>
{lineup}

<h2>2 · เปรียบเทียบเครื่องแต่งกาย Before / After</h2>
<div class="bagrid">{"".join(ba)}</div>

<h2>3 · กระโปรงทรง A-line ของรั่วซี (ภาพขยาย)</h2>
{skirt}
<ul><li>เอวสูง มีขอบเอวกับกระดุมเล็ก · สะโพกพอดีตัว · ชายบานออกเล็กน้อย · ยาวเหนือเข่า · สี Cherry Wine เดิม</li>
<li>เส้นข้างเป็นโค้งต่อเนื่อง ชายกระโปรงโค้งนุ่ม รอยพับเป็นแผ่นเงาเรียว 4 แผ่น (เงา 2 แผ่น แสง 1 แผ่น รอยพับลึก 1 แผ่น) ไม่มีเส้นจีบแข็ง ไม่บานเป็นระฆัง ไม่เป็นทรงสามเหลี่ยม</li></ul>

<h2>4 · แมวเดลต้า 德尔塔 — 3 Options (ออกแบบใหม่ทั้งหมด)</h2>
<div class="cats">{cats}</div>
<ul><li>ใช้ร่วมกันทั้งสามแบบ: แมวส้มลายเสือ ตัวอ้วนกลมมีพุงสีครีม คอสั้นจนแทบไม่เห็น ขาสั้น ขาหน้าโค้งอวบ อุ้งเท้ากลม หูสามเหลี่ยมปลายมนมีขนในหู</li>
<li>ตากลมมีตาขาว ม่านตาอำพัน รูม่านตาเรียบง่าย · จมูกชมพูเล็ก ปากรูปตัว ω ใต้จมูก แก้มอวบกับกระพุ้งหนวด · ลายส้มเข้มโค้งตามลำตัว หัว แก้ม ขา และวงหาง</li>
<li>ปลอกคอสี Cherry Wine กับกระดิ่งทอง · ทุกชิ้นแยกเป็น piece / rig (หัว หู ตา ขาหน้า หาง ฯลฯ) พร้อมทำแอนิเมชัน</li></ul>

<h2>5 · ภาพขยายรายละเอียดเสื้อผ้าและแสงเงา</h2>
<div class="dets">{details}</div>
<p class="sub" style="margin-top:14px">ชุดสี Cel Shading ของแต่ละชิ้น (สว่าง · หลัก · เงา · รอยพับ)</p>
<div class="sws">{swatches}</div>
</main></body></html>"""
open("family_v2.html", "w").write(html)
print("ok", len(html))
