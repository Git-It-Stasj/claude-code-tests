# EP08 "MAGNIFICENT SEVEN": Production Plan

**Status: PLAN ONLY. Waiting for the director to authorize it.** Updated 2026-11-29 with the director's decisions (§2a). No images, video, audio or paid jobs have been generated.
Every vehicle assignment, colour, footwear choice, dialogue line and title treatment is **PROVISIONAL** until the director approves it.
Animation does not start until every P0/P1 reference in `MISSING_REFERENCES.md` is APPROVED.

| File | Purpose |
|---|---|
| `PLAN.md` | Audit, concept, timeline, reuse, gates, estimate |
| `BIBLE_PROVISIONAL.md` | Established looks of the seven (locks from EP02–06) plus proposed full-body, footwear, colour and vehicle extensions |
| `CHECKLIST.md` | Production checklist, shot by shot (28 shots) |
| `MISSING_REFERENCES.md` | References that don't exist yet, by priority |
| `prompts/SHOT_PROMPTS.md` | Keyframe prompts for all 28 shots (start and end frames where needed) |
| `prompts/REFERENCE_PROMPTS.md` | Prompts for the missing character, vehicle and plate references |

---

## 1. Audit (2026-11-29)

### 1a. Where the previous episodes are
EP02–06 **were pushed**, but each to **its own session branch**. None was merged into `claude/unlocking-gtai` (this branch, which has only EP01) or into `main` (which has no Unlocking AI files at all).

| Ep | Employee | Branch | Latest commit | Latest export |
|---|---|---|---|---|
| 01 | Rachel | `claude/unlocking-gtai` | 2026-11-24 | `EP01_rachel_9x16_v8_nologos.mp4`, `EP01_rachel_16x9_v3_nologos.mp4` |
| 02 | Eva | `claude/upbeat-pascal-xxoh4x` (also inside `claude/magical-franklin-jg6v12`) | 2026-11-23 | `EP02_eva_9x16_v4.mp4` (v4 is only on upbeat-pascal) |
| 03 | Sonny | `claude/magical-franklin-jg6v12` | 2026-11-23 | `EP03_sonny_9x16_v5.mp4` |
| 04 | Stan | `claude/lucid-ptolemy-gd6fhb` | 2026-11-23 | `EP04_stan_9x16_v3.mp4` |
| 05 | Penny | `claude/blissful-ramanujan-qzuufj` | 2026-11-26 | `EP05_penny_9x16_v22-short.mp4` / `v16-long` |
| 06 | Walter | `claude/nifty-heisenberg-hwe2th` | 2026-11-28 | `exports/ep06/EP06_walter_website_v8.mp4` |
| 07 | Linda | **not found on any branch** | — | — |

So "the previous seven episodes" are **six produced episodes**. EP07 (Linda) was never made: no keyframes, voice or design exist.

**Recommendation (needs your OK):** merge the five episode branches into `claude/unlocking-gtai` so EP08 can point at their assets by path. It is non-destructive: the episodes live in separate folders, and the shared files (`CLAUDE.md`, `reference-assets.json`, `MASTER_PROMPT_v3.md`, `scripts/`) need a hand-merge, which I'd do and show you. Until then, EP08 references them by `branch:path`.

### 1b. Approved assets available for reuse
| Asset | Where | Reuse in EP08 |
|---|---|---|
| NOELLE_01 sheet plus 8 crops, MIAMI_YELLOW_CAR_01 sheet plus 6 crops, SHOP_OWNER_01 sheet set | `references/` (all branches) | Every Noelle, car and client shot |
| **Employee looks:** Eva portrait (EP02 S07), Sonny in person (EP03 S03/S12B, avatar S09), Stan portrait (EP04 S12), Penny portrait (EP05 S09), Walter portrait (EP06 SH11A) | Episode branches | Identity locks for the full-body sheets (see BIBLE §1) |
| **Approved demo screens:** Rachel waveform (EP01 S08), Eva dashboard (EP02 S07), Sonny drafts app (EP03 S09), Stan Pipeline (EP04 S12), Penny phone (EP05 S09/S10), Walter live site (EP06 screen sequence) | Episode branches | Montage shots 17–20, composited in post (no generation). Caveat: some show other clients' names ("Val Cruz", "Delgado"); either re-skin those to Owner 01's shop or frame the montage as a "greatest hits" callback |
| **BBY TIGR plate artwork** (user's design) | EP06 `assets/plates/BBY_TIGR_florida_plate.png` | Every plate shot, composited in post (generated plates come out garbled) |
| Invented storefront plates (LUNA BOUTIQUE, CAFE PALMERA, GALERIA SOL, AZUL INTERIORS), approved for EP06 | EP06 (Higgsfield jobs in the shot tracker) | Ocean Drive kerb backgrounds for the roll call |
| Voices: Sloane, Marcus, Emily, Imogen, Caspian, Kevin, Tamsin, Barrett, plus owners Gia, Ines, Sterling, Zoe, Gideon | Registries and manifests on the branches | All seven employees except Linda already have approved voices |
| Evergreen event pack, L6b and L6b_ep05 invite VO | `events/`, `audio/voices/events/evergreen/` | Invite slot |
| EP01 clips S01 (drive-in) and S10 (sunglasses, VO) | This branch | Shots 02 and 22 (reuse candidates) |
| Tooling: overlays, assembler, delogo, `emblem_swap`, `ep06_s01_drive` parallax rig, `ep06_sh16a_stabilize`/`fix` (pull-away stabilisation and plate), `ep06_screen_live`, `ep02 notif_pop`/`eva_ui_anim`, `ep03 lipsync_check`/`screen_comp`, `ep06_facecrop_paste` | Spread across branches | No rebuilds |

### 1c. Gaps and conflicts
1. **Rachel and Linda had no visual design in any episode.** The director is supplying images of everyone (Linda in progress, 2026-11-29). Linda and Allison need voice casting if they speak.
2. **Five employees exist only as head-and-shoulders screen portraits.** A roll call puts them in person, full-body, for the first time: a series-level call (BIBLE §1, Option A vs B).
3. **Sonny's face stays hidden in person** (director, EP03). EP08 keeps that unless you choose a finale reveal.
4. **No employee footwear or vehicles exist.** All are new and provisional.
5. **Rules learned after EP01 change my first draft:** the ending flows continuously into the drive-off, with no static plate cutaway (EP02); departure is street-level on the plate, then a crane to overhead (EP04); pull-aways are stabilised in post (EP06); 3-lane boulevard, car about one lane wide (EP04); demos show visible state changes built in post (EP02); Noelle's look-back held ≥1.2s (EP04); **Noelle holds her sunglasses without lowering them** (EP05). That last rule conflicts with reusing EP01 S10, which shows the lowering, so shot 22 needs your call.
6. **Logos:** the car sheet still reads "FERRARI_01" and shows prancing-horse badges. Every prompt suppresses badges; `emblem_swap.py` is the fallback.
7. **Policy:** resolved. **The director supplies all images** (references and keyframes); the prompts in `prompts/` are briefs for that work.
8. **Runtime:** about 60s (EP04 shipped at 43s, EP05 at 57s). A 32s cut-down is in §3.
9. **Title:** "The Magnificent Seven" is a film title. The phrase is usable, but the treatment stays original to the series (neon Miami, Bangers/Anton), with no Western-poster pastiche. PROVISIONAL.

---

## 2. Concept (PROVISIONAL except §2a)
Six months after Rachel saved his phones, SHOP_OWNER_01's business has boomed, and now *everything* is overflowing. He calls Noelle: *"You don't need one AI employee. You need seven."* The crew roll up **one by one, each in their own car**, and walk in under the MAGNIFICENT SEVEN title. **Then an eighth car pulls up: ALLISON**, the eighth employee. The gag is that the title is already out of date. The eight take over the shop in a montage, and a nine-car convoy rolls out along the waterfront.

### 2a. Director's decisions (2026-11-29)
| Decision | Effect on the plan |
|---|---|
| The director supplies images of everybody | No image generation by me. Prompts are briefs. Linda's design is being generated by the director in parallel |
| Everyone arrives in their own car | Sonny gets his own car (no longer rides with Noelle): 8 crew cars plus Noelle's = a 9-car convoy |
| ALLISON arrives as the 8th employee, after the title | New shot **15A** (start + end frames); the montage, the owner's line, the lineup and the convoy all include her |

## 3. Timeline (PROVISIONAL, about 62.5s, 9:16 first; 16:9 deferred until requested)

| # | t (s) | Shot | Frames | Dialogue (PROVISIONAL) | Notes |
|---|---|---|---|---|---|
| 01 | 0.0–2.0 | Title plate, skyline | Start | — | Title in post |
| 02 | 2.0–4.0 | Noelle drives in | **Reuse EP01 S01** | — | — |
| 03 | 4.0–5.8 | Booming shop exterior | Start | — | Storefront plate |
| 04 | 5.8–8.0 | Owner buried | Start + end | — | Stress cards pop in post (EP02 rule) |
| 05 | 8.0–10.6 | Owner on the phone | Start (MiniMax start = end) | OWNER (lip sync): "Noelle, it's not just the phones anymore. It's everything." | Stays stressed |
| 06 | 10.6–13.0 | Noelle in her car on the phone (alone) | Start | NOELLE (lip sync): "Then you don't need one. You need seven." | — |
| 07 | 13.0–14.2 | Insert: seven gold-key icons light up | Start | — | UI in post |
| 08 | 14.2–15.8 | Roll call: RACHEL | Start + end | — | Name label in post |
| 09 | 15.8–17.4 | Roll call: EVA | Start + end | — | — |
| 10 | 17.4–19.0 | Roll call: SONNY, from his own car | Start + end | — | Face hidden unless you choose a reveal |
| 11 | 19.0–20.6 | Roll call: STAN | Start + end | — | — |
| 12 | 20.6–22.2 | Roll call: PENNY | Start + end | — | — |
| 13 | 22.2–23.8 | Roll call: WALTER | Start + end | — | — |
| 14 | 23.8–25.4 | Roll call: LINDA | Start + end | — | — |
| 15 | 25.4–28.0 | Hero walk: Noelle plus the seven | Start | — | **"MAGNIFICENT SEVEN" title card** in post (PROVISIONAL) |
| **15A** | **28.0–30.0** | **ALLISON's car screeches up late; she steps out. The title card glitches to "…EIGHT"?** | **Start + end** | (optional) ALLISON: one line, TBD | Comedy beat; music hit or record-scratch; title gag PROVISIONAL |
| 16 | 30.0–31.8 | Owner at the door; the crew pours in, Allison last | Start | — | Door chime ×9 gag |
| 17 | 31.8–34.2 | Montage A: Rachel and Eva | Start | (optional) RACHEL: "Thanks for calling! How can I help?" (EP01 L4 reused) | EP01/EP02 screens in post |
| 18 | 34.2–36.6 | Montage B: Sonny and Penny | Start | — | EP03/EP05 screens in post |
| 19 | 36.6–39.0 | Montage C: Stan and Walter | Start | — | EP04/EP06 screens in post |
| 20 | 39.0–41.2 | Montage D: Linda and Allison | Start | — | New UIs; Linda = "review assist", not legal advice; Allison's demo depends on her role |
| 21 | 41.2–44.4 | Owner amazed | Start + end | OWNER (lip sync): "Wait... all EIGHT work for me?" | Pays off the Allison gag |
| 22 | 44.4–45.8 | Noelle sunglasses | **Reuse EP01 S10** *or* a new "holds glasses" frame | NOELLE (VO, L6a ≤1.2s): "I know a crew." | EP05 rule conflict; your call |
| 23 | 45.8–49.5 | Invite card | Start | NOELLE (VO, L6b ≤3.7s): event pack | One card |
| 24 | 49.5–51.5 | Exit: crew files out, Noelle's look-back, owner with the card | Start (MiniMax single take) | NOELLE (VO): "I'll show you." | Look-back held ≥1.2s |
| 25 | 51.5–55.0 | Rear wide: everyone gets into their own car | Start (MiniMax long take) | — | Roofline check on every hardtop |
| 26 | 55.0–56.0 | Plate bridge | Start = plate close-up, End = S27 first frame (MiniMax, about 2×) | — | EP02 12M pattern; plate asset; end card starts |
| 27 | 56.0–59.5 | Nine-car convoy pulls out, crane to overhead | Start | — | Stabilise in post; 3-lane boulevard |
| 28 | 59.5–62.5 | Convoy into the distance | Last frame of 27 | — | Car sound only after the music |

**29 shots total** (28 plus the 15A insert). To stay at exactly 28, I'd merge shot 07 (key icons) into the end of 06 as a post-built phone insert.
**Lip sync:** 05, 06 and 21 (plus Allison, if she gets an on-camera line). From 22 on, everything is VO.
**32s cut-down:** drop 03, 07, 16, 20 and 28; roll calls and 15A become 1.0s single frames, landing at about 34s.

## 4. Vehicles (decided: everyone has their own car)
8 crew cars (Rachel, Eva, **Sonny**, Stan, Penny, Walter, Linda, **Allison**) plus Noelle's MIAMI_YELLOW_CAR_01 = **9 cars**. The models and colours in BIBLE §2 stay PROVISIONAL until your vehicle images arrive; your images replace them.
**Risk:** a 9-car convoy (S25, S27) is the hardest shot to hold. Fallback: frame the yellow car plus 2–3 crew cars, with tail-light glows for the rest, or comp it in post from per-car plates.

## 5. Approval gates
1. **Gate 0, housekeeping:** merge the episode branches (or not). *Open.*
2. **Gate 1, concept:** ~~in person~~ ✔, ~~own cars~~ ✔, ~~Allison~~ ✔ (details open); runtime, title wording and gag, dialogue, client, Sonny's face, shot 22. *Partly open.*
3. **Gate 2, designs:** your character images (8 crew; Linda in progress), vehicle images (8), lineup.
4. **Gate 3, environments and props.**
5. **Gate 4, keyframes:** all shots in `keyframes/user/9x16/`, then the mapping table and continuity/logo pre-flight.
6. **Gate 5, audio:** lines, timing, ~62s music track.
7. **Gate 6, spend:** authorization in your own words naming the scope. **Only then does animation start.**

## 6. Rough credit estimate (images supplied by the director; re-quoted at Gate 6)
| Item | Credits |
|---|---|
| Animation: grok ≈ 30s (~135), MiniMax 14 shots (~185), 2 long takes (~40) | ~360 |
| Lip sync, about 8–10s | ~32 |
| Voices (≈5–6 lines) and a ~62s music track | ~10 |
| **First pass** | **~400** |
| +40% for 1–2 revision rounds (EP04 lesson) | **~560 total** |
| Credit balance: not checked in this session; checked before Gate 6 | — |
