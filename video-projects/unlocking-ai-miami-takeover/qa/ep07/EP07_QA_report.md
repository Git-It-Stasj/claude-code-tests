# EP07 — Linda: The Contract Situation — QA report

Final: `exports/vertical/EP07_linda/` (1080×1920, 30 fps, 45.54 s, -13.9 LUFS integrated)
- `Unlocking_AI_EP07_Linda_Master_9x16.mp4`: title, Linda name label + "Dramatization", captions, register line under the departing car
- `Unlocking_AI_EP07_Linda_Clean_9x16.mp4`: no burned-in text
- `Unlocking_AI_EP07_Linda_Dialogue.wav`, `Unlocking_AI_EP07_Linda_Music_SFX.wav`: stems
- Edit: `episodes/07-linda-legal/timeline.json` → `scripts/assemble_ep07.py`

Spend: 286.42 credits against a 295 approval (balance 2,775.45 → 2,489.03).

## Shot-by-shot (5-frame strips in `qa/ep07/`)
| # | Source | Model | Result |
|---|---|---|---|
| 01 | S01 (badges painted out) | MiniMax H3 10s | Pass. Car stays parked, brake lights flare, reflections move. Doesn't roll in; the approach is carried by engine sound |
| 02 | S04 overwhelmed | Grok 3s | Fixed in post: Grok ticked the checklist boxes, so the frame-0 checklist is tracked back over it (`scripts/patch_track.py`) |
| 03 | S05 OTS walk-in | Grok 3s | Pass |
| 04 | S06 hand up | Grok 3s | Pass. "Welcome to the party." (Grok mouth, no lip sync) |
| 05 | S07 leans on desk | Grok 3s | Pass. "That's a lot of fine print." (Grok mouth) |
| 06 | S08 pointing | Grok 3s + sync_so | Pass. "Let me guess… you know a guy?" MORE FINE PRINT stays upside-down as approved |
| 07 | S09 sunglasses | Grok 3s + sync_so | Take 1 rejected (glasses came off; kept as `S07_take1_glasses_off.mp4`). Take 2 pass: glasses stay on the nose |
| 08 | last frame of 07 | Grok 2s | Pass. Turns to Santiago and pushes the glasses back up, matching the two-shot after it |
| 09 | S11 client agreement | Grok 2s | Pass |
| 10 | S12 meet Linda | Grok 2s | Pass, monitor stable |
| 12 | S13A close-up | post | Push-in + sequential highlights; text untouched |
| 13 | S13B close-up | post | Push-in + sequential highlights; text untouched |
| 14 | S12B chin-on-hand | Grok 2s | Pass |
| 15 | S15 legal reminder | Grok 5s + sync_so | Pass. Speaker point set on Noelle; monitor text stable; line not shortened |
| 16 | S16 payoff | Grok 3s | Pass. "Less fine print, more party." (Grok mouth). Pocket square gold in source frame |
| 17 | S17 invitation | Grok 3s | Pass. One card; Santiago takes it. Evergreen L6b VO |
| 18 | S18 holds card | Grok 2s | Pass |
| 19 | S19 walkaway | Grok 3s | Pass. Card stays with Santiago, Ferrari parked outside |
| 20 | S20 departure | MiniMax H3 10s | Pass. No badges, BBY TIGR intact, recedes to sunset. Camera drifts forward a little instead of staying locked |

Shot 11 (S12B two-shot) was folded into shot 14, which uses the same frame.

## Notes
- Runtime is 45.5 s against a ~38 s target. The extra length comes from dialogue: 8 lines plus the invite VO.
- Lip sync covers 06, 07 and 15. Lines 04, 05, 08 and 16 use Grok's own mouth movement so the run stayed under the cap. Adding sync_so to all four would cost about 33 credits.
- Music: new 46 s bed (`audio/music/ep07_linda_bed.mp3`), starts at 2.5 s and fades out over the walkaway and departure.
- SFX: Epidemic Sound via Higgsfield (`audio/sfx/ep07/`). The licence covers this video only, so other episodes need their own downloads.
- No ensemble, Magnificent Seven or poster footage. No Linda-as-attorney claims; the attorney line is intact.

## v2 (2026-11-29), 129.35 credits against a 130 approval
- S01: MiniMax chase-cam from the user's waterfront frame (badges painted out, plate fixed) to the parked VEGA LIVE frame, played at 1.65x
- Talking shots S04, S05, S07, S16, S17: Wan 2.7 audio-driven base clip, then sync_so on top. Wan alone kept one open mouth shape (user: "off"); sync_so adds distinct visemes. Grok audio_references failed 3 times (refunded)
- S09 two-shot: Noelle says "But let's start with Linda" (sync_so, speaker point on Noelle); Santiago's mouth stays closed. S08 retired
- Shot 14 deleted
- Linda (voice Soraya): L1 over Meet Linda, L2 over the Contract Analysis review (`scripts/linda_review.py`: highlights wipe in band by band, checks pop with pings, Items for Review pulses), L3 over Plain-English
- Music: new 52s bed (`audio/music/ep07_linda_bed_v2.mp3`), starts at 0, full to the end
- End card: series Unlocking AI Challenge card over the departure, no promo line
- Runtime 52.04 s, -13.7 LUFS

## v2.1 (2026-11-29), no credits
- S01: removed the stretch where the Ferrari crossed the cafe sidewalk (source 3.0-4.5 s). The chase cuts to the arrival with a 0.2 s dissolve (`clips/v/S01_cut.mp4`)
- Plain-English close-up: new `scripts/linda_plain.py`. Each card brightens in turn with a ping (no outline box), then settles; Contract Analysis review unchanged
- Departure shot trimmed to 5.6 s, so the runtime stays 52.04 s

## v2.2 (2026-11-29)
- S01 re-rendered as one continuous MiniMax take from `keyframes/user/S00_chase_start_noCafe.png` (cafe removed in a one-time, user-approved image edit) to the parked VEGA LIVE frame. In frames sampled every 0.25 s through the curve, the car stays on the asphalt with the sidewalk behind the curb. The dissolve version is retired (`clips/v/S01_v2_cafe.mp4`, `S01_cut.mp4`)
- Spend for the frame edit and render: 34.75 credits (balance 2,359.68 → 2,324.93)
