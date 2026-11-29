# MAG7: Shot-by-Shot Animation Prompt Manifest (v1.0)

> Source: `00_ADMIN/MAG7_DIRECTIVE_v1.0.md`. **Nothing here has been generated.** The director supplies all reference and storyboard images. The START/END briefs say what each storyboard frame must contain; the motion prompts are what the video model receives at GATE 04.
> Model notes (verified 2026-11-29): Seedance 2.5 supports `start_image`, `end_image` and up to 30 `image_references` in `omni_reference` mode, 4–30s, up to 1080p. Generated clips are 24 fps, conformed to the 30 fps timeline (blocker B8).
> **Filenames:** `02_STORYBOARD/ACT_0N/MAG7_SHOT_NN_START_R01.png`, `…_END_R01.png`; clips `04_GENERATED_CLIPS/MAG7_SHOT_NN_ANIM_R01.mp4`. Approved versions are never overwritten: new revisions are R02, R03…
> Every image brief and motion prompt carries **[STYLE]** and **[NEG]**:

- [STYLE] Premium 2.5D Miami graphic-novel illustration: refined ink contours, cinematic cel shading, magenta and orange sunset, purple shadows, golden highlights, tropical surroundings, realistic automotive proportions, believable human anatomy. Same rendering as the attached approved references.
- [NEG] No text, letters, typography, speech bubbles, motion lines, logos, badges, emblems, wordmarks, model scripts or watermarks. No photorealism, no anime. No extra people, limbs, cars or duplicated objects.
- [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master.
- Vehicle clause: Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car.

## Shot table

| Shot | Time | Beat | Frames to supply | Method |
|---|---|---|---|---|
| 01 | 00:00–00:03 | Aerial establishing: pier at sunset, yellow Ferrari approaching | START | Seedance 2.5 `omni_reference` |
| 02 | 00:03–00:06 | Low rear three-quarter tracking: yellow Ferrari, BBY TIGR | START | Seedance 2.5 start_image |
| 03 | 00:06–00:08 | Ferrari decelerates and stops | START, END | Seedance 2.5 start+end |
| 04 | 00:08–00:10 | Noelle exits driver side, closes the door, looks toward the ocean | START, END | Seedance 2.5 start+end |
| 05 | 00:10–00:12 | Noelle turns toward the entrance; knowing smile | START, END | MiniMax H3 / Seedance 2.5 start+end |
| 06 | 00:12–00:14 | Front-wheel arrival: RACHEL's obsidian-black Lamborghini Huracán EVO | START (= CAMERA_MASTER_WHEEL, shared), END | **Recommended: post-built** from the approved END frame |
| 07 | 00:14–00:16 | Front-wheel arrival: EVA's pearl-white Rolls-Royce Wraith | START (= CAMERA_MASTER_WHEEL, shared), END | **Recommended: post-built** from the approved END frame |
| 08 | 00:16–00:18 | Front-wheel arrival: SONNY's metallic-scarlet McLaren 720S | START (= CAMERA_MASTER_WHEEL, shared), END | **Recommended: post-built** from the approved END frame |
| 09 | 00:18–00:20 | Front-wheel arrival: STAN's midnight-blue Bugatti Chiron | START (= CAMERA_MASTER_WHEEL, shared), END | **Recommended: post-built** from the approved END frame |
| 10 | 00:20–00:22 | Front-wheel arrival: PENNY's emerald-green Lotus Emira | START (= CAMERA_MASTER_WHEEL, shared), END | **Recommended: post-built** from the approved END frame |
| 11 | 00:22–00:24 | Front-wheel arrival: WALTER's metallic-silver Porsche 911 GT3 RS | START (= CAMERA_MASTER_WHEEL, shared), END | **Recommended: post-built** from the approved END frame |
| 12 | 00:24–00:26 | Front-wheel arrival: LINDA's deep-aubergine Aston Martin DBS Superleggera | START (= CAMERA_MASTER_WHEEL, shared), END | **Recommended: post-built** from the approved END frame |
| 13 | 00:26–00:28 | Footwear exit: RACHEL (black high heel) | START, END | Seedance 2.5 start+end |
| 14 | 00:28–00:30 | Footwear exit: EVA (white high heel) | START, END | Seedance 2.5 start+end |
| 15 | 00:30–00:32 | Footwear exit: SONNY (black loafer) | START, END | Seedance 2.5 start+end |
| 16 | 00:32–00:34 | Footwear exit: STAN (Stan's approved formal footwear) | START, END | Seedance 2.5 start+end |
| 17 | 00:34–00:36 | Footwear exit: PENNY (Penny's approved footwear) | START, END | Seedance 2.5 start+end |
| 18 | 00:36–00:38 | Footwear exit: WALTER (Walter's approved footwear) | START, END | Seedance 2.5 start+end |
| 19 | 00:38–00:40 | Footwear exit: LINDA (Linda's approved footwear) | START, END | Seedance 2.5 start+end |
| 20 | 00:40–00:44 | Lateral reveal: the seven by the ocean | START (TEAM_01, layered) | **Recommended: post 2.5D parallax** from layered TEAM_01 |
| 21 | 00:44–00:47 | Hero shot: Noelle ahead of the seven, all looking screen-left | START (TEAM_01B) | Post slow push-in on TEAM_01B |
| 22 | 00:47–00:50 | Horn beeps; staggered head turns to screen-right | START (= S21 last frame), END (TEAM_01B_TURNED) | **Recommended:** per-character head-turn passes |
| 23 | 00:50–00:53 | Ruby-red Ferrari enters: front three-quarter tracking | START | Seedance 2.5 start_image |
| 24 | 00:53–00:55 | Front-wheel arrival: Allison's Ferrari 812 (same master) | START (= CAMERA_MASTER_WHEEL), END | Post-built |
| 25 | 00:55–00:57 | Footwear exit: Allison | START, END | Seedance 2.5 start+end → 2.0s |
| 26 | 00:57–01:00 | Allison reveal: tilt up from shoes to face; "Room for one more?" | START (tall full-body still), (lip-sync face crop) | **Recommended:** one approved **tall full-body hero still** |
| 27 | 01:00–01:02 | Noelle lowers her sunglasses slightly; "Always." | START, END | MiniMax H3 / Seedance start+end |
| 28 | 01:02–01:05 | Final hero: all nine (TEAM_02); title composited separately | START (TEAM_02, layered) | Post 2.5D parallax/push on layered TEAM_02 |

Frames to supply: count each START/END marked above, except the shared wheel master (one image used by 8 shots) and derived frames.

---
## ACT I — THE ARCHITECT ARRIVES

### MAG7_SHOT_01 · 00:00–00:03 · Aerial establishing: pier at sunset, yellow Ferrari approaching
- **Frames:** START
- **References to attach:** PIER master (aerial), NOELLE_FERRARI_01 sheet, NOELLE_POSTER_HERO (style)
- **Method / model:** Seedance 2.5 `omni_reference`, start_image + refs, 4s gen → 3.0s used
- **START frame brief (`MAG7_SHOT_01_START_R01.png`):** High aerial view of the full Miami pier at sunset, slightly angled down. Ocean and sun to screen-left, pier road entering from screen-right. A small yellow wedge hardtop coupe (FERRARI_01) on the pier road, travelling right to left toward the waterfront, about one-twentieth of frame width. Atmospheric haze, golden highlights on the water. Upper third calm sky. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_01_ANIM_R01`):** Slow, steady forward aerial advance toward the waterfront. The yellow car keeps driving right to left along the pier road at constant speed, wheels turning. Gentle ocean swell and glints. No camera rotation, no shake, no other vehicles, no people. [STYLE] [NEG]
- **QA focus:** Single car; direction right→left; sun stays screen-left; no badges at aerial scale

### MAG7_SHOT_02 · 00:03–00:06 · Low rear three-quarter tracking: yellow Ferrari, BBY TIGR
- **Frames:** START
- **References to attach:** NOELLE_FERRARI_01: CAR_MASTER_REAR_3Q, CAR_MASTER_REAR; PIER road view; BBY TIGR plate artwork
- **Method / model:** Seedance 2.5 start_image, 4s → 3.0s; plate replaced in post with `assets/plates/BBY_TIGR_florida_plate.png` (EP06 method). Fallback: EP06 parallax rig
- **START frame brief (`MAG7_SHOT_02_START_R01.png`):** Low camera close behind the yellow FERRARI_01 hardtop, rear three-quarter from its left (driver) side, the car heading toward screen-left on the pier road, the ocean and sunset ahead and left. Quad exhausts, rectangular tail lights, plate area clean and legible (BBY TIGR composited in post). Noelle's curls just visible through the rear glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_02_ANIM_R01`):** Camera tracks behind and slightly beside the car at matching speed, locked to it. Wheels rotate naturally. Pier barrier, lamp posts and palms stream past consistently with travel. Car keeps its exact shape: no spoiler, nothing added. No other vehicles. [STYLE] [NEG]
- **QA focus:** Plate legible (post asset); wheel rotation matches travel; background parallax consistent; hardtop roof intact

### MAG7_SHOT_03 · 00:06–00:08 · Ferrari decelerates and stops
- **Frames:** START, END
- **References to attach:** FERRARI_01 side and front 3/4; PIER stop-position view
- **Method / model:** Seedance 2.5 start+end, 4s → 2.0s window
- **START frame brief (`MAG7_SHOT_03_START_R01.png`):** Side view, camera at waist height, of the yellow FERRARI_01 rolling right to left across the pier pavement at moderate speed, the driver (left) side toward camera, Noelle visible through the side glass, ocean and sun behind to screen-left. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_03_END_R01.png`):** Same camera and framing. The car is stopped at the stop mark, front wheel slightly left of frame centre, suspension settled, wheels still, Noelle seated. Identical lighting and background. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_03_ANIM_R01`):** The car decelerates smoothly and stops at the end-frame position. Wheel rotation slows to zero exactly as the car stops; subtle forward suspension dip then settle. Locked-off static camera. No skid, no tyre smoke, no sliding. [STYLE] [NEG]
- **QA focus:** Wheel rotation ends with motion; no slide; stop matches the END frame

### MAG7_SHOT_04 · 00:08–00:10 · Noelle exits driver side, closes the door, looks toward the ocean
- **Frames:** START, END
- **References to attach:** NOELLE master sheet (+3Q, SIDE), FERRARI_01 side, S03 END
- **Method / model:** Seedance 2.5 start+end, 4s → 2.0s
- **START frame brief (`MAG7_SHOT_04_START_R01.png`):** Same framing as S03 END: the yellow car stopped, driver door (conventional, front-hinged) opening toward camera, Noelle beginning to stand out of the car. Exact NOELLE_01: purple tailored pantsuit, black rectangular sunglasses, dark curls per the master sheet, gold accessories, black tee with the two-line sans-serif 'I 💜 AI' design. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_04_END_R01.png`):** Noelle standing beside the closed driver door, three-quarter back to camera, face turned toward the ocean at screen-left, relaxed confident posture. Door closed, car unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_04_ANIM_R01`):** Noelle steps out of the driver seat, stands, closes the door with one hand naturally (door swings shut, no bounce), and looks out toward the ocean at screen-left. Sunglasses stay on, opaque. Locked-off camera. [STYLE] [NEG]
- **QA focus:** Head never above the roofline while exiting; door hinge physics; shirt text unchanged; hair per sheet

### MAG7_SHOT_05 · 00:10–00:12 · Noelle turns toward the entrance; knowing smile
- **Frames:** START, END
- **References to attach:** NOELLE master, NOELLE_MASTER_CLOSEUP, S04 END
- **Method / model:** MiniMax H3 / Seedance 2.5 start+end, 5s → 2.0s
- **START frame brief (`MAG7_SHOT_05_START_R01.png`):** Medium shot of Noelle by the car looking toward the ocean at screen-left (S04 END pose), sunset rim light. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_05_END_R01.png`):** Same framing. Noelle has turned her head and upper body toward screen-right (the pier entrance behind her), a subtle knowing smile, mouth closed. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_05_ANIM_R01`):** Noelle hears distant engines: a slight pause, then she turns her head and upper body toward screen-right, and a subtle knowing smile develops. Mouth closed. Sunglasses stay in place. Feet stay planted. Locked-off camera. [STYLE] [NEG]
- **QA focus:** Smile subtle; feet planted; no mouth movement reading as speech

---
## ACT II — THE SEVEN ARRIVE

### MAG7_SHOT_06 · 00:12–00:14 · Front-wheel arrival: RACHEL's obsidian-black Lamborghini Huracán EVO
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** RACHEL's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_06_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The obsidian-black Lamborghini Huracán EVO's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_06_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_07 · 00:14–00:16 · Front-wheel arrival: EVA's pearl-white Rolls-Royce Wraith
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** EVA's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_07_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The pearl-white Rolls-Royce Wraith's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_07_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_08 · 00:16–00:18 · Front-wheel arrival: SONNY's metallic-scarlet McLaren 720S
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** SONNY's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_08_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The metallic-scarlet McLaren 720S's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_08_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_09 · 00:18–00:20 · Front-wheel arrival: STAN's midnight-blue Bugatti Chiron
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** STAN's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_09_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The midnight-blue Bugatti Chiron's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_09_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_10 · 00:20–00:22 · Front-wheel arrival: PENNY's emerald-green Lotus Emira
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** PENNY's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_10_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The emerald-green Lotus Emira's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_10_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_11 · 00:22–00:24 · Front-wheel arrival: WALTER's metallic-silver Porsche 911 GT3 RS
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** WALTER's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_11_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The metallic-silver Porsche 911 GT3 RS's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_11_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_12 · 00:24–00:26 · Front-wheel arrival: LINDA's deep-aubergine Aston Martin DBS Superleggera
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** LINDA's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_12_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The deep-aubergine Aston Martin DBS Superleggera's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_12_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

---
## ACT III — THE FOOTSTEPS

### MAG7_SHOT_13 · 00:26–00:28 · Footwear exit: RACHEL (black high heel)
- **Frames:** START, END
- **References to attach:** RACHEL sheet (footwear and lower-garment panels), RACHEL's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_13_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the obsidian-black Lamborghini Huracán EVO, conventional front-hinged door open per the start-frame convention. Visible: sill, door lower edge, footwell, and RACHEL's black high heel (as RACHEL sheet) with Rachel's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_13_END_R01.png`):** Same framing. RACHEL's black high heel (as RACHEL sheet) planted flat and firmly on the pavement beside the sill, toe pointing outward, Rachel's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_13_ANIM_R01`):** Static camera. conventional front-hinged door is open (as the start frame). The foot in the black high heel (as RACHEL sheet) extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_14 · 00:28–00:30 · Footwear exit: EVA (white high heel)
- **Frames:** START, END
- **References to attach:** EVA sheet (footwear and lower-garment panels), EVA's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_14_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the pearl-white Rolls-Royce Wraith, REAR-HINGED coach door (hinge at the rear edge; door opens from its front edge, swinging toward the rear of the car) open per the start-frame convention. Visible: sill, door lower edge, footwell, and EVA's white high heel (as EVA sheet) with Eva's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_14_END_R01.png`):** Same framing. EVA's white high heel (as EVA sheet) planted flat and firmly on the pavement beside the sill, toe pointing outward, Eva's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_14_ANIM_R01`):** Static camera. REAR-HINGED coach door (hinge at the rear edge; door opens from its front edge, swinging toward the rear of the car) is open (as the start frame). The foot in the white high heel (as EVA sheet) extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_15 · 00:30–00:32 · Footwear exit: SONNY (black loafer)
- **Frames:** START, END
- **References to attach:** SONNY sheet (footwear and lower-garment panels), SONNY's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_15_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the metallic-scarlet McLaren 720S, DIHEDRAL door raised up and forward; wide, high carbon sill the foot steps over open per the start-frame convention. Visible: sill, door lower edge, footwell, and SONNY's black loafer with red suit trouser leg (as SONNY sheet / EP03) just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_15_END_R01.png`):** Same framing. SONNY's black loafer planted flat and firmly on the pavement beside the sill, toe pointing outward, red suit trouser leg (as SONNY sheet / EP03) settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_15_ANIM_R01`):** Static camera. DIHEDRAL door raised up and forward; wide, high carbon sill the foot steps over is open (as the start frame). The foot in the black loafer extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_16 · 00:32–00:34 · Footwear exit: STAN (Stan's approved formal footwear)
- **Frames:** START, END
- **References to attach:** STAN sheet (footwear and lower-garment panels), STAN's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_16_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the midnight-blue Bugatti Chiron, conventional front-hinged door open per the start-frame convention. Visible: sill, door lower edge, footwell, and STAN's Stan's approved formal footwear with Stan's approved suit trouser just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_16_END_R01.png`):** Same framing. STAN's Stan's approved formal footwear planted flat and firmly on the pavement beside the sill, toe pointing outward, Stan's approved suit trouser settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_16_ANIM_R01`):** Static camera. conventional front-hinged door is open (as the start frame). The foot in the Stan's approved formal footwear extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_17 · 00:34–00:36 · Footwear exit: PENNY (Penny's approved footwear)
- **Frames:** START, END
- **References to attach:** PENNY sheet (footwear and lower-garment panels), PENNY's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_17_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the emerald-green Lotus Emira, conventional front-hinged door, low sill open per the start-frame convention. Visible: sill, door lower edge, footwell, and PENNY's Penny's approved footwear with Penny's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_17_END_R01.png`):** Same framing. PENNY's Penny's approved footwear planted flat and firmly on the pavement beside the sill, toe pointing outward, Penny's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_17_ANIM_R01`):** Static camera. conventional front-hinged door, low sill is open (as the start frame). The foot in the Penny's approved footwear extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_18 · 00:36–00:38 · Footwear exit: WALTER (Walter's approved footwear)
- **Frames:** START, END
- **References to attach:** WALTER sheet (footwear and lower-garment panels), WALTER's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_18_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the metallic-silver Porsche 911 GT3 RS, conventional front-hinged door open per the start-frame convention. Visible: sill, door lower edge, footwell, and WALTER's Walter's approved footwear with Walter's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_18_END_R01.png`):** Same framing. WALTER's Walter's approved footwear planted flat and firmly on the pavement beside the sill, toe pointing outward, Walter's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_18_ANIM_R01`):** Static camera. conventional front-hinged door is open (as the start frame). The foot in the Walter's approved footwear extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_19 · 00:38–00:40 · Footwear exit: LINDA (Linda's approved footwear)
- **Frames:** START, END
- **References to attach:** LINDA sheet (footwear and lower-garment panels), LINDA's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_19_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the deep-aubergine Aston Martin DBS Superleggera, SWAN-WING door (opens outward and rises slightly) open per the start-frame convention. Visible: sill, door lower edge, footwell, and LINDA's Linda's approved footwear with Linda's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_19_END_R01.png`):** Same framing. LINDA's Linda's approved footwear planted flat and firmly on the pavement beside the sill, toe pointing outward, Linda's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_19_ANIM_R01`):** Static camera. SWAN-WING door (opens outward and rises slightly) is open (as the start frame). The foot in the Linda's approved footwear extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

---
## ACT IV — THE MAGNIFICENT SEVEN

### MAG7_SHOT_20 · 00:40–00:44 · Lateral reveal: the seven by the ocean
- **Frames:** START (TEAM_01, layered)
- **References to attach:** TEAM_01 (approved), all 7 character sheets, PIER ensemble view
- **Method / model:** **Recommended: post 2.5D parallax** from layered TEAM_01 (separate layers: sky/ocean, far pier, characters, foreground). Faces are never regenerated. Wind: subtle hair/cloth via a Seedance start=end low-motion pass on the character layer, accepted only if faces hold
- **START frame brief (`MAG7_SHOT_20_START_R01.png`):** TEAM_01: the seven original employees (Rachel, Eva, Sonny, Stan, Penny, Walter, Linda) standing together along the pier barrier, ocean and sunset behind to screen-left, each fully recognizable per their sheet, distinct poses, full-length, evenly lit by the sunset. Wide 9:16 frame with extra width on the sides for a lateral camera move (deliver at 1.5× width as layered PSD/PNGs). [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_20_ANIM_R01`):** Slow lateral camera slide (left to right) with controlled parallax between layers; subtle wind in hair and clothing. No face changes. [STYLE] [NEG]
- **QA focus:** All 7 recognizable; count = 7; no face morph; parallax consistent

### MAG7_SHOT_21 · 00:44–00:47 · Hero shot: Noelle ahead of the seven, all looking screen-left
- **Frames:** START (TEAM_01B)
- **References to attach:** TEAM_01B (approved), sheets, PIER
- **Method / model:** Post slow push-in on TEAM_01B (+ optional Seedance start=end subtle motion, faces checked)
- **START frame brief (`MAG7_SHOT_21_START_R01.png`):** TEAM_01B: Noelle standing ahead and centre, the seven behind her in a shallow V, ALL EIGHT looking toward screen-left over the ocean, distinct body language, sunset rim light, exact identities. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_21_ANIM_R01`):** Slow cinematic push-in. Subtle wind only. [STYLE] [NEG]
- **QA focus:** Count = 8; gaze all screen-left; identities hold

### MAG7_SHOT_22 · 00:47–00:50 · Horn beeps; staggered head turns to screen-right
- **Frames:** START (= S21 last frame), END (TEAM_01B_TURNED)
- **References to attach:** TEAM_01B, TEAM_01B_TURNED, sheets
- **Method / model:** **Recommended:** per-character head-turn passes (8 face/upper-body crops, each start→end, MiniMax/Seedance), composited back into the plate with 2–6 frame staggered offsets. Fallback: a single full-frame Seedance start+end
- **END frame brief (`MAG7_SHOT_22_END_R01.png`):** TEAM_01B_TURNED: identical composition, positions, lighting and camera to TEAM_01B; every character's head (and slightly the shoulders) turned toward screen-right, curious and amused expressions. No position swaps. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_22_ANIM_R01`):** Per crop: the character holds still for ~0.5s, then turns head toward screen-right over ~0.6s and settles. Body planted. Mouth closed. [STYLE] [NEG]
- **QA focus:** No position exchange; environment static; stagger natural; identities hold

---
## ACT V — THE EIGHTH ARRIVES

### MAG7_SHOT_23 · 00:50–00:53 · Ruby-red Ferrari enters: front three-quarter tracking
- **Frames:** START
- **References to attach:** ALLISON_FERRARI sheet (front 3/4), PIER road view
- **Method / model:** Seedance 2.5 start_image, 4s → 3.0s
- **START frame brief (`MAG7_SHOT_23_START_R01.png`):** Low front three-quarter view of the deep ruby-red Ferrari 812 Superfast entering the pier from screen-right, heading toward screen-left, headlights on, glossy paint catching the sunset, driver hidden by windscreen reflection. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_23_ANIM_R01`):** Camera tracks alongside and slightly ahead of the car as it rolls in at moderate speed, wheels turning naturally, reflections sliding over the bodywork. Driver not revealed. No other vehicles. [STYLE] [NEG]
- **QA focus:** Driver hidden; direction right→left; wheel rotation; no badges

### MAG7_SHOT_24 · 00:53–00:55 · Front-wheel arrival: Allison's Ferrari 812 (same master)
- **Frames:** START (= CAMERA_MASTER_WHEEL), END
- **References to attach:** ALLISON_FERRARI sheet, CAMERA_MASTER_WHEEL
- **Method / model:** Post-built, as S06–12 (identical stop mark)
- **END frame brief (`MAG7_SHOT_24_END_R01.png`):** CAMERA_MASTER_WHEEL framing exactly; the ruby-red Ferrari 812's front wheel stopped on the central stop mark; fender and lower bodywork only. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_24_ANIM_R01`):** As S06–12. [STYLE] [NEG]
- **QA focus:** Identical stop pixel to S06–12

### MAG7_SHOT_25 · 00:55–00:57 · Footwear exit: Allison
- **Frames:** START, END
- **References to attach:** ALLISON sheet (footwear, lower garment), ALLISON_FERRARI door-open view, CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end → 2.0s
- **START frame brief (`MAG7_SHOT_25_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing; the Ferrari 812's conventional front-hinged driver door open; Allison's approved footwear and lower garment inside the footwell. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; no badges or emblems (series no-logo rule, pending B3); nothing added to the car. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_25_END_R01.png`):** Same framing; Allison's shoe planted firmly on the pavement. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_25_ANIM_R01`):** As S13–19. [STYLE] [NEG]
- **QA focus:** Matches S13–19 framing; footwear per sheet

### MAG7_SHOT_26 · 00:57–01:00 · Allison reveal: tilt up from shoes to face; "Room for one more?"
- **Frames:** START (tall full-body still), (lip-sync face crop)
- **References to attach:** ALLISON sheet, ALLISON_FERRARI
- **Method / model:** **Recommended:** one approved **tall full-body hero still** (about 1080×3800) of Allison beside the car → vertical camera pan in post (identity can't drift), plus subtle Seedance start=end motion on the final face section; lip sync on a face crop (EP06 method). Alternative per directive: a matched cut to the full-body hero frame
- **START frame brief (`MAG7_SHOT_26_START_R01.png`):** Tall vertical full-body image of ALLISON standing beside the ruby-red Ferrari 812 (door open behind her), from shoes at the bottom to face at the top, confident smile toward screen-right (toward the team). Exact Allison sheet. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_26_ANIM_R01`):** Camera tilts up from her shoes to her face (post pan). At the top: confident smile; optional line "Room for one more?" lip-synced. [STYLE] [NEG]
- **QA focus:** Identity per sheet; lip sync if the line is used; non-speakers N/A

### MAG7_SHOT_27 · 01:00–01:02 · Noelle lowers her sunglasses slightly; "Always."
- **Frames:** START, END
- **References to attach:** NOELLE_MASTER_CLOSEUP, NOELLE_EXPR_GLASSES_LOWER
- **Method / model:** MiniMax H3 / Seedance start+end; per B7: glasses lower 0–1.0s, line 1.0–2.0s with the glasses held; lip sync on the second half only
- **START frame brief (`MAG7_SHOT_27_START_R01.png`):** Close-up of Noelle, sunglasses on, facing screen-right toward Allison, sunset rim light, mouth closed. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_27_END_R01.png`):** Same framing; sunglasses lowered slightly down her nose with one finger, one eyebrow raised, warm smile, eyes visible over the frames. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_27_ANIM_R01`):** Noelle lowers her sunglasses slightly with one finger, raises an eyebrow and smiles; the glasses then hold still. Optional line "Always." after the glasses stop. [STYLE] [NEG]
- **QA focus:** Glasses never slide over the mouth; shirt text if visible

### MAG7_SHOT_28 · 01:02–01:05 · Final hero: all nine (TEAM_02); title composited separately
- **Frames:** START (TEAM_02, layered)
- **References to attach:** **TEAM_02 (approved, not yet supplied)**, all 9 sheets
- **Method / model:** Post 2.5D parallax/push on layered TEAM_02 (+ subtle Seedance start=end wind pass, faces checked). Titles rendered separately: clean and titled masters
- **START frame brief (`MAG7_SHOT_28_START_R01.png`):** TEAM_02 as approved: Noelle and all eight employees, exact identities, pier at sunset, the cars behind. Supply layered (background / characters / foreground) with headroom for the title. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_28_ANIM_R01`):** Slow cinematic push or drift; subtle ocean, wind and clothing motion. Title 'THE MAGNIFICENT SEVEN', then 'MAKE THAT EIGHT.' composited in post. [STYLE] [NEG]
- **QA focus:** Count = 9; identities; title not over faces; clean version has no text

---
## §R Reference requirements (GATE 01)

| Asset | Folder | Views / panels required |
|---|---|---|
| Each character (×8 + Noelle approved) | `01_REFERENCES/CHARACTERS/<NAME>/` | Full body front, 3/4, side, back; face close-up; expressions; **footwear close-up (side and 3/4)**; **lower garment close-up**. Eva, Stan, Penny and Walter must match their locked EP02/04/05/06 portraits; Sonny per EP03 (face rule B5) |
| Each vehicle (×8 + FERRARI_01 approved) | `01_REFERENCES/VEHICLES/<OWNER_MAKE>/` | Left side profile; front 3/4; **front-wheel close-up (exact wheel, tyre, caliper)**; **driver door open, low view** (shows the door mechanism); paint swatch. No badges (B3) |
| Pier environment | `01_REFERENCES/ENVIRONMENTS/` | Aerial; road-level from the entrance; stop-position side view; ensemble background; all with the same sun position (screen-left) |
| CAMERA_MASTER_WHEEL | `01_REFERENCES/CAMERA_MASTERS/` | Empty pier pavement at the fixed wheel-shot camera + one example car stopped on the mark (GATE 02) |
| CAMERA_MASTER_FOOTWEAR | `01_REFERENCES/CAMERA_MASTERS/` | Fixed low sill-level framing + one example footfall (GATE 02) |
| TEAM_01, TEAM_01B, TEAM_01B_TURNED, TEAM_02 | `01_REFERENCES/TEAM_FORMATIONS/` | Layered where possible (background / characters / foreground); widths per S20/S28 |
