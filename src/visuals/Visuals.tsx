import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Character } from "../components/Character";
import { PropShape } from "../components/Props";
import { Stamp } from "../components/Stamp";
import { colors, fonts } from "../theme";
import type { Visual } from "../types";

// Kawasan ilustrasi dalam kad (koordinat relatif kad).
export const AREA = { width: 980, height: 640 };

const useEnter = (delay: number, damping = 14) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: frame - delay, fps, config: { damping, stiffness: 110 } });
};

// Lompatan kecil berulang selepas watak siap angkat tangan.
const useIdleBounce = (start: number) => {
  const frame = useCurrentFrame();
  return frame < start ? 0 : Math.abs(Math.sin((frame - start) / 9)) * 7;
};

export const VisualView: React.FC<{ visual: Visual; delay?: number }> = ({ visual, delay = 16 }) => {
  switch (visual.type) {
    case "character":
      return <CharacterVisual visual={visual} delay={delay} />;
    case "steps":
      return <StepsVisual visual={visual} delay={delay} />;
    case "transfer":
      return <TransferVisual visual={visual} delay={delay} />;
    case "cta":
      return <CtaVisual visual={visual} delay={delay} />;
  }
};

const CharacterVisual: React.FC<{ visual: Extract<Visual, { type: "character" }>; delay: number }> = ({
  visual,
  delay,
}) => {
  const enter = useEnter(delay);
  const lift = useEnter(delay + 8, 12);
  const bounce = useIdleBounce(delay + 30);
  return (
    <div style={{ position: "relative", width: AREA.width, height: AREA.height }}>
      {visual.stamp && <Stamp text={visual.stamp} delay={delay + 14} />}
      <div
        style={{
          position: "absolute",
          left: (AREA.width - 820) / 2,
          bottom: 40,
          transform: `translateY(${interpolate(enter, [0, 1], [200, 0])}px)`,
          opacity: enter,
        }}
      >
        <Character {...visual.look} lift={lift} left={visual.left} right={visual.right} bounce={bounce} width={820} />
      </div>
    </div>
  );
};

const StepsVisual: React.FC<{ visual: Extract<Visual, { type: "steps" }>; delay: number }> = ({ visual, delay }) => {
  return (
    <div
      style={{
        width: AREA.width,
        height: AREA.height,
        display: "flex",
        flexDirection: "column",
        justifyContent: "center",
        gap: 22,
        padding: "0 78px",
        boxSizing: "border-box",
      }}
    >
      {visual.items.map((item, i) => (
        <StepRow key={i} n={i + 1} text={item} hot={visual.highlight === i} delay={delay + i * 9} />
      ))}
    </div>
  );
};

const StepRow: React.FC<{ n: number; text: string; hot: boolean; delay: number }> = ({ n, text, hot, delay }) => {
  const s = useEnter(delay);
  // Baris yang ditonjolkan "diketuk" sekali selepas semua baris muncul.
  const pulse = useEnter(delay + 40, 9);
  const scale = hot ? interpolate(pulse, [0, 0.5, 1], [1, 1.06, 1.03]) : 1;
  return (
    <div
      style={{
        display: "flex",
        alignItems: "center",
        gap: 28,
        padding: "20px 26px",
        background: hot ? "#F8E7DE" : "#EFEDE5",
        border: hot ? `4px solid ${colors.terracotta}` : "4px solid transparent",
        opacity: s,
        transform: `translateX(${interpolate(s, [0, 1], [-120, 0])}px) scale(${scale})`,
      }}
    >
      <div
        style={{
          width: 66,
          height: 66,
          borderRadius: 999,
          flexShrink: 0,
          background: hot ? colors.terracotta : colors.green,
          color: colors.white,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: fonts.serif,
          fontWeight: 700,
          fontSize: 36,
        }}
      >
        {n}
      </div>
      <div style={{ fontFamily: fonts.sans, fontWeight: 600, fontSize: 38, color: colors.ink, lineHeight: 1.2 }}>
        {text}
      </div>
    </div>
  );
};

const TransferVisual: React.FC<{ visual: Extract<Visual, { type: "transfer" }>; delay: number }> = ({
  visual,
  delay,
}) => {
  const enter = useEnter(delay);
  const lift = 0.6;
  const move = useEnter(delay + 22, 20);
  const W = 440;
  const k = W / 600;
  const top = 170;
  const leftX = 50;
  const rightX = AREA.width - 50 - W;
  // Kedudukan tangan bila lift = 0.6 (rujuk Character.tsx).
  const handY = top + (500 + (238 - 500) * lift) * k - 52 * k;
  const from = { x: leftX + (600 - (222 + (145 - 222) * lift)) * k, y: handY };
  const to = { x: rightX + (222 + (145 - 222) * lift) * k, y: handY };
  const t = move;
  const px = interpolate(t, [0, 1], [from.x, to.x]);
  const py = interpolate(t, [0, 1], [from.y, to.y]) - Math.sin(Math.PI * Math.min(Math.max(t, 0), 1)) * 170;
  const arc = `M ${from.x} ${from.y} Q ${(from.x + to.x) / 2} ${from.y - 340} ${to.x} ${to.y}`;

  return (
    <div style={{ position: "relative", width: AREA.width, height: AREA.height, opacity: enter }}>
      <svg width={AREA.width} height={AREA.height} style={{ position: "absolute", inset: 0 }}>
        <path
          d={arc}
          fill="none"
          stroke={colors.muted}
          strokeWidth={6}
          strokeDasharray="14 14"
          pathLength={1}
          style={{ strokeDasharray: `${interpolate(enter, [0, 1], [0, 1])} 1` }}
        />
      </svg>
      {[
        { x: leftX, look: visual.fromLook, label: visual.fromLabel },
        { x: rightX, look: visual.toLook ?? { variant: "tudung" as const, shirt: colors.terracotta }, label: visual.toLabel },
      ].map((c, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: c.x,
            top,
            width: W,
            transform: `translateY(${interpolate(enter, [0, 1], [160, 0])}px)`,
          }}
        >
          <Character {...c.look} lift={lift} width={W} />
          <div
            style={{
              marginTop: 14,
              textAlign: "center",
              fontFamily: fonts.sans,
              fontWeight: 600,
              fontSize: 32,
              color: colors.inkSoft,
            }}
          >
            {c.label}
          </div>
        </div>
      ))}
      <svg
        width={AREA.width}
        height={AREA.height}
        style={{ position: "absolute", inset: 0, overflow: "visible" }}
      >
        <g transform={`translate(${px}, ${py}) scale(0.85) rotate(${interpolate(t, [0, 1], [-8, 8])})`}>
          <PropShape spec={visual.prop} />
        </g>
      </svg>
    </div>
  );
};

const CtaVisual: React.FC<{ visual: Extract<Visual, { type: "cta" }>; delay: number }> = ({ visual, delay }) => {
  const enter = useEnter(delay);
  const lift = useEnter(delay + 8, 12);
  const bounce = useIdleBounce(delay + 30);
  const handle = useEnter(delay + 26, 12);
  return (
    <div style={{ position: "relative", width: AREA.width, height: AREA.height }}>
      <div
        style={{
          position: "absolute",
          left: (AREA.width - 680) / 2,
          top: -40,
          opacity: enter,
          transform: `translateY(${interpolate(enter, [0, 1], [200, 0])}px)`,
        }}
      >
        <Character
          {...visual.look}
          lift={lift}
          left={visual.left}
          right={visual.right}
          bounce={bounce}
          width={680}
        />
      </div>
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          bottom: 34,
          display: "flex",
          justifyContent: "center",
          opacity: handle,
          transform: `scale(${interpolate(handle, [0, 1], [0.7, 1])})`,
        }}
      >
        <div
          style={{
            fontFamily: fonts.sans,
            fontWeight: 700,
            fontSize: 44,
            color: colors.white,
            background: colors.green,
            padding: "14px 40px",
            transform: "rotate(-2deg)",
          }}
        >
          {visual.handle}
        </div>
      </div>
    </div>
  );
};
