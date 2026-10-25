"""Generate a music seed locally with MusicGen-small (CPU, ~2.5 min for 29 s).

Usage: python3 -I musicgen.py <out.wav> "<mood prompt>" <seconds<=29>"""
import sys, torch, numpy as np, soundfile as sf
from transformers import AutoProcessor, MusicgenForConditionalGeneration
torch.manual_seed(7)
out=sys.argv[1]; prompt=sys.argv[2]; secs=float(sys.argv[3])
torch.set_num_threads(4)
p=AutoProcessor.from_pretrained("facebook/musicgen-small")
m=MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")
inp=p(text=[prompt],padding=True,return_tensors="pt")
tok=int(secs*50)
with torch.no_grad():
    a=m.generate(**inp,max_new_tokens=tok,do_sample=True,guidance_scale=3.0)
sr=m.config.audio_encoder.sampling_rate
sf.write(out,a[0,0].numpy(),sr); print('ok',sr,a.shape)
