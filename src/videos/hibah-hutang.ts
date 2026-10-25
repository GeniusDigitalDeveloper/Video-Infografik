import { colors } from "../theme";
import type { VideoSpec } from "../types";

// Video contoh: hibah vs hutang arwah (tiru gaya rujukan Threads @pikahsteadey).
export const hibahHutang: VideoSpec = {
  id: "hibah-hutang",
  scenes: [
    {
      kicker: "Awareness · Hibah",
      title: "Guna harta hibah untuk",
      titleItalic: "bayar hutang arwah?",
      visual: {
        type: "character",
        left: { kind: "gift" },
        right: { kind: "note", label: "HUTANG" },
        stamp: "HIBAH vs HUTANG",
      },
      captions: [
        { text: "Arwah tinggalkan hutang.", at: 0.4 },
        { text: "Boleh ke guna harta hibah?", at: 2.1 },
        { text: "Sebenarnya jawapannya...", at: 3.9 },
      ],
      duration: 5.5,
    },
    {
      kicker: "Tertib harta pusaka",
      title: "Hutang dilunaskan",
      titleItalic: "sebelum faraid.",
      visual: {
        type: "steps",
        items: ["Kos urus jenazah", "Hutang si mati", "Wasiat (maksimum 1/3)", "Faraid kepada waris"],
        highlight: 1,
      },
      captions: [
        { text: "Hutang dibayar dari harta pusaka arwah", at: 0.5 },
        { text: "sebelum harta dibahagi kepada waris.", at: 3.2 },
      ],
      duration: 6.5,
    },
    {
      kicker: "Hibah sempurna",
      title: "Hibah bukan",
      titleItalic: "harta pusaka.",
      visual: {
        type: "transfer",
        prop: { kind: "gift" },
        fromLabel: "Pemberi",
        toLabel: "Penerima",
      },
      captions: [
        { text: "Hibah yang sempurna semasa hidup", at: 0.5 },
        { text: "sudah jadi milik penerima.", at: 2.7 },
        { text: "Pemiutang tak boleh tuntut harta itu.", at: 4.6 },
      ],
      duration: 7,
    },
    {
      kicker: "Tanggungjawab waris",
      title: "Pusaka tak cukup?",
      titleItalic: "Waris tak wajib bayar.",
      visual: {
        type: "character",
        left: { kind: "money" },
        right: { kind: "heart" },
        stamp: "DIGALAKKAN",
        look: { variant: "tudung", shirt: colors.terracotta, scarf: colors.mustard },
      },
      captions: [
        { text: "Waris tak wajib guna harta sendiri,", at: 0.5 },
        { text: "tapi sangat digalakkan membantu", at: 2.9 },
        { text: "supaya hutang arwah selesai.", at: 4.6 },
      ],
      duration: 7,
    },
    {
      kicker: "Simpan & kongsi",
      title: "Rancang hibah",
      titleItalic: "dengan betul.",
      visual: {
        type: "cta",
        handle: "@ustazizzul",
        left: { kind: "document", label: "HIBAH" },
        right: { kind: "heart" },
      },
      captions: [
        { text: "Rujuk peguam syarie atau perunding hibah.", at: 0.4 },
        { text: "Follow untuk info pusaka seterusnya!", at: 3.2 },
      ],
      duration: 6,
    },
  ],
};
