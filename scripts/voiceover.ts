// Jana suara latar ElevenLabs untuk satu video dan selaraskan masa sari kata.
//
//   npm run voiceover -- <slug>
//
// Hasil: public/voice/<slug>/scene-N.mp3 + timing.json. Babak yang teksnya tak
// berubah tidak dijana semula (jimat kuota).
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { videos } from "../src/videos";
import type { SceneSpec, VoiceTiming } from "../src/types";
import { narrationOf } from "../src/voice";

// Brian (suara bawaan, boleh guna pelan free). Faizal "Wc6X61hTD7yucJMheuLN" (Bahasa Melayu)
// ialah suara library yang perlukan pelan berbayar ElevenLabs.
const VOICE_ID = process.env.ELEVENLABS_VOICE_ID ?? "nPczCjzI2devNBz1zQrb";
const MODEL_ID = process.env.ELEVENLABS_MODEL_ID ?? "eleven_multilingual_v2";

type Alignment = {
  characters: string[];
  character_start_times_seconds: number[];
  character_end_times_seconds: number[];
};

const tts = async (text: string) => {
  const key = process.env.ELEVENLABS_API_KEY;
  if (!key) throw new Error("ELEVENLABS_API_KEY tiada dalam environment.");
  const res = await fetch(
    `https://api.elevenlabs.io/v1/text-to-speech/${VOICE_ID}/with-timestamps?output_format=mp3_44100_128`,
    {
      method: "POST",
      headers: { "xi-api-key": key, "content-type": "application/json" },
      body: JSON.stringify({
        text,
        model_id: MODEL_ID,
        voice_settings: { stability: 0.5, similarity_boost: 0.8, style: 0.2, use_speaker_boost: true },
      }),
    },
  );
  if (!res.ok) throw new Error(`ElevenLabs ${res.status}: ${await res.text()}`);
  const data = (await res.json()) as { audio_base64: string; alignment: Alignment };
  return { audio: Buffer.from(data.audio_base64, "base64"), alignment: data.alignment };
};

// Seragamkan kelantangan ke -16 LUFS (tahap biasa Reels/TikTok). Langkau jika ffmpeg tiada.
const normalize = (file: string) => {
  const tmp = `${file}.tmp.mp3`;
  try {
    execFileSync("ffmpeg", ["-v", "error", "-y", "-i", file, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", "-b:a", "128k", tmp]);
    fs.renameSync(tmp, file);
  } catch {
    fs.rmSync(tmp, { force: true });
    console.warn("ffmpeg tiada atau gagal: kelantangan tidak diseragamkan.");
  }
};

// Masa mula setiap sari kata = masa aksara pertamanya dalam naratif.
const captionTimes = (scene: SceneSpec, narration: string, al: Alignment, duration: number) => {
  let cursor = 0;
  return scene.captions.map((c, i) => {
    const idx = narration.indexOf(c.text, cursor);
    if (idx < 0) return { text: c.text, at: (duration * i) / scene.captions.length };
    cursor = idx + c.text.length;
    return { text: c.text, at: al.character_start_times_seconds[idx] ?? 0 };
  });
};

const main = async () => {
  const slug = process.argv[2];
  const video = videos.find((v) => v.id === slug);
  if (!video) throw new Error(`Video "${slug}" tiada. Pilihan: ${videos.map((v) => v.id).join(", ")}`);

  const dir = path.join("public", "voice", slug);
  fs.mkdirSync(dir, { recursive: true });
  const timingPath = path.join(dir, "timing.json");
  const old: VoiceTiming | null = fs.existsSync(timingPath) ? JSON.parse(fs.readFileSync(timingPath, "utf8")) : null;

  const scenes: VoiceTiming["scenes"] = [];
  for (const [i, scene] of video.scenes.entries()) {
    const text = narrationOf(scene);
    const hash = createHash("sha1").update(`${VOICE_ID}|${MODEL_ID}|${text}`).digest("hex").slice(0, 12);
    const file = `scene-${i + 1}.mp3`;
    const prev = old?.scenes[i];
    if (prev?.hash === hash && fs.existsSync(path.join(dir, file))) {
      console.log(`Babak ${i + 1}: tiada perubahan, guna semula.`);
      scenes.push(prev);
      continue;
    }
    console.log(`Babak ${i + 1}: menjana (${text.length} aksara)...`);
    const { audio, alignment } = await tts(text);
    fs.writeFileSync(path.join(dir, file), audio);
    normalize(path.join(dir, file));
    const duration = alignment.character_end_times_seconds.at(-1) ?? 0;
    scenes.push({
      hash,
      text,
      audio: `voice/${slug}/${file}`,
      duration,
      captions: captionTimes(scene, text, alignment, duration),
    });
  }

  const timing: VoiceTiming = { voiceId: VOICE_ID, modelId: MODEL_ID, scenes };
  fs.writeFileSync(timingPath, JSON.stringify(timing, null, 2) + "\n");
  console.log(`Siap: ${timingPath}`);
};

main().catch((e) => {
  console.error(e instanceof Error ? e.message : e);
  process.exit(1);
});
