import React from "react";
import { Html5Audio, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { TornPaper } from "./components/TornPaper";
import { CaptionPill, Headline, Kicker, SceneNumber } from "./components/Text";
import { colors } from "./theme";
import type { SceneSpec } from "./types";
import { VOICE_LEAD } from "./voice";
import { VisualView } from "./visuals/Visuals";

export const CARD = { left: 50, top: 300, width: 980, height: 1050 };
// Bilangan frame babak bertindih semasa kad lama keluar dan kad baru masuk.
export const OVERLAP = 12;

export const Scene: React.FC<{ scene: SceneSpec; index: number; durationInFrames: number; isLast: boolean }> = ({
  scene,
  index,
  durationInFrames,
  isLast,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = spring({ frame, fps, config: { damping: 15, stiffness: 95 } });
  const exitStart = durationInFrames - OVERLAP;
  const exit = isLast ? 0 : interpolate(frame, [exitStart, durationInFrames], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const exitEased = exit * exit;

  const tx = interpolate(exitEased, [0, 1], [0, -1250]);
  const ty = interpolate(enter, [0, 1], [1500, 0]);
  const rot = interpolate(enter, [0, 1], [7, -0.6]) + interpolate(exitEased, [0, 1], [0, -10]);

  // Sari kata semasa = yang terakhir sudah sampai masanya.
  const current = [...scene.captions].reverse().find((c) => frame >= Math.round(c.at * fps));
  const captionHide = isLast ? 0 : interpolate(frame, [exitStart - 6, exitStart + 2], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <>
      {scene.audio && (
        <Sequence from={Math.round(VOICE_LEAD * fps)} name="Suara">
          <Html5Audio src={staticFile(scene.audio)} />
        </Sequence>
      )}
      <div
        style={{
          position: "absolute",
          left: CARD.left,
          top: CARD.top,
          width: CARD.width,
          height: CARD.height,
          transform: `translate(${tx}px, ${ty}px) rotate(${rot}deg)`,
          transformOrigin: "50% 100%",
        }}
      >
        <TornPaper width={CARD.width} height={CARD.height} color={colors.paper} seed={`kad-${index}`} jag={10} shadow>
          <Tape />
          <div style={{ position: "absolute", left: 78, top: 92 }}>
            <Kicker text={scene.kicker} />
          </div>
          <div style={{ position: "absolute", right: 70, top: 36 }}>
            <SceneNumber n={index + 1} />
          </div>
          <div style={{ position: "absolute", left: 78, right: 70, top: 158 }}>
            <Headline title={scene.title} italic={scene.titleItalic} />
          </div>
          <div style={{ position: "absolute", left: 0, top: CARD.height - 680 }}>
            <VisualView visual={scene.visual} />
          </div>
        </TornPaper>
      </div>
      {current && (
        <CaptionPill
          key={current.text}
          text={current.text}
          since={Math.round(current.at * fps)}
          hide={captionHide}
        />
      )}
    </>
  );
};

const Tape: React.FC = () => (
  <div
    style={{
      position: "absolute",
      left: 370,
      top: -26,
      width: 210,
      height: 56,
      background: colors.tape,
      transform: "rotate(-3deg)",
      boxShadow: "0 1px 2px rgba(0,0,0,0.06)",
    }}
  />
);
