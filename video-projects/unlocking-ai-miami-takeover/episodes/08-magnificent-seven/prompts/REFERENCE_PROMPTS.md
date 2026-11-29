# EP08 Reference-Sheet Prompts (PROVISIONAL)

> **The director is supplying images of everyone** (2026-11-29; Linda in progress). Use these only as a checklist of views and panels the sheets should cover, or for anything still missing.

Generate these **before** any shot keyframe. Model, if the director authorizes it: `gpt_image_2_6`, 16:9 at 1k (sheets). Append **[STYLE]** and **[NEG]** from `SHOT_PROMPTS.md`, but allow **small panel labels only if the director wants them**; otherwise "no text". Existing sheets in `references/` carry labels, and those labels leak into shots.

## Character sheets: common layout
"Character model sheet on a plain magenta-to-purple gradient backdrop: full-body front, three-quarter, side profile and back views in a row, same scale, feet visible; a face close-up panel; a row of six expression heads (stressed, exhausted, curious, surprised, impressed, relieved); a footwear detail panel. Consistent outfit in every view."

### RACHEL_MASTER (new design)
Attach: NOELLE_01_master_sheet (style anchor only), EP01 `S08_user.png` (her UI colours).
"…of RACHEL, an AI receptionist: a woman in her early 30s with warm brown skin, sleek high ponytail, slim teal headset microphone, teal fitted blazer over a white shell top, slim cream trousers, teal pointed-toe low pumps, small gold key lapel pin, thin teal neon rim-light. Friendly, welcoming, poised." + layout.

### EVA_MASTER (extend the locked portrait)
Attach: EP02 `S07_user.png` (crop the portrait).
"…of EVA, matching the attached portrait exactly: platinum-blonde retro waves, black cat-eye sunglasses, red lips, pink top. Full-length: fitted pink sheath dress, cropped white jacket, pink patent kitten heels, tablet and stylus, gold key lapel pin, hot-pink neon rim-light." + layout.

### SONNY_MASTER (extend; face hidden)
Attach: EP03 `S03_user.png`, `S12B_user.png`, `S09_user_sonny_drafts.png` (avatar, as identity reference only).
"…of SONNY: red suit, dark open-collar shirt, long straight black hair, phone in hand, black Chelsea boots, gold key lapel pin, red neon rim-light. **His face is never visible in any view**: back view, three-quarter back, side view with hair covering the face, and front view with the phone raised in front of his face. Replace the expression row with six body-language poses." + layout.
*(If the director approves a finale face reveal, add one face panel matching the EP03 avatar.)*

### STAN_MASTER (extend)
Attach: EP04 `keyframes/final/S12.png` (crop the portrait).
"…of STAN, matching the attached portrait exactly: slicked-back dark hair, headset mic, grey suit, white shirt, red tie. Full-length, tall build, oxblood wingtips, leather folio, gold key lapel pin, steel-grey neon rim-light." + layout.

### PENNY_MASTER (extend)
Attach: EP05 `S09_penny_screen_features.png` (crop the portrait).
"…of PENNY, matching the attached portrait exactly: shoulder-length dark wavy hair, emerald-green collared top, pen in hand. Full-length: high-waist cream trousers, emerald retro Mary Janes, slim laptop, gold key lapel pin, emerald neon rim-light." + layout.

### WALTER_MASTER (extend)
Attach: EP06 `EP06_SH11A_R01.png` (crop the portrait).
"…of WALTER, matching the attached portrait exactly: short dark hair, glasses, dark suit and tie. Full-length: navy suit, brown brogues, large tablet and stylus, gold key lapel pin, navy neon rim-light." + layout.

### LINDA_MASTER (new design)
"…of LINDA, an AI legal *assistant* (not a lawyer): a woman in her 50s, silver-streaked chignon, black tailored pantsuit with gold buttons, gold reading glasses on a chain, black pointed slingbacks with gold heels, document folio and gold pen, gold key lapel pin, gold neon rim-light. Composed, warm, precise." + layout.

### CREW_LINEUP
Attach all 7 approved sheets and NOELLE_MASTER_FRONT.
"All nine characters standing in a row, full body, front view, same scale, against a plain gradient with faint horizontal height lines: Stan, Walter, Sonny (front view with his phone raised over his face), Noelle (centre), Linda, Eva, Rachel, Penny, Allison. Each exactly as their sheet." [STYLE] [NEG]

## Vehicle sheets: common layout
"Vehicle model sheet, original design not based on any real make or model, no badges, emblems or bonnet ornaments, no spoiler or wing, blank plate: front three-quarter hero view; left side profile; rear three-quarter; low ground-level view of the open driver door with the sill and front wheel. Wet neon Miami pavement, dusk." [STYLE]

| ID | Prompt core (PROVISIONAL) |
|---|---|
| RACHEL_CAR | Teal 1960s-style open-top cruiser convertible, long chrome side spear, white interior, plain black tyres |
| EVA_CAR | Hot-pink long-hood 1970s grand-tourer coupe, thin chrome bumpers, fixed hardtop |
| STAN_CAR | Steel-grey 1970s muscle coupe, twin white stripes over the bonnet and roof, fixed hardtop |
| PENNY_CAR | Emerald rounded 1950s-style two-seat roadster, open top, cream interior |
| SONNY_CAR | Red boxy 1980s hot-hatch, black roof, square headlamps |
| WALTER_CAR | Navy boxy 1970s station wagon, wood-effect side panels, roof rails |
| ALLISON_CAR | TBD from the director's images |
| LINDA_CAR | Long black 1960s luxury sedan, thin gold pinstripe, whitewall tyres |

### CONVOY_REF
"Nine cars in a single line, side profile, same scale, on a three-lane wet boulevard at dusk: the yellow wedge coupe (as MIAMI_YELLOW_CAR_01, no badges) leading, then the teal convertible, pink coupe, red hot-hatch, grey muscle coupe, emerald roadster, navy wagon, black sedan and Allison's car." [STYLE] [NEG]

## Environment plates (empty, 9:16)
| ID | Prompt core |
|---|---|
| OCEAN_DRIVE_CURB | Low ground-level view along a wet neon kerb in front of a pastel Art Deco shopfront row (blank signage), three-lane boulevard, palms, dusk, no people, no cars |
| SHOP_01_EXTERIOR_BOOM | The EP01 shop exterior (attach SHOP_OWNER_01_ENV_REF, EP01 S02_user), wider storefront, new awning, blank signage, dusk, no people |
| WATERFRONT_ROAD | Long-perspective waterfront three-lane boulevard at dusk, bay and skyline ahead, palms both sides, wet reflections, no cars |
