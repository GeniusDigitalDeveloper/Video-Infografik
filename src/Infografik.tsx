import React from "react";
import { AbsoluteFill, Sequence } from "remotion";
import { Background } from "./components/Background";
import { useFontsReady } from "./fonts";
import { OVERLAP, Scene } from "./Scene";
import { VIDEO } from "./theme";
import type { SceneSpec, VideoSpec } from "./types";

export const sceneFrames = (s: SceneSpec) => Math.round(s.duration * VIDEO.fps);

export const totalFrames = (scenes: SceneSpec[]) =>
  scenes.reduce((sum, s) => sum + sceneFrames(s), 0) - OVERLAP * Math.max(scenes.length - 1, 0);

export const Infografik: React.FC<VideoSpec> = ({ scenes }) => {
  useFontsReady();
  let from = 0;
  return (
    <AbsoluteFill>
      <Background />
      {scenes.map((scene, i) => {
        const duration = sceneFrames(scene);
        const start = from;
        from += duration - OVERLAP;
        return (
          <Sequence key={i} from={start} durationInFrames={duration} name={`${i + 1}. ${scene.title}`}>
            <Scene scene={scene} index={i} durationInFrames={duration} isLast={i === scenes.length - 1} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
