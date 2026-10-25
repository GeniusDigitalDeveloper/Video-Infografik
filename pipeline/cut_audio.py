"""Remove [start, end] spans from an audio file with 12 ms fades at every splice.

Usage: python3 -I cut_audio.py <in.wav> <out.wav> '[[a,b],[c,d]]'"""
import sys, json, subprocess
src, out, cuts = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode())
keep, t = [], 0.0
for a, b in sorted(cuts):
    keep.append((t, a)); t = b
keep.append((t, dur))
F = 0.012
parts = [f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d={F},afade=t=out:st={b-a-F:.3f}:d={F}[s{i}]" for i, (a, b) in enumerate(keep)]
fc = ";".join(parts) + ";" + "".join(f"[s{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[out]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[out]", out], check=True)
print("removed", round(sum(b - a for a, b in cuts), 2), "s")
