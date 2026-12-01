# MAG7: Shot-by-Shot Animation Prompt Manifest (v2.0)

> Edit order and numbering of 2026-11-30 (director). Built from `02_STORYBOARD/MAG7_STORYBOARD_ASSETS.json` by `03_ANIMATION_PROMPTS/build_manifest.py`; v1.1 is in `retired/`.
> **No animation has been generated.** These are the GATE 04 briefs. Nothing is submitted without the director's explicit approval naming the shots; at most 2 jobs run at once.
> Every frame listed below exists in the storyboard. Video models get the frame(s) as `start_image` / `end_image`, the listed references, and the motion prompt. Clips are generated longer and trimmed to the slot; 24 fps clips are conformed to the 30 fps timeline.
> Clips: `04_GENERATED_CLIPS/MAG7_SHOT_<ID>_ANIM_R01.mp4`. Approved versions are never overwritten (R02, R03…).

Tokens appended to every motion prompt:

- [STYLE] Keep the exact rendering of the start frame: Miami graphic-novel illustration, ink contours, cel shading, magenta and orange sunset, purple shadows. No restyling.
- [NEG] No text, letters, logos, badges, emblems, wordmarks or watermarks. No extra people, limbs or cars; no duplicated objects; no face or outfit changes.
- [HOLD] Characters, cars, wardrobe and background stay exactly as in the frame(s); only the described motion happens.
- Plates are replaced in post with the designed assets in `assets/plates/` (BBY_TIGR, IFALO_UP, FNE_PRNT, WEB_BOSS, FIND_ME, GT_LEADS, I_POST_4U, TIME_BAC, RNG_RNG); a smeared plate in the clip is acceptable.

## Running order

| # | Shot | Time | Beat | Frames | Method |
|---|---|---|---|---|---|
| 1 | S01 | 0:00–0:03 | Aerial, Ferrari approaches | START | Seedance start_image |
| 2 | S02 | 0:03–0:06 | Rear tracking, BBY TIGR | START | Seedance start_image |
| 3 | S03 | 0:06–0:08 | Ferrari stops | START+END | Seedance start+end |
| 4 | S04 | 0:08–0:10 | Noelle steps out, looks to the ocean | START+END | Seedance start+end |
| 5 | S05 | 0:10–0:12 | Engines rev off-screen; Noelle turns, smiles | START+END | Seedance / MiniMax start+end |
| 6 | S06 | 0:12–0:14 | Linda wheel arrival | START (= prev END)+END | Post-built (fallback Seedance) |
| 7 | S07 | 0:14–0:16 | Walter wheel arrival | START (= prev END)+END | Post-built (fallback Seedance) |
| 8 | S08 | 0:16–0:18 | Penny wheel arrival | START (= prev END)+END | Post-built (fallback Seedance) |
| 9 | S09 | 0:18–0:20 | Stan wheel arrival | START (= prev END)+END | Post-built (fallback Seedance) |
| 10 | S10 | 0:20–0:22 | Sonny wheel arrival | START (= prev END)+END | Post-built (fallback Seedance) |
| 11 | S11 | 0:22–0:24 | Eva wheel arrival | START (= prev END)+END | Post-built (fallback Seedance) |
| 12 | S12 | 0:24–0:26 | Rachel wheel arrival | START (= prev END)+END | Post-built (fallback Seedance) |
| 13 | S13 | 0:26–0:26.9 | Linda foot hits the pavement | START+END | Seedance start+end |
| 14 | S13H | 0:26.9–0:28 | Linda hero insert (FNE PRNT) | START | Seedance start_image |
| 15 | S14 | 0:28–0:28.9 | Walter foot hits the pavement | START+END | Seedance start+end |
| 16 | S14H | 0:28.9–0:30 | Walter hero insert (WEB BOSS) | START | Seedance start_image |
| 17 | S15 | 0:30–0:30.9 | Penny foot hits the pavement | START+END | Seedance start+end |
| 18 | S15H | 0:30.9–0:32 | Penny hero insert (FIND ME) | START | Seedance start_image |
| 19 | S16 | 0:32–0:32.9 | Stan foot hits the pavement | START+END | Seedance start+end |
| 20 | S16H | 0:32.9–0:34 | Stan hero insert (GT LEADS) | START | Seedance start_image |
| 21 | S17 | 0:34–0:34.9 | Sonny foot hits the pavement | START+END | Seedance start+end |
| 22 | S17H | 0:34.9–0:36 | Sonny hero insert (I POST 4U) | START | Seedance start_image |
| 23 | S18 | 0:36–0:36.9 | Eva foot hits the pavement | START+END | Seedance start+end |
| 24 | S18H | 0:36.9–0:38 | Eva hero insert (TIME BAC) | START | Seedance start_image |
| 25 | S19 | 0:38–0:38.9 | Rachel foot hits the pavement | START+END | Seedance start+end |
| 26 | S19H | 0:38.9–0:40 | Rachel hero insert (RNG RNG) | START | Seedance start_image |
| 27 | S21 | 0:40–0:43 | Lineup pan, ends on Noelle | PAN START/END (art) | Post pan (no generation) |
| 28 | S22 | 0:43–0:45 | Low hero shot from the water, the eight | START | Seedance start_image, subtle |
| 29 | S21P | 0:45–0:47 | Black title card, Ken Burns; screech enters | built | Post (done, approved) |
| 30 | S23 | 0:47–0:48.5 | The group turns toward the screech | START | Seedance start_image |
| 31 | S23A | 0:48.5–0:49.5 | Drift 1: nose enters from the right | START | Seedance start_image |
| 32 | S23B | 0:49.5–0:50.5 | Drift 2: rear sweep, IFALO UP | START | Seedance start_image |
| 33 | S23C | 0:50.5–0:51.5 | Drift 3: stops ~3 ft from Noelle | START | Seedance start_image |
| 34 | S26 | 0:51.5–0:52.5 | Noelle lowers her glasses | START+END | Seedance / MiniMax start+end |
| 35 | S24 | 0:52.5–0:53.5 | Allison's pump hits the pavement | START+END | Seedance start+end |
| 36 | S25 | 0:53.5–0:56 | Allison: "Did I miss it?" | START | Seedance start_image + lip sync |
| 37 | S27 | 0:56–0:59 | Lineup pan again, now nine | PAN START/END (art) | Post pan (no generation) |
| 38 | S28 | 0:59–1:01 | S22 again, with Allison | START | Seedance start_image, same motion as S22 |
| 39 | S29 | 1:01–1:05 | Title card redlined SEVEN → EIGHT, Linda VO | built | Post (done, approved) |

Video generations needed: **28** clips (S01–S05, S13–S19, S13H–S19H, S22, S23, S23A–C, S26, S24, S25, S28). Post-built, no generation: S06–S12 (fallback Seedance), S21, S27, S21P, S29. S20 is cut.

---
## ACT I — The Architect arrives (0:00–0:12)

### S01 · 0:00–0:03 · Aerial: pier at sunset, yellow Ferrari approaching
- **Frames:** START `02_STORYBOARD/ACT_01/MAG7_SHOT_01_START_R02.png`
- **References:** `01_REFERENCES/ENVIRONMENTS/PIER/approved/`
- **Method:** Seedance 2.5 start_image, 4 s → 3.0 s
- **Motion prompt (`MAG7_SHOT_01_ANIM_R01`):** Slow, steady forward aerial advance toward the waterfront. The small yellow car drives right to left along the pier road at constant speed. Gentle ocean swell and glints on the water. No camera rotation or shake; no other vehicles or people. [HOLD] [STYLE] [NEG]
- **QA:** one car; direction right→left; sun stays screen-left

### S02 · 0:03–0:06 · Low rear tracking on the Ferrari; BBY TIGR
- **Frames:** START `02_STORYBOARD/ACT_01/MAG7_SHOT_02_START_R02.png`
- **References:** plate artwork upload a57f2c1e (BBY TIGR)
- **Method:** Seedance 2.5 start_image, 4 s → 3.0 s; plate replaced in post
- **Motion prompt (`MAG7_SHOT_02_ANIM_R01`):** Camera tracks directly behind the car at matching speed, locked to it, heading into the sunset. Wheels turn naturally; barrier lights and pavement reflections stream past consistently with the travel. The car keeps its exact shape; nothing added. [HOLD] [STYLE] [NEG]
- **QA:** wheel rotation matches travel; car shape stable; plate region trackable for the post replacement

### S03 · 0:06–0:08 · Ferrari decelerates and stops
- **Frames:** START `02_STORYBOARD/ACT_01/MAG7_SHOT_03_START_R03.png`; END `02_STORYBOARD/ACT_01/MAG7_SHOT_03_END_R03.png`
- **Method:** Seedance 2.5 start+end, 4 s → 2.0 s
- **Motion prompt (`MAG7_SHOT_03_ANIM_R01`):** Locked-off camera. The car decelerates smoothly and stops exactly at the end-frame position; wheel rotation slows to zero as it stops; a subtle suspension dip and settle. No skid, no smoke, no slide. [HOLD] [STYLE] [NEG]
- **QA:** stops on the END position; wheels stop with the car; 24 in barrier unchanged

### S04 · 0:08–0:10 · Noelle steps out, closes the door, looks to the ocean
- **Frames:** START `02_STORYBOARD/ACT_01/MAG7_SHOT_04_START_R06.png`; END `02_STORYBOARD/ACT_01/MAG7_SHOT_04_END_R04.png`
- **References:** `references/noelle/NOELLE_01_master_sheet.png` (purple pantsuit, I 💜 AI tee, black opaque sunglasses, black pointed pumps)
- **Method:** Seedance 2.5 start+end, 4 s → 2.0 s
- **Motion prompt (`MAG7_SHOT_04_ANIM_R01`):** Noelle steps out of the driver seat, stands, closes the front-hinged door with one hand (it swings shut, no bounce) and walks a step toward the ocean at screen-left. Sunglasses stay on and opaque. Locked-off camera. [HOLD] [STYLE] [NEG]
- **QA:** heels (black pumps) on both feet; door hinge physics; tee design unchanged

### S05 · 0:10–0:12 · Engines rev off-screen; Noelle turns with a knowing smile
- **Frames:** START `02_STORYBOARD/ACT_01/MAG7_SHOT_05_START_R03.png`; END `02_STORYBOARD/ACT_01/MAG7_SHOT_05_END_R02.png`
- **References:** `references/noelle/NOELLE_01_master_sheet.png` (purple pantsuit, I 💜 AI tee, black opaque sunglasses, black pointed pumps)
- **Method:** Seedance 2.5 or MiniMax start+end, 5 s → 2.0 s; SFX: engines revving off-screen right just before the turn (this is what makes her turn)
- **Motion prompt (`MAG7_SHOT_05_ANIM_R01`):** Noelle looks out at the ocean. At 0.4 s she reacts to a sound off-screen right: a brief pause, then she turns her head and upper body toward screen-right and a subtle knowing smile develops. Mouth closed. Sunglasses stay on. Feet planted. Locked-off camera. [HOLD] [STYLE] [NEG]
- **QA:** turn motivated (cut the revs SFX to land just before it); smile subtle; no speech-like mouth movement

---
## ACT II — The Seven arrive (0:12–0:26), Linda first

Each shot starts on the previous shot's END (the parked car) and the arriving car rolls in and covers it while the camera tracks back. S06 starts on the empty pier `01_REFERENCES/CAMERA_MASTERS/CAM_WHEEL_EMPTY_R02.png`. Cars never stop with the nose against the pier wall.

### S06 · 0:12–0:14 · Front-wheel arrival: Linda, deep-aubergine Aston Martin DBS
- **Frames:** START `01_REFERENCES/CAMERA_MASTERS/CAM_WHEEL_EMPTY_R02.png`; END `02_STORYBOARD/ACT_02/MAG7_SHOT_06_END_R01.png`
- **References:** `01_REFERENCES/VEHICLES/LINDA_ASTONMARTIN/approved/` (SIDE_L, WHEEL_FL)
- **Method:** **Recommended: post-built** (0 credits): cut the arriving car out of the END frame, slide it in from screen-right with an ease-out that lands on the beat, wheel rotation = distance ÷ radius (counter-clockwise for leftward travel), 2–3 px suspension settle, contact shadow; a slight scale-down of the plate sells the camera tracking back. Fallback: Seedance 2.5 start+end, 4 s → 2.0 s
- **Motion prompt (`MAG7_SHOT_06_ANIM_R01`):** (Fallback prompt) Low camera at wheel-hub height. The deep-aubergine Aston Martin DBS rolls in from screen-right, covering the empty pavement, decelerates from 1.2 s and stops exactly at the end-frame position at about 1.65 s, then holds; the camera eases back slightly as it arrives. The wheel turns counter-clockwise in proportion to travel and stops with the car. No skid. [HOLD] [STYLE] [NEG]
- **QA:** stop position matches the END frame; rotation direction vs travel; wheel design exact; cut lands on the beat

### S07 · 0:14–0:16 · Front-wheel arrival: Walter, metallic-silver Porsche 911 GT3 RS
- **Frames:** START `02_STORYBOARD/ACT_02/MAG7_SHOT_06_END_R01.png`; END `02_STORYBOARD/ACT_02/MAG7_SHOT_07_END_R01.png`
- **References:** `01_REFERENCES/VEHICLES/WALTER_PORSCHE/approved/` (SIDE_L, WHEEL_FL)
- **Method:** **Recommended: post-built** (0 credits): cut the arriving car out of the END frame, slide it in from screen-right with an ease-out that lands on the beat, wheel rotation = distance ÷ radius (counter-clockwise for leftward travel), 2–3 px suspension settle, contact shadow; a slight scale-down of the plate sells the camera tracking back. Fallback: Seedance 2.5 start+end, 4 s → 2.0 s
- **Motion prompt (`MAG7_SHOT_07_ANIM_R01`):** (Fallback prompt) Low camera at wheel-hub height. The metallic-silver Porsche 911 GT3 RS rolls in from screen-right, covering the car parked before it, decelerates from 1.2 s and stops exactly at the end-frame position at about 1.65 s, then holds; the camera eases back slightly as it arrives. The wheel turns counter-clockwise in proportion to travel and stops with the car. No skid. [HOLD] [STYLE] [NEG]
- **QA:** stop position matches the END frame; rotation direction vs travel; wheel design exact; cut lands on the beat

### S08 · 0:16–0:18 · Front-wheel arrival: Penny, emerald-green Lotus Emira
- **Frames:** START `02_STORYBOARD/ACT_02/MAG7_SHOT_07_END_R01.png`; END `02_STORYBOARD/ACT_02/MAG7_SHOT_08_END_R01.png`
- **References:** `01_REFERENCES/VEHICLES/PENNY_LOTUS/approved/` (SIDE_L, WHEEL_FL)
- **Method:** **Recommended: post-built** (0 credits): cut the arriving car out of the END frame, slide it in from screen-right with an ease-out that lands on the beat, wheel rotation = distance ÷ radius (counter-clockwise for leftward travel), 2–3 px suspension settle, contact shadow; a slight scale-down of the plate sells the camera tracking back. Fallback: Seedance 2.5 start+end, 4 s → 2.0 s
- **Motion prompt (`MAG7_SHOT_08_ANIM_R01`):** (Fallback prompt) Low camera at wheel-hub height. The emerald-green Lotus Emira rolls in from screen-right, covering the car parked before it, decelerates from 1.2 s and stops exactly at the end-frame position at about 1.65 s, then holds; the camera eases back slightly as it arrives. The wheel turns counter-clockwise in proportion to travel and stops with the car. No skid. [HOLD] [STYLE] [NEG]
- **QA:** stop position matches the END frame; rotation direction vs travel; wheel design exact; cut lands on the beat

### S09 · 0:18–0:20 · Front-wheel arrival: Stan, two-tone blue Bugatti Chiron
- **Frames:** START `02_STORYBOARD/ACT_02/MAG7_SHOT_08_END_R01.png`; END `02_STORYBOARD/ACT_02/MAG7_SHOT_09_END_R01.png`
- **References:** `01_REFERENCES/VEHICLES/STAN_BUGATTI/approved/` (SIDE_L, WHEEL_FL)
- **Method:** **Recommended: post-built** (0 credits): cut the arriving car out of the END frame, slide it in from screen-right with an ease-out that lands on the beat, wheel rotation = distance ÷ radius (counter-clockwise for leftward travel), 2–3 px suspension settle, contact shadow; a slight scale-down of the plate sells the camera tracking back. Fallback: Seedance 2.5 start+end, 4 s → 2.0 s
- **Motion prompt (`MAG7_SHOT_09_ANIM_R01`):** (Fallback prompt) Low camera at wheel-hub height. The two-tone blue Bugatti Chiron rolls in from screen-right, covering the car parked before it, decelerates from 1.2 s and stops exactly at the end-frame position at about 1.65 s, then holds; the camera eases back slightly as it arrives. The wheel turns counter-clockwise in proportion to travel and stops with the car. No skid. [HOLD] [STYLE] [NEG]
- **QA:** stop position matches the END frame; rotation direction vs travel; wheel design exact; cut lands on the beat

### S10 · 0:20–0:22 · Front-wheel arrival: Sonny, metallic-scarlet McLaren 720S
- **Frames:** START `02_STORYBOARD/ACT_02/MAG7_SHOT_09_END_R01.png`; END `02_STORYBOARD/ACT_02/MAG7_SHOT_10_END_R01.png`
- **References:** `01_REFERENCES/VEHICLES/SONNY_MCLAREN/approved/` (SIDE_L, WHEEL_FL)
- **Method:** **Recommended: post-built** (0 credits): cut the arriving car out of the END frame, slide it in from screen-right with an ease-out that lands on the beat, wheel rotation = distance ÷ radius (counter-clockwise for leftward travel), 2–3 px suspension settle, contact shadow; a slight scale-down of the plate sells the camera tracking back. Fallback: Seedance 2.5 start+end, 4 s → 2.0 s
- **Motion prompt (`MAG7_SHOT_10_ANIM_R01`):** (Fallback prompt) Low camera at wheel-hub height. The metallic-scarlet McLaren 720S rolls in from screen-right, covering the car parked before it, decelerates from 1.2 s and stops exactly at the end-frame position at about 1.65 s, then holds; the camera eases back slightly as it arrives. The wheel turns counter-clockwise in proportion to travel and stops with the car. No skid. [HOLD] [STYLE] [NEG]
- **QA:** stop position matches the END frame; rotation direction vs travel; wheel design exact; cut lands on the beat

### S11 · 0:22–0:24 · Front-wheel arrival: Eva, pearl-white Rolls-Royce Wraith
- **Frames:** START `02_STORYBOARD/ACT_02/MAG7_SHOT_10_END_R01.png`; END `02_STORYBOARD/ACT_02/MAG7_SHOT_11_END_R01.png`
- **References:** `01_REFERENCES/VEHICLES/EVA_ROLLSROYCE/approved/` (SIDE_L, WHEEL_FL)
- **Method:** **Recommended: post-built** (0 credits): cut the arriving car out of the END frame, slide it in from screen-right with an ease-out that lands on the beat, wheel rotation = distance ÷ radius (counter-clockwise for leftward travel), 2–3 px suspension settle, contact shadow; a slight scale-down of the plate sells the camera tracking back. Fallback: Seedance 2.5 start+end, 4 s → 2.0 s
- **Motion prompt (`MAG7_SHOT_11_ANIM_R01`):** (Fallback prompt) Low camera at wheel-hub height. The pearl-white Rolls-Royce Wraith rolls in from screen-right, covering the car parked before it, decelerates from 1.2 s and stops exactly at the end-frame position at about 1.65 s, then holds; the camera eases back slightly as it arrives. The wheel turns counter-clockwise in proportion to travel and stops with the car. No skid. [HOLD] [STYLE] [NEG]
- **QA:** stop position matches the END frame; rotation direction vs travel; wheel design exact; cut lands on the beat

### S12 · 0:24–0:26 · Front-wheel arrival: Rachel, obsidian-black Lamborghini Huracán EVO
- **Frames:** START `02_STORYBOARD/ACT_02/MAG7_SHOT_11_END_R01.png`; END `02_STORYBOARD/ACT_02/MAG7_SHOT_12_END_R01.png`
- **References:** `01_REFERENCES/VEHICLES/RACHEL_LAMBORGHINI/approved/` (SIDE_L, WHEEL_FL)
- **Method:** **Recommended: post-built** (0 credits): cut the arriving car out of the END frame, slide it in from screen-right with an ease-out that lands on the beat, wheel rotation = distance ÷ radius (counter-clockwise for leftward travel), 2–3 px suspension settle, contact shadow; a slight scale-down of the plate sells the camera tracking back. Fallback: Seedance 2.5 start+end, 4 s → 2.0 s
- **Motion prompt (`MAG7_SHOT_12_ANIM_R01`):** (Fallback prompt) Low camera at wheel-hub height. The obsidian-black Lamborghini Huracán EVO rolls in from screen-right, covering the car parked before it, decelerates from 1.2 s and stops exactly at the end-frame position at about 1.65 s, then holds; the camera eases back slightly as it arrives. The wheel turns counter-clockwise in proportion to travel and stops with the car. No skid. [HOLD] [STYLE] [NEG]
- **QA:** stop position matches the END frame; rotation direction vs travel; wheel design exact; cut lands on the beat

---
## ACT III — Footsteps + hero inserts (0:26–0:40), Option A

Each 2 s slot = ~0.9 s footfall (S13–S19, foot lands on the beat) + ~1.1 s low-angle hero insert (S13H–S19H). Hero framing (template S17H R03): ground-level camera behind the rear driver-side quarter, whole rear and centred plate in frame, character head to toe. Door open at normal height, swung outward and behind the character (it does NOT lift). Only Sonny's door lifts; Eva stands behind her rear-hinged door.

**STEP-OUT DIRECTION LOCK (director, 2026-12-01, applies to S13–S19):** every car's nose points screen-LEFT. The leg enters from the RIGHT side of the frame at seat height (upper right, hem/trouser at the top-right edge), the shin angles down and to the left, and the foot plants with the TOE POINTING LEFT, toward the nose, exactly as in each shot's approved END frame. The foot never comes from the left/pedal/hinge side, never drops vertically from the top edge, and never points right. QA each take on frame strips: entry side, entry height, toe direction at every sampled frame. (Grok Lite T01 came from the hinge side; T02 came from the right but dropped from the top with the toe pointing right. Both rejected.)

### S13 · 0:26–0:26.9 · Linda's black patent pump hits the pavement
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_13_START_R01.png`; END `02_STORYBOARD/ACT_03/MAG7_SHOT_13_END_R02.png`
- **References:** `01_REFERENCES/CHARACTERS/LINDA/approved/` (footwear panel); `01_REFERENCES/VEHICLES/LINDA_ASTONMARTIN/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start+end, 4 s → 0.9 s (keep the footfall frame on the beat)
- **Notes:** Linda: pencil skirt, never trousers.
- **Motion prompt (`MAG7_SHOT_13_ANIM_R01`):** Static low camera at the open driver door of the deep-aubergine Aston Martin DBS. The foot in the black patent pump (red pencil skirt hem, bare calf) extends from the footwell, crosses the sill and lands flat and firmly on the pavement at about 0.6 s, then a small weight transfer and fabric settle. One foot only; correct ankle anatomy. No face, no full body. Door does not move. [HOLD] [STYLE] [NEG]
- **QA:** firm contact (no float or slide); shoe and garment per sheet; framing identical across the seven

### S13H · 0:26.9–0:28 · Linda hero insert, plate FNE PRNT
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_13H_LINDA_HERO_R02.png`
- **References:** `01_REFERENCES/CHARACTERS/LINDA/approved/` sheet; `01_REFERENCES/VEHICLES/LINDA_ASTONMARTIN/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start_image, 4 s → 1.1 s
- **Motion prompt (`MAG7_SHOT_13H_ANIM_R01`):** Ground-level camera behind the rear quarter of the deep-aubergine Aston Martin DBS, very slow push-in and slight rise. Linda stands by the car, arms crossed, body and face turned to screen-left, away from the car: a slow, unimpressed blink; a slight tilt of the head; arms stay crossed. Door open at normal height, swung outward and behind the character (it does NOT lift). The car and door do not move. Plate stays centred on the rear. [HOLD] [STYLE] [NEG]
- **QA:** pose and props per the director (see pose); door state unchanged; plate area stable for replacement; face identity per sheet

### S14 · 0:28–0:28.9 · Walter's black lace-up derby hits the pavement
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_14_START_R01.png`; END `02_STORYBOARD/ACT_03/MAG7_SHOT_14_END_R01.png`
- **References:** `01_REFERENCES/CHARACTERS/WALTER/approved/` (footwear panel); `01_REFERENCES/VEHICLES/WALTER_PORSCHE/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start+end, 4 s → 0.9 s (keep the footfall frame on the beat)
- **Motion prompt (`MAG7_SHOT_14_ANIM_R01`):** Static low camera at the open driver door of the metallic-silver Porsche 911 GT3 RS. The foot in the black lace-up derby (light-grey pleated trouser) extends from the footwell, crosses the sill and lands flat and firmly on the pavement at about 0.6 s, then a small weight transfer and fabric settle. One foot only; correct ankle anatomy. No face, no full body. Door does not move. [HOLD] [STYLE] [NEG]
- **QA:** firm contact (no float or slide); shoe and garment per sheet; framing identical across the seven

### S14H · 0:28.9–0:30 · Walter hero insert, plate WEB BOSS
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_14H_WALTER_HERO_R02.png`
- **References:** `01_REFERENCES/CHARACTERS/WALTER/approved/` sheet; `01_REFERENCES/VEHICLES/WALTER_PORSCHE/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start_image, 4 s → 1.1 s
- **Motion prompt (`MAG7_SHOT_14H_ANIM_R01`):** Ground-level camera behind the rear quarter of the metallic-silver Porsche 911 GT3 RS, very slow push-in and slight rise. Walter stands by the car, hands in pockets: a small weight shift and a confident half-smile; hands stay in pockets. Door open at normal height, swung outward and behind the character (it does NOT lift). The car and door do not move. Plate stays centred on the rear. [HOLD] [STYLE] [NEG]
- **QA:** pose and props per the director (see pose); door state unchanged; plate area stable for replacement; face identity per sheet

### S15 · 0:30–0:30.9 · Penny's teal pointed flat hits the pavement
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_15_START_R01.png`; END `02_STORYBOARD/ACT_03/MAG7_SHOT_15_END_R01.png`
- **References:** `01_REFERENCES/CHARACTERS/PENNY/approved/` (footwear panel); `01_REFERENCES/VEHICLES/PENNY_LOTUS/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start+end, 4 s → 0.9 s (keep the footfall frame on the beat)
- **Motion prompt (`MAG7_SHOT_15_ANIM_R01`):** Static low camera at the open driver door of the emerald-green Lotus Emira. The foot in the teal pointed flat (green trouser) extends from the footwell, crosses the sill and lands flat and firmly on the pavement at about 0.6 s, then a small weight transfer and fabric settle. One foot only; correct ankle anatomy. No face, no full body. Door does not move. [HOLD] [STYLE] [NEG]
- **QA:** firm contact (no float or slide); shoe and garment per sheet; framing identical across the seven

### S15H · 0:30.9–0:32 · Penny hero insert, plate FIND ME
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_15H_PENNY_HERO_R02.png`
- **References:** `01_REFERENCES/CHARACTERS/PENNY/approved/` sheet; `01_REFERENCES/VEHICLES/PENNY_LOTUS/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start_image, 4 s → 1.1 s
- **Motion prompt (`MAG7_SHOT_15H_ANIM_R01`):** Ground-level camera behind the rear quarter of the emerald-green Lotus Emira, very slow push-in and slight rise. Penny stands by the car, one hand on hip, no phone: she flicks her hair back with her free hand, then settles; the other hand stays on her hip; nothing in her hands. Door open at normal height, swung outward and behind the character (it does NOT lift). The car and door do not move. Plate stays centred on the rear. [HOLD] [STYLE] [NEG]
- **QA:** pose and props per the director (see pose); door state unchanged; plate area stable for replacement; face identity per sheet

### S16 · 0:32–0:32.9 · Stan's tan brogue with navy sock hits the pavement
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_16_START_R01.png`; END `02_STORYBOARD/ACT_03/MAG7_SHOT_16_END_R01.png`
- **References:** `01_REFERENCES/CHARACTERS/STAN/approved/` (footwear panel); `01_REFERENCES/VEHICLES/STAN_BUGATTI/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start+end, 4 s → 0.9 s (keep the footfall frame on the beat)
- **Motion prompt (`MAG7_SHOT_16_ANIM_R01`):** Static low camera at the open driver door of the two-tone blue Bugatti Chiron. The foot in the tan brogue with navy sock (charcoal suit trouser) extends from the footwell, crosses the sill and lands flat and firmly on the pavement at about 0.6 s, then a small weight transfer and fabric settle. One foot only; correct ankle anatomy. No face, no full body. Door does not move. [HOLD] [STYLE] [NEG]
- **QA:** firm contact (no float or slide); shoe and garment per sheet; framing identical across the seven

### S16H · 0:32.9–0:34 · Stan hero insert, plate GT LEADS
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_16H_STAN_HERO_R04.png`
- **References:** `01_REFERENCES/CHARACTERS/STAN/approved/` sheet; `01_REFERENCES/VEHICLES/STAN_BUGATTI/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start_image, 4 s → 1.1 s
- **Motion prompt (`MAG7_SHOT_16H_ANIM_R01`):** Ground-level camera behind the rear quarter of the two-tone blue Bugatti Chiron, very slow push-in and slight rise. Stan stands by the car, holding a tablet, over-ear headset on: he taps the tablet twice and glances up; headset stays on. Door open at normal height, swung outward and behind the character (it does NOT lift). The car and door do not move. Plate stays centred on the rear. [HOLD] [STYLE] [NEG]
- **QA:** pose and props per the director (see pose); door state unchanged; plate area stable for replacement; face identity per sheet

### S17 · 0:34–0:34.9 · Sonny's black penny loafer hits the pavement
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_17_START_R01.png`; END `02_STORYBOARD/ACT_03/MAG7_SHOT_17_END_R01.png`
- **References:** `01_REFERENCES/CHARACTERS/SONNY/approved/` (footwear panel); `01_REFERENCES/VEHICLES/SONNY_MCLAREN/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start+end, 4 s → 0.9 s (keep the footfall frame on the beat)
- **Motion prompt (`MAG7_SHOT_17_ANIM_R01`):** Static low camera at the open driver door of the metallic-scarlet McLaren 720S. The foot in the black penny loafer (red suit trouser) extends from the footwell, crosses the sill and lands flat and firmly on the pavement at about 0.6 s, then a small weight transfer and fabric settle. One foot only; correct ankle anatomy. No face, no full body. Door does not move. [HOLD] [STYLE] [NEG]
- **QA:** firm contact (no float or slide); shoe and garment per sheet; framing identical across the seven

### S17H · 0:34.9–0:36 · Sonny hero insert, plate I POST 4U
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_17H_SONNY_HERO_R03.png`
- **References:** `01_REFERENCES/CHARACTERS/SONNY/approved/` sheet; `01_REFERENCES/VEHICLES/SONNY_MCLAREN/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start_image, 4 s → 1.1 s
- **Motion prompt (`MAG7_SHOT_17H_ANIM_R01`):** Ground-level camera behind the rear quarter of the metallic-scarlet McLaren 720S, very slow push-in and slight rise. Sonny stands by the car, looking at his phone, face visible: his thumb scrolls the phone; a small grin; he does not look up. Dihedral door raised up and forward (the only door that lifts). The car and door do not move. Plate stays centred on the rear. [HOLD] [STYLE] [NEG]
- **QA:** pose and props per the director (see pose); door state unchanged; plate area stable for replacement; face identity per sheet

### S18 · 0:36–0:36.9 · Eva's black stiletto hits the pavement
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_18_START_R01.png`; END `02_STORYBOARD/ACT_03/MAG7_SHOT_18_END_R02.png`
- **References:** `01_REFERENCES/CHARACTERS/EVA/approved/` (footwear panel); `01_REFERENCES/VEHICLES/EVA_ROLLSROYCE/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start+end, 4 s → 0.9 s (keep the footfall frame on the beat)
- **Motion prompt (`MAG7_SHOT_18_ANIM_R01`):** Static low camera at the open driver door of the pearl-white Rolls-Royce Wraith. The foot in the black stiletto (pink suit trouser) extends from the footwell, crosses the sill and lands flat and firmly on the pavement at about 0.6 s, then a small weight transfer and fabric settle. One foot only; correct ankle anatomy. No face, no full body. Door does not move. [HOLD] [STYLE] [NEG]
- **QA:** firm contact (no float or slide); shoe and garment per sheet; framing identical across the seven

### S18H · 0:36.9–0:38 · Eva hero insert, plate TIME BAC
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_18H_EVA_HERO_R06.png`
- **References:** `01_REFERENCES/CHARACTERS/EVA/approved/` sheet; `01_REFERENCES/VEHICLES/EVA_ROLLSROYCE/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start_image, 4 s → 1.1 s
- **Motion prompt (`MAG7_SHOT_18H_ANIM_R01`):** Ground-level camera behind the rear quarter of the pearl-white Rolls-Royce Wraith, very slow push-in and slight rise. Eva stands by the car, holding a notebook and pen: she writes a quick note in the notebook and glances up. Rear-hinged coach door, hinged aft of the driver, open toward camera; the camera sees its pearl-white exterior face, never the leather interior; Eva stands behind it. The car and door do not move. Plate stays centred on the rear. [HOLD] [STYLE] [NEG]
- **QA:** pose and props per the director (see pose); door state unchanged; plate area stable for replacement; face identity per sheet

### S19 · 0:38–0:38.9 · Rachel's teal pointed flat hits the pavement
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_19_START_R01.png`; END `02_STORYBOARD/ACT_03/MAG7_SHOT_19_END_R01.png`
- **References:** `01_REFERENCES/CHARACTERS/RACHEL/approved/` (footwear panel); `01_REFERENCES/VEHICLES/RACHEL_LAMBORGHINI/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start+end, 4 s → 0.9 s (keep the footfall frame on the beat)
- **Motion prompt (`MAG7_SHOT_19_ANIM_R01`):** Static low camera at the open driver door of the obsidian-black Lamborghini Huracán EVO. The foot in the teal pointed flat (dark-green trouser) extends from the footwell, crosses the sill and lands flat and firmly on the pavement at about 0.6 s, then a small weight transfer and fabric settle. One foot only; correct ankle anatomy. No face, no full body. Door does not move. [HOLD] [STYLE] [NEG]
- **QA:** firm contact (no float or slide); shoe and garment per sheet; framing identical across the seven

### S19H · 0:38.9–0:40 · Rachel hero insert, plate RNG RNG
- **Frames:** START `02_STORYBOARD/ACT_03/MAG7_SHOT_19H_RACHEL_HERO_R02.png`
- **References:** `01_REFERENCES/CHARACTERS/RACHEL/approved/` sheet; `01_REFERENCES/VEHICLES/RACHEL_LAMBORGHINI/approved/` DOOR_OPEN_L
- **Method:** Seedance 2.5 start_image, 4 s → 1.1 s
- **Motion prompt (`MAG7_SHOT_19H_ANIM_R01`):** Ground-level camera behind the rear quarter of the obsidian-black Lamborghini Huracán EVO, very slow push-in and slight rise. Rachel stands by the car, phone held to her ear, on a call: she talks on the phone (small natural mouth movement, no lip sync needed), free hand gesturing slightly. Door open at normal height, swung outward and behind the character (it does NOT lift). The car and door do not move. Plate stays centred on the rear. [HOLD] [STYLE] [NEG]
- **QA:** pose and props per the director (see pose); door state unchanged; plate area stable for replacement; face identity per sheet

---
## ACT IV — The Magnificent Seven (0:40–0:51.5)

### S21 · 0:40–0:43 · Lineup pan across the director's art (Noelle + seven), ending on Noelle
- **Frames:** PAN START `02_STORYBOARD/ACT_04/MAG7_SHOT_21_PAN_START_R01.png`; PAN END `02_STORYBOARD/ACT_04/MAG7_SHOT_21_PAN_END_R01.png`; source `01_REFERENCES/ENSEMBLE_USER/MAG7_LINEUP_SEVEN_PLUS_LINDA_R01.png`
- **Method:** **Post-built, no generation:** slow lateral pan left to right across the source art, eased, ending on Noelle. No title here (the title is S21P).
- **Motion prompt (`MAG7_SHOT_21_ANIM_R01`):** n/a (post move). [HOLD] [STYLE] [NEG]
- **QA:** ends framed on Noelle; no upscale softness on faces

### S22 · 0:43–0:45 · Low hero shot from the water: the eight along the barrier
- **Frames:** START `02_STORYBOARD/ACT_04/MAG7_SHOT_22_START_R09.png`
- **References:** all 8 character sheets
- **Method:** Seedance 2.5 start_image, 4 s → 2.0 s (or post parallax if faces drift)
- **Motion prompt (`MAG7_SHOT_22_ANIM_R01`):** Camera at the water surface, very slow push-in. The eight stand along the 24 in barrier looking out to sea; subtle wind in hair and clothing; small swells and glints on the water in the foreground. Nobody turns, walks or speaks. [HOLD] [STYLE] [NEG]
- **QA:** count = 8; identities and wardrobe per sheets (Rachel navy blazer + green trousers); no face morph

### S21P · 0:45–0:47 · Black title card THE MAGNIFICENT SEVEN
- **Built and approved:** `06_EDIT/title_cards/MAG7_S21P_TITLE_KENBURNS_2s_PREVIEW.mp4` (2 s Ken Burns push-in, 1.00 → 1.08). Frame `02_STORYBOARD/ACT_04/MAG7_SHOT_21P_TITLE_R01.png`. Tyre screech enters at ~0:46.5 and carries into S23. No generation.

### S23 · 0:47–0:48.5 · The group turns toward the screech
- **Frames:** START `02_STORYBOARD/ACT_04/MAG7_SHOT_23_START_R05.png`
- **References:** all 8 character sheets
- **Method:** Seedance 2.5 start_image, 4 s → 1.5 s; screech SFX continues from S21P
- **Motion prompt (`MAG7_SHOT_23_ANIM_R01`):** The eight react to a tyre screech off-screen right: staggered by a few frames, each turns head and shoulders toward screen-right with surprised, curious expressions. Feet stay planted; nobody swaps places. Very slight camera drift. [HOLD] [STYLE] [NEG]
- **QA:** no position swaps; stagger natural; identities hold

### S23A · 0:48.5–0:49.5 · Orbital drift 1: the ruby Ferrari's nose enters from the right
- **Frames:** START `02_STORYBOARD/ACT_04/MAG7_SHOT_23A_R01.png`
- **References:** `01_REFERENCES/VEHICLES/ALLISON_FERRARI/approved/` (SIDE_L, FRONT3Q_L)
- **Method:** Seedance 2.5 start_image, 4 s → 1.0 s
- **Motion prompt (`MAG7_SHOT_23A_ANIM_R01`):** Low camera tracking the group. The ruby-red Ferrari's nose and front wheel slide in from the right edge, sideways, front wheel counter-steering, tyre smoke rolling; the crew keeps turning toward it. The car moves right to left; it never touches anyone. [HOLD] [STYLE] [NEG]
- **QA:** drift physics (slip angle, counter-steer, smoke from the rear tyres); no contact; driver not revealed; no badges

### S23B · 0:49.5–0:50.5 · Orbital drift 2: rear sweep between camera and group, IFALO UP
- **Frames:** START `02_STORYBOARD/ACT_04/MAG7_SHOT_23B_R02.png`
- **References:** `01_REFERENCES/VEHICLES/ALLISON_FERRARI/approved/` (SIDE_L, FRONT3Q_L)
- **Method:** Seedance 2.5 start_image, 4 s → 1.0 s
- **Motion prompt (`MAG7_SHOT_23B_ANIM_R01`):** The Ferrari sweeps clockwise between the camera and the group, rear and IFALO UP plate to camera, rear tyres spinning and smoking, the car sliding at a steady angle. The group stays behind it, watching. Low camera, slight pan to follow. [HOLD] [STYLE] [NEG]
- **QA:** drift physics (slip angle, counter-steer, smoke from the rear tyres); no contact; driver not revealed; no badges

### S23C · 0:50.5–0:51.5 · Orbital drift 3: the Ferrari stops at an angle, nose ~3 ft from Noelle
- **Frames:** START `02_STORYBOARD/ACT_04/MAG7_SHOT_23C_R06.png`
- **References:** `01_REFERENCES/VEHICLES/ALLISON_FERRARI/approved/` (SIDE_L, FRONT3Q_L)
- **Method:** Seedance 2.5 start_image, 4 s → 1.0 s
- **Motion prompt (`MAG7_SHOT_23C_ANIM_R01`):** The Ferrari finishes its arc and stops, nose pointing at Noelle about 3 ft from her; the suspension settles, smoke drifts across the pavement, the tyre marks arc into the rear wheels. The group holds still. Wide static camera. [HOLD] [STYLE] [NEG]
- **QA:** drift physics (slip angle, counter-steer, smoke from the rear tyres); no contact; driver not revealed; no badges

---
## ACT V — The Eighth arrives, and the shoot starts over (0:51.5–1:05)

### S26 · 0:51.5–0:52.5 · Noelle lowers her glasses
- **Frames:** START `02_STORYBOARD/ACT_05/MAG7_SHOT_26_START_R02.png`; END `02_STORYBOARD/ACT_05/MAG7_SHOT_26_END_R07.png`
- **References:** `references/noelle/NOELLE_01_master_sheet.png` (purple pantsuit, I 💜 AI tee, black opaque sunglasses, black pointed pumps)
- **Method:** Seedance 2.5 or MiniMax start+end, 5 s → 1.0 s. No dialogue
- **Motion prompt (`MAG7_SHOT_26_ANIM_R01`):** Noelle, front-facing, lowers her sunglasses slightly with her RIGHT hand, one eyebrow lifts, a warm amused smile. Mouth closed throughout. [HOLD] [STYLE] [NEG]
- **QA:** right hand; glasses move only as intended; tee design unchanged; mouth closed

### S24 · 0:52.5–0:53.5 · Allison's black pump hits the pavement
- **Frames:** START `02_STORYBOARD/ACT_05/MAG7_SHOT_24_START_R03.png`; END `02_STORYBOARD/ACT_05/MAG7_SHOT_24_END_R03.png`
- **References:** `01_REFERENCES/CHARACTERS/ALLISON/approved/`; `01_REFERENCES/VEHICLES/ALLISON_FERRARI/approved/ALLISON_FERRARI_DOOR_OPEN_L_R03.png`
- **Method:** Seedance 2.5 start+end, 4 s → 1.0 s (matches the Act III footfalls, bold style)
- **Motion prompt (`MAG7_SHOT_24_ANIM_R01`):** Static low camera at the Ferrari's open door, smoke wisps at the edges. Allison's foot in a black pointed pump comes out under her black pencil skirt and lands firmly on the pavement at about 0.6 s. One foot only. No face. [HOLD] [STYLE] [NEG]
- **QA:** black pencil skirt, never trousers; firm contact; framing echoes S13–S19

### S25 · 0:53.5–0:56 · Allison: "Did I miss it?"
- **Frames:** START `02_STORYBOARD/ACT_05/MAG7_SHOT_25_START_R05.png`
- **References:** `01_REFERENCES/CHARACTERS/ALLISON/approved/`; ALLISON_FERRARI sheet
- **Method:** Seedance 2.5 start_image, 5 s → 2.5 s; then lip sync on a face crop (EP06 method). Allison = Skye (approved); VO take `05_AUDIO/VO/MAG7_S25_ALLISON_DID_I_MISS_IT_R01.mp3`
- **Motion prompt (`MAG7_SHOT_25_ANIM_R01`):** Camera on the Ferrari's right side; Allison stands on the far side with the car between her and camera, smoke clearing. She waves with a playful, apologetic grin toward the team at screen-left and says "Did I miss it?". Slight push-in. [HOLD] [STYLE] [NEG]
- **QA:** identity per sheet (red blouse, black pencil skirt); same wave as the frame; mouth closed before the line

### S27 · 0:56–0:59 · The crew "re-shoots": the same lineup pan, now nine
- **Frames:** PAN START `02_STORYBOARD/ACT_05/MAG7_SHOT_27_PAN_START_R02.png`; PAN END `02_STORYBOARD/ACT_05/MAG7_SHOT_27_PAN_END_R02.png`; source `01_REFERENCES/ENSEMBLE_USER/MAG7_USER_LINEUP_EIGHT_UP4K.png`
- **Method:** **Post-built, no generation:** the exact S21 move (same speed and easing) on the nine-person art. No title.
- **Motion prompt (`MAG7_SHOT_27_ANIM_R01`):** n/a (post move). [HOLD] [STYLE] [NEG]
- **QA:** move matches S21 so the repeat reads as a re-shoot

### S28 · 0:59–1:01 · S22 again, now with Allison in the line
- **Frames:** START `02_STORYBOARD/ACT_05/MAG7_SHOT_28_START_R01.png`
- **References:** all 9 character sheets
- **Method:** Seedance 2.5 start_image, 4 s → 2.0 s, with the S22 motion prompt word for word (it is a re-shoot)
- **Motion prompt (`MAG7_SHOT_28_ANIM_R01`):** Camera at the water surface, very slow push-in. The nine stand along the 24 in barrier looking out to sea; subtle wind in hair and clothing; small swells and glints on the water. Nobody turns, walks or speaks. [HOLD] [STYLE] [NEG]
- **QA:** count = 9; Allison between Eva and Walter; matches S22 motion

### S29 · 1:01–1:05 · Title card redlined SEVEN → EIGHT
- **Built and approved:** `06_EDIT/title_cards/MAG7_S29_TITLE_REDLINE_ANIM_R01.mp4` (4 s, Linda VO "I found a discrepancy" `05_AUDIO/VO/MAG7_S29_LINDA_DISCREPANCY_R01.mp3`). No generation.

---
## Still to do before GATE 04

- Plate assets R02 built (`assets/plates/*_florida_plate.png`, lettering matched to the BBY TIGR photo; awaiting the director's look check); applied in post after each clip is generated.
- Director approval of the shots to generate, in the director's words (at most 2 jobs at a time).
