# EP.01 圣诞节，你收到了什么礼物？ — คริสต์มาสนี้ ใครได้ของขวัญอะไร?

การ์ตูน 2D สอนภาษาจีน HSK 1–3 สำหรับคนไทย · 3840×2160 · 30 fps · Remotion (React + TypeScript) · ยาวราว 13:40

โปรเจกต์นี้แยกจากช่อง Odd Hours กฎใน `../../CLAUDE.md` (เฟรม 9:16 ตัวละครเจม/ตะวัน ฯลฯ) ไม่ใช้กับโปรเจกต์นี้
มาตรฐานของโปรเจกต์นี้อยู่ใน Style Guide (`preview/phase01.html`) และ `src/style/tokens.ts`

## ขั้นตอนการผลิต (ต้องได้รับอนุมัติก่อนขึ้น Phase ถัดไปทุกครั้ง)
| Phase | งาน | สถานะ |
|---|---|---|
| 01 | Pre-production: Reference, Art Style, Style Guide, โครงสร้าง, Script DB, Asset Inventory | ได้คำตอบ 6 ข้อแล้ว (บันทึกใน `preview/phase02.html`) |
| 02 | Character Design: Lineup, Look Poses (หน้าตรงอย่างเดียว), Expression, Mouth Shape, Costume | แผ่นที่ 1 Lineup อนุมัติแล้ว · แผ่นที่ 2 Look Poses อนุมัติแล้ว · แผ่นที่ 3 Expressions อนุมัติแล้ว · แผ่นที่ 4 Mouth Shapes อนุมัติแล้ว · แผ่นที่ 5 Costume (ชุดนอกบ้าน) อนุมัติแล้ว · **Phase 02 อนุมัติครบแล้ว** |
| 03 | Environment Design | ตัวประกอบ CH-EX แบบ B (เต็มตัว หน้าเรียบ) · แผ่นที่ 1 ห้องนั่งเล่น ENV-02 อนุมัติแล้ว · แผ่นที่ 2 ห้องนอนพี่ชาย ENV-07 อนุมัติแล้ว · แผ่นที่ 3 ร้านเครื่องมือช่าง ENV-03 + ตัวประกอบ อนุมัติแล้ว · แผ่นที่ 4 ร้านเครื่องสำอาง ENV-04 อนุมัติแล้ว · แผ่นที่ 5 ร้านตุ๊กตา ENV-05 อนุมัติแล้ว · แผ่นที่ 6 ร้านเสื้อผ้า ENV-06 อนุมัติแล้ว · แผ่นที่ 7 พื้นหลังภาพจินตนาการ ENV-08 อนุมัติแล้ว · แผ่นที่ 8 สวนสนุก ENV-01 ออกแบบใหม่ (ฉบับจาก Style Frame เก็บไว้ใน assets/environments/_superseded/) อนุมัติแล้ว · **Phase 03 ครบ** |
| 04 | Prop Design | สเกลพร็อพ ~1.35 เท่าของจริง (K = 4.6 หน่วย/ซม.) · แผ่นที่ 1 ของขวัญหลัก (มือถือ กล่องมือถือ สบู่ ลิปสติก หมี สว่าน ถุงเท้า) อนุมัติแล้ว · แผ่นที่ 2 กล่องของขวัญ 1–5 กล่องซ้อน กล่องแมว ฉลาก ถุงช็อปปิ้ง อนุมัติแล้ว · แผ่นที่ 3 เครื่องดื่ม แก้วโกโก้ เค้ก มือถือบนขาตั้ง ธนบัตร อนุมัติแล้ว · แผ่นที่ 4 ม้าหมุนแยก 7 ชั้นหมุนได้ (tools/prop_carousel.py) ต้นคริสต์มาส ของตกแต่ง อนุมัติแล้ว · **Phase 04 ครบ** |
| 05 | Storyboard shot-by-shot | ภาพแต่ละช็อตประกอบจาก Asset จริง (tools/sb_engine.py, sb_s01.py … sb_s08.py) ข้อมูลครบทุกหัวข้อใน data/storyboard.json · 142 ช็อต 13:40 · **อนุมัติครบแล้ว** (สีในบ้านแบบสดใส · ตัดภาพฝัน S01, S05 · เลิกเบลอ) (หน้า preview/phase05/) |
| 06 | Animatic | เสียงพากย์ชั่วคราว ElevenLabs (tools/vo_temp.py) · จับเวลาใหม่ตามเสียงและเวลาอ่านซับ (tools/animatic.py) · 142 ช็อต 11:36 · รอตรวจ (หน้า preview/phase06/) |
| 07 | Final Animation | – |
| 08 | Final QC + Render MP4 | – |

กฎ: จบแต่ละ Phase ต้องมี Preview ที่เปิดดูได้จริง และห้ามรายงานว่างานเสร็จถ้ายังไม่ได้เรนเดอร์และตรวจภาพจริง

## คำสั่ง
```bash
npm install
python3 -I tools/extract_assets.py   # แยกฉาก/ตัวละคร/เอฟเฟกต์จาก assets/reference/scene01-approved-v5.svg
python3 -I tools/script_db.py        # สร้าง data/script.json
python3 -I tools/asset_inventory.py  # สร้าง data/assets.json
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npx remotion still StyleFrame out/styleframe-s01-l01.png --frame=0
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npx remotion still StyleFrame out/styleframe-s01-l03.png --frame=0 --props='{"lineId":"S01-L03"}'
python3 -I tools/build_preview.py    # สร้าง preview/phase01.html
python3 -I tools/characters.py       # สร้างตัวละคร + lineup (src/generated/characters.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:lineup
python3 -I tools/look_sheet.py         # ท่ามองซ้าย/ขวา (src/generated/looks.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:looks
python3 -I tools/expression_sheet.py   # สีหน้า 7 แบบ (src/generated/expressions.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:expr
python3 -I tools/mouth_sheet.py        # รูปปากลิปซิงก์ 9 แบบ (src/generated/mouths.ts, data/visemes.json)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:mouths
python3 -I tools/costume_sheet.py      # ชุดนอกบ้าน โค้ต + ผ้าพันคอ (src/generated/costumes.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:costume
python3 -I tools/build_phase02_preview.py  # สร้าง preview/phase02.html
python3 -I tools/env_living.py         # ฉากห้องนั่งเล่น ENV-02 (src/generated/env_living.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:env-living
python3 -I tools/env_bedroom.py        # ห้องนอนพี่ชาย ENV-07 (src/generated/env_bedroom.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:env-bedroom
python3 -I tools/extras.py            # ตัวประกอบ CH-EX (src/generated/extras.ts)
python3 -I tools/env_toolshop.py      # ร้านเครื่องมือช่าง ENV-03 (src/generated/env_toolshop.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:env-toolshop
python3 -I tools/env_cosmetics.py     # ร้านเครื่องสำอาง ENV-04 (src/generated/env_cosmetics.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:env-cosmetics
python3 -I tools/env_dollshop.py      # ร้านตุ๊กตา ENV-05 (src/generated/env_dollshop.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:env-dollshop
python3 -I tools/env_clothes.py       # ร้านเสื้อผ้า ENV-06 (src/generated/env_clothes.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:env-clothes
python3 -I tools/env_dream.py         # ภาพจินตนาการ ENV-08 (src/generated/env_dream.ts) · ไม่ใช้แล้ว ผู้ใช้ให้ตัดภาพฝันออกทั้งหมด
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:env-dream
python3 -I tools/env_park.py          # สวนสนุก ENV-01 แบบใหม่ (src/generated/env_park.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:env-park
python3 -I tools/props_sheet1.py      # Phase 04 แผ่นที่ 1 ของขวัญหลัก (src/generated/props_gifts.ts, ไลบรารีพร็อพ tools/props.py)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:props-gifts
python3 -I tools/props_sheet2.py      # Phase 04 แผ่นที่ 2 กล่องของขวัญ ฉลาก ถุง (src/generated/props_boxes.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:props-boxes
python3 -I tools/props_sheet3.py      # Phase 04 แผ่นที่ 3 ของกินและของใช้ (src/generated/props_food.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:props-food
python3 -I tools/props_sheet4.py      # Phase 04 แผ่นที่ 4 ม้าหมุน ต้นไม้ ของตกแต่ง (src/generated/props_set.ts, props_carousel_spin.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run still:props-set && npm run render:carousel-spin && cp out/phase04-04-carousel-spin.mp4 preview/carousel-spin.mp4
python3 -I tools/storyboard.py         # Phase 05 storyboard (data/storyboard.json, src/generated/storyboard.ts)
python3 -I tools/vo_temp.py            # Phase 06 เสียงพากย์ชั่วคราว (public/vo/*.mp3, data/vo_temp.json)
python3 -I tools/animatic.py           # Phase 06 จับเวลาใหม่ (data/animatic.json, src/generated/animatic.ts)
SB_CLEAN=1 python3 -I tools/storyboard.py   # ภาพช็อตแบบไม่มีลูกศร/ป้าย (src/generated/animatic_frames.ts)
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run render:animatic-plates
python3 -I tools/animatic_plates.py    # public/animatic/sb/<shot>.jpg
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run render:animatic   # out/animatic.mp4 (1920×1080) · ทำหลังขั้น rig และเสียงด้านล่าง
# Phase 06 การเคลื่อนไหว (กะพริบตา ปากตามเสียง หายใจ แขน/ขา เดินเข้าฉาก ควัน ไฟกะพริบ ชิงช้าสวรรค์/ม้าหมุน หิมะ)
SB_RIG=1 SB_CLEAN=1 python3 -I tools/storyboard.py      # public/rig/src/*.json, src/generated/rig_jobs.ts (SB_RIG_SHOTS=... เฉพาะบางช็อต)
npx remotion render RigW out/rigW --sequence --image-format=jpeg --jpeg-quality=96 --concurrency=1   # ~1 วินาที/ภาพ
npx remotion render RigM out/rigM --sequence --image-format=png --concurrency=1
npx remotion render RigA out/rigA --sequence --image-format=png --concurrency=1     # ชิ้นส่วนชิงช้าสวรรค์/ม้าหมุน
python3 -I tools/rig_post.py           # public/rig/<shot>/*.webp, src/generated/rig.ts (~11 นาที)
python3 -I tools/sound.py              # เพลง + เสียงเอฟเฟกต์ (ElevenLabs, สร้างครั้งเดียว) แล้วมิกซ์ -> public/audio/mix_animatic.mp3 (-16 LUFS)
python3 -I tools/build_phase06_preview.py   # preview/phase06/
# คลิป Episode/Animatic: ช็อตสวนสนุก S01-SH03..SH10 (เฟรม 344-1224) และ S08-SH02..SH18 (14370-17841)
# ต้องเรนเดอร์ --concurrency=1 ถ้าใช้ 4 จะมีเฟรมแว๊บ (กล้อง/ซับผิดจังหวะ 1 เฟรม) ส่วนอื่นใช้ 4 ได้
REMOTION_CHROMIUM=/opt/pw-browsers/chromium npm run render:storyboard   # ภาพทุกช็อต out/storyboard/ (concurrency 1 กันฟิลเตอร์เกรนเพี้ยน)
python3 -I tools/build_phase05_preview.py   # -> preview/phase05/index.html + sb/*.jpg
python3 -I tools/build_phase04_preview.py
python3 -I tools/build_phase03_preview.py  # สร้าง preview/phase03.html
npx remotion studio                  # เปิดดู/แก้แบบสด
```
ตั้ง `REMOTION_CHROMIUM` เฉพาะเครื่องที่มี Chromium อยู่แล้ว (เครื่องอื่นไม่ต้องตั้ง Remotion จะดาวน์โหลดเอง)

## ข้อตกลง
- ภาพต้นฉบับที่ผ่านแล้วอยู่ใน `assets/reference/` ห้ามแก้มือ ก่อนแก้ให้สำรองเป็นเวอร์ชันใหม่
- `src/generated/` ถูกสร้างโดยสคริปต์ ห้ามแก้มือ
- คำอ่านไทย: วรรณยุกต์ 1 สามัญ · 2 จัตวา · 3 เอก · 4 โท · พินอินเขียนเสียงที่เปลี่ยนของ 一/不 แต่ไม่เขียนเสียงที่เปลี่ยนของวรรณยุกต์ 3

## กฎตัวละครที่ผู้ใช้กำหนด
- ตัวละครใช้มุมหน้าตรงอย่างเดียว ไม่มีมุม 3/4 และด้านข้าง
- ถ้าจะให้ดูหันหรือมองซ้ายขวา ขยับแค่หู ตา จมูก ปาก (แก้มตาม) เล็กน้อย หรือกรอกตาอย่างเดียว ตัวและรูปหน้าอยู่กับที่ ค่าอยู่ใน `SHIFT` ของ `tools/characters.py`
- ผู้ใหญ่สูงเท่ากันหมด 2.9 หัว น้องชาย 2.3 หัว แมวไม่เกินเข่า ทุกคนผมดำ ชุดธีมคริสต์มาส

## กฎภาพที่ผู้ใช้กำหนด (Phase 05)
- ในบ้าน (ห้องนั่งเล่น ห้องนอน) ใช้โทนสว่างสดใส (อนุมัติแล้ว) ผนังครีมอุ่น งานไม้สีน้ำผึ้ง ขาวนวล แดง เขียว ทอง ไม่ให้ม่วงมาก (ชมพูยังต้องมี) · ฉบับเดิมเก็บใน `assets/environments/_superseded/v1-before-bright/`
- ไม่มีภาพฝัน/ภาพจินตนาการในเรื่อง (ตัดออกทั้งหมด รวม ENV-08 และช็อต EXPECTATION ใน S05) · บทพูดยังครบ
- ไม่ใช้ฉากหน้าชัดหลังเบลอ (ระยะชัดตื้น) ตัวละครคมชัดทุกช็อต · หลังการ์ดกราฟิกใช้หรี่ฉากแทนเบลอ (`E.veil`)
