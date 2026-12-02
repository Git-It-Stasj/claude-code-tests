# MAG7 Audio Cue Sheet (DRAFT, pending GATE 05)

Original music only (ElevenLabs Music v2.5 via Higgsfield, generated to 65s): no GTA, Fast & Furious or *Magnificent Seven* themes. Stems kept separate: MUSIC / ENGINES / DOORS / FOOTSTEPS / AMBIENCE / DIALOGUE. Mix target about −16 LUFS, true peak −1.5 dBTP, stereo.

| Time | Section | Music | SFX | Dialogue |
|---|---|---|---|---|
| 00:00–00:12 | Act I | Atmospheric synth pads, a bass pulse fading in | Ocean waves, gulls (sparse), Ferrari flat-12 approach (S01–02), gentle brake and settle (S03), door open and close (S04), distant multi-engine rumble rising (S05) | — |
| 00:12–00:26 | Act II, wheels | Drum pattern at a tempo where **each car stop lands on a downbeat every 2.0s** (e.g. 120 BPM, one bar per car) | **Rev chain (director 2026-11-30):** each car's engine revs off-screen right the moment the car before it parks (1.65 s into each shot), then that car rolls in. Linda's rev is the S05 rev that turns Noelle; Walter revs as Linda parks (0:13.65), Penny as Walter parks (0:15.65), Stan 0:17.65, Sonny 0:19.65, Eva 0:21.65, Rachel 0:23.65. No rev after Rachel parks. **No tyre squeal** | — |
| 00:26–00:40 | Act III, footsteps | Percussion-led; **a distinct hit on each footfall** (about 1.25–1.5s into each shot) | Door mechanism per car (below), shoe-specific footfall: heel click, loafer, brogue… | — |
| 00:40–00:47.5 | Act IV, hero A | Full cinematic crescendo; **title hit** on "THE MAGNIFICENT SEVEN" | Wind and ocean bed | — |
| 00:47.5–00:50.5 | Drift | **Music cuts hard** under the first screech | Ferrari 812 V12 at high revs, **intentional tyre screech** (drift only), smoke hiss; ocean continues | — |
| 00:50.5–00:52.5 | Turn | Silence or a held low pad | Engine settles to idle, ticking | — |
| 00:52.5–00:57.5 | Allison | Playful restart (bass pickup) | Optional door + heel click (S24) | ALLISON: **"Did I miss it?"** (lip sync; voice TBD from 3 candidates) |
| 00:57.5–00:59 | Noelle reacts | Build | — | — (silent) |
| 00:59–01:05 | Hero B | Full resolution; **record-scratch or strike SFX on "SEVEN" crossed out**, then a decisive accent on "EIGHT" | Wind | — |

## Rev chain, TEMP sound (R01, 2026-11-30) — approved as final by the director 2026-12-02 (no replacement at GATE 05)
Stand-in revs from the Epidemic Sound library (via Higgsfield), similar engine types, **not these cars** (B10); for timing only, to be replaced by character-matched engines at GATE 05. Built by `scripts/mag7_rev_chain.py`; chain `05_AUDIO/ENGINES/MAG7_REV_CHAIN_S05-S12_TEMP_R01.wav`, single revs in `05_AUDIO/ENGINES/TEMP/`, preview `04_GENERATED_CLIPS/post_built/MAG7_S05-S12_POSTBUILT_REVS_PREVIEW_R01.mp4`.

| Car | Starts | Stand-in |
|---|---|---|
| Linda, Aston | 0:10.3 (S05) | BMW E38 V12 revving |
| Walter, GT3 RS | 0:13.65 | drag-race car, high-RPM revs |
| Penny, Lotus | 0:15.65 | Audi TT V6 revving |
| Stan, Bugatti | 0:17.65 | BMW M5 F10 twin-turbo V8 |
| Sonny, McLaren | 0:19.65 | rallycross supercar, backfire |
| Eva, Rolls | 0:21.65 | Porsche Macan S, smooth |
| Rachel, Lamborghini | 0:23.65 | Mazda RX-8 rotary, high-revving |

## Engine and door characters (generated to match broadly, not recordings, per blocker B10)
| Car | Engine character | Door sound |
|---|---|---|
| Yellow FERRARI_01 (Testarossa-inspired) | Flat-12, smooth, mechanical, 80s | Conventional latch |
| Lamborghini Huracán EVO | Naturally aspirated V10, high-pitched, sharp | Conventional |
| Rolls-Royce Wraith | Twin-turbo V12, near-silent waft | **Coach door**, soft-close hush |
| McLaren 720S | Twin-turbo V8, turbo whoosh, flat bark | **Dihedral** strut hiss as it rises |
| Bugatti Chiron | Quad-turbo W16, deep whoosh and spool | Heavy, solid latch |
| Lotus Emira | Supercharged V6, raspy, light | Light latch |
| Porsche 911 GT3 RS | Naturally aspirated flat-six, very high-revving, crisp | Light latch |
| Aston Martin DBS Superleggera | Twin-turbo V12, deep, refined growl | **Swan-wing** soft rise |
| Ferrari 812 Superfast | Naturally aspirated V12, screaming top end | Conventional latch |

## Dialogue (v1.1)
| Line | Speaker | Voice | Mode |
|---|---|---|---|
| "Did I miss it?" | Allison | TBD (3 candidates via `elevenlabs_v4`) | Lip sync (face crop, S25) |
