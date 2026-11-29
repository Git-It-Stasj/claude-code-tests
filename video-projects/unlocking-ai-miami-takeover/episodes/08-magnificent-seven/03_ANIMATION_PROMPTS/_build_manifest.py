import sys, re
out = sys.argv[1]
STYLE = "[STYLE] Premium 2.5D Miami graphic-novel illustration: refined ink contours, cinematic cel shading, magenta and orange sunset, purple shadows, golden highlights, tropical surroundings, realistic automotive proportions, believable human anatomy. Same rendering as the attached approved references."
NEG = "[NEG] No text, letters, typography, speech bubbles, motion lines, logos, badges, emblems, wordmarks, model scripts or watermarks. No photorealism, no anime. No extra people, limbs, cars or duplicated objects."
PIER = "[PIER] The approved Miami waterfront pier at sunset: ocean and low sun toward SCREEN-LEFT, vehicle entrance toward SCREEN-RIGHT, concrete barrier, smooth pavement, skyline across the water, palms; sun position and shadows exactly as the pier master."
CARNOTE = "Match the attached vehicle reference exactly: body geometry, paint, wheel design and proportions; left-hand drive; recreated WITHOUT any badges, emblems, wordmarks or model scripts (director, 2026-11-29); nothing added to the car."

cars = [
 # shot wheel, shot foot, name, car, door, footwear, lower
 ("06","13","RACHEL","obsidian-black Lamborghini Huracán EVO","conventional front-hinged door","black high heel (as RACHEL sheet)","Rachel's approved lower garment"),
 ("07","14","EVA","pearl-white Rolls-Royce Wraith","REAR-HINGED coach door (hinge at the rear edge; door opens from its front edge, swinging toward the rear of the car)","white high heel (as EVA sheet)","Eva's approved lower garment"),
 ("08","15","SONNY","metallic-scarlet McLaren 720S","DIHEDRAL door raised up and forward; wide, high carbon sill the foot steps over","black loafer","red suit trouser leg (as SONNY sheet / EP03)"),
 ("09","16","STAN","midnight-blue Bugatti Chiron","conventional front-hinged door","Stan's approved formal footwear","Stan's approved suit trouser"),
 ("10","17","PENNY","emerald-green Lotus Emira","conventional front-hinged door, low sill","Penny's approved footwear","Penny's approved lower garment"),
 ("11","18","WALTER","metallic-silver Porsche 911 GT3 RS","conventional front-hinged door","Walter's approved footwear","Walter's approved lower garment"),
 ("12","19","LINDA","deep-aubergine Aston Martin DBS Superleggera","SWAN-WING door (opens outward and rises slightly)","Linda's approved footwear","Linda's approved lower garment"),
]
t_wheel = {"06":"00:12–00:14","07":"00:14–00:16","08":"00:16–00:18","09":"00:18–00:20","10":"00:20–00:22","11":"00:22–00:24","12":"00:24–00:26"}
t_foot = {"13":"00:26–00:28","14":"00:28–00:30","15":"00:30–00:32","16":"00:32–00:34","17":"00:34–00:36","18":"00:36–00:38","19":"00:38–00:40"}

S = []
def shot(n, t, title, frames, refs, method, briefs, motion, qa):
    S.append((n,t,title,frames,refs,method,briefs,motion,qa))

shot("01","00:00–00:03","Aerial establishing: pier at sunset, yellow Ferrari approaching",
 ["START"],"PIER master (aerial), NOELLE_FERRARI_01 sheet, NOELLE_POSTER_HERO (style)",
 "Seedance 2.5 `omni_reference`, start_image + refs, 4s gen → 3.0s used",
 {"START":"High aerial view of the full Miami pier at sunset, slightly angled down. Ocean and sun to screen-left, pier road entering from screen-right. A small yellow wedge hardtop coupe (FERRARI_01) on the pier road, travelling right to left toward the waterfront, about one-twentieth of frame width. Atmospheric haze, golden highlights on the water. Upper third calm sky. "+PIER},
 "Slow, steady forward aerial advance toward the waterfront. The yellow car keeps driving right to left along the pier road at constant speed, wheels turning. Gentle ocean swell and glints. No camera rotation, no shake, no other vehicles, no people.",
 "Single car; direction right→left; sun stays screen-left; no badges at aerial scale")
shot("02","00:03–00:06","Low rear three-quarter tracking: yellow Ferrari, BBY TIGR",
 ["START"],"NOELLE_FERRARI_01: CAR_MASTER_REAR_3Q, CAR_MASTER_REAR; PIER road view; BBY TIGR plate artwork",
 "Seedance 2.5 start_image, 4s → 3.0s; plate replaced in post with `assets/plates/BBY_TIGR_florida_plate.png` (EP06 method). Fallback: EP06 parallax rig",
 {"START":"Low camera close behind the yellow FERRARI_01 hardtop, rear three-quarter from its left (driver) side, the car heading toward screen-left on the pier road, the ocean and sunset ahead and left. Quad exhausts, rectangular tail lights, plate area clean and legible (BBY TIGR composited in post). Noelle's curls just visible through the rear glass. "+CARNOTE+" "+PIER},
 "Camera tracks behind and slightly beside the car at matching speed, locked to it. Wheels rotate naturally. Pier barrier, lamp posts and palms stream past consistently with travel. Car keeps its exact shape: no spoiler, nothing added. No other vehicles.",
 "Plate legible (post asset); wheel rotation matches travel; background parallax consistent; hardtop roof intact")
shot("03","00:06–00:08","Ferrari decelerates and stops",
 ["START","END"],"FERRARI_01 side and front 3/4; PIER stop-position view",
 "Seedance 2.5 start+end, 4s → 2.0s window",
 {"START":"Side view, camera at waist height, of the yellow FERRARI_01 rolling right to left across the pier pavement at moderate speed, the driver (left) side toward camera, Noelle visible through the side glass, ocean and sun behind to screen-left. "+CARNOTE+" "+PIER,
  "END":"Same camera and framing. The car is stopped at the stop mark, front wheel slightly left of frame centre, suspension settled, wheels still, Noelle seated. Identical lighting and background."},
 "The car decelerates smoothly and stops at the end-frame position. Wheel rotation slows to zero exactly as the car stops; subtle forward suspension dip then settle. Locked-off static camera. No skid, no tyre smoke, no sliding.",
 "Wheel rotation ends with motion; no slide; stop matches the END frame")
shot("04","00:08–00:10","Noelle exits driver side, closes the door, looks toward the ocean",
 ["START","END"],"NOELLE master sheet (+3Q, SIDE), FERRARI_01 side, S03 END",
 "Seedance 2.5 start+end, 4s → 2.0s",
 {"START":"Same framing as S03 END: the yellow car stopped, driver door (conventional, front-hinged) opening toward camera, Noelle beginning to stand out of the car. Exact NOELLE_01: purple tailored pantsuit, black rectangular sunglasses, dark curls per the master sheet, gold accessories, black tee with the two-line sans-serif 'I 💜 AI' design.",
  "END":"Noelle standing beside the closed driver door, three-quarter back to camera, face turned toward the ocean at screen-left, relaxed confident posture. Door closed, car unchanged."},
 "Noelle steps out of the driver seat, stands, closes the door with one hand naturally (door swings shut, no bounce), and looks out toward the ocean at screen-left. Sunglasses stay on, opaque. Locked-off camera.",
 "Head never above the roofline while exiting; door hinge physics; shirt text unchanged; hair per sheet")
shot("05","00:10–00:12","Noelle turns toward the entrance; knowing smile",
 ["START","END"],"NOELLE master, NOELLE_MASTER_CLOSEUP, S04 END",
 "MiniMax H3 / Seedance 2.5 start+end, 5s → 2.0s",
 {"START":"Medium shot of Noelle by the car looking toward the ocean at screen-left (S04 END pose), sunset rim light.",
  "END":"Same framing. Noelle has turned her head and upper body toward screen-right (the pier entrance behind her), a subtle knowing smile, mouth closed."},
 "Noelle hears distant engines: a slight pause, then she turns her head and upper body toward screen-right, and a subtle knowing smile develops. Mouth closed. Sunglasses stay in place. Feet stay planted. Locked-off camera.",
 "Smile subtle; feet planted; no mouth movement reading as speech")

for w,f,name,car,door,shoe,lower in cars:
    shot(w,t_wheel[w],f"Front-wheel arrival: {name}'s {car}",
     ["START (= CAMERA_MASTER_WHEEL, shared)","END"],f"{name}'s vehicle sheet (side profile, wheel close-up), CAMERA_MASTER_WHEEL",
     "**Recommended: post-built** from the approved END frame (cutout; translate right→left with an ease-out landing on the beat; wheel rotation = distance ÷ radius, counter-clockwise for leftward travel; 2–3px suspension settle; contact shadow). 0 credits, identical stop position. Fallback: Seedance 2.5 start(master)+end, 4s, retimed to 2.0s",
     {"END":f"CAMERA_MASTER_WHEEL framing, exactly: fixed low camera at wheel-hub height, pier pavement, concrete barrier and sunset ocean softly out of focus behind. The {car}'s FRONT WHEEL stopped precisely on the central stop mark, filling the frame as in the master; front fender, front bumper corner and limited lower bodywork only. Exact wheel design, tyre and brake caliper per the vehicle reference. No driver visible, no door glass. "+CARNOTE},
     "(Fallback prompt) Static camera. The car's front wheel enters from screen-right at 0.2s, rolls toward screen-left, decelerates from 1.2s and stops exactly at the end-frame position at 1.65s, then holds. The wheel rotates counter-clockwise in proportion to travel and stops as the car stops. Subtle suspension settle. No skid.",
     "Same stop pixel as the other six (overlay check); rotation direction and speed vs travel; wheel design exact; hard cut lands on the beat")
for w,f,name,car,door,shoe,lower in cars:
    shot(f,t_foot[f],f"Footwear exit: {name} ({shoe.split(' (')[0]})",
     ["START","END"],f"{name} sheet (footwear and lower-garment panels), {name}'s vehicle sheet (door-open view), CAMERA_MASTER_FOOTWEAR",
     "Seedance 2.5 start+end (or MiniMax H3), 4–5s → 2.0s; footfall frame aligned to the percussion hit in the edit",
     {"START":f"CAMERA_MASTER_FOOTWEAR framing, exactly: fixed low camera at pavement level at the driver side of the {car}, {door} open per the start-frame convention. Visible: sill, door lower edge, footwell, and {name}'s {shoe} with {lower} just inside the footwell. No face, no full body. "+CARNOTE+" "+PIER,
      "END":f"Same framing. {name}'s {shoe} planted flat and firmly on the pavement beside the sill, toe pointing outward, {lower} settled, weight transferred. Door position unchanged."},
     f"Static camera. {door} is open (as the start frame). The foot in the {shoe} extends naturally from the footwell, crosses the sill, lowers and lands firmly on the pavement at about 1.25–1.5s, then a subtle weight transfer and fabric settle. Correct ankle anatomy, one foot only visible stepping, shoe orientation correct. No face, no full body.",
     "Door mechanism correct for this car; contact firm (no float/slide); shoe matches the sheet; one leg; framing identical to the other six")

shot("20","00:40–00:43","Lateral reveal: the seven by the ocean",
 ["START (TEAM_01, layered)"],"TEAM_01 (approved), all 7 character sheets, PIER ensemble view",
 "**Recommended: post 2.5D parallax** from layered TEAM_01 (sky/ocean, far pier, characters, foreground). Faces are never regenerated. Optional Seedance start=end low-motion wind pass, accepted only if faces hold",
 {"START":"TEAM_01: the seven original employees (Rachel, Eva, Sonny with his face visible, Stan, Penny, Walter, Linda) standing together along the pier barrier, ocean and sunset behind to screen-left, each fully recognizable per their sheet, distinct poses, full-length. Deliver about 1.5× frame width, layered. "+PIER},
 "Slow lateral camera slide with controlled parallax between layers; subtle wind in hair and clothing. No face changes.",
 "All 7 recognizable; count = 7; no face morph")
shot("21","00:43–00:47.5","HERO POSE A: Noelle + the seven; title THE MAGNIFICENT SEVEN",
 ["START (HERO_A, layered)"],"HERO_A formation (approved), 8 sheets, PIER; the parked row of 8 cars behind them",
 "Post slow push-in on layered HERO_A (+ optional subtle wind pass). Title composited in post (clean + titled)",
 {"START":"HERO_A: Noelle front and centre, the seven in a shallow V behind her, all looking toward screen-left over the ocean, distinct body language. **Behind the group, their eight cars parked in a row** (FERRARI_01 plus the seven), clear lane behind the row for the drift in S22. Leave an empty slot in the formation where Allison will stand in S27 (not obvious). Headroom for the title. Deliver layered: background / parked cars / characters / foreground. "+PIER},
 "Slow cinematic push-in; subtle wind. Title 'THE MAGNIFICENT SEVEN' lands on the music hit and holds.",
 "Count = 8; gaze screen-left; identities; title clear of faces")
shot("22","00:47.5–00:50.5","Allison's ruby Ferrari drifts behind the parked cars, tyres screeching",
 ["START","END"],"ALLISON_FERRARI sheet, HERO_A parked row, PIER",
 "Seedance 2.5 start+end, 4–5s → 3.0s (fallback: MiniMax H3)",
 {"START":"Low wide angle from the group's side of the parked row: the eight parked cars in the foreground and mid-ground, static. Far right, the deep ruby-red Ferrari 812 entering the lane behind the row, already sideways, rear sliding out, front wheels counter-steering, tyre smoke starting. "+CARNOTE+" "+PIER,
  "END":"Same camera. The red Ferrari has drifted along behind the full row and is coming to a stop at its far end (screen-left), tyre smoke drifting across the lane, parked cars untouched."},
 "The ruby-red Ferrari drifts from screen-right to screen-left in the lane behind the parked row: controlled oversteer, rear sliding, front wheels counter-steering, rear tyres spinning and smoking, smooth arc, then it straightens and stops at the end of the row. The parked cars stay perfectly still and are never touched. Static or very slow camera. Driver not revealed.",
 "Drift physics (slip angle, counter-steer, smoke from the rear tyres); no contact with the parked cars; parked cars unchanged; driver hidden")
shot("23","00:50.5–00:52.5","The eight turn to see who it is (staggered)",
 ["START (= HERO_A)","END (HERO_A_TURNED)"],"HERO_A, HERO_A_TURNED, 8 sheets",
 "**Recommended:** per-character head-turn passes (8 face/upper-body crops, start→end, MiniMax/Seedance), composited into the HERO_A plate with 2–6 frame staggered offsets. Fallback: full-frame Seedance start+end",
 {"END":"HERO_A_TURNED: identical composition, positions, lighting and camera to HERO_A; every character's head (and slightly the shoulders) turned toward screen-right/back toward the drift, surprised and curious expressions, tyre smoke drifting in the background. No position swaps."},
 "Per crop: brief hold, then the head turns toward screen-right over about 0.5s and settles; mouths closed; bodies planted.",
 "No position exchange; environment static; stagger natural; identities hold")
shot("24","00:52.5–00:54","(Optional callback) Allison's footwear hits the pavement",
 ["START","END"],"ALLISON sheet (footwear, lower garment), ALLISON_FERRARI door-open view, CAMERA_MASTER_FOOTWEAR",
 "Seedance 2.5 start+end → 1.5s; matches the Act III framing",
 {"START":"CAMERA_MASTER_FOOTWEAR framing; the Ferrari 812's conventional front-hinged driver door open, tyre smoke wisps at the edges; Allison's approved footwear inside the footwell. "+CARNOTE,
  "END":"Same framing; Allison's shoe planted firmly on the pavement."},
 "As S13–19, slightly quicker (1.5s).",
 "Matches S13–19 framing; footwear per sheet")
shot("25","00:54–00:57.5","Allison reveal: \"Did I miss it?\"",
 ["START (tall full-body still)"],"ALLISON sheet, ALLISON_FERRARI",
 "Tall full-body still → vertical pan up in post (identity locked) + subtle Seedance start=end on the face section; **lip sync on a face crop** (EP06 method)",
 {"START":"Tall vertical full-body image of ALLISON standing beside the ruby-red Ferrari 812 (door open, smoke clearing), shoes at the bottom to face at the top, a playful apologetic grin toward screen-left (toward the team). Exact Allison sheet. "+PIER},
 "Camera tilts up from her shoes to her face (post pan). At the top she says \"Did I miss it?\" (lip-synced).",
 "Identity per sheet; lip sync quality; mouth closed before the line")
shot("26","00:57.5–00:59","Noelle reacts: glasses lowered slightly, a smile (no dialogue)",
 ["START","END"],"NOELLE compact-curls reference (v2, director supplying), NOELLE_EXPR_GLASSES_LOWER",
 "MiniMax H3 / Seedance start+end, 5s → 1.5s. No lip sync (directive §8 S27 line 'Always.' dropped)",
 {"START":"Close-up of Noelle (compact curls per the v2 reference) looking toward screen-right at Allison, sunglasses on, mouth closed.",
  "END":"Same framing; sunglasses lowered slightly with one finger, one eyebrow raised, warm amused smile, mouth closed."},
 "Noelle lowers her sunglasses slightly with one finger, raises an eyebrow and smiles. Mouth closed throughout.",
 "Glasses move only as intended; shirt text if visible; mouth closed")
shot("27","00:59–01:05","HERO POSE B: the exact same pose, now nine; title THE MAGNIFICENT ~~SEVEN~~ EIGHT",
 ["START (HERO_B = HERO_A + Allison)"],"HERO_A layers, ALLISON hero-pose cutout (or TEAM_02 if supplied), 9 sheets",
 "**Recommended:** build HERO_B by compositing Allison's approved pose into the HERO_A layers (empty slot), and park her Ferrari at the end of the row, so the 'redo' is pixel-identical. Same push-in move as S21. Titles in post: 'SEVEN' gets a strike-through, then 'EIGHT' is written in. Clean + titled versions",
 {"START":"HERO_B: identical to HERO_A (same camera, poses, lighting, parked cars), plus ALLISON in the formation slot, looking screen-left like the others, and her ruby Ferrari parked at the end of the row. Layered."},
 "Same slow push-in as S21. Title 'THE MAGNIFICENT SEVEN' reappears; 'SEVEN' is struck through, and 'EIGHT' is written in on the title accent. Hold to the end.",
 "Count = 9; pose identical to S21 except Allison; titles clear of faces; clean version has no text")
L = ["# MAG7: Shot-by-Shot Animation Prompt Manifest (v1.1)",
"",
"> Source: `00_ADMIN/MAG7_DIRECTIVE_v1.0.md` + `00_ADMIN/MAG7_CHANGES_v1.1.md` (new ending, 27 shots). **Nothing here has been generated.** The director supplies all reference and storyboard images. The START/END briefs say what each storyboard frame must contain; the motion prompts are what the video model receives at GATE 04.",
"> Model notes (verified 2026-11-29): Seedance 2.5 supports `start_image`, `end_image` and up to 30 `image_references` in `omni_reference` mode, 4–30s, up to 1080p. Generated clips are 24 fps, conformed to the 30 fps timeline (blocker B8).",
"> **Filenames:** `02_STORYBOARD/ACT_0N/MAG7_SHOT_NN_START_R01.png`, `…_END_R01.png`; clips `04_GENERATED_CLIPS/MAG7_SHOT_NN_ANIM_R01.mp4`. Approved versions are never overwritten: new revisions are R02, R03…",
"> Every image brief and motion prompt carries **[STYLE]** and **[NEG]**:",
"",
"- "+STYLE, "- "+NEG, "- "+PIER, "- Vehicle clause: "+CARNOTE, "",
"## Shot table", "",
"| Shot | Time | Beat | Frames to supply | Method |", "|---|---|---|---|---|"]
for n,t,title,frames,refs,method,briefs,motion,qa in S:
    L.append(f"| {n} | {t} | {title} | {', '.join(frames)} | {re.split(r'[,(;]', method)[0].strip().replace('|','/')} |")
L += ["", "Frames to supply: count each START/END marked above, except the shared wheel master (one image used by 7 shots) and derived frames.", ""]
acts = {"01":"ACT I — THE ARCHITECT ARRIVES","06":"ACT II — THE SEVEN ARRIVE","13":"ACT III — THE FOOTSTEPS","20":"ACT IV — THE MAGNIFICENT SEVEN","22":"ACT V — THE EIGHTH ARRIVES (v1.1 ending)"}
for n,t,title,frames,refs,method,briefs,motion,qa in S:
    if n in acts: L += ["---", f"## {acts[n]}", ""]
    L += [f"### MAG7_SHOT_{n} · {t} · {title}",
          f"- **Frames:** {', '.join(frames)}",
          f"- **References to attach:** {refs}",
          f"- **Method / model:** {method}"]
    for k,v in briefs.items():
        L.append(f"- **{k} frame brief (`MAG7_SHOT_{n}_{k}_R01.png`):** {v} [STYLE] [NEG]")
    L += [f"- **Motion prompt (`MAG7_SHOT_{n}_ANIM_R01`):** {motion} [STYLE] [NEG]",
          f"- **QA focus:** {qa}", ""]
L += ["---","## §R Reference requirements (GATE 01)","",
"| Asset | Folder | Views / panels required |","|---|---|---|",
"| Noelle compact-curls reference v2 (new file; the original sheet stays untouched) | `01_REFERENCES/CHARACTERS/NOELLE/` | Front, 3/4, close-up |",
"| Each character (×8 + Noelle approved) | `01_REFERENCES/CHARACTERS/<NAME>/` | Full body front, 3/4, side, back; face close-up; expressions; **footwear close-up (side and 3/4)**; **lower garment close-up**. Eva, Stan, Penny and Walter must match their locked EP02/04/05/06 portraits; Sonny's face is now revealed (director, 2026-11-29), matching his EP03 app avatar |",
"| Each vehicle (×8 + FERRARI_01 approved) | `01_REFERENCES/VEHICLES/<OWNER_MAKE>/` | Left side profile; front 3/4; **front-wheel close-up (exact wheel, tyre, caliper)**; **driver door open, low view** (shows the door mechanism); paint swatch. No badges (B3) |",
"| Pier environment | `01_REFERENCES/ENVIRONMENTS/` | Aerial; road-level from the entrance; stop-position side view; ensemble background; all with the same sun position (screen-left) |",
"| CAMERA_MASTER_WHEEL | `01_REFERENCES/CAMERA_MASTERS/` | Empty pier pavement at the fixed wheel-shot camera + one example car stopped on the mark (GATE 02) |",
"| CAMERA_MASTER_FOOTWEAR | `01_REFERENCES/CAMERA_MASTERS/` | Fixed low sill-level framing + one example footfall (GATE 02) |",
"| TEAM_01, HERO_A (Noelle + 7, parked row behind, empty slot for Allison), HERO_A_TURNED, Allison hero-pose cutout (→ HERO_B) | `01_REFERENCES/TEAM_FORMATIONS/` | Layered (background / parked cars / characters / foreground) |",
""]
open(out,"w").write("\n".join(L))
print(len(S),"shots")
