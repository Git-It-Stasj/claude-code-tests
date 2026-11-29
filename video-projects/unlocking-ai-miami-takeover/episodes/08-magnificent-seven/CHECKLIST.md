# EP08 Production Checklist (shot by shot)

Tick in order. A shot can't move right past a ☐. Animation (the "Clip" column) is **locked** until Gates 1–6 in PLAN.md are signed off.
S = start frame, E = end frame. All entries are PROVISIONAL until Gate 1.

## Pre-production gates
- [ ] G0 Decide on merging EP02–06 branches into `claude/unlocking-gtai`
- [x] G1a In person; everyone in their own car; Allison is the 8th employee after the title (director, 2026-11-29)
- [ ] G1b Allison's role/gender/voice, runtime (≈62s / 32s), title wording and gag, dialogue, client, Sonny's face, shot 22
- [ ] G2 Designs (director supplying): 8 character sheets (Linda in progress, Allison new), CREW_LINEUP, 8 crew car sheets, colours, footwear
- [ ] G3 Environment plates and props; P3 derivations done; the 6 pending uploads done
- [ ] G4 All keyframes in `keyframes/user/9x16/`, mapping table confirmed, logo/continuity pre-flight passed
- [ ] G5 Voice lines recorded and timed, 60s music track, `audio_edit` built in `manifests/ep08-magnificent-seven.json`
- [ ] G6 Spend authorized in the director's own words naming the scope; balance checked

## Shot table
| # | Shot | Frames | Refs required | Gen plan | Lip sync | Notes | Refs OK | KF start OK | KF end OK | Logo/continuity pre-flight | Clip | QA strip PASS | Lip sync PASS | In cut |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Title plate | S | — | grok 2s | — | Title text (PROV) | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 02 | Drive-in | REUSE EP01 S01 | — | reuse | — | Confirm reuse; Sonny visible? | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 03 | Booming shop ext. | S | SHOP_01_EXTERIOR_BOOM | grok 2s | — |  | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 04 | Owner buried | S+E | Owner sheets, EP01 S03/S06 | MiniMax 5s | — | Stress cards in post | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 05 | The call | S | Owner sheets | MiniMax start=end | Owner | Lip sync L1 | ☐ | ☐ | — | ☐ | ☐ | ☐ | ☐ | ☐ |
| 06 | Noelle in her car | S | Noelle, CAR_INTERIOR | MiniMax start=end | Noelle | Lip sync L2 | ☐ | ☐ | — | ☐ | ☐ | ☐ | ☐ | ☐ |
| 07 | Seven keys insert | S | NOELLE_EXPR_PHONE | grok 1s / push-in | — | UI in post | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 08 | Roll call Rachel | S+E | RACHEL_MASTER, RACHEL_CAR, CURB | MiniMax 5s | — | Name label | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 09 | Roll call Eva | S+E | EVA_MASTER, EVA_CAR, CURB | MiniMax 5s | — | Name label | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 10 | Roll call Sonny | S+E | SONNY_MASTER, SONNY_CAR, CURB | MiniMax 5s | — | Own car; face hidden | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 11 | Roll call Stan | S+E | STAN_MASTER, STAN_CAR, CURB | MiniMax 5s | — | Name label | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 12 | Roll call Penny | S+E | PENNY_MASTER, PENNY_CAR, CURB | MiniMax 5s | — | Name label | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 13 | Roll call Walter | S+E | WALTER_MASTER, WALTER_CAR, CURB | MiniMax 5s | — | Name label | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 14 | Roll call Linda | S+E | LINDA_MASTER, LINDA_CAR, CURB | MiniMax 5s | — | Name label | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 15 | Hero walk (8) | S | CREW_LINEUP, all sheets | grok 3s | — | Title card (PROV); split-comp fallback | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 15A | Allison arrives (8th) | S+E | ALLISON_MASTER, ALLISON_CAR, CURB, S15 | MiniMax 5s | (opt.) | Title gag (PROV); name label | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 16 | Owner at door | S | Owner, CREW_LINEUP | grok 2s | — | Door chime gag | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 17 | Montage Rachel + Eva | S | RACHEL, EVA | grok 3s | (opt. Rachel) | EP01/EP02 screens in post | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 18 | Montage Sonny + Penny | S | SONNY, PENNY | grok 3s | — | EP03/EP05 screens in post | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 19 | Montage Stan + Walter | S | STAN, WALTER | grok 3s | — | EP04/EP06 screens in post | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 20 | Montage Linda + Allison | S | LINDA, ALLISON | grok 3s | — | Review-assist UI + Allison UI; claims check | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 21 | Owner amazed | S+E | Owner expressions | MiniMax 5s | Owner | Lip sync L3 | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ |
| 22 | Sunglasses | REUSE EP01 S10 / new | Noelle | reuse / MiniMax | — | VO L6a; EP05 rule conflict | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 23 | Invite card | S | Noelle 3Q, Owner, card crop | grok 4s | — | VO L6b; one card | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 24 | Exit + look-back | S | EP01 S12, EP04 S15A | MiniMax 5s | — | VO; look-back ≥1.2s | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 25 | Everyone gets in | S | EP01 S13, CONVOY_REF | MiniMax 10s | — | 9 cars; roofline check on every hardtop | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 26 | Plate bridge | S+E (derived) | Plate crop + S27 start | MiniMax 5s @2× | — | Plate asset in post; end card in | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | — | ☐ |
| 27 | 9-car convoy pull-out + crane | S | WATERFRONT_ROAD, CONVOY_REF | MiniMax 6s | — | Stabilise in post | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |
| 28 | Into the distance | derived (S27 last frame) | — | grok 3s | — | Car sound only after the music | ☐ | ☐ | — | ☐ | ☐ | ☐ | — | ☐ |

## Per-clip QA (MASTER_PROMPT §10 plus later lessons)
- [ ] ≥5 sampled frames per clip (start, 25/50/75%, end, plus contacts); strip reviewed
- [ ] Intent matches the beat; camera stable; order of events right
- [ ] Physics: roofline, door before body, feet planted, one card, one phone, exact car count, wheels turn, three-lane road
- [ ] Identity: Noelle, Owner and each crew member vs their sheet; **Sonny's face never visible**; sunglasses opaque
- [ ] Non-speaker mouths closed on VO and lip-sync shots
- [ ] Every visible character has an action
- [ ] No logos/badges (car hub, nose, steering wheel, laptops)
- [ ] Graphics never cover faces, the demo screens or anyone getting into a car; "Dramatization" on 17–20; Linda claims check
- [ ] ffprobe: duration, 1080×1920, 24 fps; loudness about −16 LUFS
