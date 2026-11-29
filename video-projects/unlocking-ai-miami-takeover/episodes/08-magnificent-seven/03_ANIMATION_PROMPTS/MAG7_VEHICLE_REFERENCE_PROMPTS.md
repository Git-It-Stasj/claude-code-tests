# MAG7 Vehicle Reference Recreations: Generation Prompts (pending authorization)

**Nothing generated yet.** These turn the director's photos into **logo-free, series-style** approved references. They need authorization in the director's own words (project rule), e.g. *"approved: generate the vehicle reference sheets for Rachel, Eva and Sonny"*.

- **Model:** Higgsfield `gpt_image_2_6` (series keyframe model), medium quality, about 1 credit per image.
- **Inputs per image:** that car's `source/clean/` photos as image references, plus `references/vehicle/MIAMI_YELLOW_CAR_01_master_sheet.png` and an EP01 keyframe as **style** references.
- **Order:** one **style test first** (Rachel, side profile). The director approves the look, then the remaining 11 images run 2 at a time (account cap).
- **Output:** `<CAR>/approved/<CAR>_<VIEW>_R01.png`, plus a QA strip checking each image for leftover badges or text.
- **Estimate:** 12 images + about 4 retries ≈ **16 credits** (balance 2,775).

## Shared blocks
**[VSTYLE]** Premium 2.5D Miami graphic-novel illustration matching the attached series references: refined ink contours, cinematic cel shading, glossy automotive reflections rendered as clean graphic shapes, magenta and orange sunset light from screen-left, purple shadows, golden highlights. Realistic automotive proportions: match the attached photos' body geometry, stance, wheel design and proportions exactly.
**[VNEG]** No logos, badges, crests, emblems, bonnet ornaments, model names, decals, caliper lettering, tyre sidewall text or watermarks. Plain centre caps. Blank plate area. No people. No added spoilers, wings or aero beyond what the reference car has. No photorealism, no anime.
**[VSET]** Neutral setting for a reference sheet: smooth pier pavement and a soft sunset gradient background, low horizon, no other objects.

## Views (4 per car)
| View | Purpose | Framing |
|---|---|---|
| `SIDE_L` | Parked row (S21/S27), wheel-shot basis (S06–12) | True left side profile, car pointing screen-left, wheels fully visible, camera at wheel-hub height, 16:9 |
| `FRONT3Q_L` | General identity, S22 drift reference (Allison only) | Front three-quarter from the left, low camera, 16:9 |
| `WHEEL_FL` | Wheel montage (S06–12) | Close-up of the **front-left wheel**, fender and lower bodywork, camera at hub height, perpendicular, 9:16 |
| `DOOR_OPEN_L` | Footwear shots (S13–19) | Low pavement-level view of the open driver door showing the sill and footwell, empty seat, 9:16 |

## RACHEL_LAMBORGHINI (assuming Q1 = STO as photographed)
- **SIDE_L:** "Left side profile of a gloss obsidian-black mid-engine supercar exactly like the attached photos: sharp wedge nose, Y-shaped headlight graphics, roof air scoop, shark-fin engine cover, large rear wing on twin struts, black forged centre-lock web-pattern multi-spoke wheels with red calipers and drilled discs. [VSET] [VSTYLE] [VNEG]"
- **FRONT3Q_L:** same car, front three-quarter from the left, low angle, Y headlights lit. [VSET] [VSTYLE] [VNEG]
- **WHEEL_FL:** "Perpendicular hub-height close-up of the front-left wheel: black forged web-pattern multi-spoke centre-lock wheel, plain red centre-lock nut, red caliper with no lettering, drilled carbon-ceramic disc, gloss black fender above with the amber side marker." [VSTYLE] [VNEG]
- **DOOR_OPEN_L:** "Pavement-level view of the open driver door (conventional front-hinged) of the black supercar: wide carbon sill, black Alcantara footwell, door swung forward toward camera-left." [VSTYLE] [VNEG]

## EVA_ROLLSROYCE
- **SIDE_L:** "Left side profile of a pearl-white luxury two-door fastback coupé exactly like the attached photos: long bonnet, upright vertical-vane chrome grille, sweeping fastback roofline, chrome window surround, rear-hinged coach door with its chrome handle at the door's front edge, silver polished 7-spoke wheels with plain centre caps. Clean bonnet with **no ornament**." [VSET] [VSTYLE] [VNEG]
- **FRONT3Q_L:** same, front three-quarter from the left; grille without any badge; no bonnet ornament. [VSET] [VSTYLE] [VNEG]
- **WHEEL_FL:** "Hub-height close-up of the front-left wheel: polished silver 7-spoke wheel, plain centre cap, tall tyre without lettering, pearl-white front wing with the amber side marker." [VSTYLE] [VNEG]
- **DOOR_OPEN_L:** "Pavement-level view of the open **rear-hinged coach door**: the hinge is at the door's rear edge, so the door opens from its front edge and swings toward the rear of the car (screen-right). Cream leather seat and footwell, chrome sill plate without lettering." [VSTYLE] [VNEG]

## SONNY_MCLAREN (assuming Q2 = metallic scarlet body + bronze wheels)
- **SIDE_L:** "Left side profile of a metallic-scarlet mid-engine supercar exactly like the attached 720S photos (ignore the 600LT photo's shape): hollow eye-socket headlight recesses, teardrop canopy, carbon side blade, deep scalloped side intake, flying-buttress rear haunch, bronze forged 10-spoke (5 split-spoke) wheels with drilled discs." [VSET] [VSTYLE] [VNEG]
- **FRONT3Q_L:** same, front three-quarter from the left, low angle. [VSET] [VSTYLE] [VNEG]
- **WHEEL_FL:** "Hub-height close-up of the front-left wheel: bronze forged 5-split-spoke wheel, plain centre cap, drilled disc, metallic-scarlet front wing and the dark eye-socket headlight edge." [VSTYLE] [VNEG]
- **DOOR_OPEN_L:** "Pavement-level view of the open **dihedral driver door** raised up and forward (hinged at the A-pillar/roof), wide high carbon sill the foot must step over, black racing-seat footwell." [VSTYLE] [VNEG]
