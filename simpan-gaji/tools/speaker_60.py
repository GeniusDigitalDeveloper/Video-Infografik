# Usage: python3 -I speaker_60.py <clean.mp4> <out_dir> [segment indices]; join: ffmpeg -f concat -safe 0 -i <out>/list.txt -c copy
"""Speaker footage for simpan-gaji: same cuts as the voice, studio-light grade, alternate punch-in, 60 fps."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
src, out = sys.argv[1], sys.argv[2]
segs = [(0, 5.76, 0), (6.02, 9.30, 1), (10.30, 12.86, 0), (13.18, 20.48, 1),  # (start, end, punch-in)
        (20.72, 32.0, 0), (32.0, 44.0, 0), (44.0, 56.0, 0), (56.0, 67.2, 0)]
GRADE = ("eq=gamma=1.22:contrast=1.08:saturation=1.10:brightness=0.03,"
         "curves=m='0/0 0.2/0.27 0.5/0.58 0.8/0.86 1/0.98',colortemperature=temperature=5600:mix=0.3,"
         "colorbalance=gm=-0.04:gh=-0.02")
def job(i):
    a, b, z = segs[i]
    n = round((b - a) * 60)
    crop = "crop=667:1185:27:40," if z else ""
    vf = (f"trim={a}:{b},setpts=PTS-STARTPTS,{crop}{GRADE},"
          f"minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop_duration=1,"
          f"scale=1080:1920:flags=lanczos,unsharp=5:5:0.4:5:5:0,setsar=1")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "16",
                    "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "60", f"{out}/s{i}.mp4"], check=True)
    return i, n
with ThreadPoolExecutor(8) as ex:
    for i, n in ex.map(job, [int(a) for a in sys.argv[3:]] or range(len(segs))):
        print("seg", i, n, flush=True)
open(f"{out}/list.txt", "w").write("".join(f"file 's{i}.mp4'\n" for i in range(len(segs))))
