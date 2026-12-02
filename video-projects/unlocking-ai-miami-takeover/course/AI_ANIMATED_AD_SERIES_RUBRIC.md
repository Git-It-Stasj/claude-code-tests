# Rubric: Producing an AI-Animated Short-Form Ad Series

**Source:** 8 episodes of *Unlocking AI: Miami Takeover* (EP01–EP08), covering every revision round, director note and lesson logged in production. Each real case below is a mistake or fix that actually happened.

**What it assesses:** a student takes a short vertical ad (30–70 s, 9:16, optional 16:9) from a brief and a set of keyframes to a finished, shippable episode. The stack is image-to-video models, AI voice and music, lip sync, and post-production compositing and editing.

**How to use it:**
- 12 domains. Each has a weight, observable criteria (the "Proficient" standard), the real failure the criterion prevents, and four performance levels.
- **Auto-fail items** (Section B) override the score: the episode can't ship until they're fixed.
- **Process gates** (Section C) are checkpoints where the student must stop for approval.
- Benchmarks (Section D) give real numbers to grade against.

---

## A. Scoring scale (all domains)

| Level | Label | Meaning |
|---|---|---|
| 4 | Exemplary | Meets every criterion first time. Catches problems before the reviewer does. Reuses or extends existing tools instead of rebuilding. |
| 3 | Proficient | Meets every criterion. Problems are caught at the student's own QA, not by the reviewer. |
| 2 | Developing | Most criteria met. One or more problems reach the reviewer, but they're fixed correctly in one round. |
| 1 | Beginning | Criteria are missed. Problems reach the reviewer, need several rounds, or a fix breaks something already approved. |

**Score** = Σ (domain level ÷ 4 × domain weight). The weights total 100.

| # | Domain | Weight |
|---|---|---|
| 1 | Pre-production and keyframe QA | 10 |
| 2 | Character, voice and asset locks | 6 |
| 3 | Audio-first timing and music structure | 8 |
| 4 | Model selection and prompting | 12 |
| 5 | Generation economics and workflow | 8 |
| 6 | Clip QA: intent, physics, continuity, motion | 12 |
| 7 | Lip sync | 8 |
| 8 | Post-production compositing | 10 |
| 9 | Editing and continuity of the cut | 10 |
| 10 | Sound design and mix | 6 |
| 11 | Delivery, brand and marketing compliance | 5 |
| 12 | Revision handling and director collaboration | 5 |

---

## 1. Pre-production and keyframe QA (10)

**Proficient standard**
1. The story is broken into one-line beats ("she gets **into** the car and drives away"). Each shot maps to exactly one beat.
2. The keyframes are mapped to shots in a single table, and the director confirms the table before anything is generated.
3. A continuity pre-flight runs on every keyframe before animation:
   - hair, facial hair, glasses, watch and wardrobe on every recurring character;
   - scale against props (a character next to a car: seated, the head stays below the roofline; standing, about 1.3–1.5× the roof height at the same depth);
   - lane count and road layout in vehicle shots;
   - third-party logos.
4. Drift found in a source frame is reported and fixed in the image, not left for the animation to hide.
5. A low-resolution or off-style frame is redrawn from an approved sibling frame, not just upscaled.
6. Each keyframe's origin is recorded: supplied, painted in post, or model-edited with approval.

**Real failures this prevents**
- A seated character's head stood above the sports-car roof in an approved start frame. Trimming the clip didn't hide it, and after two review rounds the shot was cut.
- A shop owner's buzz cut and watch didn't match between frames. The director caught it after the clips were already paid for.
- An upscaled soft keyframe still animated soft and had to be redone.
- A road came back with 4 lanes and the car at 3× scale.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Pre-flight catches every issue before any generation; fixes are local pixel edits | All checks done and logged; mapping approved | Some checks skipped; one issue reaches review | No pre-flight; issues found only after paid clips |

---

## 2. Character, voice and asset locks (6)

**Proficient standard**
1. A single registry holds every locked asset: reference sheets, voice IDs and settings, the plate design, music, and the media IDs for each keyframe.
2. Voices are fixed per character and never reused for a different character. Each new character gets about 3 candidate voices for the director to pick from.
3. Wardrobe and signature details are written as locks and restated in every prompt. Examples: always a black pencil skirt; sunglasses held, never lowered; a recurring licence plate.
4. Locked assets are never overwritten. A new version gets a new filename, and retired takes stay listed.
5. Jobs are submitted by looking up the keyframe's filename, then its media ID; never by shot number.

**Real failures this prevents**
- Going by shot number, not keyframe filename, animated the wrong frame and wasted a paid job.
- A preset voice named after one character was nearly reused for a different owner.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Registry complete and current; locks restated in every prompt without reminders | Registry complete; locks respected | Gaps in registry; one lock broken and fixed | No registry; locks broken repeatedly |

---

## 3. Audio-first timing and music structure (8)

**Proficient standard**
1. Dialogue is generated first and measured. Pauses are tightened by trimming the audio, not by regenerating it. Shot lengths are then set from the audio.
2. Every line is marked as either **lip sync** (speaker on screen and talking) or **voiceover** (back turned, walking, off screen). Phone or device voices get a device EQ and are never lip-synced.
3. Each episode gets its own music track, generated to its final runtime. A track is never stretched or looped to fill a longer cut without asking.
4. The music structure serves the story:
   - silence under comedy cutaways, with SFX only;
   - music drops out where engine or tyre sound should carry the moment;
   - the music returns for the hero beat.
5. Title cards and big cuts land on a measured music hit (from the stem's level envelope), not on a preset slot length.

**Real failures this prevents**
- Extending the runtime produced unrequested "extended music". The director reverted to the original track.
- A title card was first placed on a fixed slot. The director moved it to the point where the crescendo fades (about 45 s).

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Timeline built from measured audio; music structure supports every beat | Audio-first timeline; correct LS/VO split | Timing adjusted by ear; one structure note from reviewer | Picture cut first, audio forced to fit |

---

## 4. Model selection and prompting (12)

**Proficient standard**
1. The model fits the shot pattern:

| Shot pattern | Approach that worked | What failed |
|---|---|---|
| Seated reaction or expression | Start+end-frame model with the same keyframe at both ends | Single-frame model morphed the face; a laptop folded shut and vanished |
| Multi-beat continuous action (walk, get in, drive off) | One long take from one keyframe, "locked-off static camera, never orbits" | Stitched short clips: car spun, a character still getting in after the cutaway |
| Getting into a car | Rear or rear-quarter framing, roof hides the body, roofline locked in the prompt, sit-down covered by a cutaway | She walked away from the car; her head came through the roof |
| Holding a pose with small motion | Start=end anchoring plus **one clear, specific action** | "Subtle, minimal" produced clips that read as stills |
| Readable UI text, product art | Build in post (never animate with a video model) | Model rewrote "Pipeline" to "Prospect" and grew 4 cards to 6 |
| Extending a shot | Last frame of the approved clip as the start image | — (passes first time) |
| Overhead driving | Camera tracks the car; the car stays centred and the world scrolls | Car crossing a still frame |

2. Every prompt states:
   - what must stay (identity, wardrobe, car geometry, style);
   - the single action of the beat;
   - the camera behaviour;
   - negatives ("no other cars, no new people, no duplicated props, no text, nothing added to the car").
3. Every visible character gets an action. A frozen bystander reads as "weird".
4. The keyframe pose and accessories are restated as constraints, e.g. "arms stay crossed", "dark opaque sunglasses, never clear".
5. Speakers are named by appearance and position ("the woman on the RIGHT with the copper bob"), and the prompt says who stays silent.
6. Direction is locked when it matters: entry side, height and toe direction of a foot planting.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Right model and prompt first time on high-risk patterns | Correct model choice; complete prompts; ≤1 retake per shot | Generic prompts; several retakes | Wrong tool for the shot; repeated failures on known patterns |

---

## 5. Generation economics and workflow (8)

**Proficient standard**
1. Every paid job is quoted before it runs, using the cost estimator for the exact model and settings. A running total is kept.
2. The student tests on **one shot** before any batch, and compares models on one shot, not across every shot.
3. Only failed shots are regenerated. A shot gets at most one retake before the director is consulted.
4. Free post-production (crops, last-frame grabs, retiming, compositing, local rigs) is used wherever it can do the job.
5. The budget includes about 40% for 1–2 revision rounds.
6. Platform limits are respected: concurrency caps, upload formats (audio as mp3), and long queues handled with scheduled check-ins instead of polling.

**Real benchmarks**
- One episode was estimated at about 225 credits and came in at about 370 (first pass 260, plus two revision rounds of 87 and 26).
- A 3-model × 5-shot comparison was the single largest cost in EP08 (about 28–35 credits per premium clip).
- An image edit quoted at 1–2 credits cost about 15 at 2K.
- Lip sync costs about 3.5 credits per second of clip, not a flat amount per shot.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Within estimate; post-built alternatives chosen proactively | Quotes, tests one shot, tracks totals | Occasional unquoted job or batch without a test | Batches without tests; no tracking; budget blown |

---

## 6. Clip QA: intent, physics, continuity and motion (12)

**Proficient standard**
1. Frames are pulled from every clip at **at least 5 timestamps** (start, 25%, 50%, 75%, end, plus any contact or transition) and actually looked at.
2. Every QA claim is backed by frames. No single-frame judgements and no guesses.
3. **Intent first:** does the clip do the beat? A good-looking clip that does the wrong action fails.
4. **Physics:**
   - solid bodies (nothing passes through roofs, doors, screens or people);
   - feet planted;
   - suspension dips when someone sits;
   - wheels turn in step;
   - exactly one of each prop.
5. **Camera and order of events:** a locked camera stays locked and events happen in the right order.
6. **Identity:** faces, hair, wardrobe, car silhouette, roof height and plate all match.
7. **Motion measured, not eyeballed:** on "subtle" clips, measure the change against the first frame on the **face crop** as well as the body. Place the cut on the motion peak, not on a held pose.
8. Each shot gets PASS, SOFT or FAIL with a reason.

**Real failures this prevents**
- "The glasses barely move" was wrong; the frames showed them lowering.
- A frame check confirmed the head stayed below the roof but missed the camera orbiting the car.
- Three hero shots passed QA as "very subtle". The director saw that they "don't move at all"; a body-wide metric had missed a grin on a face under 1% of the frame.
- A step-out came in from the wrong side with the toe pointing the wrong way, twice.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Measured QA; every issue caught before review | Frame-strip QA on every clip with written verdicts | QA on some clips; issues reach review | No systematic QA |

---

## 7. Lip sync (8)

**Proficient standard**
1. Talking shots are done in two steps: a short base clip, then lip sync with the recorded line padded to the slot length. Native audio-driven generation isn't shipped without a sync pass.
2. Face detection:
   - **default** detection for a single face;
   - the **speaker's coordinates** when two faces are visible (otherwise auto-detection can sync the wrong person).
3. A face narrower than about 120 px is cropped, upscaled about 3×, synced, and pasted back.
4. One test shot is reviewed before the rest are run.
5. Sync is verified by measuring mouth motion against the audio level, not by ear. Lag is shifted in whole frames.
6. The **non-speaking** characters' mouths are checked across the whole shot. A silent character's open-mouth smile closes and reads as talking; fix it in post by holding a closed-mouth frame.
7. Known weak cases are flagged: a held toothy grin, sunglasses sliding over the mouth.

**Real failures this prevents**
- A line ran 7 frames late; after the measured shift it was in sync.
- An 80 px face barely moved its mouth until it was cropped and upscaled.
- A bystander visibly "talked" during the hero's catchphrase.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Measured sync on all shots; bystanders clean | Correct detection mode; test shot first | Sync judged by eye; one bystander issue | Wrong speaker synced or unsynced dialogue shipped |

---

## 8. Post-production compositing (10)

**Proficient standard**
1. **UI and screens:** state changes are built in post over the keyframe (red→green, ticks, typing, cards popping in one at a time). A demo must visibly show the AI working; a static screen isn't enough. UI changes stay inside the monitor.
2. **Elements** are cut out with a feathered mask, never by pixel-diffing two separately generated keyframes, which don't line up.
3. **Placement:** the keyframe-to-clip scale and crop are measured before overlays go on (e.g. a clip that is the keyframe scaled 0.765 with a few pixels cropped).
4. **Tracking replacements** (plates, logos):
   - real colour values sampled before any thresholding;
   - smoothed track, not per-frame jitter;
   - tint taken from the clean area only;
   - debug strips inspected for every clip before compositing.
5. **Logo removal** uses a row-by-row fill on patterned areas (a bilinear fill smears grilles).
6. **Environmental motion:** water uses enough displacement to read as moving (about 2 px at the waterline rising to about 20 px at the frame edge), with glints at a wavelength of at least 45 px so they don't band.
7. **Stabilising and fills:** a camera that follows the car is stabilised in post. Uncovered edges get a constant crop-zoom, not a mirrored or frame-0 fill.
8. **Fingers over screens:** composite and raw clip compared at 2× zoom across the touch, so fingertips aren't chopped off.

**Real failures this prevents**
- A fingertip was cut off by the screen layer and shipped twice.
- An old plate's top band showed above the new plate.
- Water "not animated" at 1–8 px displacement.
- A mirrored edge fill read as a blur.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Composites invisible at full zoom; reusable scripts | Clean composites verified with strips | Visible seams caught by the reviewer | Obvious artefacts shipped |

---

## 9. Editing and continuity of the cut (10)

**Proficient standard**
1. **No jump cuts between near-identical keyframes.** Merge them into one shot and add the new elements in post.
2. **Two different frames of the same scene:** push the outgoing shot so the shared object lines up, then dissolve over about 5 frames into the next shot's first frame.
3. **Continuous moves** (openers, endings, drive-offs) play as one take, with no dissolve or jump inside the move. The ending flows into the drive-off with no frozen-car cutaway.
4. **Cut on the action as it lands.** The frozen time between the end of a gesture and the next line is checked. Signature holds keep their specified length (e.g. a look back held at least 1.2 s, then one smooth exit).
5. **Effect timing:** a push-in end or a dissolve is timed from the frames actually shown in the edit, not the file length. A dissolve into a still starts only once the motion has stopped.
6. **Slot lengths** are whole frames (multiples of 1/24 s), and every render's duration, resolution and frame rate are verified.
7. **Runtime:** when a requested change breaks the spec'd runtime, the change is made, the new length is stated, and a way back to spec is offered.

**Real failures this prevents**
- Fractional slot lengths left the picture 3 frames short of the audio, with no error.
- A dissolve started 70 px early and ghosted a sign.
- A point gesture "sat for a couple of seconds".

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Every cut reads as intentional; contact sheet clean at every cut point | Continuity rules followed; durations verified | One jump or dead hold flagged in review | Jump cuts, frozen holds, wrong lengths |

---

## 10. Sound design and mix (6)

**Proficient standard**
1. Every on-screen sound event has a sound, e.g. **each** car roll-in gets its own engine rev, including the first car.
2. Library SFX are screened:
   - level envelope scanned, rejecting jumps over about 6 dB (a backfire reads as "a crash");
   - low-end energy checked, with ambience high-passed if it rumbles (wind that read as "a train");
   - mismatched SFX replaced (a vulture screech read as a whistle).
3. Sync points are re-derived from the current picture whenever the picture is retimed. Don't reuse old timings.
4. Stems are kept separate (dialogue, SFX, music). Music ducks under dialogue, and dialogue stays on top.
5. The mix is about −16 LUFS integrated, with a true peak of about −1.5 dB.
6. Sound licences and downloads are approved before use.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Every event sounded, screened and in sync; mix on target | Complete SFX; on-target mix | Missing or mistimed SFX caught in review | Silent events, harsh SFX, unbalanced mix |

---

## 11. Delivery, brand and marketing compliance (5)

**Proficient standard**
1. **Evergreen by default:** no dates, times or promo codes in the picture, captions or VO. Event details live in a swappable event pack, so a new event never needs re-animation.
2. **No visible third-party logos.**
3. **On-screen text:**
   - captions sit clear of the key action and the demo screens (placement set per shot where needed);
   - the end card never covers the hero's exit;
   - the registration link is exact;
   - a "Dramatization" note is shown;
   - there are no unsupported claims.
4. **Aspect ratios:** 16:9 is a native re-shoot from 16:9 keyframes. An AI reframe or blurred pillarbox was rejected for the main asset. A non-native source in 9:16 uses the approved blurred-fill treatment.
5. **Series signatures** are kept: catchphrase, plate, look back, step-out direction.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Fully swappable event pack; all signatures intact | All compliance items pass | One text or placement issue | Logo, date or wrong link shipped |

---

## 12. Revision handling and director collaboration (5)

**Proficient standard**
1. Only what's flagged gets fixed. An approved asset (music, voice, keyframe, logo) is **never changed as a side effect** of another fix; if a fix seems to need that, the student asks first.
2. Every revision gets a new filename and a logged version with the director's note and what changed. Retired takes stay listed.
3. Ambiguous notes are interpreted explicitly, and the interpretation is stated back.
4. Costed options are offered where a fix could be paid or free (e.g. a paid regeneration vs a free cut).
5. Changes are never claimed as complete until they're rendered and verified.
6. Lessons are written up as standing rules after each episode.

| 4 | 3 | 2 | 1 |
|---|---|---|---|
| Each note fixed in one round with nothing else disturbed; lessons captured | Fixes scoped correctly; versions logged | Fix disturbs an approved element once | Fixes cause regressions; versions overwritten |

---

## B. Auto-fail items (the episode can't ship until fixed)

1. The clip doesn't do its story beat (wrong action).
2. A physics break is visible: a body through a solid object, a prop appearing or vanishing, an extra car or person.
3. A third-party logo is visible.
4. Wrong or invented registration link, date, price or promo.
5. A date or time appears in an episode meant to be evergreen.
6. The wrong character is lip-synced, or a silent character visibly talks.
7. Readable on-screen text is warped or rewritten by a video model.
8. A locked character detail is broken (wardrobe, signature accessory, voice).
9. An approved asset was changed without approval.
10. The render fails its technical check: wrong duration, resolution or frame rate, a missing overlay, or a picture/audio length mismatch.

---

## C. Process gates (stop for approval)

| Gate | When | What the student presents |
|---|---|---|
| G1 Mapping | After keyframes arrive | Shot-to-keyframe table plus pre-flight issues |
| G2 Voices | Before any new character speaks | 3 voice candidates per new character |
| G3 Budget | Before any paid generation | Itemised estimate plus revision buffer; approval naming the scope |
| G4 Test shot | Before a batch or lip sync run | One finished test shot |
| G5 First cut | After assembly | Full render plus a contact sheet of every cut point |
| G6 Each revision | After every round | New version, change log, updated running cost |
| G7 Paid fix vs free fix | Whenever a note could be fixed either way | Both options with their costs |

A student who passes a gate without approval scores no higher than 2 in Domain 12.

---

## D. Benchmarks from the series

| Measure | Real figure |
|---|---|
| Runtime | 32 s nominal (EP01 shipped at 35 s); the ensemble episode ran 67 s |
| Episode cost, first pass | About 230–300 credits for a 32–35 s vertical episode |
| Revision overhead | About +40% (one episode: estimate 225 → actual 370) |
| Image-to-video | About 4.5 credits/s (fast model); premium models about 18–35 per clip |
| Start+end-frame long take | About 20 credits for 10 s |
| Lip sync | About 3.5 credits per second of clip |
| Voice line | About 0.23 credits |
| Music track | About 5–6 credits for 32–44 s |
| Post-built shots (pans, pushes, UI, water, plates) | 0 credits |
| Review rounds to ship | Typically 3–4 (R01 → R04 on the ensemble episode) |
| Loudness target | −16 LUFS integrated, −1.5 dB true peak |
| QA sampling | At least 5 timestamps per clip, plus every cut point |

---

## E. Learning outcomes (one per domain)

By the end, the learner can:

1. Run a keyframe continuity pre-flight and catch identity, scale, lane and logo issues before generating anything.
2. Build and maintain a locked-asset registry for characters, voices and recurring details.
3. Build a timeline from measured dialogue and design a music structure that serves each beat.
4. Choose the right model for each shot pattern and write prompts that lock identity, action, camera and negatives.
5. Quote, test and budget generation so a whole episode lands within about 40% of the first-pass estimate.
6. QA clips with sampled and measured frames for intent, physics, continuity and motion.
7. Produce accurate lip sync, including multi-face shots, small faces and silent bystanders.
8. Composite UI, plates, logo removal, environmental motion and stabilisation invisibly.
9. Cut a sequence with no jump cuts, dead holds or frame-length errors.
10. Design and mix sound so every on-screen event is sounded, screened and in sync, at the target loudness.
11. Deliver evergreen, brand-safe and native-ratio versions.
12. Handle director notes in scoped, versioned rounds that never disturb approved work.
