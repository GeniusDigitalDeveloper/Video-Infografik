import React, { useMemo } from "react";
import { random } from "remotion";

type Props = {
  width: number;
  height: number;
  color: string;
  seed: string;
  // Kedalaman koyakan tepi (px). 0 = tepi lurus.
  jag?: number;
  shadow?: boolean;
  style?: React.CSSProperties;
  children?: React.ReactNode;
};

// Bina poligon tepi koyak: titik setiap ~14px dengan anjakan rawak (seed tetap supaya tak berkelip).
const tornPolygon = (w: number, h: number, jag: number, seed: string) => {
  const pts: string[] = [];
  const step = 14;
  const j = (i: number, side: string) => random(`${seed}-${side}-${i}`) * jag;
  const nx = Math.ceil(w / step);
  const ny = Math.ceil(h / step);
  for (let i = 0; i <= nx; i++) pts.push(`${Math.min(i * step, w)}px ${j(i, "t")}px`);
  for (let i = 0; i <= ny; i++) pts.push(`${w - j(i, "r")}px ${Math.min(i * step, h)}px`);
  for (let i = nx; i >= 0; i--) pts.push(`${Math.min(i * step, w)}px ${h - j(i, "b")}px`);
  for (let i = ny; i >= 0; i--) pts.push(`${j(i, "l")}px ${Math.min(i * step, h)}px`);
  return `polygon(${pts.join(",")})`;
};

export const TornPaper: React.FC<Props> = ({
  width,
  height,
  color,
  seed,
  jag = 7,
  shadow = false,
  style,
  children,
}) => {
  const clip = useMemo(() => tornPolygon(width, height, jag, seed), [width, height, jag, seed]);
  return (
    <div
      style={{
        position: "absolute",
        width,
        height,
        filter: shadow ? "drop-shadow(0 14px 22px rgba(60, 50, 30, 0.18))" : undefined,
        ...style,
      }}
    >
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: color,
          clipPath: clip,
        }}
      />
      {children}
    </div>
  );
};
