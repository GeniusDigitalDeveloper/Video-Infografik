import json, subprocess, sys
S=sys.argv[1]; P=sys.argv[2]
sil=[(0.02,1.08),(4.02,4.46),(6.06,6.46),(10.62,11.44),(19.16,20.28),(23.62,24.96),(25.56,26.92),(28.92,30.08),(31.52,32.06),(38.34,38.78),(41.82,42.76),(53.10,53.52),(55.82,57.18),(60.18,60.74),(65.84,66.84),(69.90,70.48),(72.98,73.40),(75.72,76.30),(77.42,77.94),(83.42,84.88),(87.68,88.54),(89.46,89.94),(93.52,94.04),(94.86,95.88),(100.72,102.28),(110.32,110.92),(115.80,116.48),(117.56,118.52),(122.24,122.88),(124.08,124.94),(126.46,127.50),(129.66,130.28),(132.42,132.94),(137.88,138.76),(143.82,144.78),(146.98,148.42),(151.84,152.24)]
# breathing room around the ayah
long={(55.82,57.18):0.5,(60.18,60.74):0.45,(65.84,66.84):0.55,(75.72,76.30):0.45}
cuts=[]
for a,b in sil:
    keep=long.get((a,b),0.24)
    if a<0.1: cuts.append((0.0,b-0.15)); continue
    if b-a<=keep+0.05: continue
    lead=min(0.13,keep/2)
    cuts.append((a+lead,b-(keep-lead)))
# repeated "ketahuilah" (first take) + silence before it
cuts.append((104.74+0.13,107.14))
END=157.18+0.35
cuts.sort()
keep=[];t=0.0
for a,b in cuts:
    if a>t: keep.append((t,a))
    t=max(t,b)
keep.append((t,END))
json.dump(keep,open(f'{S}/src/keep.json','w'))
tot=sum(b-a for a,b in keep); print('segments',len(keep),'new length',round(tot,2))
F=0.012
parts=[];labels=[]
for i,(a,b) in enumerate(keep):
    parts.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d={F},afade=t=out:st={b-a-F:.3f}:d={F}[s{i}]")
    labels.append(f"[s{i}]")
fc=';'.join(parts)+';'+''.join(labels)+f"concat=n={len(keep)}:v=0:a=1[out]"
open(f'{S}/src/fc.txt','w').write(fc)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{S}/src/voice48k.wav','-filter_complex_script',f'{S}/src/fc.txt','-map','[out]','-ar','48000','-ac','2',f'{S}/src/voice_cut.wav'],check=True)
