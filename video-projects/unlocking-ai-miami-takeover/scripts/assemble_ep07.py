"""Assemble EP07 (Linda) 1080x1920 from episodes/07-linda-legal/timeline.json.

Usage: python3 scripts/assemble_ep07.py <outdir>
Writes: Unlocking_AI_EP07_Linda_Master_9x16.mp4 (captions + title + Linda label + register line),
        Unlocking_AI_EP07_Linda_Clean_9x16.mp4 (no burned-in text),
        Unlocking_AI_EP07_Linda_Dialogue.wav, Unlocking_AI_EP07_Linda_Music_SFX.wav
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_overlays as bo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, "episodes", "07-linda-legal")
W, H, FPS, SR = 1080, 1920, 30, 48000
P = lambda *a: os.path.join(ROOT, *a)


def run(cmd):
    subprocess.run(cmd, check=True)


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


def main(out):
    out = os.path.abspath(out)
    tl = json.load(open(os.path.join(EP, "timeline.json")))
    os.makedirs(out, exist_ok=True)
    work = os.path.join(out, "work"); os.makedirs(work, exist_ok=True)

    # ---- picture: normalise each slot, then concat ----
    t, starts, segs = 0.0, {}, []
    for s in tl["shots"]:
        starts[s["id"]] = t
        seg = os.path.join(work, f"seg_{s['id']}.mp4")
        vf = (f"setpts=(PTS-STARTPTS)/{s.get('speed', 1)},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},"
              f"trim=0:{s['dur']},setpts=PTS-STARTPTS")
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(s.get("in", 0)), "-i", P(s["file"]), "-an", "-vf", vf,
             "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", seg])
        segs.append(seg); t += s["dur"]
    total = round(t, 3)
    lst = os.path.join(work, "list.txt")
    open(lst, "w").write("".join(f"file '{x}'\n" for x in segs))
    pic = os.path.join(work, "picture.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", pic])

    # ---- dialogue stem ----
    ins, fl, lab = [], [], []
    for i, d in enumerate(tl["dialogue"]):
        ins += ["-i", P(d["file"])]
        at = int((starts[d["shot"]] + d["at"]) * 1000)
        fl.append(f"[{i}:a]aformat=sample_rates={SR}:channel_layouts=stereo,volume={d.get('gain_db', 0)}dB,adelay={at}|{at}[d{i}]")
        lab.append(f"[d{i}]")
    fl.append(f"{''.join(lab)}amix=inputs={len(lab)}:normalize=0,apad=whole_dur={total},atrim=0:{total}[dlg]")
    dlg = os.path.join(out, "Unlocking_AI_EP07_Linda_Dialogue.wav")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[dlg]", "-ar", str(SR), dlg])

    # ---- music + sfx stem (music ducked under dialogue) ----
    ins, fl, lab = [], [], []
    n = 0
    for c in tl["sfx"]:
        ins += ["-i", P(c["file"])]
        at = int((starts[c["shot"]] + c["at"]) * 1000)
        fo = max(c["dur"] - c.get("fade_out", 0.4), 0)
        fl.append(f"[{n}:a]atrim={c.get('src_in', 0)}:{c.get('src_in', 0) + c['dur']},asetpts=PTS-STARTPTS,"
                  f"aformat=sample_rates={SR}:channel_layouts=stereo,volume={c['gain_db']}dB,"
                  f"afade=t=in:d={c.get('fade_in', 0.05)},afade=t=out:st={fo}:d={c.get('fade_out', 0.4)},adelay={at}|{at}[s{n}]")
        lab.append(f"[s{n}]"); n += 1
    mu = tl["music"]
    ins += ["-i", P(mu["file"])]
    mend = mu["end_at"]
    fl.append(f"[{n}:a]aformat=sample_rates={SR}:channel_layouts=stereo,volume={mu['gain_db']}dB,atrim=0:{mend},"
              f"afade=t=out:st={mend - mu['fade_out']}:d={mu['fade_out']},adelay={int(mu.get('start_at', 0) * 1000)}|{int(mu.get('start_at', 0) * 1000)},apad=whole_dur={total}[mraw]")
    n += 1
    ins += ["-i", dlg]
    fl.append(f"[{n}:a]asplit=1[sc]")
    fl.append(f"[mraw][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[mduck]")
    fl.append(f"{''.join(lab)}[mduck]amix=inputs={len(lab) + 1}:normalize=0,apad=whole_dur={total},atrim=0:{total}[ms]")
    ms = os.path.join(out, "Unlocking_AI_EP07_Linda_Music_SFX.wav")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[ms]", "-ar", str(SR), ms])

    mix = os.path.join(work, "mix.wav")
    run(["ffmpeg", "-v", "error", "-y", "-i", dlg, "-i", ms, "-filter_complex",
         "[0:a][1:a]amix=inputs=2:normalize=0,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5:LRA=9[a]", "-map", "[a]", "-ar", str(SR), mix])

    # ---- clean ----
    clean = os.path.join(out, "Unlocking_AI_EP07_Linda_Clean_9x16.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "17",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", str(total), "-movflags", "+faststart", clean])

    # ---- master overlays ----
    ov = []
    bo.title(os.path.join(work, "title.png")); ov.append((os.path.join(work, "title.png"), *tl["title_t"]))
    bo.employee_lt(os.path.join(work, "linda_lt.png"), "LINDA", "AI LEGAL ASSISTANT")
    a = starts[tl["linda_lt"]["shot"]] + tl["linda_lt"]["at"]; ov.append((os.path.join(work, "linda_lt.png"), a, a + tl["linda_lt"]["dur"]))
    for i, c in enumerate(tl["captions"]):
        f = os.path.join(work, f"cap{i}.png"); bo.caption(c["text"], f)
        a = starts[c["shot"]] + c["at"]; ov.append((f, a, a + c["dur"]))
    if tl.get("endcard"):  # series end card (Unlocking AI Challenge) from the event pack
        e = tl["endcard"]; ev = json.load(open(P(e["event"])))["end_card"]
        m = {"end_card": {"lines": ["UNLOCKING AI CHALLENGE", "BUILD AN AI-AMPLIFIED BUSINESS", ev.get("event_line"),
                                    ev.get("date_line"), ev.get("time_line"), ev.get("format_line")],
                          "registration": ev["registration"], **({"promo": ev["promo"]} if ev.get("promo") and e.get("promo", True) else {})}}
        f = os.path.join(work, "endcard.png"); bo.endcard(m, f)
        a = starts[e["shot"]] + e["at"]; ov.append((f, a, total))
    elif tl.get("register"):
        r = tl["register"]; f = os.path.join(work, "register.png")
        from PIL import Image
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bo.label(img, W // 2, r["y"], r["text"], bo.font(bo.ANTON, 44), bo.WHITE, bg=bo.PINK, skew=-0.08)
        img.save(f); a = starts[r["shot"]] + r["at"]; ov.append((f, a, total))
    ins, fl, last = ["-i", pic], [], "0:v"
    for i, (f, a, b) in enumerate(ov):
        ins += ["-i", f]
        fl.append(f"[{last}][{i + 1}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[v{i}]"); last = f"v{i}"
    master = os.path.join(out, "Unlocking_AI_EP07_Linda_Master_9x16.mp4")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-i", mix, "-filter_complex", ";".join(fl), "-map", f"[{last}]",
         "-map", f"{len(ov) + 1}:a", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k",
         "-t", str(total), "-movflags", "+faststart", master])
    for f in (master, clean, dlg, ms):
        print(os.path.basename(f), round(dur(f), 2))
    print("timeline total", total)


if __name__ == "__main__":
    main(sys.argv[1])
