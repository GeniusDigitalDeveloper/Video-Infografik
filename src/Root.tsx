import React from "react";
import { Composition } from "remotion";
import { Infografik, totalFrames } from "./Infografik";
import { VIDEO } from "./theme";
import type { VideoSpec } from "./types";
import { videos } from "./videos";
import { withVoice } from "./voice";

// Setiap video dalam src/videos/index.ts didaftarkan sebagai satu komposisi (id = nama render).
export const RemotionRoot: React.FC = () => (
  <>
    {videos.map((v) => (
      <Composition
        key={v.id}
        id={v.id}
        component={Infografik}
        width={VIDEO.width}
        height={VIDEO.height}
        fps={VIDEO.fps}
        durationInFrames={totalFrames(v.scenes)}
        defaultProps={v}
        calculateMetadata={async ({ props }: { props: VideoSpec }) => {
          const voiced = await withVoice(props);
          return { durationInFrames: totalFrames(voiced.scenes), props: voiced };
        }}
      />
    ))}
  </>
);
