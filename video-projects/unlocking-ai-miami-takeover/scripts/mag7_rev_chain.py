"""MAG7 rev chain (director, 2026-11-30): each car's engine rev sounds the moment the car before it parks.

  Linda's Aston rev  -> plays in S05 and makes Noelle turn; Linda rolls in (S06) and parks at 1.65 s
  Walter's GT3 rev   -> starts when Linda parks;   Walter rolls in (S07) and parks
  Penny's Lotus rev  -> starts when Walter parks;  ... and so on through Rachel (S12)
  After Rachel parks: no rev (Act III footsteps begin).

TEMP sound: trimmed revs from the Epidemic Sound library via Higgsfield (stand-ins of a similar
engine type, not these cars; blocker B10). They lock the timing only; character-matched engines
replace them at GATE 05. Sources and trims are listed in REVS below and in the cue sheet.

Writes 05_AUDIO/ENGINES/TEMP/MAG7_REV_<CAR>_TEMP_R01.wav (one trimmed rev each),
05_AUDIO/ENGINES/MAG7_REV_CHAIN_S05-S12_TEMP_R01.wav (the chain, starting at S05 = 0:10)
and a preview: S05 storyboard frames (2 s) + the post-built S06-S12 roll-ins with the chain.
Optional: a generated S05 clip as the 2nd argument replaces the two storyboard stills with the clip's first
2 s (the S05 slot), so the rev and Noelle's turn can be judged together; the output is named after the clip.
Usage: python3 scripts/mag7_rev_chain.py <folder with the downloaded library mp3s> [S05 clip]"""
import os, sys, subprocess
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes/08-magnificent-seven')
SR, SLOT, PARK, LEN, FADE = 48000, 2.0, 1.65, 2.4, 0.45
# car, shot it arrives in, source file, library id, trim start (s), stand-in engine
REVS = [
    ('LINDA_ASTON',    6, 'linda_v12.mp3',     'c213d7ce-5fb5-432d-993e-162eb37f247e', 0.7,  'BMW E38 (V12) exterior revving'),
    ('WALTER_GT3',     7, 'walter_hirpm.mp3',  'f2a0419b-b5ef-45b9-9dc7-58c630f399c5', 1.6,  'drag-race car, high-RPM revs'),
    ('PENNY_LOTUS',    8, 'penny_v6.mp3',      '158ac988-fd88-447e-b671-7e120339f7e4', 2.3,  'Audi TT 2006 (V6) revving, exhaust'),
    ('STAN_BUGATTI',   9, 'stan_tt_v8.mp3',    '2e3eb246-edfe-4de0-b62a-29e386c14ed9', 2.5,  'BMW M5 F10 (twin-turbo V8) revving'),
    ('SONNY_MCLAREN', 10, 'sonny_turbo.mp3',   'd09cb33e-c824-419d-82ab-fc672a7193d8', 16.5, 'rallycross supercar revs, backfire'),
    ('EVA_ROLLS',     11, 'eva_smooth.mp3',    '2e76f470-89d7-4d39-ad5e-0cb068273232', 5.3,  'Porsche Macan S revs (smooth)'),
    ('RACHEL_LAMBO',  12, 'rachel_scream.mp3', '567af99b-7538-4703-b88e-9bb56a8617ef', 27.2, 'Mazda RX-8 RENESIS rev (high-revving)'),
]
LINDA_IN_S05 = 0.3            # seconds into S05: the rev that makes Noelle turn
SEQ = 'MAG7_S06-S12_POSTBUILT_SEQ_R03.mp4'                 # post-built roll-ins to preview over
PREVIEW = 'MAG7_S05-S12_POSTBUILT_REVS_PREVIEW_R03.mp4'

def load(path, start, dur):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(start), '-t', str(dur), '-i', path, '-ac', '2',
                          '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

def shape(x):
    n = len(x); t = np.arange(n) / SR
    env = np.clip(t / 0.04, 0, 1) * np.clip((n / SR - t) / FADE, 0, 1)
    x = x * env[:, None]
    rms = np.sqrt((x ** 2).mean()) + 1e-9
    x = x * (0.18 / rms)                                   # level-match the revs
    pk = np.abs(x).max(); x *= min(1.0, 0.89 / pk)         # keep peaks under -1 dBFS
    return x

def pan_right(x, amount=0.45):
    """The next car is off-screen right: lean the rev right, drifting to centre as it arrives."""
    n = len(x); p = amount * (1 - np.linspace(0, 1, n))     # 0 = centre
    l = np.cos((0.25 + p / 4) * np.pi) / np.cos(np.pi / 4); r = np.sin((0.25 + p / 4) * np.pi) / np.sin(np.pi / 4)
    m = x.mean(1); return np.stack([m * l, m * r], 1) * 0.85

def wav(path, x):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                    '-c:a', 'pcm_s16le', path], input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)

if __name__ == '__main__':
    src = sys.argv[1]
    tmp = os.path.join(EP, '05_AUDIO/ENGINES/TEMP'); os.makedirs(tmp, exist_ok=True)
    total = SLOT + 7 * SLOT                                 # S05 + S06..S12, chain starts at 0:10
    mix = np.zeros((int(total * SR) + SR, 2), np.float32)
    for name, shot, f, _, st, _ in REVS:
        x = pan_right(shape(load(os.path.join(src, f), st, LEN)))
        wav(os.path.join(tmp, f'MAG7_REV_{name}_TEMP_R01.wav'), x)
        at = LINDA_IN_S05 if shot == 6 else SLOT * (shot - 6) + PARK   # previous car parks
        i = int(at * SR); mix[i:i + len(x)] += x
        print(f'{name:14s} S{shot:02d}  rev at {at + 10:5.2f}s in the film ({at:4.2f}s into the preview)')
    mix = mix[:int(total * SR)]
    mix *= min(1.0, 0.89 / np.abs(mix).max())
    chain = os.path.join(EP, '05_AUDIO/ENGINES/MAG7_REV_CHAIN_S05-S12_TEMP_R01.wav'); wav(chain, mix)
    # preview video: S05 START 1 s + END 1 s (storyboard stills), then the post-built roll-ins
    pb = os.path.join(EP, '04_GENERATED_CLIPS/post_built')
    s5 = [os.path.join(EP, '02_STORYBOARD/ACT_01/MAG7_SHOT_05_START_R03.png'),
          os.path.join(EP, '02_STORYBOARD/ACT_01/MAG7_SHOT_05_END_R02.png')]
    s05 = sys.argv[2] if len(sys.argv) > 2 else None
    if s05:                                                 # generated S05 clip, first 2 s (the S05 slot)
        tag = os.path.basename(s05).replace('MAG7_SHOT_S05_', '').replace('.mp4', '')
        out = os.path.join(EP, '04_GENERATED_CLIPS/model_test', PREVIEW.replace('POSTBUILT_REVS', f'REVS_S05-{tag}'))
        ins = ['-t', str(SLOT), '-i', s05]
        flt = ('[0:v]scale=752:1344,setsar=1,fps=24[a];[1:v]fps=24,setsar=1[c];[a][c]concat=n=2:v=1:a=0[v]')
        amap = '2:a'
    else:
        out = os.path.join(pb, PREVIEW)
        ins = ['-loop', '1', '-t', '1', '-i', s5[0], '-loop', '1', '-t', '1', '-i', s5[1]]
        flt = ('[0:v]scale=752:1344,setsar=1,fps=24[a];[1:v]scale=752:1344,setsar=1,fps=24[b];'
               '[2:v]fps=24,setsar=1[c];[a][b][c]concat=n=3:v=1:a=0[v]')
        amap = '3:a'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-i', os.path.join(pb, SEQ), '-i', chain,
                    '-filter_complex', flt, '-map', '[v]', '-map', amap, '-c:v', 'libx264', '-crf', '18',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    print(out)
