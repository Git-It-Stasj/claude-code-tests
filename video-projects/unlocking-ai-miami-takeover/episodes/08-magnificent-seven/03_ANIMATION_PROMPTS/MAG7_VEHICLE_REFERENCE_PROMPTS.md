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

## RACHEL_LAMBORGHINI (Huracán EVO; roof per Q4, coupé recommended)
- **SIDE_L:** "Left side profile of a gloss obsidian-black mid-engine supercar exactly like the attached EVO photos: sharp wedge nose, Y-shaped headlight graphics, deep scalloped side intake, integrated rear ducktail with **no wing**, 5-spoke Y-fork wheels in gloss black with machined silver spoke faces, black calipers, drilled discs; [coupé roofline / soft top raised]." [VSET] [VSTYLE] [VNEG]
- **FRONT3Q_L:** same car, front three-quarter from the left, low angle, Y headlights lit, hexagonal intakes. [VSET] [VSTYLE] [VNEG]
- **WHEEL_FL:** "Perpendicular hub-height close-up of the front-left wheel: 5-spoke Y-fork wheel, gloss black with machined silver faces, plain centre cap, black caliper with no lettering, drilled carbon-ceramic disc, gloss black fender above with the amber side marker." [VSTYLE] [VNEG]
- **DOOR_OPEN_L:** "Pavement-level view of the open driver door (conventional front-hinged) of the black supercar: carbon sill, black footwell, door swung forward toward screen-left." [VSTYLE] [VNEG]

## EVA_ROLLSROYCE
- **SIDE_L:** "Left side profile of a pearl-white luxury two-door fastback coupé exactly like the attached photos: long bonnet, upright vertical-vane chrome grille, sweeping fastback roofline, chrome window surround, rear-hinged coach door with its chrome handle at the door's front edge, silver polished 7-spoke wheels with plain centre caps. Clean bonnet with **no ornament**." [VSET] [VSTYLE] [VNEG]
- **FRONT3Q_L:** same, front three-quarter from the left; grille without any badge; no bonnet ornament. [VSET] [VSTYLE] [VNEG]
- **WHEEL_FL:** "Hub-height close-up of the front-left wheel: polished silver 7-spoke wheel, plain centre cap, tall tyre without lettering, pearl-white front wing with the amber side marker." [VSTYLE] [VNEG]
- **DOOR_OPEN_L:** "Pavement-level view of the open **rear-hinged coach door**, mechanism exactly as the attached open-door photo **mirrored to the left side**: the hinge is at the door's rear edge, so the door swings toward the rear of the car (screen-right). Inner panel white with an armrest insert, chrome inner handle; [red / cream] leather seat and footwell (Q5); chrome sill plate without lettering; no headrest monogram." [VSTYLE] [VNEG]

## SONNY_MCLAREN (assuming Q2 = metallic scarlet body + bronze wheels)
- **SIDE_L:** "Left side profile of a metallic-scarlet mid-engine supercar exactly like the attached 720S photos (ignore the 600LT photo's shape): hollow eye-socket headlight recesses, teardrop canopy, carbon side blade, deep scalloped side intake, flying-buttress rear haunch, bronze forged 10-spoke (5 split-spoke) wheels with drilled discs." [VSET] [VSTYLE] [VNEG]
- **FRONT3Q_L:** same, front three-quarter from the left, low angle. [VSET] [VSTYLE] [VNEG]
- **WHEEL_FL:** "Hub-height close-up of the front-left wheel: bronze forged 5-split-spoke wheel, plain centre cap, drilled disc, metallic-scarlet front wing and the dark eye-socket headlight edge." [VSTYLE] [VNEG]
- **DOOR_OPEN_L:** "Pavement-level view of the open **dihedral driver door** raised up and forward at the same angle as the attached open-door photo (use its hinge motion only; ignore its orange colour and wheels), the door taking a section of the roof with it as on the 720S, wide high carbon sill the foot must step over, black racing-seat footwell." [VSTYLE] [VNEG]

## ALLISON_FERRARI R02: WIDEBODY (director, 2026-11-29). Pending authorization
**Refs:** `source/clean/IMG_9142_widebody_side_MASTER_clean.png`, `IMG_9144_widebody_front_clean.png`, the neutral style crop (3fdc578e). The new SIDE_L R02 then becomes the anchor for the other 3 views (anchor lesson).
- **SIDE_L:** "Left side profile of a deep ruby-red front-engine V12 grand-touring coupé in widebody form, exactly like the attached side photo: long bonnet with a vent, flared front and rear arches, deep side scallop behind the front wheel, carbon side skirts, wide rear haunches, a **raised rear wing on uprights** above the tail, polished silver 5 twin-spoke wheels, red calipers, plain silver centre caps." [VSET] [VSTYLE] [VNEG; the rear wing is part of this car and must be kept]
- **FRONT3Q_L:** same car, front three-quarter from the left, low angle; mesh lower grille **without any emblem**; carbon splitter; slim swept headlights lit; wing visible above the roofline. [VSET] [VSTYLE] [VNEG]
- **WHEEL_FL:** hub-height close-up of the front-left wheel: polished silver 5 twin-spoke, plain cap, red caliper without lettering, drilled disc, flared ruby-red arch above. [VSTYLE] [VNEG]
- **DOOR_OPEN_L:** pavement-level view of the open conventional front-hinged driver door, carbon sill, black-and-red leather footwell. [VSTYLE] [VNEG]
- **Cost:** 4 images + about 1 retry ≈ 5 credits, run 2 at a time.
