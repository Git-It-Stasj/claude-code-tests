"""MAG7 engine test: 3-up comparison reel of S01-S05 (Seedance 2.0 | Seedance 2.5 | Kling 4.0, all 720p).
Each shot plays its three versions side by side, same start, labelled; shots run back to back in order.
Writes 04_GENERATED_CLIPS/model_test/MAG7_S01-S05_ENGINE_COMPARE_T01.mp4 (silent: generate_audio was off).
Usage: python3 scripts/mag7_model_compare.py"""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MT = os.path.join(ROOT, 'episodes/08-magnificent-seven/04_GENERATED_CLIPS/model_test')
FONT = os.path.join(ROOT, 'templates/fonts/Anton-Regular.ttf')
MODELS = [('seedance_2_0', 'SEEDANCE 2.0'), ('seedance_2_5', 'SEEDANCE 2.5'), ('kling4_0', 'KLING 4.0')]
W, H = 480, 854
OUT = os.path.join(MT, 'MAG7_S01-S05_ENGINE_COMPARE_T01.mp4')

def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)

parts = []
for s in range(1, 6):
    ins, f = [], []
    for i, (m, lab) in enumerate(MODELS):
        ins += ['-i', os.path.join(MT, f'MAG7_SHOT_S{s:02d}_{m}_T01.mp4')]
        f.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=24,"
                 f"drawtext=fontfile={FONT}:text='{lab}':x=(w-tw)/2:y=24:fontsize=34:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=10[v{i}]")
    f.append(f"[v0][v1][v2]hstack=3,drawtext=fontfile={FONT}:text='S{s:02d}':x=24:y=h-70:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=10[o]")
    p = os.path.join(MT, f'.cmp_S{s:02d}.mp4'); parts.append(p)
    run(*ins, '-filter_complex', ';'.join(f), '-map', '[o]', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-an', p)
lst = os.path.join(MT, '.cmp_list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
run('-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', OUT)
for p in parts + [lst]: os.remove(p)
print(OUT)
