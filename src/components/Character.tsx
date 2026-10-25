import React from "react";
import { interpolate } from "remotion";
import { colors } from "../theme";
import { PropShape, PropSpec } from "./Props";

export type CharacterLook = {
  // "kopiah" (lelaki) atau "tudung" (perempuan).
  variant?: "kopiah" | "tudung";
  shirt?: string;
  scarf?: string;
};

type Props = CharacterLook & {
  // 0 = tangan ke bawah, 1 = tangan diangkat penuh.
  lift: number;
  left?: PropSpec;
  right?: PropSpec;
  // Lompatan kecil (px) untuk animasi.
  bounce?: number;
  // Untuk babak "beri": prop kanan bergerak keluar dari tangan.
  rightPropOffset?: { x: number; y: number };
  width?: number;
};

// Watak vektor ringkas dari bentuk asas. viewBox 600x520, badan di tengah bawah.
export const Character: React.FC<Props> = ({
  variant = "kopiah",
  shirt = colors.green,
  scarf = colors.sage,
  lift,
  left,
  right,
  bounce = 0,
  rightPropOffset,
  width = 600,
}) => {
  const shoulderY = 352;
  const lShoulder = { x: 252, y: shoulderY };
  const rShoulder = { x: 348, y: shoulderY };
  // Tangan bergerak dari sisi badan ke atas kepala.
  const lHand = {
    x: interpolate(lift, [0, 1], [222, 145]),
    y: interpolate(lift, [0, 1], [500, 238]),
  };
  const rHand = { x: 600 - lHand.x, y: lHand.y };
  const arm = 34;

  return (
    <svg viewBox="0 0 600 520" width={width} height={(width * 520) / 600} style={{ overflow: "visible" }}>
      <g transform={`translate(0, ${-bounce})`}>
        <line x1={lShoulder.x} y1={lShoulder.y} x2={lHand.x} y2={lHand.y} stroke={shirt} strokeWidth={arm} strokeLinecap="butt" />
        <line x1={rShoulder.x} y1={rShoulder.y} x2={rHand.x} y2={rHand.y} stroke={shirt} strokeWidth={arm} strokeLinecap="butt" />
        <rect x="236" y="332" width="128" height="200" fill={shirt} />
        <circle cx={lHand.x} cy={lHand.y} r="17" fill={colors.skin} />
        <circle cx={rHand.x} cy={rHand.y} r="17" fill={colors.skin} />
        {variant === "tudung" ? (
          <>
            <path d="M300 222 C 236 222, 228 286, 236 344 L364 344 C 372 286, 364 222, 300 222 Z" fill={scarf} />
            <circle cx="300" cy="292" r="36" fill={colors.skin} />
          </>
        ) : (
          <>
            <circle cx="300" cy="290" r="46" fill={colors.skin} />
            <path d="M252 276 C 252 236, 348 236, 348 276 Z" fill={colors.cap} />
          </>
        )}
        <circle cx="284" cy="296" r="5" fill={colors.ink} />
        <circle cx="316" cy="296" r="5" fill={colors.ink} />
        {left && (
          <g transform={`translate(${lHand.x}, ${lHand.y - 52})`}>
            <PropShape spec={left} />
          </g>
        )}
        {right && (
          <g
            transform={`translate(${rHand.x + (rightPropOffset?.x ?? 0)}, ${
              rHand.y - 52 + (rightPropOffset?.y ?? 0)
            })`}
          >
            <PropShape spec={right} />
          </g>
        )}
      </g>
    </svg>
  );
};
