import subprocess, re, numpy as np, wave, json, sys
SR=48000
EQ={'O':'highpass=f=70,treble=g=3:f=3000:w=0.7','R':'highpass=f=70,bass=g=5:f=140:w=0.7,equalizer=f=2500:t=q:w=1:g=-2,treble=g=-3:f=3500:w=0.7'}
import os
B=os.environ.get('SRCDIR','.')
SRC={'O':B+'/src/raw.mov','R':B+'/src2/rec2.bin'}
# (sumber, mula, tamat, senyap_sebelum)
PIECES=[('O',1.10,34.30,0.0),
        ('R',1.40,26.25,0.55),     # 124 rakaman baru hingga ...ٱلْمَلَـٰٓئِكَةِ (hentian ة)
        ('O',55.38,75.60,0.0),     # مُنزَلِينَ dari rakaman lama (munzalin) + 125
        ('O',76.50,105.40,0.0),('O',106.50,121.95,0.0),
        ('R',67.80,137.85,0.55),   # 128-131 rakaman baru
        ('R',142.15,152.95,0.6)]   # 132: bacaan kedua sahaja (bacaan pertama 'warasul' dibuang)
def load(src,a,b):
  raw=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',SRC[src],'-vn','-ac','1','-ar',str(SR),'-af',EQ[src],'-f','f32le','-'],capture_output=True,check=True).stdout
  return np.frombuffer(raw,np.float32).astype(np.float64)
def lufs(x):
  p=subprocess.run(['ffmpeg','-v','info','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-af','ebur128','-f','null','-'],input=x.tobytes(),capture_output=True)
  return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',p.stderr.decode())[-1])
# normalise ikut sumber (kekalkan dinamik dalam setiap sumber)
segs=[load(s,a,b) for s,a,b,_ in PIECES]
gain={}
for s in 'OR':
  cat=np.concatenate([x for x,(src,*_ ) in zip(segs,PIECES) if src==s]); L=lufs(cat); gain[s]=10**((-18-L)/20); print(s,'LUFS',L)
out=[];t=0.0;mapping=[]
fade=int(0.02*SR)
for x,(s,a,b,gap) in zip(segs,PIECES):
  if gap: out.append(np.zeros(int(gap*SR))); t+=gap
  y=x*gain[s]; y[:fade]*=np.linspace(0,1,fade); y[-fade:]*=np.linspace(1,0,fade)
  mapping.append(dict(src=s,a=a,b=b,o=round(t,4))); out.append(y); t+=len(y)/SR
dry=np.concatenate(out+[np.zeros(int(2.5*SR))])
# --- gema dewan tilawah: IR sintetik (pantulan awal + ekor RT60 ~1.7s) ---
rng=np.random.default_rng(7); n=int(2.2*SR); tt=np.arange(n)/SR
def ir(seed):
  r=np.random.default_rng(seed); h=r.standard_normal(n)*np.exp(-6.91*tt/1.7)
  h[:int(0.03*SR)]=0
  k=np.ones(6)/6; h=np.convolve(h,k,'same')            # gelapkan sedikit
  for d,g in [(0.019,0.55),(0.031,0.45),(0.047,0.38),(0.063,0.30),(0.089,0.24),(0.121,0.18)]:
    h[int((d+(seed%3)*0.002)*SR)]+=g*(1 if r.random()>.5 else -1)
  return h/np.sqrt(np.sum(h**2))
def conv(x,h):
  N=1<<int(np.ceil(np.log2(len(x)+len(h)))); return np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h,N),N)[:len(x)]
WET=float(sys.argv[1]) if len(sys.argv)>1 else 0.30
L=dry+WET*conv(dry,ir(1)); R=dry+WET*conv(dry,ir(2))
# gema jelas (slapback ~260ms, -17dB) ala dewan
d=int(0.26*SR); g=10**(-17/20)
for ch in (L,R): ch[d:]+=g*dry[:-d]
st=np.stack([L,R],1); st/=np.max(np.abs(st))*1.05
with wave.open(B+'/mix_dry_rev.wav','wb') as w:
  w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
json.dump(dict(pieces=mapping,total=round(t,3)),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pieces.json'),'w'),indent=1); print(mapping,t)
