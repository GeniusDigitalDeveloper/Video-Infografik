import React from "react";
import { colors, fonts } from "../theme";

// Prop yang dipegang watak. Setiap satu dilukis berpusat pada (0,0) dalam koordinat SVG.
export type PropSpec =
  | { kind: "gift" }
  | { kind: "note"; label: string }
  | { kind: "heart" }
  | { kind: "money" }
  | { kind: "house" }
  | { kind: "document"; label: string };

export const PropShape: React.FC<{ spec: PropSpec }> = ({ spec }) => {
  switch (spec.kind) {
    case "gift":
      return (
        <g transform="translate(-50,-62)">
          <rect x="4" y="26" width="92" height="74" fill={colors.mustard} />
          <rect x="0" y="12" width="100" height="22" fill="#E2B550" />
          <rect x="44" y="12" width="12" height="88" fill={colors.white} />
          <path d="M50 12 C 30 -8, 18 8, 50 12 C 82 8, 70 -8, 50 12" fill="none" stroke={colors.white} strokeWidth="6" />
        </g>
      );
    case "note":
      return <Note label={spec.label} color={colors.terracotta} />;
    case "document":
      return <Note label={spec.label} color={colors.green} />;
    case "heart":
      return (
        <path
          transform="translate(-44,-40) scale(1.1)"
          d="M40 72 C 10 50, 0 34, 0 20 C 0 8, 10 0, 21 0 C 30 0, 36 6, 40 12 C 44 6, 50 0, 59 0 C 70 0, 80 8, 80 20 C 80 34, 70 50, 40 72 Z"
          fill={colors.terracotta}
        />
      );
    case "money":
      return (
        <g transform="translate(-60,-36) rotate(-6 60 36)">
          <rect width="120" height="72" rx="6" fill={colors.sage} stroke={colors.green} strokeWidth="4" />
          <circle cx="60" cy="36" r="18" fill="none" stroke={colors.green} strokeWidth="4" />
          <text x="60" y="44" textAnchor="middle" fontFamily={fonts.sans} fontWeight={700} fontSize="22" fill={colors.green}>
            RM
          </text>
        </g>
      );
    case "house":
      return (
        <g transform="translate(-50,-50)">
          <path d="M50 0 L100 42 L88 42 L88 100 L12 100 L12 42 L0 42 Z" fill={colors.mustard} />
          <rect x="40" y="62" width="20" height="38" fill={colors.green} />
        </g>
      );
  }
};

const Note: React.FC<{ label: string; color: string }> = ({ label, color }) => (
  <g transform="rotate(-8) translate(-82,-58)">
    <rect width="164" height="116" fill={colors.white} stroke={color} strokeWidth="4" />
    <rect x="18" y="20" width="110" height="7" fill={colors.muted} />
    <rect x="18" y="38" width="80" height="7" fill={colors.muted} />
    <text x="82" y="92" textAnchor="middle" fontFamily={fonts.sans} fontWeight={700} fontSize="27" fill={color} letterSpacing="1">
      {label}
    </text>
  </g>
);
