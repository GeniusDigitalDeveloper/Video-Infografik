"""Slow down a silent screen-recorded tutorial and make it play at a true 60 fps.

Each step (src_start, src_end, film_seconds) is slowed, cropped to the phone screen, motion-interpolated to
60 fps (ffmpeg minterpolate, so slowed footage glides instead of repeating frames), upscaled for 4K and locked
to an exact frame count; steps run 4 at a time, then join with: ffmpeg -f concat -safe 0 -i <out>/list.txt -c copy clip.mp4
Edit SEGS and the crop for each recording (pg-tutorial/: crop=504:1094:106:96).

Usage: python3 -I slow_tutorial_60.py <recording.mp4> <out_dir>"""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
segs = [  # SEGS: (src_start, src_end, film_seconds)(7.6, 10.6, 4.0), (12.8, 15.0, 3.6), (15.0, 17.8, 3.8), (17.8, 23.6, 7.6), (23.6, 24.9, 3.0), (24.9, 28.8, 5.2),
        (28.8, 37.8, 12.0), (37.8, 43.8, 6.0 * 13.6 / 10.3), (44.6, 48.9, 4.3 * 13.6 / 10.3)]
src, out = sys.argv[1], sys.argv[2]
def job(i):
    a, b, d = segs[i]
    n = round(d * 60)
    vf = (f"trim={a}:{b},setpts=(PTS-STARTPTS)*{d / (b - a):.5f},crop=504:1094:106:96,"
          f"minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop_duration=1,"
          f"scale=728:1580:flags=lanczos,setsar=1")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "14",
                    "-preset", "slow", "-pix_fmt", "yuv420p", "-r", "60", f"{out}/s{i}.mp4"], check=True)
    return i, n
with ThreadPoolExecutor(4) as ex:
    for i, n in ex.map(job, range(len(segs))):
        print("seg", i, n, flush=True)
open(f"{out}/list.txt", "w").write("".join(f"file 's{i}.mp4'\n" for i in range(len(segs))))
