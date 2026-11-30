"""Builds MAG7_PROMPT_MANIFEST.md (v2.0, edit order of 2026-11-30) from the approved storyboard.
Run from this folder: python3 build_manifest.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(HERE, '../02_STORYBOARD/MAG7_STORYBOARD_ASSETS.json')))
SB = '02_STORYBOARD/'
def f(key, field='file'):
    p = A[key][field]
    return p if p.startswith('02_') or p.startswith('01_') or p.startswith('06_') else SB + p

STYLE = '[STYLE]'; NEG = '[NEG]'; HOLD = '[HOLD]'
CREW = [  # order of arrival
    dict(n='LINDA', car='deep-aubergine Aston Martin DBS', veh='LINDA_ASTONMARTIN', shoe='black patent pump', leg='red pencil skirt hem, bare calf',
         plate='FNE PRNT', pose='arms crossed, body and face turned to screen-left, away from the car', act='a slow, unimpressed blink; a slight tilt of the head; arms stay crossed'),
    dict(n='WALTER', car='metallic-silver Porsche 911 GT3 RS', veh='WALTER_PORSCHE', shoe='black lace-up derby', leg='light-grey pleated trouser',
         plate='WEB BOSS', pose='hands in pockets', act='a small weight shift and a confident half-smile; hands stay in pockets'),
    dict(n='PENNY', car='emerald-green Lotus Emira', veh='PENNY_LOTUS', shoe='teal pointed flat', leg='green trouser',
         plate='FIND ME', pose='one hand on hip, no phone', act='she flicks her hair back with her free hand, then settles; the other hand stays on her hip; nothing in her hands'),
    dict(n='STAN', car='two-tone blue Bugatti Chiron', veh='STAN_BUGATTI', shoe='tan brogue with navy sock', leg='charcoal suit trouser',
         plate='GT LEADS', pose='holding a tablet, over-ear headset on', act='he taps the tablet twice and glances up; headset stays on'),
    dict(n='SONNY', car='metallic-scarlet McLaren 720S', veh='SONNY_MCLAREN', shoe='black penny loafer', leg='red suit trouser',
         plate='I POST 4U', pose='looking at his phone, face visible', act='his thumb scrolls the phone; a small grin; he does not look up'),
    dict(n='EVA', car='pearl-white Rolls-Royce Wraith', veh='EVA_ROLLSROYCE', shoe='black stiletto', leg='pink suit trouser',
         plate='TIME BAC', pose='holding a notebook and pen', act='she writes a quick note in the notebook and glances up'),
    dict(n='RACHEL', car='obsidian-black Lamborghini Huracán EVO', veh='RACHEL_LAMBORGHINI', shoe='teal pointed flat', leg='dark-green trouser',
         plate='RNG RNG', pose='phone held to her ear, on a call', act='she talks on the phone (small natural mouth movement, no lip sync needed), free hand gesturing slightly'),
]
DOOR = {'SONNY': 'Dihedral door raised up and forward (the only door that lifts).',
        'EVA': 'Rear-hinged coach door, hinged aft of the driver, open toward camera; the camera sees its pearl-white exterior face, never the leather interior; Eva stands behind it.'}
DOOR_DEFAULT = 'Door open at normal height, swung outward and behind the character (it does NOT lift).'

out = []
w = out.append
w('# MAG7: Shot-by-Shot Animation Prompt Manifest (v2.0)\n')
w('> Edit order and numbering of 2026-11-30 (director). Built from `02_STORYBOARD/MAG7_STORYBOARD_ASSETS.json` by `03_ANIMATION_PROMPTS/build_manifest.py`; v1.1 is in `retired/`.')
w('> **No animation has been generated.** These are the GATE 04 briefs. Nothing is submitted without the director\'s explicit approval naming the shots; at most 2 jobs run at once.')
w('> Every frame listed below exists in the storyboard. Video models get the frame(s) as `start_image` / `end_image`, the listed references, and the motion prompt. Clips are generated longer and trimmed to the slot; 24 fps clips are conformed to the 30 fps timeline.')
w('> Clips: `04_GENERATED_CLIPS/MAG7_SHOT_<ID>_ANIM_R01.mp4`. Approved versions are never overwritten (R02, R03…).\n')
w('Tokens appended to every motion prompt:\n')
w('- [STYLE] Keep the exact rendering of the start frame: Miami graphic-novel illustration, ink contours, cel shading, magenta and orange sunset, purple shadows. No restyling.')
w('- [NEG] No text, letters, logos, badges, emblems, wordmarks or watermarks. No extra people, limbs or cars; no duplicated objects; no face or outfit changes.')
w('- [HOLD] Characters, cars, wardrobe and background stay exactly as in the frame(s); only the described motion happens.')
w('- Plates (BBY TIGR, IFALO UP, the seven hero plates) are replaced in post with designed plate assets; a smeared plate in the clip is acceptable.\n')
w('## Running order\n')
w('| # | Shot | Time | Beat | Frames | Method |')
w('|---|---|---|---|---|---|')
rows = []
def row(shot, t, beat, frames, method): rows.append((shot, t, beat, frames, method))
row('S01', '0:00–0:03', 'Aerial, Ferrari approaches', 'START', 'Seedance start_image')
row('S02', '0:03–0:06', 'Rear tracking, BBY TIGR', 'START', 'Seedance start_image')
row('S03', '0:06–0:08', 'Ferrari stops', 'START+END', 'Seedance start+end')
row('S04', '0:08–0:10', 'Noelle steps out, looks to the ocean', 'START+END', 'Seedance start+end')
row('S05', '0:10–0:12', 'Engines rev off-screen; Noelle turns, smiles', 'START+END', 'Seedance / MiniMax start+end')
for i, c in enumerate(CREW):
    row(f'S{6+i:02d}', f'0:{12+2*i:02d}–0:{14+2*i:02d}', f'{c["n"].title()} wheel arrival', 'START (= prev END)+END', 'Post-built (fallback Seedance)')
for i, c in enumerate(CREW):
    a = 26 + 2 * i
    row(f'S{13+i}', f'0:{a}–0:{a}.9', f'{c["n"].title()} foot hits the pavement', 'START+END', 'Seedance start+end')
    row(f'S{13+i}H', f'0:{a}.9–0:{a+2}', f'{c["n"].title()} hero insert ({c["plate"]})', 'START', 'Seedance start_image')
row('S21', '0:40–0:43', 'Lineup pan, ends on Noelle', 'PAN START/END (art)', 'Post pan (no generation)')
row('S22', '0:43–0:45', 'Low hero shot from the water, the eight', 'START', 'Seedance start_image, subtle')
row('S21P', '0:45–0:47', 'Black title card, Ken Burns; screech enters', 'built', 'Post (done, approved)')
row('S23', '0:47–0:48.5', 'The group turns toward the screech', 'START', 'Seedance start_image')
row('S23A', '0:48.5–0:49.5', 'Drift 1: nose enters from the right', 'START', 'Seedance start_image')
row('S23B', '0:49.5–0:50.5', 'Drift 2: rear sweep, IFALO UP', 'START', 'Seedance start_image')
row('S23C', '0:50.5–0:51.5', 'Drift 3: stops ~3 ft from Noelle', 'START', 'Seedance start_image')
row('S26', '0:51.5–0:52.5', 'Noelle lowers her glasses', 'START+END', 'Seedance / MiniMax start+end')
row('S24', '0:52.5–0:53.5', "Allison's pump hits the pavement", 'START+END', 'Seedance start+end')
row('S25', '0:53.5–0:56', 'Allison: "Did I miss it?"', 'START', 'Seedance start_image + lip sync')
row('S27', '0:56–0:59', 'Lineup pan again, now nine', 'PAN START/END (art)', 'Post pan (no generation)')
row('S28', '0:59–1:01', 'S22 again, with Allison', 'START', 'Seedance start_image, same motion as S22')
row('S29', '1:01–1:05', 'Title card redlined SEVEN → EIGHT, Linda VO', 'built', 'Post (done, approved)')
for k, r in enumerate(rows, 1): w(f'| {k} | ' + ' | '.join(r) + ' |')
gen = [r for r in rows if 'Seedance' in r[4] and 'fallback' not in r[4]]
w(f'\nVideo generations needed: **{len(gen)}** clips (S01–S05, S13–S19, S13H–S19H, S22, S23, S23A–C, S26, S24, S25, S28). Post-built, no generation: S06–S12 (fallback Seedance), S21, S27, S21P, S29. S20 is cut.\n')

def shot(sid, t, beat, frames, refs, method, prompt, qa, extra=None):
    w(f'### {sid} · {t} · {beat}')
    w('- **Frames:** ' + '; '.join(frames))
    if refs: w('- **References:** ' + refs)
    w('- **Method:** ' + method)
    if extra: w('- **Notes:** ' + extra)
    w(f'- **Motion prompt (`MAG7_SHOT_{sid[1:]}_ANIM_R01`):** {prompt} {HOLD} {STYLE} {NEG}')
    w('- **QA:** ' + qa + '\n')

NOELLE = '`references/noelle/NOELLE_01_master_sheet.png` (purple pantsuit, I 💜 AI tee, black opaque sunglasses, black pointed pumps)'
w('---\n## ACT I — The Architect arrives (0:00–0:12)\n')
shot('S01', '0:00–0:03', 'Aerial: pier at sunset, yellow Ferrari approaching', [f'START `{f("S01_START")}`'],
     '`01_REFERENCES/ENVIRONMENTS/PIER/approved/`', 'Seedance 2.5 start_image, 4 s → 3.0 s',
     'Slow, steady forward aerial advance toward the waterfront. The small yellow car drives right to left along the pier road at constant speed. Gentle ocean swell and glints on the water. No camera rotation or shake; no other vehicles or people.',
     'one car; direction right→left; sun stays screen-left')
shot('S02', '0:03–0:06', 'Low rear tracking on the Ferrari; BBY TIGR', [f'START `{f("S02_START")}`'],
     'plate artwork upload a57f2c1e (BBY TIGR)', 'Seedance 2.5 start_image, 4 s → 3.0 s; plate replaced in post',
     'Camera tracks directly behind the car at matching speed, locked to it, heading into the sunset. Wheels turn naturally; barrier lights and pavement reflections stream past consistently with the travel. The car keeps its exact shape; nothing added.',
     'wheel rotation matches travel; car shape stable; plate region trackable for the post replacement')
shot('S03', '0:06–0:08', 'Ferrari decelerates and stops', [f'START `{f("S03_START")}`', f'END `{f("S03_END")}`'],
     None, 'Seedance 2.5 start+end, 4 s → 2.0 s',
     'Locked-off camera. The car decelerates smoothly and stops exactly at the end-frame position; wheel rotation slows to zero as it stops; a subtle suspension dip and settle. No skid, no smoke, no slide.',
     'stops on the END position; wheels stop with the car; 24 in barrier unchanged')
shot('S04', '0:08–0:10', 'Noelle steps out, closes the door, looks to the ocean', [f'START `{f("S04_START")}`', f'END `{f("S04_END")}`'],
     NOELLE, 'Seedance 2.5 start+end, 4 s → 2.0 s',
     'Noelle steps out of the driver seat, stands, closes the front-hinged door with one hand (it swings shut, no bounce) and walks a step toward the ocean at screen-left. Sunglasses stay on and opaque. Locked-off camera.',
     'heels (black pumps) on both feet; door hinge physics; tee design unchanged')
shot('S05', '0:10–0:12', 'Engines rev off-screen; Noelle turns with a knowing smile', [f'START `{f("S05_START")}`', f'END `{f("S05_END")}`'],
     NOELLE, 'Seedance 2.5 or MiniMax start+end, 5 s → 2.0 s; SFX: engines revving off-screen right just before the turn (this is what makes her turn)',
     'Noelle looks out at the ocean. At 0.4 s she reacts to a sound off-screen right: a brief pause, then she turns her head and upper body toward screen-right and a subtle knowing smile develops. Mouth closed. Sunglasses stay on. Feet planted. Locked-off camera.',
     'turn motivated (cut the revs SFX to land just before it); smile subtle; no speech-like mouth movement')

w('---\n## ACT II — The Seven arrive (0:12–0:26), Linda first\n')
w('Each shot starts on the previous shot\'s END (the parked car) and the arriving car rolls in and covers it while the camera tracks back. S06 starts on the empty pier `01_REFERENCES/CAMERA_MASTERS/CAM_WHEEL_EMPTY_R02.png`. Cars never stop with the nose against the pier wall.\n')
prev = '01_REFERENCES/CAMERA_MASTERS/CAM_WHEEL_EMPTY_R02.png'
for i, c in enumerate(CREW):
    sid = f'S{6+i:02d}'; end = f(f'{sid}_END')
    shot(sid, f'0:{12+2*i:02d}–0:{14+2*i:02d}', f'Front-wheel arrival: {c["n"].title()}, {c["car"]}', [f'START `{prev}`', f'END `{end}`'],
         f'`01_REFERENCES/VEHICLES/{c["veh"]}/approved/` (SIDE_L, WHEEL_FL)',
         '**Recommended: post-built** (0 credits): cut the arriving car out of the END frame, slide it in from screen-right with an ease-out that lands on the beat, wheel rotation = distance ÷ radius (counter-clockwise for leftward travel), 2–3 px suspension settle, contact shadow; a slight scale-down of the plate sells the camera tracking back. Fallback: Seedance 2.5 start+end, 4 s → 2.0 s',
         f'(Fallback prompt) Low camera at wheel-hub height. The {c["car"]} rolls in from screen-right, covering the {"empty pavement" if i == 0 else "car parked before it"}, decelerates from 1.2 s and stops exactly at the end-frame position at about 1.65 s, then holds; the camera eases back slightly as it arrives. The wheel turns counter-clockwise in proportion to travel and stops with the car. No skid.',
         'stop position matches the END frame; rotation direction vs travel; wheel design exact; cut lands on the beat')
    prev = end

w('---\n## ACT III — Footsteps + hero inserts (0:26–0:40), Option A\n')
w('Each 2 s slot = ~0.9 s footfall (S13–S19, foot lands on the beat) + ~1.1 s low-angle hero insert (S13H–S19H). Hero framing (template S17H R03): ground-level camera behind the rear driver-side quarter, whole rear and centred plate in frame, character head to toe. ' + DOOR_DEFAULT + ' Only Sonny\'s door lifts; Eva stands behind her rear-hinged door.\n')
for i, c in enumerate(CREW):
    s = 13 + i; a = 26 + 2 * i; n = c['n']
    shot(f'S{s}', f'0:{a}–0:{a}.9', f'{n.title()}\'s {c["shoe"]} hits the pavement', [f'START `{f(f"S{s}_START")}`', f'END `{f(f"S{s}_END")}`'],
         f'`01_REFERENCES/CHARACTERS/{n}/approved/` (footwear panel); `01_REFERENCES/VEHICLES/{c["veh"]}/approved/` DOOR_OPEN_L',
         'Seedance 2.5 start+end, 4 s → 0.9 s (keep the footfall frame on the beat)',
         f'Static low camera at the open driver door of the {c["car"]}. The foot in the {c["shoe"]} ({c["leg"]}) extends from the footwell, crosses the sill and lands flat and firmly on the pavement at about 0.6 s, then a small weight transfer and fabric settle. One foot only; correct ankle anatomy. No face, no full body. Door does not move.',
         'firm contact (no float or slide); shoe and garment per sheet; framing identical across the seven',
         'Linda: pencil skirt, never trousers.' if n == 'LINDA' else None)
    shot(f'S{s}H', f'0:{a}.9–0:{a+2}', f'{n.title()} hero insert, plate {c["plate"]}', [f'START `{f(f"S{s}H")}`'],
         f'`01_REFERENCES/CHARACTERS/{n}/approved/` sheet; `01_REFERENCES/VEHICLES/{c["veh"]}/approved/` DOOR_OPEN_L',
         'Seedance 2.5 start_image, 4 s → 1.1 s',
         f'Ground-level camera behind the rear quarter of the {c["car"]}, very slow push-in and slight rise. {n.title()} stands by the car, {c["pose"]}: {c["act"]}. {DOOR.get(n, DOOR_DEFAULT)} The car and door do not move. Plate stays centred on the rear.',
         'pose and props per the director (see pose); door state unchanged; plate area stable for replacement; face identity per sheet')

w('---\n## ACT IV — The Magnificent Seven (0:40–0:51.5)\n')
shot('S21', '0:40–0:43', 'Lineup pan across the director\'s art (Noelle + seven), ending on Noelle',
     [f'PAN START `{SB}{A["S21_PAN"]["start"]}`', f'PAN END `{SB}{A["S21_PAN"]["end"]}`', 'source `01_REFERENCES/ENSEMBLE_USER/MAG7_LINEUP_SEVEN_PLUS_LINDA_R01.png`'],
     None, '**Post-built, no generation:** slow lateral pan left to right across the source art, eased, ending on Noelle. No title here (the title is S21P).',
     'n/a (post move).', 'ends framed on Noelle; no upscale softness on faces')
shot('S22', '0:43–0:45', 'Low hero shot from the water: the eight along the barrier', [f'START `{f("S22_START")}`'],
     'all 8 character sheets', 'Seedance 2.5 start_image, 4 s → 2.0 s (or post parallax if faces drift)',
     'Camera at the water surface, very slow push-in. The eight stand along the 24 in barrier looking out to sea; subtle wind in hair and clothing; small swells and glints on the water in the foreground. Nobody turns, walks or speaks.',
     'count = 8; identities and wardrobe per sheets (Rachel navy blazer + green trousers); no face morph')
w('### S21P · 0:45–0:47 · Black title card THE MAGNIFICENT SEVEN')
w(f'- **Built and approved:** `{A["S21P_title_card"]["preview"].split(" ")[0]}` (2 s Ken Burns push-in, 1.00 → 1.08). Frame `{f("S21P_title_card", "frame")}`. Tyre screech enters at ~0:46.5 and carries into S23. No generation.\n')
shot('S23', '0:47–0:48.5', 'The group turns toward the screech', [f'START `{f("S23_START")}`'],
     'all 8 character sheets', 'Seedance 2.5 start_image, 4 s → 1.5 s; screech SFX continues from S21P',
     'The eight react to a tyre screech off-screen right: staggered by a few frames, each turns head and shoulders toward screen-right with surprised, curious expressions. Feet stay planted; nobody swaps places. Very slight camera drift.',
     'no position swaps; stagger natural; identities hold')
for sid, t, beat, p in [
    ('S23A', '0:48.5–0:49.5', 'Orbital drift 1: the ruby Ferrari\'s nose enters from the right',
     'Low camera tracking the group. The ruby-red Ferrari\'s nose and front wheel slide in from the right edge, sideways, front wheel counter-steering, tyre smoke rolling; the crew keeps turning toward it. The car moves right to left; it never touches anyone.'),
    ('S23B', '0:49.5–0:50.5', 'Orbital drift 2: rear sweep between camera and group, IFALO UP',
     'The Ferrari sweeps clockwise between the camera and the group, rear and IFALO UP plate to camera, rear tyres spinning and smoking, the car sliding at a steady angle. The group stays behind it, watching. Low camera, slight pan to follow.'),
    ('S23C', '0:50.5–0:51.5', 'Orbital drift 3: the Ferrari stops at an angle, nose ~3 ft from Noelle',
     'The Ferrari finishes its arc and stops, nose pointing at Noelle about 3 ft from her; the suspension settles, smoke drifts across the pavement, the tyre marks arc into the rear wheels. The group holds still. Wide static camera.')]:
    shot(sid, t, beat, [f'START `{f(sid)}`'], '`01_REFERENCES/VEHICLES/ALLISON_FERRARI/approved/` (SIDE_L, FRONT3Q_L)',
         'Seedance 2.5 start_image, 4 s → 1.0 s', p,
         'drift physics (slip angle, counter-steer, smoke from the rear tyres); no contact; driver not revealed; no badges',
         'Paint out the small yellow marks on the S23C frame before generating.' if sid == 'S23C' else None)

w('---\n## ACT V — The Eighth arrives, and the shoot starts over (0:51.5–1:05)\n')
shot('S26', '0:51.5–0:52.5', 'Noelle lowers her glasses', [f'START `{f("S26_START")}`', f'END `{f("S26_END")}`'],
     NOELLE, 'Seedance 2.5 or MiniMax start+end, 5 s → 1.0 s. No dialogue',
     'Noelle, front-facing, lowers her sunglasses slightly with her RIGHT hand, one eyebrow lifts, a warm amused smile. Mouth closed throughout.',
     'right hand; glasses move only as intended; tee design unchanged; mouth closed')
shot('S24', '0:52.5–0:53.5', 'Allison\'s black pump hits the pavement', [f'START `{f("S24_START")}`', f'END `{f("S24_END")}`'],
     '`01_REFERENCES/CHARACTERS/ALLISON/approved/`; `01_REFERENCES/VEHICLES/ALLISON_FERRARI/approved/ALLISON_FERRARI_DOOR_OPEN_L_R03.png`',
     'Seedance 2.5 start+end, 4 s → 1.0 s (matches the Act III footfalls, bold style)',
     'Static low camera at the Ferrari\'s open door, smoke wisps at the edges. Allison\'s foot in a black pointed pump comes out under her black pencil skirt and lands firmly on the pavement at about 0.6 s. One foot only. No face.',
     'black pencil skirt, never trousers; firm contact; framing echoes S13–S19')
shot('S25', '0:53.5–0:56', 'Allison: "Did I miss it?"', [f'START `{f("S25_START")}`'],
     '`01_REFERENCES/CHARACTERS/ALLISON/approved/`; ALLISON_FERRARI sheet',
     'Seedance 2.5 start_image, 5 s → 2.5 s; then lip sync on a face crop (EP06 method). Allison\'s voice is not chosen yet: the line needs a voice pick and a paid TTS job (director approval)',
     'Camera on the Ferrari\'s right side; Allison stands on the far side with the car between her and camera, smoke clearing. She waves with a playful, apologetic grin toward the team at screen-left and says "Did I miss it?". Slight push-in.',
     'identity per sheet (red blouse, black pencil skirt); same wave as the frame; mouth closed before the line')
shot('S27', '0:56–0:59', 'The crew "re-shoots": the same lineup pan, now nine',
     [f'PAN START `{SB}{A["S27_PAN"]["start"]}`', f'PAN END `{SB}{A["S27_PAN"]["end"]}`', 'source `01_REFERENCES/ENSEMBLE_USER/MAG7_USER_LINEUP_EIGHT_UP4K.png`'],
     None, '**Post-built, no generation:** the exact S21 move (same speed and easing) on the nine-person art. No title.',
     'n/a (post move).', 'move matches S21 so the repeat reads as a re-shoot')
shot('S28', '0:59–1:01', 'S22 again, now with Allison in the line', [f'START `{f("S28_plan")}`'],
     'all 9 character sheets', 'Seedance 2.5 start_image, 4 s → 2.0 s, with the S22 motion prompt word for word (it is a re-shoot)',
     'Camera at the water surface, very slow push-in. The nine stand along the 24 in barrier looking out to sea; subtle wind in hair and clothing; small swells and glints on the water. Nobody turns, walks or speaks.',
     'count = 9; Allison between Eva and Walter; matches S22 motion')
w('### S29 · 1:01–1:05 · Title card redlined SEVEN → EIGHT')
w(f'- **Built and approved:** `{A["S29_poster_revised_plan"]["animation"]["file"]}` (4 s, Linda VO "I found a discrepancy" `05_AUDIO/VO/MAG7_S29_LINDA_DISCREPANCY_R01.mp3`). No generation.\n')

w('---\n## Still to do before GATE 04\n')
w('- Designed plate assets for IFALO UP and the seven hero plates (BBY TIGR exists).')
w('- Paint out the small yellow marks on S23C.')
w('- Allison\'s voice for S25 (pick + paid TTS; director approval).')
w('- Director approval of the shots to generate, in the director\'s words (at most 2 jobs at a time).')
open(os.path.join(HERE, 'MAG7_PROMPT_MANIFEST.md'), 'w').write('\n'.join(out) + '\n')
print(len(rows), 'rows,', len(gen), 'generations')
