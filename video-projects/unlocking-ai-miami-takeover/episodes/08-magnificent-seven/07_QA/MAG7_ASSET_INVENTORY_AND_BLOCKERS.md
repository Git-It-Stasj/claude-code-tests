# MAG7: Asset Inventory and Production Blockers (pre-GATE 01)

**Status: audit complete. Nothing has been generated. Production is blocked at GATE 01 (references).**
Spec: `00_ADMIN/MAG7_DIRECTIVE_v1.0.md`. Audited 2026-11-29.

---

## A. Tools and integrations (verified live, not assumed)
| Need | Available | Verified how | Notes |
|---|---|---|---|
| Image-to-video with start/end frames and reference images | **Higgsfield: Seedance 2.5** (default; start_image, end_image, up to 30 image refs, 4–30s, up to 1080p/4K), **Seedance 2.0**, MiniMax H3 / H3 Max, Grok 1.5, Cinema Studio 3.0/4.0, FLUX 3 Video, Kling (used on EP05) | `models_explore`, 2026-11-29 | The directive's named service (Seedance) is available. No other endpoints are used |
| Credits | **2,775.45** (Ultra plan) | `balance` | Enough for a full first pass plus revisions (estimate in §F) |
| Lip sync | `sync_so` (Sync Lipsync 3) | Series history | For "Room for one more?" / "Always." |
| Voices | ElevenLabs v4 **via Higgsfield** (Sloane = Noelle, approved) | Series history | The direct ElevenLabs connector needs sign-in in claude.ai settings. Not required, because the Higgsfield route works |
| Music and SFX | ElevenLabs Music v2.5 via Higgsfield (original, generated to length); Higgsfield SFX search/generation | Series history | See blocker B10 on engine authenticity |
| 24→30 fps conform | Topaz frame interpolation, Bytedance upscaler (fps 24–60) on Higgsfield; ffmpeg locally | `models_explore` | See blocker B8 |
| Editing, compositing, titles, export | Local ffmpeg + PIL; series scripts (overlays, assembler, delogo, emblem swap, parallax rig, stabiliser, plate compositor, face-crop lip sync) | Repo and branches | Some scripts live only on the EP02–06 branches (B1) |

## B. Asset inventory vs. the directive

### Characters (directive §5)
| # | Character | In the repo | Status for MAG7 |
|---|---|---|---|
| 1 | **Noelle** | `references/noelle/` master sheet plus 8 crops (approved), all branches | ✅ **Available.** See B6: the directive says "compact dark curls"; the master sheet shows voluminous curls |
| 2 | Rachel | **No visual in any episode** (EP01 shows only a phone waveform) | ❌ **Missing: you are supplying it** |
| 3 | Eva | Head-and-shoulders portrait on the EP02 laptop (`claude/upbeat-pascal-xxoh4x`) | ⚠️ Face lock only. **Full body, white heel and lower garment missing: you are supplying them** |
| 4 | Sonny | In person in EP03 (red suit, long black hair, **face always hidden**) (`claude/magical-franklin-jg6v12`) | ⚠️ Lower body (red trousers) partly visible in EP03 S03/S12B. **Black loafer and full sheet missing.** See B5 on his face in shots 20–28 |
| 5 | Stan | Portrait on the EP04 laptop (`claude/lucid-ptolemy-gd6fhb`) | ⚠️ Face lock only. **Full body and footwear missing** |
| 6 | Penny | Portrait on the EP05 phone (`claude/blissful-ramanujan-qzuufj`) | ⚠️ Face lock only. **Full body and footwear missing** |
| 7 | Walter | Portrait on the EP06 monitor (`claude/nifty-heisenberg-hwe2th`) | ⚠️ Face lock only. **Full body and footwear missing** |
| 8 | Linda | **No episode exists on any branch** | ❌ **Missing: you are generating it now** |
| 9 | Allison | Not in the repo | ❌ **Missing: "separately approved character sheet" needed** |

### Vehicles (directive §6)
| Owner | Vehicle | In the repo | Door mechanism to animate (shots 13–19, 25) |
|---|---|---|---|
| Noelle | Yellow Testarossa-inspired hardtop, FERRARI_01, BBY TIGR | ✅ `references/vehicle/` (6 views + sheet) plus the **approved plate artwork** `assets/plates/BBY_TIGR_florida_plate.png` (EP06 branch) | Conventional front-hinged |
| Rachel | Obsidian-black Lamborghini Huracán EVO | ❌ | Conventional front-hinged (the Huracán has no scissor doors) |
| Eva | Pearl-white Rolls-Royce Wraith | ❌ | **Rear-hinged coach door**: it opens from the front edge, so the foot emerges with the door *behind* it. The start frame must show this |
| Sonny | Metallic-scarlet McLaren 720S | ❌ | **Dihedral door, swinging up and forward**, with a wide, high sill. The foot steps *over* the sill |
| Stan | Midnight-blue Bugatti Chiron | ❌ | Conventional front-hinged |
| Penny | Emerald Lotus Emira | ❌ | Conventional front-hinged, low sill |
| Walter | Metallic-silver Porsche 911 GT3 RS | ❌ | Conventional front-hinged |
| Linda | Deep-aubergine Aston Martin DBS Superleggera | ❌ | **Swan-wing door**: it opens outward and rises slightly |
| Allison | Deep ruby-red Ferrari 812 Superfast | ❌ | Conventional front-hinged |

All cars are left-hand drive and travel right to left, so **the driver side faces camera** in every arrival and footwear shot. That matches the directive's framing. Each car needs: a side profile with its **exact wheel design**, a front three-quarter, a driver door open (start frame for the footwear shot), and its paint swatch.

### Environment, camera masters, team formations
| Required | Status |
|---|---|
| **Miami waterfront pier** environment (ocean and sun screen-left, entrance screen-right, concrete barrier, skyline, palms) | ❌ **Missing.** No pier exists in any episode; earlier episodes used Ocean Drive and the waterfront boulevard. Views needed: aerial (S01), road level for tracking (S02, S23), stop position (S03–05), ensemble background (S20–22, S28) |
| CAMERA_MASTER_WHEEL: empty pier pavement at the fixed wheel-shot camera, with the stop mark | ❌ Missing (GATE 02) |
| CAMERA_MASTER_FOOTWEAR: fixed low camera at the driver sill | ❌ Missing (GATE 02) |
| TEAM_01: the seven standing by the ocean (S20) | ❌ Missing |
| TEAM_01B: Noelle ahead of the seven, all looking screen-left (S21) | ❌ Missing (not named in the directive, but S21/S22 need it) |
| TEAM_01B_TURNED: same, all heads turned screen-right (S22 end) | ❌ Missing |
| **TEAM_02**: the final nine (S28), referenced as "approved" | ❌ **Not found in the repo or on any branch.** Please send it |

## C. Production blockers and decisions (in priority order)

| # | Blocker / decision | Why it matters | My recommendation |
|---|---|---|---|
| **B1** | **Episode assets are split across 6 branches**; nothing is merged | MAG7 needs the EP02–06 likenesses, plate artwork and scripts by path | Approve merging the 5 episode branches into `claude/unlocking-gtai` (non-destructive; I hand-merge the shared files and show you) |
| **B2** | **Missing references:** 8 character sheets (all but Noelle), 8 vehicles, pier environment, 2 camera masters, 3–4 team formations | GATE 01 cannot pass | You supply them (as you said). Put each in its `01_REFERENCES/…` folder, or attach them in chat and I'll file them. Required views are listed in `03_ANIMATION_PROMPTS/MAG7_PROMPT_MANIFEST.md` §R |
| **B3** | **Real car makes and logos.** The directive names eight real production cars. Your standing rule (EP01 v8 onward) is **no visible third-party logos**, and every episode painted Ferrari badges out | Image models often add badges and wordmarks. Recognisable branded cars in a commercial ad also carry trademark and trade-dress risk (implied endorsement) | Your call, ideally with brand/legal sign-off. Default I'll apply unless told otherwise: **recognisable silhouettes, no badges, emblems, wordmarks or model scripts, no plates except BBY TIGR**, with `emblem_swap.py` / `delogo_track.py` as the post fallback |
| B4 | **Allison**: no sheet; no voice for "Room for one more?" | S23–28 are blocked | Send her sheet. If the line stays, I'll prepare 3 voice samples (about 1 credit) |
| B5 | **Sonny's face.** The director's EP03 rule: his face is never visible in person. Shots 20, 21, 22 and 28 require all characters "individually recognizable" | Direct conflict | Either (a) reveal his face here as a deliberate finale moment (matching his EP03 app avatar), or (b) keep it hidden, recognisable by red suit and hair, with a three-quarter-back pose in the formations |
| B6 | **Noelle's hair**: the directive says "compact dark curls"; the approved master sheet shows voluminous curls (EP03 drew them compact) | Identity lock | The master sheet wins unless you say otherwise |
| B7 | **Shot 27 sunglasses vs lip sync.** The EP05 rule says Noelle *holds* her glasses, because models slide them over her mouth and break lip sync. S27 asks her to lower them *and* say "Always." | QA risk | Lower the glasses first (0–1.0s), then say "Always." with the glasses held still (1.0–2.0s); lip sync only that second half |
| B8 | **30 fps.** The series ran at 24 fps, and generated clips come out at 24 fps | Duplicating frames from 24→30 makes spinning wheels and pans judder | Edit on a 30 fps timeline. Render post-built shots natively at 30. Conform generated clips with Topaz motion interpolation (`apo-8`), judged per shot. Re-quoted at the spend gate |
| B9 | **No call to action.** Every episode ended on the evergreen end card and registration link. The directive ends on the title | Marketing | Confirm: title only, or add the evergreen end card after "MAKE THAT EIGHT." (a separate version) |
| B10 | **Engine authenticity.** Generated engine SFX can suggest a V12, V10 or flat-six, but they are not recordings of these cars | §9 says "broadly correspond", which generated audio can meet | Generated, character-matched engines (cue sheet in `05_AUDIO/`). Licensed real recordings only if you supply them |
| B11 | **Wheel montage precision** (identical stop position, beat sync, hard match cuts) | Generative video won't land 7 cars on the same pixel at the same frame | **Build shots 06–12 and 24 in post** from each car's approved end frame: cut out, translate right to left with an ease-out timed to the beat, wheel rotation = distance ÷ wheel radius, a 2–3px suspension settle, contact shadow. Identical stop guaranteed, 0 credits. Seedance start/end frames as the fallback |
| B12 | **Ensemble identity drift** (S20–22, S28) | Highest-risk shots | Build S20 and S28 as **2.5D parallax from layered approved stills** (faces never regenerated). S21 is a post push-in. **S22 head turns**: per-character face crops animated individually (start/end), then composited with staggered offsets. Full-frame Seedance only as a fallback |
| B13 | **16:9** | Needs native landscape assets | Deferred until you supply landscape frames |

## D. Gate status
| Gate | Status | Blocked by |
|---|---|---|
| GATE 01 references | ⛔ Blocked | B1–B6, B13 (16:9 only) |
| GATE 02 wheel and footwear masters | ⛔ | GATE 01 |
| GATE 03 storyboard frames | ⛔ | GATE 02 |
| GATE 04 clips | ⛔ | GATE 03 + spend authorization in your own words |
| GATE 05 rough cut and sound | ⛔ | GATE 04, B7–B10 |
| GATE 06 titles and export | ⛔ | GATE 05, B9 |

## E. What's ready now
- Folder structure per directive §11; the directive saved verbatim.
- `03_ANIMATION_PROMPTS/MAG7_PROMPT_MANIFEST.md`: all 28 shots with frame files needed, references, start/end image briefs, motion prompts, method, model and QA focus. Plus §R, the reference-sheet requirements.
- `07_QA/MAG7_PRODUCTION_CHECKLIST.md`: per-shot gate tracker.
- `05_AUDIO/MAG7_AUDIO_CUE_SHEET_DRAFT.md`: timing, music, engine characters, footfalls, horn, dialogue.

## F. Rough credit view (re-quoted with `estimate_video_cost` at the spend gate)
About 75–90 generated seconds (Seedance/MiniMax start-end shots S01–05, S13–19, S23, S25–27, plus subtle-motion passes and S22 face crops), lip sync of about 3s, voice samples, a 65s music track, SFX and the 30 fps conform. Expect a few hundred credits for the first pass, plus about 40% for revisions (EP04 lesson). Well within the 2,775 balance. Shots 06–12, 20, 21, 24 and 28 are built in post at 0 credits.
