import type { CharacterLook } from "./components/Character";
import type { PropSpec } from "./components/Props";

export type { CharacterLook, PropSpec };

// Sari kata: `at` = saat dari mula babak.
export type Caption = { text: string; at: number };

export type Visual =
  // Watak memegang prop di kiri/kanan, dengan cop pudar di belakang.
  | { type: "character"; left?: PropSpec; right?: PropSpec; stamp?: string; look?: CharacterLook }
  // Senarai langkah bernombor yang muncul satu demi satu.
  | { type: "steps"; items: string[]; highlight?: number }
  // Pemberi menyerahkan prop kepada penerima.
  | {
      type: "transfer";
      prop: PropSpec;
      fromLabel: string;
      toLabel: string;
      fromLook?: CharacterLook;
      toLook?: CharacterLook;
    }
  // Penutup: watak + nama akaun.
  | { type: "cta"; handle: string; left?: PropSpec; right?: PropSpec; look?: CharacterLook };

export type SceneSpec = {
  kicker: string;
  title: string;
  titleItalic?: string;
  visual: Visual;
  captions: Caption[];
  // Tempoh babak dalam saat.
  duration: number;
};

export type VideoSpec = {
  id: string;
  scenes: SceneSpec[];
};
