# EP08 Missing-Reference Inventory

Status: **MISSING** (doesn't exist) · **EXTEND** (locked portrait exists; full-body sheet needed) · **ON BRANCH** (approved, but on another episode's branch) · **DERIVE** (free crop or frame-grab) · **UPLOAD** (local, no Higgsfield media ID) · **APPROVED**.
P0 and P1 must be APPROVED before keyframes; all must be APPROVED before animation. Prompts for MISSING and EXTEND rows are in `prompts/REFERENCE_PROMPTS.md`.

## P0: character sheets (block every crew shot)
| ID | Base | Needed | Shots | Status |
|---|---|---|---|---|
| RACHEL_MASTER | **No visual exists** (EP01 waveform only) | Full new sheet: front, 3/4, side, back, face close-up, 6 expressions, footwear panel | 08, 15–17, 23, 25 | **DIRECTOR SUPPLYING** |
| EVA_MASTER | EP02 `S07_user.png` portrait (`claude/upbeat-pascal-xxoh4x`) | Full-body extension, same face, hair and sunglasses | 09, 15–17, 25 | **DIRECTOR SUPPLYING** (must match the locked portrait) |
| SONNY_MASTER | EP03 `S03_user.png`, `S12B_user.png`, avatar `S09` (`claude/magical-franklin-jg6v12`) | Full-body, **face hidden in every in-person panel**; back, 3/4-back, side-hair-covered; footwear | 02?, 06, 10, 15, 18, 25 | **DIRECTOR SUPPLYING** (must match the locked portrait) |
| STAN_MASTER | EP04 `keyframes/final/S12.png` (`claude/lucid-ptolemy-gd6fhb`) | Full-body extension | 11, 15, 16, 19, 25 | **DIRECTOR SUPPLYING** (must match the locked portrait) |
| PENNY_MASTER | EP05 `keyframes/S09_penny_screen_features.png` (`claude/blissful-ramanujan-qzuufj`) | Full-body extension | 12, 15, 18, 25 | **DIRECTOR SUPPLYING** (must match the locked portrait) |
| WALTER_MASTER | EP06 `02-approved-storyboard/EP06_SH11A_R01.png` (`claude/nifty-heisenberg-hwe2th`) | Full-body extension | 13, 15, 19, 25 | **DIRECTOR SUPPLYING** (must match the locked portrait) |
| LINDA_MASTER | **Never produced** | Full new sheet | 14, 15, 20, 23, 25 | **IN PROGRESS** (director generating, 2026-11-29) |
| ALLISON_MASTER | **New 8th employee** (director, 2026-11-29) | Full sheet: front, 3/4, side, back, face, expressions, footwear | 15A, 16, 20, 21, 25 | **DIRECTOR SUPPLYING** |
| CREW_LINEUP | After the 8 sheets | All 9 (Noelle plus 8) in a row on a height chart | 15, 15A, 16, 25 | **MISSING** |

## P1: vehicles, environments, props
| ID | Needed | Shots | Status |
|---|---|---|---|
| 8 crew car sheets (Rachel, Eva, **Sonny**, Stan, Penny, Walter, Linda, **Allison**) | Front 3/4, side, rear 3/4, low open-driver-door view | 08–15A, 25, 27, 28 | **DIRECTOR SUPPLYING** (decided: everyone has their own car) |
| CONVOY_REF | 9 cars in a line, side-on, same scale | 25, 27, 28 | **MISSING** |
| OCEAN_DRIVE_CURB (9:16) | Empty kerb in front of the shop, 3-lane boulevard | 08–15 | **MISSING**; EP06 storefront plates may cover it |
| SHOP_01_EXTERIOR_BOOM (9:16) | Bigger, busier storefront | 03, 16 | **MISSING** (open since EP01) |
| WATERFRONT_ROAD (9:16) | Empty waterfront 3-lane boulevard at dusk | 27, 28 | **MISSING** (open since EP01) |
| Linda "Review assist" UI | Post-built screen | 20 | **MISSING** (post graphic) |
| Seven-keys phone UI | Post-built | 07 | **MISSING** (post graphic) |

## P2: approved, on other branches (resolve by merging or `git show`)
| ID | Branch:path | Use |
|---|---|---|
| BBY_TIGR plate artwork | `nifty-heisenberg`: `assets/plates/BBY_TIGR_florida_plate.png` (+ `reference/`) | 26, 27 |
| Storefront plates LUNA / PALMERA / SOL / AZUL | `nifty-heisenberg`: Higgsfield jobs in `episodes/06-walter-website/shot-tracker.md` | Kerb backgrounds |
| Eva dashboard | `upbeat-pascal`: `episodes/02-…/keyframes/user/S07_user.png` | 17 |
| Sonny drafts app | `magical-franklin`: `episodes/03-…/keyframes/user/S09_user_sonny_drafts.png` | 18 |
| Stan Pipeline | `lucid-ptolemy`: `episodes/04-…/keyframes/final/S12.png` | 19 |
| Penny cards | `blissful-ramanujan`: `episodes/05-…/keyframes/S10_end_cards.png`, `S09_penny_screen_features.png` | 18 |
| Walter site sequence | `nifty-heisenberg`: `episodes/06-…/04-generated-clips/` (SCREEN_LIVE) | 19 |
| Voices (Imogen, Caspian, Kevin, Tamsin, Barrett, plus owners) | Each branch's `reference-assets.json` / manifest | If employees speak |
| Post scripts (stabilise, plate fix, screen_live, notif_pop, lipsync_check, facecrop_paste, emblem_swap, parallax rig) | Various | Edit stage |

## P3: free derivations and uploads on this branch
| ID | Source | Status |
|---|---|---|
| INVITE_CARD_PROP | EP01 `keyframes/user/S11_user.png` crop | DERIVE |
| SHOP_01_INTERIOR | EP01 `keyframes/user/S03_user.png`, `S04_user.png`, `S06_user.png` | DERIVE |
| REAR_DOOR_FRAMING | EP01 `keyframes/user/S13_user.png` | DERIVE |
| PLATE_CLOSEUP | EP01 `keyframes/user/S14A_plate_crop.png` | DERIVE |
| RACHEL_UI | EP01 `keyframes/user/S08_user.png` (phone screen) | DERIVE |
| NOELLE_MASTER_3Q, NOELLE_MASTER_SIDE, NOELLE_EXPR_LAUGH, SHOP_OWNER_01_TURNAROUND, CAR_MASTER_REAR, CAR_MASTER_INTERIOR | `references/` | UPLOAD (free) |

## Audio
| Item | Status |
|---|---|
| Owner lines (Marcus), Noelle lines (Sloane) | MISSING: after the dialogue is approved |
| L6a "I know a crew." | MISSING: PROVISIONAL wording |
| L6b invite, "I'll show you." | Reuse the evergreen L6b; "I'll show you." from EP05 L15 or EP01 |
| Rachel optional line | Reuse EP01 `audio/voices/ep01/L4_rachel.mp3` |
| Linda voice | MISSING: 3 candidates, only if she speaks |
| Allison voice | MISSING: 3 candidates, only if she speaks |
| 60s music track | MISSING |

## Not found anywhere
- **EP07 Linda**: no branch, keyframes or voice; design in progress with the director.
- Higgsfield Elements library: no series characters saved.
- EP08 16:9 keyframes (deferred until requested).
