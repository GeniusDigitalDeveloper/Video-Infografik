import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { colors } from "../theme";
import { TornPaper } from "./TornPaper";

// Latar krim berjalur + tiga blok kertas berwarna (mustard, sage, terakota).
export const Background: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = (delay: number) =>
    spring({ frame: frame - delay, fps, config: { damping: 18, stiffness: 90 } });
  // Goyangan halus supaya latar terasa hidup.
  const drift = (speed: number, amp: number) => Math.sin(frame / speed) * amp;

  return (
    <AbsoluteFill style={{ background: colors.bg, overflow: "hidden" }}>
      <AbsoluteFill
        style={{
          backgroundImage: `repeating-linear-gradient(90deg, ${colors.bgStripe} 0 118px, ${colors.bg} 118px 124px)`,
        }}
      />
      <TornPaper
        width={600}
        height={230}
        color={colors.mustard}
        seed="blok-mustard"
        jag={9}
        style={{
          left: 600,
          top: 118,
          transform: `translateX(${interpolate(enter(0), [0, 1], [500, 0])}px) rotate(${-1 + drift(70, 0.4)}deg)`,
        }}
      />
      <TornPaper
        width={540}
        height={500}
        color={colors.sage}
        seed="blok-sage"
        jag={9}
        style={{
          left: -40,
          top: 1300,
          transform: `translateY(${interpolate(enter(4), [0, 1], [600, 0])}px) rotate(${drift(80, 0.3)}deg)`,
        }}
      />
      <TornPaper
        width={620}
        height={500}
        color={colors.terracotta}
        seed="blok-terakota"
        jag={9}
        style={{
          left: 492,
          top: 1282,
          transform: `translateY(${interpolate(enter(8), [0, 1], [600, 0])}px) rotate(${0.5 + drift(90, 0.3)}deg)`,
        }}
      />
      <Grain />
    </AbsoluteFill>
  );
};

// Tekstur bijirin kertas yang sangat halus.
const Grain: React.FC = () => (
  <AbsoluteFill style={{ opacity: 0.07, mixBlendMode: "multiply" }}>
    <svg width="100%" height="100%">
      <filter id="grain">
        <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="100%" height="100%" filter="url(#grain)" />
    </svg>
  </AbsoluteFill>
);
