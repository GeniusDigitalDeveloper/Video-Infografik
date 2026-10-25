# Voice pipeline

Turns a raw recording (any video/audio) into the clean voice track an infographic film is
timed against. Run the Python scripts with `python3 -I` and keep downloads and scratch files
outside the repo (e.g. the session scratchpad).

```bash
# 0. tools (once per container)
pip install --break-system-packages --prefer-binary faster-whisper
pip install --break-system-packages --prefer-binary torch --index-url https://download.pytorch.org/whl/cpu
pip install --break-system-packages --prefer-binary transformers soundfile scipy

# 1. get the audio (Drive link shared "anyone with the link")
curl -sSL -o src.mov "https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t"
ffmpeg -i src.mov -vn -ac 1 -ar 16000 voice16k.wav
ffmpeg -i src.mov -vn -ac 2 -ar 48000 voice48k.wav

# 2. transcribe (Malay; Quran recitation: re-run that span with lang=ar to read the ayah)
python3 -I transcribe.py voice16k.wav transcript.json medium ms

# 3. shorten pauses (>0.28 s → 0.24 s; keep ~0.5 s around an ayah by hand) and cut repeats
python3 -I find_pauses.py voice16k.wav > pauses.json      # edit: add repeated-phrase spans
python3 -I cut_audio.py voice48k.wav voice_cut.wav "$(cat pauses.json)"

# 4. fillers: "emm / aaa / eee / haa / okey"
./clean_voice.sh voice_cut.wav voice_tmp
python3 -I transcribe.py voice_tmp_16k.wav words.json
python3 -I find_fillers.py voice_tmp_16k.wav words.json   # candidates, each re-heard
python3 -I split_filler.py voice_tmp_16k.wav 2.45,3.62    # exact word/filler boundary
python3 -I cut_audio.py voice_cut.wav voice_cut2.wav '[[2.78,3.30], ...]'
#    re-transcribe around each splice and read it: it must sound like one sentence

# 5. final clean voice → <project>/assets/audio/voice.mp3
./clean_voice.sh voice_cut2.wav voice

# 6. music bed (no HeyGen account: local MusicGen)
python3 -I musicgen.py seed.wav "calm premium ambient corporate background music, soft warm synth pads, gentle felt piano arpeggio, light subtle pulse, elegant and minimal, no drums, no vocals, 80 bpm" 29
python3 -I loop_music.py seed.wav bgm_raw.wav <film seconds>
ffmpeg -i bgm_raw.wav -af "highpass=f=60,loudnorm=I=-18:TP=-2" -ar 48000 -ac 2 bgm.wav   # → assets/audio/bgm.mp3
```

Notes
- Whisper does not write fillers even when prompted; `find_fillers.py` finds them acoustically
  (voiced but untranscribed, or a word held > 0.75 s) and re-hears each one.
- If fillers are cut after the scenes were timed, list the cuts (as-written timeline) in the
  film's `Film(cuts=...)`: the kit remaps every scene and SFX time onto the edited voice.
- `split_filler.py`/`cut_audio.py` assume 16 kHz mono / any WAV respectively.
