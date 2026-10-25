import { staticFile } from "remotion";
import type { SceneSpec, VideoSpec, VoiceTiming } from "./types";

// Jeda sebelum suara mula (kad masuk dulu) dan selepas suara habis (termasuk masa kad keluar).
export const VOICE_LEAD = 0.35;
export const VOICE_TAIL = 0.8;

export const narrationOf = (scene: SceneSpec) => scene.voice ?? scene.captions.map((c) => c.text).join(" ");

// Gabungkan public/voice/<id>/timing.json (jika ada) ke dalam babak: audio, tempoh dan masa sari kata.
// Babak yang teksnya sudah berubah sejak suara dijana kekal tanpa suara.
export const withVoice = async (video: VideoSpec): Promise<VideoSpec> => {
  let timing: VoiceTiming;
  try {
    const res = await fetch(staticFile(`voice/${video.id}/timing.json`));
    if (!res.ok) return video;
    timing = await res.json();
  } catch {
    return video;
  }
  return {
    ...video,
    scenes: video.scenes.map((scene, i) => {
      const v = timing.scenes[i];
      if (!v || v.text !== narrationOf(scene)) return scene;
      return {
        ...scene,
        audio: v.audio,
        duration: VOICE_LEAD + v.duration + VOICE_TAIL,
        captions: v.captions.map((c) => ({ text: c.text, at: VOICE_LEAD + c.at })),
      };
    }),
  };
};
