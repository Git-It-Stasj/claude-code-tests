# EP08 "MAGNIFICENT SEVEN": Shot Keyframe Prompts (28 shots)

> **The director supplies all images** (decided 2026-11-29). These prompts are briefs for that work: framing, action, what must be visible. **PROVISIONAL.** Use them only after Gates 1–3 (PLAN.md §5). Wardrobe, colour, footwear and vehicle details follow `BIBLE_PROVISIONAL.md` and change if it changes.
> **Model** (if the director authorizes generation): Higgsfield `gpt_image_2_6`, medium, 9:16 at 1k. Attach the listed references on every prompt. Once a sheet is approved, say "match the attached <ID> exactly".
> **Files:** `keyframes/user/9x16/S<NN>_start.png` / `S<NN>_end.png`. 16:9 is deferred until requested (series rule).
> **Start + end frames** (MiniMax H3 start/end): S04, S08–S14, **S15A** and S21 (10 shots). S26 is a bridge between two existing frames.

## Shared blocks (append as noted)

**[STYLE]** Premium 2.5D cel-shaded graphic-novel illustration, crisp black ink outlines, flat cel shading with soft gradients, saturated Miami palette (hot pink, purple, orange, teal), neon reflections on wet pavement, palms, pastel Art Deco, dusk sky. Adult proportions. Same rendering as the attached series keyframes.

**[NOELLE]** NOELLE_01 exactly as her master sheet: voluminous tight dark curls, opaque black rectangular sunglasses (never clear, never lowered unless the shot says so), confident smile, tailored purple blazer and trousers, black tee with a white "I", a purple heart and a white "AI", white sneakers.

**[CAR]** MIAMI_YELLOW_CAR_01 exactly as its sheet: low yellow wedge coupe with a **fixed hardtop**, horizontal side strakes, rectangular lights, dark trim, five-spoke silver wheels, same roof height. Plain hubs, plain nose, no badges or emblems, no spoiler, nothing added. Plate area plain (BBY TIGR plate composited in post).

**[OWNER]** SHOP_OWNER_01 exactly as his sheet (hair, glasses, beard, shirt, apron, watch).

**[CREW:<NAME>]** The named employee, matching their approved reference exactly (face, hair and wardrobe from the locked EP02–06 portrait or the approved full-body sheet), with a thin neon rim-light in their signature colour and a small gold key lapel pin. (Rim-light and pin are PROVISIONAL.)
- **SONNY special rule:** his face is never visible: back to camera, hair or phone covering it.

**[ROAD]** A three-lane boulevard with exactly two dashed lane lines; each car is about one lane wide.

**[NEG]** No text, no letters, no logos, no brand badges, no watermarks, no sheet labels, no extra people, no duplicated characters or props, no extra cars, no photorealism, no anime, no child proportions.

---

## ACT 1: Cold open and problem

### S01: Title plate · start · 0.0–2.0s
**Refs:** NOELLE_POSTER_HERO (style), EP01 S01_user.
Empty wide view of the Miami skyline across the bay at dusk, neon Art Deco hotels at the left, palms framing both edges, a low glowing sun, wet reflective boulevard in the foreground. Clean empty sky in the top third for the title. No people, no vehicles. [STYLE] [NEG]

### S02: Drive-in · REUSE EP01 `clips/v/S01.mp4`
**Fallback** (if reuse is rejected): low front three-quarter of [CAR] driving toward camera on [ROAD] along neon Ocean Drive, spray off the wet road. [NOELLE] driving alone, one hand on the wheel. Single car. [STYLE] [NEG]
*(If it moves the camera, use the EP06 parallax rig (`ep06_s01_drive.py`) rather than grok, per EP04/06 lessons.)*

### S03: Booming shop · start · 4.0–5.8s
**Refs:** SHOP_OWNER_01_ENV_REF, EP01 S02_user, EP06 storefront plates.
Street-level exterior of the owner's shop from EP01, now bigger: a wider glass storefront, a fresh awning, a short queue of customers, shipping boxes stacked by the door. Through the glass, [OWNER] is small at the counter with his hands on his head. Signage is blank shapes. Dusk neon, wet pavement. [STYLE] [NEG]

### S04: Owner buried · START + END · 5.8–8.0s
**Refs:** SHOP_OWNER_01_MASTER, _EXPRESSIONS (stressed, exhausted), EP01 S03_user / S06_user.
**START:** Medium shot of [OWNER] behind the EP01 counter, **stressed**: desk phone at his ear, a second phone face-down on the counter, a laptop open with a plain glowing screen (no logo), a tower of paper invoices, sticky notes. Eyes wide, brow furrowed. Leave clear space left and right of his head for notification cards added in post. [STYLE] [NEG]
**END:** Identical framing, lighting and props. [OWNER] now **exhausted**: slumped, forehead on the paper stack, receiver dangling on its cord, glasses pushed up. Nothing else changes. [STYLE] [NEG]

### S05: The call · start (MiniMax start = end) · 8.0–10.6s
**Refs:** SHOP_OWNER_01_MASTER, _EXPRESSIONS (stressed).
Close-up of [OWNER] holding a plain dark smartphone to his ear (no logo), mid-word, mouth open in a neutral shape (not a grin), head tilted, glasses on, apron strap visible. Face clear and front-lit, at least 300px wide at 1k, for lip sync. Shop shelves blurred behind, warm neon bokeh. [STYLE] [NEG]

### S06: Noelle answers · start · 10.6–13.0s
**Refs:** NOELLE_EXPR_PHONE, NOELLE_MASTER_CLOSEUP, CAR_MASTER_INTERIOR (layout).
Medium close-up through the windscreen of [CAR] parked at a neon kerb: [NOELLE] alone in the driver's seat, phone to her ear in her right hand, a knowing half-smile, mouth slightly open in a neutral shape (not a toothy grin; lip sync works poorly on grins). Passenger seat empty. Plain steering-wheel hub, no emblem. [STYLE] [NEG]

### S07: Seven keys insert · start · 13.0–14.2s
**Refs:** NOELLE_EXPR_PHONE.
Extreme close-up of Noelle's hand holding a smartphone in front of the purple blazer cuff, thumb about to tap. The screen is a plain dark glowing rectangle (UI added in post). Pink and yellow neon bokeh. [STYLE] [NEG]

---

## ACT 2: Roll call (S08–S14)

**Template:** a low ground-level camera at the kerb in front of the shop (OCEAN_DRIVE_CURB plate), [ROAD] behind. **START:** a close-up of one shoe stepping onto wet pavement from the open driver door; the car's sill and wheel behind; a puddle reflection. **END:** the same camera, the employee standing beside the car in a hero pose, face clear (except Sonny), door still open. MiniMax start/end gives the "step out, rise up" reveal; name label in post.
**Refs for each:** that employee's approved sheet (with the footwear panel), their car sheet, and OCEAN_DRIVE_CURB. Colours, shoes and cars are PROVISIONAL (BIBLE §2).

### S08: RACHEL · 14.2–15.8s
**START:** Close-up of a teal pointed-toe low pump stepping onto wet pavement from a teal 1960s-style open-top cruiser convertible with a chrome side spear. [STYLE] [NEG]
**END:** [CREW:RACHEL] beside the convertible, one finger on her slim headset mic, warm welcoming smile, teal blazer and cream trousers, high ponytail. [STYLE] [NEG]

### S09: EVA · 15.8–17.4s
**START:** Close-up of a pink patent kitten heel stepping out of a pink long-hood 1970s grand-tourer coupe. [STYLE] [NEG]
**END:** [CREW:EVA] beside the coupe: platinum-blonde retro waves, black cat-eye sunglasses, red lips, as in her EP02 portrait, now full-length in a pink sheath dress and cropped white jacket, tablet under her arm, stylus raised like a baton. [STYLE] [NEG]

### S10: SONNY · 17.4–19.0s (his own car)
**START:** Close-up of a black Chelsea boot under red suit trousers stepping out of a red boxy 1980s hot-hatch with a black roof and square headlamps onto wet pavement. [STYLE] [NEG]
**END:** [CREW:SONNY] standing beside his hot-hatch, **back three-quarter to camera**, red suit, long black hair, phone held up as if filming the street; **his face is not visible** (unless the director approves a reveal). [STYLE] [NEG]

### S11: STAN · 19.0–20.6s
**START:** Close-up of an oxblood wingtip planting on the pavement beside a steel-grey 1970s muscle coupe with twin white stripes. [STYLE] [NEG]
**END:** [CREW:STAN] standing tall: slicked-back dark hair, headset mic, grey suit, white shirt, red tie, as in his EP04 portrait, buttoning his jacket with a confident closer's smile. [STYLE] [NEG]

### S12: PENNY · 20.6–22.2s
**START:** Close-up of an emerald retro Mary Jane stepping out of an emerald rounded 1950s-style two-seat roadster. [STYLE] [NEG]
**END:** [CREW:PENNY] beside the roadster: shoulder-length dark waves, emerald collared top, pen in hand, as in her EP05 portrait, with high-waist cream trousers; slim laptop hugged to her chest, bright curious smile. [STYLE] [NEG]

### S13: WALTER · 22.2–23.8s
**START:** Close-up of a brown brogue stepping out of a navy boxy 1970s station wagon with wood-effect side panels. [STYLE] [NEG]
**END:** [CREW:WALTER] beside the wagon: short dark hair, glasses, dark navy suit and tie, as in his EP06 portrait; large tablet under one arm, stylus in hand, a craftsman's grin. [STYLE] [NEG]

### S14: LINDA · 23.8–25.4s
**START:** Close-up of a black pointed slingback with a gold heel stepping out of a long black 1960s luxury sedan with a thin gold pinstripe and whitewall tyres. [STYLE] [NEG]
**END:** [CREW:LINDA] beside the sedan, document folio to her chest, gold reading glasses lowered on their chain, a composed knowing smile, silver-streaked chignon, black pantsuit with gold buttons. [STYLE] [NEG]

### S15: Hero walk · start · 25.4–28.0s
**Refs:** CREW_LINEUP, all seven sheets, NOELLE_MASTER_FRONT, OCEAN_DRIVE_CURB.
Low-angle wide: eight figures walk abreast toward camera along the wet neon sidewalk at dusk. [NOELLE] in the centre with [CREW:RACHEL], [CREW:EVA], [CREW:SONNY] (head turned to look back at the cars, face hidden by his hair), [CREW:STAN], [CREW:PENNY], [CREW:WALTER] and [CREW:LINDA] fanned out, mid-stride, feet on the ground, heights per the lineup. Their cars line the kerb behind, out of focus. Exactly eight people. Empty sky at the top for the title card. [STYLE] [NEG]
**Risk:** highest identity drift. **Fallback:** two four-person halves comped in post (free).

### S15A: ALLISON arrives late, the 8th employee · START + END · 28.0–30.0s
**Refs:** ALLISON_MASTER and ALLISON_CAR (director supplying), OCEAN_DRIVE_CURB, the S15 frame (for continuity: the seven and Noelle in the background).
**START:** Ground-level kerb view in the S08–S14 roll-call framing: ALLISON's car **skids to a stop** at the kerb, spray off the wet road, driver door swinging open. In the soft background, Noelle and the seven have stopped mid-walk and turned to look. [ROAD] [STYLE] [NEG]
**END:** Same camera. ALLISON stands beside her car in a hero pose, an apologetic *"did I miss it?"* grin, gold key pin. The seven and Noelle in the background react: Noelle smiles, the others exchange looks. [STYLE] [NEG]
**Post:** the "MAGNIFICENT SEVEN" title card from S15 glitches or gets a hand-scrawled "+1" (PROVISIONAL gag); name label. Her wardrobe, colour, footwear and car come from the director's images.

### S16: Owner at the door · start · 30.0–31.8s
**Refs:** SHOP_OWNER_01_EXPRESSIONS (surprised), EP01 S04_user, CREW_LINEUP.
Inside the shop looking at the glass door: [OWNER] in the foreground holding the door, **surprised** (still not smiling). [NOELLE] leads the crew in; [CREW:RACHEL], [CREW:EVA] and [CREW:STAN] are visible behind her, the rest as colour silhouettes through the glass, with ALLISON last in line. [STYLE] [NEG]

---

## ACT 3: Takeover montage (demo screens from EP01–06 composited in post; "Dramatization" note)

### S17: Rachel and Eva · 31.8–34.2s
[CREW:RACHEL] at the counter with one finger on her headset mic, mid-sentence, smiling. [CREW:EVA] beside her, tablet held toward camera, stylus mid-swipe. The tablet screen and the desk phone's display are plain glowing rectangles, flat and front-facing (for screen compositing). The S04 paper tower is now neatly squared. [STYLE] [NEG]
**Post:** Rachel waveform (EP01 S08 UI) and Eva dashboard (EP02 S07 crop) composited onto the screens, with live state changes.

### S18: Sonny and Penny · 34.2–36.6s
[CREW:SONNY] crouched, **back to camera**, framing a shelf product with his phone (the phone screen faces camera). [CREW:PENNY] in the foreground at a café table typing on her slim laptop, screen angled toward camera. Both screens are plain glowing rectangles. [STYLE] [NEG]
**Post:** Sonny drafts app (EP03 S09) and Penny cards (EP05 S10).

### S19: Stan and Walter · 36.6–39.0s
[CREW:STAN] leans on the counter pointing at a large wall monitor; [CREW:WALTER] beside it, stylus mid-stroke on his tablet. The monitor faces camera squarely, a plain glowing rectangle. Hands never touch the monitor. [STYLE] [NEG]
**Post:** Stan Pipeline (EP04 S12) and Walter live-site sequence (EP06, `ep06_screen_live.py` method).

### S20: Linda and Allison · 39.0–41.2s
At the counter: [CREW:LINDA] in the foreground, printed pages in front of her with no legible text, gold pen poised, reading glasses on, focused and calm. Behind her, ALLISON works on her own device (screen a plain glowing rectangle), action matching her role (TBD). [STYLE] [NEG]
**Post:** a new "Review assist" UI for Linda (highlighted clauses, summary card; **no legal-advice language**) plus Allison's demo UI (TBD).

### S21: Owner amazed · START + END (lip sync) · 41.2–44.4s
**Refs:** SHOP_OWNER_01_EXPRESSIONS (exhausted, impressed), EP01 S09_user.
**START:** Close-up of [OWNER] at the now-tidy counter, still **exhausted**, eyes half-lidded, glasses crooked. Crew members are soft colour shapes behind him. [STYLE] [NEG]
**END:** Identical framing, [OWNER] **amazed**: upright, eyes wide behind straightened glasses, mouth open in a neutral "wait" shape, palms up. Face clear for lip sync. [STYLE] [NEG]

---

## ACT 4: Invite and exit

### S22: Signature gesture · REUSE EP01 `clips/v/S10.mp4` (pending your call)
**Alternative (EP05 rule):** close-up of [NOELLE] in the shop, one finger touching the bridge of her sunglasses, which **stay where they are and do not move or lower**, mischievous closed-mouth smile. [STYLE] [NEG]

### S23: Invite card · start · 45.8–49.5s
**Refs:** NOELLE_MASTER_3Q, SHOP_OWNER_01_MASTER, EP01 S11_user (card and composition).
Over-the-counter two-shot. [NOELLE], **mouth closed**, extends **one** matte-black card embossed with a single gold key in her right hand; [OWNER] reaches for it with his right hand. In the background, [CREW:RACHEL] and [CREW:LINDA] nod approvingly. Exactly one card. [STYLE] [NEG]

### S24: Exit with look-back · start (MiniMax single take) · 49.5–51.5s
**Refs:** EP01 S12_user, EP04 S15A (look-back).
Inside the shop facing the door: [OWNER] in the foreground holding up the gold-key card, delighted. Beyond him, the crew exits onto the neon street, backs to camera. [NOELLE] in the doorway glances back over her shoulder at the owner, **mouth closed**, sunglasses on. [STYLE] [NEG]
**Motion note:** hold the look-back ≥1.2s, then one smooth walk out with no stutter step.

### S25: Everyone gets in · start (MiniMax long take) · 51.5–55.0s
**Refs:** EP01 S13_user (rear framing), CONVOY_REF, CAR_MASTER_REAR_3Q.
Locked-off rear view down the kerb at dusk. Nine cars in a row seen from behind, nearest first: [CAR] (driver door open, [NOELLE] about to duck in), then the teal convertible, pink coupe, red hot-hatch, grey muscle coupe, emerald roadster, navy wagon, black sedan and ALLISON's car, receding. Each driver is at their own door, back to camera. Hardtop roofs sit between camera and bodies. [ROAD] [STYLE] [NEG]
**Motion note:** "Each person opens the door, ducks fully below the roof (head never above the roofline), sits, door closes. Locked-off camera, never orbits. Exactly nine cars, nothing added, no spoilers." **Fallback:** frame only [CAR] plus two crew cars, with tail-light glows for the rest.

### S26: Plate bridge · START + END (MiniMax, about 2× in the edit) · 55.0–56.0s
**START:** a crop of the approved plate close-up (EP01 `keyframes/user/S14A_plate_crop.png`), with the plate replaced in post by `assets/plates/BBY_TIGR_florida_plate.png`.
**END:** the S27 start frame. No new image is generated. End card starts here.

### S27: Convoy pulls out, crane to overhead · start · 56.0–59.5s
**Refs:** WATERFRONT_ROAD, CONVOY_REF, CAR_MASTER_REAR, all car sheets.
Street-level rear view on the waterfront boulevard at dusk, [CAR] nearest camera starting to pull away, the eight crew cars ahead of it in a single line toward the glowing bay and skyline. Tail lights glow; neon streaks on the wet road; palms on both sides. [ROAD] Exactly nine cars, no other traffic. Bottom 20% darker and clear for the end card. [STYLE] [NEG]
**Motion note:** a single MiniMax take, street level → crane up and back to overhead. Plan to stabilise in post (`ep06_sh16a_stabilize.py`).

### S28: Into the distance · no new image
Start frame = the last frame of the approved S27 clip (free derivation, logged in the manifest). "Continuation, locked-off camera, the convoy keeps driving away until it is a ribbon of tail lights."

---

## Image count (9:16)
| Type | Count |
|---|---|
| Start frames to supply | 24 (29, minus reuses S02 and S22, minus derived S26 and S28) |
| End frames to supply | 10 (S04, S08–S14, S15A, S21) |
| **Total new images** | **34** (+1 if S22 is redrawn under the EP05 rule) |
