# MAG7: Shot-by-Shot Animation Prompt Manifest (v1.1)

> Source: `00_ADMIN/MAG7_DIRECTIVE_v1.0.md` + `00_ADMIN/MAG7_CHANGES_v1.1.md` (new ending, 27 shots). **Nothing here has been generated.** The director supplies all reference and storyboard images. The START/END briefs say what each storyboard frame must contain; the motion prompts are what the video model receives at GATE 04.
> Model notes (verified 2026-11-29): Seedance 2.5 supports `start_image`, `end_image` and up to 30 `image_references` in `omni_reference` mode, 4–30s, up to 1080p. Generated clips are 24 fps, conformed to the 30 fps timeline (blocker B8).
> **Filenames:** `02_STORYBOARD/ACT_0N/MAG7_SHOT_NN_START_R01.png`, `…_END_R01.png`; clips `04_GENERATED_CLIPS/MAG7_SHOT_NN_ANIM_R01.mp4`. Approved versions are never overwritten: new revisions are R02, R03…
> Every image brief and motion prompt carries **[STYLE]** and **[NEG]**:

- [STYLE] Premium 2.5D Miami graphic-novel illustration: refined ink contours, cinematic cel shading, magenta and orange sunset, purple shadows, golden highlights, tropical surroundings, realistic automotive proportions, believable human anatomy. Same rendering as the attached approved references.
- [NEG] No text, letters, typography, speech bubbles, motion lines, logos, badges, emblems, wordmarks, model scripts or watermarks. No photorealism, no anime. No extra people, limbs, cars or duplicated objects.
- [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master.
- Vehicle clause: Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car.

> **REORDER (director, 2026-11-30) — supersedes the shot-to-character mapping below for S06–S19.**
> Arrivals are reversed: Linda arrives first onto an empty pier, and each new car rolls in and covers the car parked before it while the camera tracks back.
> | Shot | Wheel (S06–S12) | Step-out (S13–S19) | Former shot |
> |---|---|---|---|
> | 1st | S06 Linda | S13 Linda | S12 / S19 |
> | 2nd | S07 Walter | S14 Walter | S11 / S18 |
> | 3rd | S08 Penny | S15 Penny | S10 / S17 |
> | 4th | S09 Stan | S16 Stan | S09 / S16 |
> | 5th | S10 Sonny | S17 Sonny | S08 / S15 |
> | 6th | S11 Eva | S18 Eva | S07 / S14 |
> | 7th | S12 Rachel | S19 Rachel | S06 / S13 |
> Wheel shots: S06 starts on the empty pier; S07–S12 each start on the previous shot's END frame (the parked car), and the arriving car covers it. Frame files were renamed to the new shot numbers; `02_STORYBOARD/MAG7_STORYBOARD_ASSETS.json` keeps each `former_id`. The per-shot briefs below still carry the old numbering until they are rewritten.

> **ENDING REVISION (director, 2026-11-30, latest).** S05: engines revving off-screen make Noelle turn. Edit order from 0:40: S21 pan → S22 lineup → **S21P** black title card THE MAGNIFICENT SEVEN, 2 s Ken Burns push-in, built in post (tyre screech comes in at the end) → S23 turn → S23A–C drift → S26 → S24 → S25 → then the crew "re-shoots" the ensemble with Allison: S27 pan (nine) → **S28** (S22 + Allison) → **S29** the same black title card; Linda VO "I found a discrepancy", SEVEN highlighted and redlined to EIGHT in post. S20 cut. Details: `02_STORYBOARD/MAG7_STORYLINE_2026-11-30.md`.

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
| 20 | 00:40–00:43 | Lateral reveal: the seven by the ocean | START (TEAM_01, layered) | **Recommended: post 2.5D parallax** from layered TEAM_01 |
| 21 | 00:43–00:47.5 | HERO POSE A: Noelle + the seven; title THE MAGNIFICENT SEVEN | START (HERO_A, layered) | Post slow push-in on layered HERO_A |
| 22 | 00:47.5–00:50.5 | Allison's ruby Ferrari drifts behind the parked cars, tyres screeching | START, END | Seedance 2.5 start+end |
| 23 | 00:50.5–00:52.5 | The eight turn to see who it is (staggered) | START (= HERO_A), END (HERO_A_TURNED) | **Recommended:** per-character head-turn passes |
| 24 | 00:52.5–00:54 | (Optional callback) Allison's footwear hits the pavement | START, END | Seedance 2.5 start+end → 1.5s |
| 25 | 00:54–00:57.5 | Allison reveal: "Did I miss it?" | START (tall full-body still) | Tall full-body still → vertical pan up in post |
| 26 | 00:57.5–00:59 | Noelle reacts: glasses lowered slightly, a smile (no dialogue) | START, END | MiniMax H3 / Seedance start+end |
| 27 | 00:59–01:05 | HERO POSE B: the exact same pose, now nine; title THE MAGNIFICENT ~~SEVEN~~ EIGHT | START (HERO_B = HERO_A + Allison) | **Recommended:** build HERO_B by compositing Allison's approved pose into the HERO_A layers |

Frames to supply: count each START/END marked above, except the shared wheel master (one image used by 7 shots) and derived frames.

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
- **START frame brief (`MAG7_SHOT_02_START_R01.png`):** Low camera close behind the yellow FERRARI_01 hardtop, rear three-quarter from its left (driver) side, the car heading toward screen-left on the pier road, the ocean and sunset ahead and left. Quad exhausts, rectangular tail lights, plate area clean and legible (BBY TIGR composited in post). Noelle's curls just visible through the rear glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_02_ANIM_R01`):** Camera tracks behind and slightly beside the car at matching speed, locked to it. Wheels rotate naturally. Pier barrier, lamp posts and palms stream past consistently with travel. Car keeps its exact shape: no spoiler, nothing added. No other vehicles. [STYLE] [NEG]
- **QA focus:** Plate legible (post asset); wheel rotation matches travel; background parallax consistent; hardtop roof intact

### MAG7_SHOT_03 · 00:06–00:08 · Ferrari decelerates and stops
- **Frames:** START, END
- **References to attach:** FERRARI_01 side and front 3/4; PIER stop-position view
- **Method / model:** Seedance 2.5 start+end, 4s → 2.0s window
- **START frame brief (`MAG7_SHOT_03_START_R01.png`):** Side view, camera at waist height, of the yellow FERRARI_01 rolling right to left across the pier pavement at moderate speed, the driver (left) side toward camera, Noelle visible through the side glass, ocean and sun behind to screen-left. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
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
- **END frame brief (`MAG7_SHOT_06_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The obsidian-black Lamborghini Huracán EVO's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_06_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_07 · 00:14–00:16 · Front-wheel arrival: EVA's pearl-white Rolls-Royce Wraith
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** EVA's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_07_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The pearl-white Rolls-Royce Wraith's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_07_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_08 · 00:16–00:18 · Front-wheel arrival: SONNY's metallic-scarlet McLaren 720S
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** SONNY's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_08_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The metallic-scarlet McLaren 720S's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_08_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_09 · 00:18–00:20 · Front-wheel arrival: STAN's midnight-blue Bugatti Chiron
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** STAN's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_09_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The midnight-blue Bugatti Chiron's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_09_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_10 · 00:20–00:22 · Front-wheel arrival: PENNY's emerald-green Lotus Emira
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** PENNY's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_10_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The emerald-green Lotus Emira's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_10_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_11 · 00:22–00:24 · Front-wheel arrival: WALTER's metallic-silver Porsche 911 GT3 RS
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** WALTER's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_11_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The metallic-silver Porsche 911 GT3 RS's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_11_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

### MAG7_SHOT_12 · 00:24–00:26 · Front-wheel arrival: LINDA's deep-aubergine Aston Martin DBS Superleggera
- **Frames:** START (= CAMERA_MASTER_WHEEL, shared), END
- **References to attach:** LINDA's vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL
- **Method / model:** **Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s
- **END frame brief (`MAG7_SHOT_12_END_R01.png`):** CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The deep-aubergine Aston Martin DBS Superleggera's FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_12_ANIM_R01`):** (Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid. [STYLE] [NEG]
- **QA focus:** Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat

---
## ACT III — THE FOOTSTEPS

### MAG7_SHOT_13 · 00:26–00:28 · Footwear exit: RACHEL (black high heel)
- **Frames:** START, END
- **References to attach:** RACHEL sheet (footwear and lower-garment panels), RACHEL's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_13_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the obsidian-black Lamborghini Huracán EVO, conventional front-hinged door open per the start-frame convention. Visible: sill, door lower edge, footwell, and RACHEL's black high heel (as RACHEL sheet) with Rachel's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_13_END_R01.png`):** Same framing. RACHEL's black high heel (as RACHEL sheet) planted flat and firmly on the pavement beside the sill, toe pointing outward, Rachel's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_13_ANIM_R01`):** Static camera. conventional front-hinged door is open (as the start frame). The foot in the black high heel (as RACHEL sheet) extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_14 · 00:28–00:30 · Footwear exit: EVA (white high heel)
- **Frames:** START, END
- **References to attach:** EVA sheet (footwear and lower-garment panels), EVA's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_14_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the pearl-white Rolls-Royce Wraith, REAR-HINGED coach door (hinge at the rear edge; door opens from its front edge, swinging toward the rear of the car) open per the start-frame convention. Visible: sill, door lower edge, footwell, and EVA's white high heel (as EVA sheet) with Eva's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_14_END_R01.png`):** Same framing. EVA's white high heel (as EVA sheet) planted flat and firmly on the pavement beside the sill, toe pointing outward, Eva's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_14_ANIM_R01`):** Static camera. REAR-HINGED coach door (hinge at the rear edge; door opens from its front edge, swinging toward the rear of the car) is open (as the start frame). The foot in the white high heel (as EVA sheet) extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_15 · 00:30–00:32 · Footwear exit: SONNY (black loafer)
- **Frames:** START, END
- **References to attach:** SONNY sheet (footwear and lower-garment panels), SONNY's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_15_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the metallic-scarlet McLaren 720S, DIHEDRAL door raised up and forward; wide, high carbon sill the foot steps over open per the start-frame convention. Visible: sill, door lower edge, footwell, and SONNY's black loafer with red suit trouser leg (as SONNY sheet / EP03) just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_15_END_R01.png`):** Same framing. SONNY's black loafer planted flat and firmly on the pavement beside the sill, toe pointing outward, red suit trouser leg (as SONNY sheet / EP03) settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_15_ANIM_R01`):** Static camera. DIHEDRAL door raised up and forward; wide, high carbon sill the foot steps over is open (as the start frame). The foot in the black loafer extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_16 · 00:32–00:34 · Footwear exit: STAN (Stan's approved formal footwear)
- **Frames:** START, END
- **References to attach:** STAN sheet (footwear and lower-garment panels), STAN's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_16_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the midnight-blue Bugatti Chiron, conventional front-hinged door open per the start-frame convention. Visible: sill, door lower edge, footwell, and STAN's Stan's approved formal footwear with Stan's approved suit trouser just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_16_END_R01.png`):** Same framing. STAN's Stan's approved formal footwear planted flat and firmly on the pavement beside the sill, toe pointing outward, Stan's approved suit trouser settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_16_ANIM_R01`):** Static camera. conventional front-hinged door is open (as the start frame). The foot in the Stan's approved formal footwear extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_17 · 00:34–00:36 · Footwear exit: PENNY (Penny's approved footwear)
- **Frames:** START, END
- **References to attach:** PENNY sheet (footwear and lower-garment panels), PENNY's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_17_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the emerald-green Lotus Emira, conventional front-hinged door, low sill open per the start-frame convention. Visible: sill, door lower edge, footwell, and PENNY's Penny's approved footwear with Penny's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_17_END_R01.png`):** Same framing. PENNY's Penny's approved footwear planted flat and firmly on the pavement beside the sill, toe pointing outward, Penny's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_17_ANIM_R01`):** Static camera. conventional front-hinged door, low sill is open (as the start frame). The foot in the Penny's approved footwear extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_18 · 00:36–00:38 · Footwear exit: WALTER (Walter's approved footwear)
- **Frames:** START, END
- **References to attach:** WALTER sheet (footwear and lower-garment panels), WALTER's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_18_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the metallic-silver Porsche 911 GT3 RS, conventional front-hinged door open per the start-frame convention. Visible: sill, door lower edge, footwell, and WALTER's Walter's approved footwear with Walter's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_18_END_R01.png`):** Same framing. WALTER's Walter's approved footwear planted flat and firmly on the pavement beside the sill, toe pointing outward, Walter's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_18_ANIM_R01`):** Static camera. conventional front-hinged door is open (as the start frame). The foot in the Walter's approved footwear extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

### MAG7_SHOT_19 · 00:38–00:40 · Footwear exit: LINDA (Linda's approved footwear)
- **Frames:** START, END
- **References to attach:** LINDA sheet (footwear and lower-garment panels), LINDA's vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit
- **START frame brief (`MAG7_SHOT_19_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the deep-aubergine Aston Martin DBS Superleggera, SWAN-WING door (opens outward and rises slightly) open per the start-frame convention. Visible: sill, door lower edge, footwell, and LINDA's Linda's approved footwear with Linda's approved lower garment just inside the footwell. No face, no full body. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_19_END_R01.png`):** Same framing. LINDA's Linda's approved footwear planted flat and firmly on the pavement beside the sill, toe pointing outward, Linda's approved lower garment settled, weight transferred. Door position unchanged. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_19_ANIM_R01`):** Static camera. SWAN-WING door (opens outward and rises slightly) is open (as the start frame). The foot in the Linda's approved footwear extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body. [STYLE] [NEG]
- **QA focus:** Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six

---
## ACT IV — THE MAGNIFICENT SEVEN

### MAG7_SHOT_20 · 00:40–00:43 · Lateral reveal: the seven by the ocean
- **Frames:** START (TEAM_01, layered)
- **References to attach:** TEAM_01 (approved), all 7 character sheets, PIER ensemble view
- **Method / model:** **Recommended: post 2.5D parallax** from layered TEAM_01 (sky/ocean, far pier, characters, foreground). Faces are never regenerated. Optional Seedance start=end low-motion wind pass, accepted only if faces hold
- **START frame brief (`MAG7_SHOT_20_START_R01.png`):** TEAM_01: the seven original employees (Rachel, Eva, Sonny with his face visible, Stan, Penny, Walter, Linda) standing together along the pier barrier, ocean and sunset behind to screen-left, each fully recognizable per their sheet, distinct poses, full-length. Deliver about 1.5× frame width, layered. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_20_ANIM_R01`):** Slow lateral camera slide with controlled parallax between layers; subtle wind in hair and clothing. No face changes. [STYLE] [NEG]
- **QA focus:** All 7 recognizable; count = 7; no face morph

### MAG7_SHOT_21 · 00:43–00:47.5 · HERO POSE A: Noelle + the seven; title THE MAGNIFICENT SEVEN
- **Frames:** START (HERO_A, layered)
- **References to attach:** HERO_A formation (approved), 8 sheets, PIER; the parked row of 8 cars behind them
- **Method / model:** Post slow push-in on layered HERO_A (+ optional subtle wind pass). Title composited in post (clean + titled)
- **START frame brief (`MAG7_SHOT_21_START_R01.png`):** HERO_A: Noelle front and centre, the seven in a shallow V behind her, all looking toward screen-left over the ocean, distinct body language. **Behind the group, their eight cars parked in a row** (FERRARI_01 plus the seven), clear lane behind the row for the drift in S22. Leave an empty slot in the formation where Allison will stand in S27 (not obvious). Headroom for the title. Deliver layered: background / parked cars / characters / foreground. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_21_ANIM_R01`):** Slow cinematic push-in; subtle wind. Title 'THE MAGNIFICENT SEVEN' lands on the music hit and holds. [STYLE] [NEG]
- **QA focus:** Count = 8; gaze screen-left; identities; title clear of faces

---
## ACT V — THE EIGHTH ARRIVES (v1.1 ending)

### MAG7_SHOT_22 · 00:47.5–00:50.5 · Allison's ruby Ferrari drifts behind the parked cars, tyres screeching
- **Frames:** START, END
- **References to attach:** ALLISON_FERRARI sheet, HERO_A parked row, PIER
- **Method / model:** Seedance 2.5 start+end, 4–5s → 3.0s (fallback: MiniMax H3)
- **START frame brief (`MAG7_SHOT_22_START_R01.png`):** Low wide angle from the group's side of the parked row: the eight parked cars in the foreground and mid-ground, static. Far right, the deep ruby-red Ferrari 812 entering the lane behind the row, already sideways, rear sliding out, front wheels counter-steering, tyre smoke starting. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_22_END_R01.png`):** Same camera. The red Ferrari has drifted along behind the full row and is coming to a stop at its far end (screen-left), tyre smoke drifting across the lane, parked cars untouched. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_22_ANIM_R01`):** The ruby-red Ferrari drifts from screen-right to screen-left in the lane behind the parked row: controlled oversteer, rear sliding, front wheels counter-steering, rear tyres spinning and smoking, smooth arc, then it straightens and stops at the end of the row. The parked cars stay perfectly still and are never touched. Static or very slow camera. Driver not revealed. [STYLE] [NEG]
- **QA focus:** Drift physics (slip angle, counter-steer, smoke from the rear tyres); no contact with the parked cars; parked cars unchanged; driver hidden

### MAG7_SHOT_23 · 00:50.5–00:52.5 · The eight turn to see who it is (staggered)
- **Frames:** START (= HERO_A), END (HERO_A_TURNED)
- **References to attach:** HERO_A, HERO_A_TURNED, 8 sheets
- **Method / model:** **Recommended:** per-character head-turn passes (8 face/upper-body crops, start→end, MiniMax/Seedance), composited into the HERO_A plate with 2–6 frame staggered offsets. Fallback: full-frame Seedance start+end
- **END frame brief (`MAG7_SHOT_23_END_R01.png`):** HERO_A_TURNED: identical composition, positions, lighting and camera to HERO_A; every character's head (and slightly the shoulders) turned toward screen-right/back toward the drift, surprised and curious expressions, tyre smoke drifting in the background. No position swaps. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_23_ANIM_R01`):** Per crop: brief hold, then the head turns toward screen-right over about 0.5s and settles; mouths closed; bodies planted. [STYLE] [NEG]
- **QA focus:** No position exchange; environment static; stagger natural; identities hold

### MAG7_SHOT_24 · 00:52.5–00:54 · (Optional callback) Allison's footwear hits the pavement
- **Frames:** START, END
- **References to attach:** ALLISON sheet (footwear, lower garment), ALLISON_FERRARI door-open view, CAMERA_MASTER_FOOTWEAR
- **Method / model:** Seedance 2.5 start+end → 1.5s; matches the Act III framing
- **START frame brief (`MAG7_SHOT_24_START_R01.png`):** CAMERA_MASTER_FOOTWEAR framing; the Ferrari 812's conventional front-hinged driver door open, tyre smoke wisps at the edges; Allison's approved footwear inside the footwell. Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_24_END_R01.png`):** Same framing; Allison's shoe planted firmly on the pavement. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_24_ANIM_R01`):** As S13–19, slightly quicker (1.5s). [STYLE] [NEG]
- **QA focus:** Matches S13–19 framing; footwear per sheet

### MAG7_SHOT_25 · 00:54–00:57.5 · Allison reveal: "Did I miss it?"
- **Frames:** START (tall full-body still)
- **References to attach:** ALLISON sheet, ALLISON_FERRARI
- **Method / model:** Tall full-body still → vertical pan up in post (identity locked) + subtle Seedance start=end on the face section; **lip sync on a face crop** (EP06 method)
- **START frame brief (`MAG7_SHOT_25_START_R01.png`):** Tall vertical full-body image of ALLISON standing beside the ruby-red Ferrari 812 (door open, smoke clearing), shoes at the bottom to face at the top, a playful apologetic grin toward screen-left (toward the team). Exact Allison sheet. [PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_25_ANIM_R01`):** Camera tilts up from her shoes to her face (post pan). At the top she says "Did I miss it?" (lip-synced). [STYLE] [NEG]
- **QA focus:** Identity per sheet; lip sync quality; mouth closed before the line

### MAG7_SHOT_26 · 00:57.5–00:59 · Noelle reacts: glasses lowered slightly, a smile (no dialogue)
- **Frames:** START, END
- **References to attach:** NOELLE compact-curls reference (v2, director supplying), NOELLE_EXPR_GLASSES_LOWER
- **Method / model:** MiniMax H3 / Seedance start+end, 5s → 1.5s. No lip sync (directive §8 S27 line 'Always.' dropped)
- **START frame brief (`MAG7_SHOT_26_START_R01.png`):** Close-up of Noelle (compact curls per the v2 reference) looking toward screen-right at Allison, sunglasses on, mouth closed. [STYLE] [NEG]
- **END frame brief (`MAG7_SHOT_26_END_R01.png`):** Same framing; sunglasses lowered slightly with one finger, one eyebrow raised, warm amused smile, mouth closed. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_26_ANIM_R01`):** Noelle lowers her sunglasses slightly with one finger, raises an eyebrow and smiles. Mouth closed throughout. [STYLE] [NEG]
- **QA focus:** Glasses move only as intended; shirt text if visible; mouth closed

### MAG7_SHOT_27 · 00:59–01:05 · HERO POSE B: the exact same pose, now nine; title THE MAGNIFICENT ~~SEVEN~~ EIGHT
- **Frames:** START (HERO_B = HERO_A + Allison)
- **References to attach:** HERO_A layers, ALLISON hero-pose cutout (or TEAM_02 if supplied), 9 sheets
- **Method / model:** **Recommended:** build HERO_B by compositing Allison's approved pose into the HERO_A layers (empty slot), and park her Ferrari at the end of the row, so the 'redo' is pixel-identical. Same push-in move as S21. Titles in post: 'SEVEN' gets a strike-through, then 'EIGHT' is written in. Clean + titled versions
- **START frame brief (`MAG7_SHOT_27_START_R01.png`):** HERO_B: identical to HERO_A (same camera, poses, lighting, parked cars), plus ALLISON in the formation slot, looking screen-left like the others, and her ruby Ferrari parked at the end of the row. Layered. [STYLE] [NEG]
- **Motion prompt (`MAG7_SHOT_27_ANIM_R01`):** Same slow push-in as S21. Title 'THE MAGNIFICENT SEVEN' reappears; 'SEVEN' is struck through, and 'EIGHT' is written in on the title accent. Hold to the end. [STYLE] [NEG]
- **QA focus:** Count = 9; pose identical to S21 except Allison; titles clear of faces; clean version has no text

---
## §R Reference requirements (GATE 01)

| Asset | Folder | Views / panels required |
|---|---|---|
| Noelle compact-curls reference v2 (new file; the original sheet stays untouched) | `01_REFERENCES/CHARACTERS/NOELLE/` | Front, 3/4, close-up |
| Each character (×8 + Noelle approved) | `01_REFERENCES/CHARACTERS/<NAME>/` | Full body front, 3/4, side, back; face close-up; expressions; **footwear close-up (side and 3/4)**; **lower garment close-up**. Eva, Stan, Penny and Walter must match their locked EP02/04/05/06 portraits; Sonny's face is now revealed (director, 2026-11-29), matching his EP03 app avatar |
| Each vehicle (×8 + FERRARI_01 approved) | `01_REFERENCES/VEHICLES/<OWNER_MAKE>/` | Left side profile; front 3/4; **front-wheel close-up (exact wheel, tyre, caliper)**; **driver door open, low view** (shows the door mechanism); paint swatch. No badges (B3) |
| Pier environment | `01_REFERENCES/ENVIRONMENTS/` | Aerial; road-level from the entrance; stop-position side view; ensemble background; all with the same sun position (screen-left) |
| CAMERA_MASTER_WHEEL | `01_REFERENCES/CAMERA_MASTERS/` | Empty pier pavement at the fixed wheel-shot camera + one example car stopped on the mark (GATE 02) |
| CAMERA_MASTER_FOOTWEAR | `01_REFERENCES/CAMERA_MASTERS/` | Fixed low sill-level framing + one example footfall (GATE 02) |
| TEAM_01, HERO_A (Noelle + 7, parked row behind, empty slot for Allison), HERO_A_TURNED, Allison hero-pose cutout (→ HERO_B) | `01_REFERENCES/TEAM_FORMATIONS/` | Layered (background / parked cars / characters / foreground) |
