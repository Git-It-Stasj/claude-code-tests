# Unlocking AI: Miami Takeover — Project Rules

## Preemptive Checks — run before starting this category of work

- Before submitting paid Higgsfield jobs (grok, flux, ElevenLabs, sync_so, music), submit at most 2 at a time and wait for them to finish. The account now caps concurrency at 2; a 3-job batch had its third job rejected.
- Before submitting paid Higgsfield jobs (grok, minimax, ElevenLabs, sync_so, music), submit at most 2 at once and wait for a slot to free. The account cap is 2 concurrent jobs across all models: in Ep02 a third was refused with "max 2 concurrent job(s)". Audio returns in about 10s, so finish all voice lines before starting video pairs.
- Before animating a reaction or expression shot of a seated character (laughing, gasping, leaning toward camera), use `minimax_h3_max` with the user's keyframe as BOTH `start_image` and `end_image`, not grok. In Ep02 S08, two grok takes failed: one morphed the face at 1.8s, and the other (even with "head stays in the same position") drifted the face and made the laptop fold shut and vanish. Minimax anchored at both ends held the face and the props.
- Before animating a "character gets into a car" shot, use a rear or rear-quarter framing where the roof hides the body, lock the roofline in the prompt ("ducks fully below the roof, head never above it"), and cover the sit-down moment with a cutaway. Two earlier takes failed: in one she walked away from the car, in the other her head poked through the roof.
- Before running sync_so lip sync, use default face detection and do not pass manual `active_speaker_detection` coordinates for a single speaker. The manual-coordinate job queued for a long time and then failed; the default worked on the cel-shaded faces.
- Before running `scripts/assemble_vertical.py`, set the Bash timeout to at least 600000 ms. A full render takes longer than the 120s default.
- Before removing files through a shell variable, write the target as `"${VAR:?}"/*` or as a literal absolute path. A bare `rm -f $VAR/*` is blocked by the safety check, and the whole command fails with it.
- Before waiting on a Higgsfield job, use `jobs_wait` or a background command with an `until` loop. A foreground `sleep` is blocked by the harness.
- Before submitting paid Higgsfield jobs in auto mode, get approval in the user's own words naming the scope (e.g. "approved: run the 16:9 pilot and the evergreen voice lines"). A plain "go" did not get past the auto-mode safety check: the batch was blocked and cost a round-trip.
- Before uploading to Higgsfield, PUT each file with `python3 scripts/hf_put.py <file> <content-type> <upload_url>` (it prints the HTTP status) and then call `media_confirm`. Hand-built curl commands with the long presigned URLs are slow and error-prone.
- Before waiting on a MiniMax H3 job, schedule a `send_later` check-in (about 5 min) instead of polling. A 10s 2K render took over 8 minutes, and 15+ empty `jobs_wait` calls were wasted.
- Before running the assembler, check that every `shots[].file` in the manifest exists on disk, and build the generation queue from the manifest's shot list. S02 was left out of the 16:9 queue and only showed up when the final render failed.
- Before compositing post-built graphics onto a grok clip, measure the keyframe-to-clip mapping by scaling the keyframe, cropping, and comparing with the clip's first frame. Grok outputs in Ep02 were the keyframe scaled 0.765 with a 0–7px crop. Guessing the scale would misplace overlays and break seamless cuts.
- Before building a crop-zoomed QA strip (mouths, plates, UI), grab one frame at full clip resolution from the timestamp you will analyse, overlay a 100px grid (`ffmpeg -vf drawgrid=w=100:h=100`), and read the coordinates off it. Characters move during a shot, so a frame-0 estimate is not enough. In Ep02 the crops for S04 and S08 both missed the face. In Ep03 S06, the first two mouth crops (estimated from a half-scale frame) landed on hair and background.

- Before lip-syncing Noelle, expect weak results on frames where she holds a toothy grin: in Ep03 S02 and S08b, sync_so articulated only the first word, and an identical re-run gave the same result. Val's neutral/open mouths synced well. Measure mouth-band motion against the audio level (`scripts/ep03/lipsync_check.py`) instead of eyeballing a few crops.
- Before lip-syncing a two-person shot, pass `active_speaker_detection` {frame_number, coordinates} on the speaker. In Ep03 S06 auto-detect synced Val to Noelle's line. (The default-detection rule above is for single-speaker shots.)
- Before animating a talking line, prompt the speaker by appearance and position ("the woman on the RIGHT with the copper bob...") and say who stays silent. Ep03 S10 take 2 swapped roles.
- Before running ffmpeg inside a `while read` loop, pass `-nostdin`. In Ep03 ffmpeg consumed the loop's stdin and chopped the first letter off five filenames.
- Before uploading more than ~10 files with media_upload, request at least 15 slots so the response is saved to a file you can read with jq; an inline response forces copying long signed URLs by hand.
- Before timing a post-built tap highlight, measure fingertip contact (skin coverage near the target per frame). In Ep03 S12B the second tap landed on a different chip than planned.
- When blanking areas of a post-built UI, blend the app's background colour in through a feathered mask. cv2.inpaint over large regions produced diagonal streaks and pulled colour from neighbouring art.
- Before calling a post-built screen finished when a finger touches it, compare the composite with the raw clip side by side: fingertip crops at 2x zoom, at least 6 timestamps across the touch. A hue/saturation skin mask misses the pale, low-saturation nail, so the screen layer chops the fingertip off. Add bright, unsaturated pixels within ~12px of the skin blob to the mask, and keep the edge dilation at 3px or less, or the raw screen bleeds through around the finger. In Ep03 S09 this shipped twice and the user caught it both times.
- Before animating a shot where one character must stay silent, check the keyframe's mouth. If they start with an open-mouth smile, the animation closes it in the first ~0.6s, which reads as talking. Measure mouth-band motion for the silent character too (`lipsync_check.py`). To fix it in post, hold a later closed-mouth frame with a feathered, phase-correlation-aligned patch. Don't re-generate. (Ep03 S06 Val)
- Before submitting sync_so with `active_speaker_detection` coordinates, expect a queue of 10–20 minutes. Schedule a check-in with `send_later` instead of polling, and delete it once the job has been handled. (Ep03 S06 v3: completed after ~15 min.)
- Before reviewing lip sync, find the face in one full-size frame and crop from there (a crop sheet of the mouth area every 1/6 s). Crops from fixed coordinates missed the mouth 3 times in Ep04 (S07 twice, S14 once, where he leans in) and had to be redone.
- Before running ffmpeg on Grok clips, select the first video stream only (`-map 0:v:0`). Grok MP4s carry a second video stream, and `-map 0:v` failed on all 16 clips while building the Ep04 review reel.
- Before overlaying still PNGs (title, captions, end card) on video in ffmpeg, give each one `-loop 1 -framerate 24 -t <total>`. Without it a PNG shows for only one frame: Ep04 v1 rendered with no title, captions or end card, and nothing reported an error.
- Before sending a QA frame grab near the end of a clip, seek to at most duration − 0.12 s. A grab at 98% of the length returned no frame, and building the strip failed.
- Before uploading a lip-sync audio file to Higgsfield, convert it to mp3. The upload slot is typed audio/mpeg even when the filename ends in .wav.
- Before mixing a generated wind or ambience SFX, measure its energy below 200 Hz (`lowpass=f=200,volumedetect` against the full file) and high-pass it at about 400 Hz if the low end dominates. Two Mirelo wind files were mostly rumble below 200 Hz and read as "a train" (user-caught in Ep04 v2).
- Before animating a car pulling away from camera, plan to stabilise it in post (`scripts/ep06_sh16a_stabilize.py` + `scripts/ep06_sh16a_fix.py`). Both Grok and MiniMax tracked the car with the camera despite "locked-off static camera" prompts (EP06 16A R01 and R02). Use only the frames before the stabilised edge reaches the car (about 1.9 s), and hide the uncovered edge with a constant right-anchored crop-zoom. Filling it from frame 0 ghosted the parked car; a mirrored fill showed as blur (user-caught).
- Before showing a licence plate on screen, replace it in post with `assets/plates/BBY_TIGR_florida_plate.png`: the user's reference design (`assets/plates/reference/`), with palms, FLORIDA, the orange and BBY TIGR. Put it on a polynomial-smoothed track, tinted from the plate's bright pixels only. Generated plates come out garbled. Per-frame placement jittered, and a median tint that included the lettering went grey (two user-caught rounds).
- Before running sync_so on a face narrower than about 120 px, crop and upscale it 3x (keeping other faces out of the crop), sync that, then paste it back with `scripts/ep06_facecrop_paste.py`. A full-frame sync on an 80 px face barely moved the mouth (user-caught, EP06 SH09).
- If MiniMax returns `nsfw` on a keyframe, switch to Grok rather than rewording. The EP06 SH10A frame was rejected twice with different prompts (no charge), and Grok accepted it on the first try.
- Before compositing a grabCut cutout, render the mask over solid green and check the cabin/glass, the wheels and stray background. grabCut is not stable between runs: a re-run dropped the dark glass and Noelle, making the hardtop read as a convertible. Add an explicit polygon for dark glass and fill the silhouette.
- Before thresholding colours (plate, sky, glass), sample the real HSV values of the target region first. The plate detector failed twice on an assumed "white, low saturation" plate that was actually S≈100 under sunset light.
- Before animating any talking shot, plan two steps: a short image-to-video base clip, then `sync_so` with the recorded line padded to the slot length. Don't use `grok_video_v15` `audio_references`: it failed 3 times in a row with a generic error. Don't ship a Wan 2.7 audio-driven clip without sync_so on top: Wan held one open-mouth shape and the user said the sync was "off" on 5 of 6 shots.
- Before submitting a shot, look up its keyframe filename in the manifest's `shots[].keyframe`, then its media ID in `hf_media_ids.json`. That file is keyed by keyframe filename, not shot number (EP07_S04.png is the shot-02 frame). Going by shot number once animated the wrong frame and wasted a paid job.
- Before a MiniMax start+end-frame take, compare the road or floor layout of the two frames. If the path between them would cross a sidewalk, wall or furniture, fix the start frame (with the user's approval) before rendering. The cafe-patio frame made the car drive across the sidewalk. A dissolve cut around it was rejected as a visible jump. Only a frame with continuous road fixed it.
- Before quoting an image edit, run `estimate_image_cost` with the exact model, resolution and quality. A 2K gpt_image_2_6 edit was quoted at 1-2 credits and cost about 15.
- Before using a Wan 2.7 clip, keep the usable part to about 3s and trim the final frame. A 5s take swung the camera and walked the character out after about 3s, and Wan clips end on a black frame.
- Before running sync_so on a frame with two visible faces, pass `active_speaker_detection` with frame 0 and the speaker's mouth coordinates. That worked on S09 (Noelle beside Santiago) and S16. With one face, keep default detection.

## Campaign decisions (user's calls)

- Use the user-supplied keyframes. Change a keyframe only when the user asks for that specific fix (Ep04: new S08 empty pipeline, S16 plate and lanes, S07 redraw, S05/S15/S15A edits). Prefer a local pixel fix. For a GPT Image edit, paste back only the changed area (a screen, a head, a wrist), so approved faces and composition stay exactly as they were.
- 16:9 is a native re-shoot from user-supplied 16:9 keyframes (`keyframes/user/16x9/`). No AI reframe or blurred pillarbox; the user rejected both as "tacky" for the main YouTube asset. `manifests/*-16x9.json` inherits audio, captions and event from the 9:16 manifest via `"base"` and overrides only picture and layout.
- No visible third-party logos (user's call, EP01 v8 / 16:9 v3). The Ferrari badge and Apple logos were painted out in post with `scripts/delogo_track.py` (`--badge` mode for round badges). In keyframe QA for new episodes, flag any logo before animating so it can be fixed in the image instead.
- Voices are approved and fixed: Noelle = Sloane, Owner = Marcus, Rachel = Emily (IDs in `manifests/reference-assets.json`).
- Voices (Ep03): Val = Ines (`023ebf5e-1970-40d8-825c-a5ef6a1dd4ff`, stab 0.4), Sonny = Caspian (`ef70cc83-3015-4bad-9359-0ea968c43ec0`, stab 0.6, phone `device_eq` on his app line).
- Sonny's face stays hidden in person; his face on the app avatar is intentional (director, Ep03).
- Voices (Ep02): Exec = Gia (`530df032-c311-483b-a750-cb3c9e1bcdfd`, stab 0.4), Eva = Imogen (`3811e986-0891-47cf-a1f5-78a1d62a547a`, stab 0.6, laptop `device_eq`). New supporting characters and employees still get 3 candidate samples before use.
- Voices are approved and fixed: Noelle = Sloane, Owner = Marcus, Rachel = Emily, EP05 Penny = Tamsin, Eva (EP02) = Imogen (never reuse it), EP05 owner Mimi = Zoe with the `_fast` post-process (+12% speed, ~+1 semitone; IDs and filter in `manifests/reference-assets.json`).
- Voices are approved and fixed: Noelle = Sloane, Owner = Marcus, Rachel = Emily, Santiago (Ep07) = Bram (IDs in `manifests/reference-assets.json`).
- In Ep01, Noelle is voiceover after shot 10: no lip sync or mouth animation from there on. Lip sync only shots where the speaker is on screen.
- BBY TIGR is a recurring plate detail.
- Registration: https://stan.store/noelleai/unlockingai. The link sits low in frame, under the car.
- Ep01 music is the original 32s track, fading out at about 32s. The 35s runtime ends on car sound only.
- To extend a shot, use the last frame of the current clip as the start image, so the cut is seamless.
- Regenerate only failed shots. Keep retired takes listed in the manifest.
- Episodes are evergreen by default: no dates, times or promo codes in picture, captions or VO. Use `events/evergreen.json` unless the user asks for a dated event pack.
- Every AI-employee demo must visibly show the employee working: state changes such as red→green, ticks, or text typing in. Build these in post over the user's keyframe (see `scripts/ep02/eva_ui_anim.py`), never with grok. A static screen was flagged as not enough.
- The supporting character stays stressed until the AI employee is revealed: no smiles, no turning away from Noelle before the demo. Ep02 S04 take 1 was rejected for an early smile.
- Never jump-cut between two near-identical keyframes (for example "desk" then "desk + notifications"). Merge them into one shot and add the new elements in post. The user asked for notification cards to pop in one at a time to build stress.
- The ending must flow continuously into the drive-off. No static plate cutaway, and no zoom on a still where the car is frozen. Use the approved pattern: Minimax with first frame = plate close-up crop and last frame = the drive-off clip's first frame, played at about 2× (see `manifests/ep02-eva-executive-assistant.json`, shot 12M).
- When cutting between two different user keyframes of the same scene (e.g. phone-in-hand frames S08 → S09, where the phone differs in size and position), never hard-cut. End the outgoing shot with a push-in that scales and translates the phone's centre onto the incoming shot's phone, then dissolve over 5 frames into the incoming shot's frame 0 (`screen_comp.py` `pushin` with `target`/`blend_to`). The user flagged the hard cut as a jump.
- Voices: Marcus Vega (Ep04 owner) = Sterling `dc382508-c8bd-443c-8cb2-46e57b8d2e6f`; Stan = Kevin `f1373f24-3b96-433f-9a68-e595810ef608`. The "Marcus" preset is Ep01's shop owner; don't reuse it for a different owner.
- Overhead driving shots (S01 style): the camera tracks the car. The car stays fixed in the centre and the street, palms and buildings scroll from bottom to top. Don't animate the car crossing a still frame (user-caught in Ep04 S01 v1).
- The street is a 3-lane boulevard in every vehicle shot. Put the lane count ("exactly two dashed lane lines") and "car about one lane wide" in every vehicle prompt. Ep04 S16 came back at 3x car scale and then with 4 lanes (both user-caught).
- Departure shots: start at street level square on the BBY TIGR plate, then crane up and back to overhead in one MiniMax take.
- Noelle's look back as she leaves is a signature move. Hold it at least 1.2 s, then one smooth walk out with no stutter step (user-caught in Ep04 S15A). Do the hold-then-exit as a single MiniMax take, not Grok; add a freeze on the first frame in the edit if the look is shorter.
- Comedy cutaways run 1 s each (Ep04 S08 empty pipeline, S09 tumbleweed). The music cuts to silence under the gag, with SFX only: crickets on the empty pipeline, then a light breeze with no rumble under the tumbleweed. A vulture screech read as a whistle and was replaced (user's call, Ep04 v3).
- Each episode gets its own music track, generated to the final runtime (ElevenLabs Music v2.5, about 6 credits for 44 s). Don't stretch Ep01's 32 s track over a longer cut.
- Exception to "never generate shot images": for parallax rigs the user approved generated background plates in their own words (EP06 S01: a Delgado clean plate plus 4 invented storefronts with no real brands, about 10 credits). Each new plate still needs that kind of explicit approval.
- In vehicle and character prompts, restate the keyframe pose and accessories as constraints, e.g. "arms stay crossed, hands never go near the monitor", "dark opaque sunglasses, never clear, stays in profile". Grok uncrossed Vic's arms through the screen and swapped Noelle's sunglasses for clear glasses (both user-caught). For holds, MiniMax with the same frame as start and end kept the pose.
- Linda (Ep07) = Soraya (`5c1d2f7f-cdb4-5b1d-bca9-156439e3275e`, elevenlabs_v4 preset).
- Allison (Ep08) = Skye (`1fb253b8-928b-4d29-a349-f242a71eaddf`, elevenlabs_v4 preset, stab 0.4, sim 0.8).
- Monitor close-ups: show "highlight" by brightening the card itself in sequence. No outline rectangles; the user rejected the drawn box on the Plain-English summary.
- Ep07 end card: the Unlocking AI Challenge lines plus the register link, with no "Use Code" promo line.
- Opening and closing car shots must play as one continuous take. No dissolve or jump cut inside the move.
- Record each keyframe's origin in the episode manifest (user-supplied, painted in post, or model-edited with approval). When the user asked where the chase frame came from, the answer had to be dug out of history.

## Evergreen event swaps

- Shot 10 (sunglasses) line is the series catchphrase: "I know a gal." when the AI employee is female, "I know a guy." when male (Sonny, Stan, Walter). Use it in every episode.
- Ep01 runs the fully evergreen pack (`events/evergreen.json`): no day, date or time anywhere, in VO or on screen.

- When the user asks to change the event date, time, link, promo or invite voiceover, follow `EVERGREEN.md`. Edit only `events/<id>.json` and the two VO slots (L6a in shot 10, sunglasses, max 1.2s; L6b in shot 11, invite card, max 3.7s). Never re-animate for an event swap.
- Keep event-specific text out of episode manifests. It belongs in the event pack that `"event"` points to.

## Editing and QA

- Never change an approved asset (music bed, voice, keyframe, logo) as a side effect of a different change. If the change seems to require altering it, ask first. Extending the runtime once led to unrequested "extended music", which the user reverted in favor of the original track.
- Back every QA claim about motion or content with sampled frames at several timestamps, never a single frame or a guess. A "glasses barely move" note was wrong and had to be corrected after review.
- In ffmpeg filtergraphs, never use an input stream label (e.g. `[0:a]`) twice. Use `asplit`/`split`, or pass the file as two inputs. Reusing a label can give output of the wrong length with no error (19.3s instead of 35.2s). Check every rendered file's duration with ffprobe.
- When an episode has a spec'd length (the brief says 32s) and a requested change breaks it, do the change, state the new length, and offer a way back to spec.
- Animate on-screen UI, notification cards and any readable text in post, not with grok. Grok warps text and duplicates UI elements: Ep02 S03B grew 4 notification cards to 6. Cut elements from the user's keyframe with a rounded, feathered mask and composite them (`scripts/ep02/notif_pop.py`).
- Don't pixel-diff two user keyframes to extract the elements that differ between them. They are separate renders and not pixel-aligned (Ep02 S03A/S03B differed in 32% of pixels everywhere). Cut the element with a mask instead.
- Captions on 3:4 shots that show a demo screen go at y≈1600, below the screen and just under the "Dramatization" note. The default y=1330 covered Eva's UI, and y=1700 ran into the phone app's bottom bar. Use the per-caption `"y"` key.
- When moving files by name prefix, match the exact filename (`S12_user.png`), not a glob (`S12*`). In Ep02 `ls S12*.png | head -1` picked `S12P_plate_crop.png` and retired the wrong file.
- When an effect must land on a shot's last frame (push-in end, dissolve), time it from the edit's shot duration (frames actually shown), not the clip's file duration. Ep03 08B is 1.15s in the edit but 1.167s as a file, so the final frame would otherwise be cut before the effect completes.
- When a speaker's mouth looks ahead of or behind their voice, measure the lag by cross-correlating mouth-band motion with the audio level, then shift the voice line by that many frames in `retime_A.py`. Don't nudge by ear. In Ep03 S10, "How do I get this?" was 7 frames late; after shifting the line, the lag measured ~0.

- For a continuous multi-beat action (walk to car, get in, drive into the distance), animate it as one long take with MiniMax H3 (10s, about 20 credits) from one keyframe, with "locked-off static camera, never orbits" in the prompt. Don't stitch short grok clips or reuse one clip across slots on both sides of a cutaway. That gave a car that spun, a character still getting in after the cutaway, and a jump to a separate drive-off image (user-caught in 16:9 v1).
- In clip QA, check camera stability and the order of events as well as the subject. A v1 frame check confirmed the head stayed below the roof but missed the camera orbiting the car.
- In every motion prompt, give each visible character an action. A walk-in where only Noelle moved read as "weird" because the owner was frozen (user-caught).
- In vehicle prompts, describe the car as it is in the keyframe and add "no spoiler, nothing added to the car". Grok added a rear wing halfway through one take.
- With flux start/end-frame clips, trim the last ~0.5s before the jump to the end image (it showed as a motion spike at about 2.8s of 5s).
- When estimating cost, price lip sync (sync_so) at about 3.5 credits per second of clip, not ~8 per shot. The 16:9 pilot came in at 96 credits against a ~75 estimate.
- In keyframe QA, check every recurring character's hair, facial hair, watch and accessories across all frames before animating. Marcus's buzz cut (S15) and his watch (S15A) didn't match in Ep04, and the user caught both after the clips were made.
- If a supplied keyframe is lower resolution or drawn differently from its sibling frames, upscaling isn't enough. Redraw it with an approved sibling (same character) as the style reference, then crop. Ep04 S07 was upscaled, still animated soft, and had to be redone.
- Don't run Grok on screens with readable UI text or approved product-character art. Build those shots in post (glows lighting up in sequence plus a slow push-in). Grok rewrote "Pipeline" to "Prospect" and redrew Stan's face (Ep04 S12, self-caught).
- When removing logos from keyframes, use a row-by-row fill for patterned areas (grilles, steering-wheel hubs). The default bilinear fill in `delogo_track.fill` smeared both. `fill()` changes the array in place and returns None.
- Budget an extra ~40% over the first-pass estimate for 1–2 revision rounds after the first cut. Ep04 was estimated at ~225 credits and came in at ~370 (first pass 260, revisions 87 + 26).
- In lip-sync QA, check the mouths of the non-speaking characters as well as the speaker's, in frames across the whole shot. Vic visibly talked during Noelle's "I know a guy" because it was baked into the Grok take (user-caught). Fix in post by time-remapping a feathered region from that character's own closed-mouth frames (`scripts/ep06_sh09_vic_hold.py`).
- Cut action shots as the action lands, and check the frozen time between the end of a gesture and the start of the line. Noelle's point held for about 1 s, then held again through the push-in ("sits for a couple of seconds", user-caught).
- When a shot dissolves into an approved still, start the dissolve only once the motion has stopped (within a few pixels). Starting 70 px early ghosted the Delgado sign.
- Keep UI and website changes inside the monitor. Flatten each still's screen into a shared screen space and composite it back into one fixed monitor (`scripts/ep06_screen_live.py`). The user rejected full-frame wipes and asked to see Walter revising the site live.

## Token discipline

- Batch retrieval into one call before a multi-step build; preload context once and reference it afterwards.
- Iterate in this same session ("in [file], change X to Y, keep Z") rather than starting a new chat per change.
- Before paid generation or a large build, state the scope and credit estimate and confirm before running it.
- Before building an asset from scratch, check whether an existing script, template or clip can be extended instead.

## Noelle's sunglasses (user's call, EP05)

- Noelle holds her sunglasses without lowering them. Image-to-video models keep sliding them down over her mouth (EP05 S07, two takes), which breaks lip sync. Prompt: "holds her sunglasses where they are; they do not move or lower at all".

## MAG7 footfalls (director lock, EP08)

- Before animating any MAG7 step-out (S13–S19), lock the direction: the car's nose points screen-left, the leg enters from the right side of frame at seat height, and the foot plants with the toe pointing left (toward the nose), matching the shot's approved END frame. Never from the hinge/pedal side, never dropping from the top edge, never toe-right. Two Grok Lite takes on S13 broke this and the user caught both. Check entry side, height and toe direction on a frame strip before showing a take.
- Before passing or cutting a "subtle movement" clip, measure motion against the first frame across the full clip and inside the chosen cut, on the face crop (mean change) as well as the body. A body-wide 99th-percentile metric missed Sonny's clear grin (face is <1% of the frame); face mean change under ~2 reads as a still: fail it, don't call it "very subtle". Place the cut on the motion peak, not on a held pose. In EP08 Walter and Sonny (7/255) were passed and the Stan cut sat on the held glance; the user saw three heroes "don't move at all". With start=end anchoring, prompt one clear, specific action, not "subtle, minimal".
