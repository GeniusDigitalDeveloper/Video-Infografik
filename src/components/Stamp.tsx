import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { colors, fonts } from "../theme";

// Cop pudar di belakang ilustrasi, "dihentak" masuk.
export const Stamp: React.FC<{ text: string; delay?: number }> = ({ text, delay = 18 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { damping: 11, stiffness: 160 } });
  return (
    <div
      style={{
        position: "absolute",
        left: "50%",
        top: "50%",
        transform: `translate(-50%, -50%) rotate(-3deg) scale(${interpolate(s, [0, 1], [1.7, 1])})`,
        opacity: interpolate(s, [0, 1], [0, 0.22]),
        border: `8px solid ${colors.inkSoft}`,
        borderRadius: 26,
        padding: "18px 44px",
        whiteSpace: "nowrap",
        fontFamily: fonts.sans,
        fontWeight: 700,
        fontSize: 64,
        letterSpacing: 4,
        color: colors.inkSoft,
      }}
    >
      {text}
    </div>
  );
};
