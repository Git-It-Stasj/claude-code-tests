"""MAG7 EP08 first assembly, 67 s (director 2026-12-02: "Keep 67s for now").
Writes manifests/ep08-magnificent-seven.json (for scripts/assemble_vertical.py) and the 67 s music stem
05_AUDIO/MUSIC/MAG7_MUSIC_STEM_67s_R02.wav (approved Miami bed + heroic cue, placed and crossfaded).
All shot times are computed here so the cut list, rev chain and music hits stay in sync.
Usage: python3 scripts/mag7_ep08_manifest.py"""
import json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPD = 'episodes/08-magnificent-seven'; EP = os.path.join(ROOT, EPD)
MT, PB, TC = '04_GENERATED_CLIPS/model_test/', '04_GENERATED_CLIPS/post_built/', '06_EDIT/title_cards/'
DUR = 67.0
shots, t = [], 0.0
def add(sid, f, d, src_in=0.0, note=''):
    global t
    shots.append({'id': sid, 'file': f, 't': [round(t, 3), round(t + d, 3)], 'src_in': src_in, **({'note': note} if note else {})}); t += d
# Act I (Kling 4.0 finals, in-points picked for the action)
add('S01', MT + 'MAG7_SHOT_S01_kling4_0_T01.mp4', 2.5, 0.5, 'aerial approach (R04: +0.75 s)')
add('S02', MT + 'MAG7_SHOT_S02_kling4_0_T01.mp4', 1.75, 1.0, 'BBY TIGR rear tracking (R04: +0.5 s)')
add('S03', MT + 'MAG7_SHOT_S03_kling4_0_T01.mp4', 2.5, 0.6, 'Ferrari slides in and stops (R04: takes S04 time)')
# S04 removed from the cut (director 2026-12-02: Noelle still oversized vs the Ferrari, "delete"); clip kept on disk.
s05 = t; add('S05', MT + 'MAG7_SHOT_S05_kling4_0_T01.mp4', 2.5, 0.0, "Linda's rev at +0.3, Noelle turns")
# Act II: approved dolly R01, tail trimmed to 0.25 s after Rachel parks (18.75)
dolly = t; add('S06-S12', PB + 'MAG7_DOLLY_S06-S12_R01.mp4', 19.0, 0.0, 'approved dolly R01; arrivals 1.65, 4.5, ... 18.75')
STOPS = [1.65, 4.5, 7.35, 10.2, 13.05, 15.9, 18.75]
# Act III: footfall (last 0.85 s: the reverse-method landing) + plated hero insert (1.0 s)
FOOT = ['13_grok_lite_T03_REV', '14_grok_lite_T01_REV', '15_grok_lite_T01_REV', '16_grok_lite_T01_REV',
        '17_grok_lite_T01_REV', '18_grok_lite_T01_REV', '19_grok_lite_T01_REV']
HERO = ['13H_kling3_0_T01', '14H_kling3_0_T02', '15H_kling3_0_T01', '16H_kling3_0_T01', '17H_kling3_0_T02',
        '18H_kling3_0_T01', '19H_kling3_0_T01']
for k, (fo, he) in enumerate(zip(FOOT, HERO)):
    add(f'S{13 + k}', MT + f'MAG7_SHOT_{fo}.mp4', 0.85, 0.19)
    add(f'S{13 + k}H', MT + f'MAG7_SHOT_{he}_CUT_1.1s_PLATE.mp4', 1.0, 0.05, 'plate replaced in post + push-in')
# Act IV
h1 = t
add('S21', PB + 'MAG7_SHOT_21_PAN_2.25s_R02.mp4', 2.25, 0, 'post pan, ends on Noelle (R04: 2.25 s)')
add('S22', PB + 'MAG7_SHOT_22_PUSH_WATER_1.75s_R03.mp4', 1.75, 0, 'post push-in + animated ocean (R04: 1.75 s)')
assert abs(t - (h1 + 4.0)) < 1e-6   # S21P cuts in as the heroic crescendo peaks and starts to ring out (cue src 7.0 s)
add('S21P', TC + 'MAG7_S21P_TITLE_KENBURNS_3s_R01.mp4', 3.0, 0, 'title card, 3 s, cuts in as the crescendo fades (R04)')
b2 = t
add('S23', MT + 'MAG7_SHOT_23_grok_lite_T01_REV_CUT_1.5s.mp4', 1.5)
add('S23A', MT + 'MAG7_SHOT_23A_grok_lite_T01_CUT_1.0s.mp4', 1.0)
add('S23B', MT + 'MAG7_SHOT_23B_minimax_orbit_T01_PLATE_3.0s.mp4', 3.0, 0, 'orbit drift, IFALO UP plate')
add('S23C', MT + 'MAG7_SHOT_23C_grok_lite_T02_SETTLED_CUT_1.0s.mp4', 1.0)
add('S26', MT + 'MAG7_SHOT_26_kling3_0_T01_CUT_1.0s.mp4', 0.75, 0.25, 'trimmed from the head to fit 67 s')
add('S24', MT + 'MAG7_SHOT_24_grok_lite_T01_REV.mp4', 0.8, 0.24, 'trimmed from the head; landing kept')
s25 = t; add('S25', MT + 'MAG7_SHOT_25_grok_lite_T02_CUT_2.0s_LIPSYNC.mp4', 2.0, 0, 'lip sync; VO at +0.5')
h2 = t
add('S27', PB + 'MAG7_SHOT_27_PAN_3s_R01.mp4', 3.0, 0, 'post pan, ends on Noelle')
add('S28', PB + 'MAG7_SHOT_28_PUSH_WATER_2s_R02.mp4', 2.0, 0, 'S22 move with Allison')
s29 = t; add('S29', TC + 'MAG7_S29_TITLE_REDLINE_ANIM_R01.mp4', DUR - t, 0, 'title card SEVEN -> EIGHT; Linda VO at +0.30')
assert abs(t - DUR) < 1e-6 and DUR - s29 >= 3.5, (t, s29)

# Rev chain rule (approved): each car revs the moment the car before it parks. Linda revs in S05.
REVS = ['LINDA_ASTON', 'WALTER_GT3', 'PENNY_LOTUS', 'STAN_BUGATTI', 'SONNY_MCLAREN', 'EVA_ROLLS', 'RACHEL_LAMBO']
at = [s05 + 0.3] + [dolly + s for s in STOPS[:6]]
# R02 (director 2026-12-02): Linda's rev also plays as her car rolls in (dolly start).
# R03: Sonny's R01 ("sounds like a crash": backfire ~18 dB over the rev) replaced by TEMP R02, a clean turbo high-rev
# hold and lift (Epidemic Sound 'Subaru Impreza GC8 Turbo, Take 08, Exhaust 1, RPM Ramps' ea2fe5c9-..., 39.6-42.0 s).
REV_R = {'SONNY_MCLAREN': 'R02'}
sfx = [{'type': 'native', 'path': f'{EPD}/05_AUDIO/ENGINES/TEMP/MAG7_REV_{c}_TEMP_{REV_R.get(c, "R01")}.wav', 'at': round(a, 3), 'dur': 2.4,
        'gain_db': -3, 'src_in': 0, 'note': c} for c, a in zip(REVS, at)]
sfx.append({'type': 'native', 'path': f'{EPD}/05_AUDIO/ENGINES/TEMP/MAG7_REV_LINDA_ASTON_TEMP_R01.wav', 'at': round(dolly, 3),
            'dur': 1.65, 'gain_db': -3, 'src_in': 0, 'note': 'LINDA_ASTON roll-in (Act II)'})
# Drift: screech enters under the end of S21P and carries S23 > S23A; a second pass under S23B (stand-in until the
# drift-with-engine recording is downloaded). Source: Epidemic Sound 'Skid, Peugeot, Drive, Accelerate, Depart, Slip,
# Tire, Drift, Screech 02' (bc7f5713-beed-468e-b116-a198fefe2d3e), screech body 0.9-3.9 s.
SCR = f'{EPD}/05_AUDIO/SFX/SRC/es_skid_peugeot_drift_screech_02.mp3'
# R03: the S23B pass is the drift-with-engine recording (Epidemic Sound 'Car Drifting, Skids, On Concrete, Dry Circuit,
# Exterior Perspective, Engines 01' c2d8ad26-...): engine at high revs + tyres, peak at 17.0 s set mid-S23B.
DRIFT = f'{EPD}/05_AUDIO/SFX/SRC/es_car_drifting_concrete_engines_01.mp3'
s23b = next(x['t'][0] for x in shots if x['id'] == 'S23B')
sfx += [{'type': 'native', 'path': SCR, 'at': round(b2 - 0.5, 3), 'dur': 3.0, 'gain_db': 0, 'src_in': 0.9, 'note': 'screech in, S21P > S23 > S23A'},
        {'type': 'native', 'path': DRIFT, 'at': round(s23b - 0.4, 3), 'dur': 4.2, 'gain_db': 3, 'src_in': 15.4, 'note': 'drift engine redline + tyres, S23B > S23C'}]
# R03 (director 2026-12-02): stiletto click as Allison's black pump lands (S24 frame 19 = 0.79 s into the clip).
# Epidemic Sound 'Footsteps, Human, High Heels, Concrete, Walk, Close' (f6c63bfa-...), single click at 9.19 s.
s24 = next(x for x in shots if x['id'] == 'S24')
sfx.append({'type': 'native', 'path': f'{EPD}/05_AUDIO/SFX/SRC/es_high_heels_concrete_walk_close.mp3',
            'at': round(s24['t'][0] + 0.79 - s24['src_in'] - 0.04, 3), 'dur': 0.4, 'gain_db': 4, 'src_in': 9.15, 'note': 'Allison stiletto click (S24)'})

# Music stem R02 (director 2026-12-02): bed 0 -> h1; heroic cue last 7 s over S21 > S22 > S21P (rings out on the title);
# NO music from the end of S21P to S27 (the drift engine and tyres carry it); heroic cue from its top over S27 > S28 > S29.
XF = 0.4
BED, HER = f'{EP}/05_AUDIO/MUSIC/MAG7_MUSIC_MIAMI_BED_50s_R01.mp3', f'{EP}/05_AUDIO/MUSIC/MAG7_MUSIC_HEROIC_CUE_10s_R01.mp3'
HLEN = 10.031
segs = [  # (file, src_in, timeline_at, length, crescendo?)
    (BED, 0.0, 0.0, h1 + XF, False),
    (HER, HLEN - 7.0, h1, 7.0, True),
    (HER, 0.0, h2, DUR - h2, True),
]
stem = f'{EP}/05_AUDIO/MUSIC/MAG7_MUSIC_STEM_67s_R02.wav'
ins, fl = [], []
for i, (f, a, at_, ln, cres) in enumerate(segs):
    ins += ['-i', f]
    ch = f'[{i}:a]atrim={a}:{a + ln},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo'
    if cres:   # crescendo: -4 dB rising to 0 dB at the cue's 7 s peak (source time), then the cue's own ring-out
        ch += f",volume='pow(10,(-4+4*min(1,(t+{a})/7))/20)':eval=frame"
    ch += f',afade=t=in:d={XF if at_ > 0 else 0.01},afade=t=out:st={ln - XF}:d={XF}' if f == BED else f',afade=t=in:d={XF}'
    if f == HER and at_ + ln >= DUR - 1e-6: ch += f',afade=t=out:st={ln - 0.6}:d=0.6'
    ms = int(round(at_ * 1000)); fl.append(f'{ch},adelay={ms}|{ms}[m{i}]')
fl.append(''.join(f'[m{i}]' for i in range(len(segs))) + f'amix=inputs={len(segs)}:normalize=0,apad=whole_dur={DUR},atrim=0:{DUR}[out]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[out]', '-ar', '48000', stem], check=True)

m = {
    'episode': 8, 'title': 'THE MAGNIFICENT SEVEN', 'version': 'assembly R04 (director 2026-12-02: S04 deleted, S21P cuts in at the crescendo fade ~45.2 s) / R03 (director 2026-12-02: S04 starts at 2.2 s, Sonny rev R02, drift engine, stiletto click) / R02 (director 2026-12-02 tweaks: Linda roll-in rev, Sonny rev muted pending replacement, S22/S28 water R02, no music S21P->S27, drift screech)',
    'frame': [1080, 1920], 'episode_dir': EPD, 'clips_dir': '.', 'overlay_subdir': '06_EDIT/overlays', 'duration_s': DUR,
    'music_file': f'{EPD}/05_AUDIO/MUSIC/MAG7_MUSIC_STEM_67s_R02.wav', 'music_at': 0, 'music_fade_out': [DUR - 0.3, 0.3],
    'music_layout': {'bed_1': [0, round(h1, 3)], 'heroic_tail_7s': [round(h1, 3), round(b2, 3)], 'silence_drift_allison': [round(b2, 3), round(h2, 3)],
                     'heroic_full': [round(h2, 3), DUR]},
    'sfx_cues': sfx,
    'dialogue': [{'id': 'ALLISON_S25', 'file': f'{EPD}/05_AUDIO/VO/MAG7_S25_ALLISON_DID_I_MISS_IT_R01.mp3'},
                 {'id': 'LINDA_S29', 'file': f'{EPD}/05_AUDIO/VO/MAG7_S29_LINDA_DISCREPANCY_R01.mp3'}],
    'audio_edit': {'ALLISON_S25': {'segs': [[0, 1.149]], 'at': round(s25 + 0.5, 3)},
                   'LINDA_S29': {'segs': [[0, 2.116]], 'at': round(s29 + 0.30, 3)}},
    'shots': shots, 'overlays': [], 'captions': [],
    'not_yet_in_mix': [ 'doors (Act III, S24)',
                       'footfalls / heel clicks (Act III)', 'ocean and wind bed'],
}
mp = os.path.join(ROOT, 'manifests/ep08-magnificent-seven.json'); json.dump(m, open(mp, 'w'), indent=1)
missing = [s['file'] for s in shots if not os.path.exists(os.path.join(EP, s['file']))] + \
          [c['path'] for c in sfx if not os.path.exists(os.path.join(ROOT, c['path']))] + \
          [d['file'] for d in m['dialogue'] if not os.path.exists(os.path.join(ROOT, d['file']))]
print('wrote', mp, '| shots', len(shots), '| missing:', missing or 'none')
for s in shots: print(f"{s['t'][0]:6.2f}-{s['t'][1]:6.2f}  {s['id']:8} {s['file'].split('/')[-1]}")
print('revs at', [c['at'] for c in sfx]); print('music', m['music_layout'])
