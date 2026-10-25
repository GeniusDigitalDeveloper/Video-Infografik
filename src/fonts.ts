import "@fontsource/playfair-display/600.css";
import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/600-italic.css";
import "@fontsource/poppins/500.css";
import "@fontsource/poppins/600.css";
import "@fontsource/poppins/700.css";
import { useEffect, useState } from "react";
import { continueRender, delayRender } from "remotion";

const FACES = [
  '600 60px "Playfair Display"',
  '700 60px "Playfair Display"',
  'italic 600 60px "Playfair Display"',
  '500 30px "Poppins"',
  '600 30px "Poppins"',
  '700 30px "Poppins"',
];

// Tahan render sehingga semua font siap dimuat, supaya frame pertama tak guna font sandaran.
export const useFontsReady = () => {
  const [handle] = useState(() => delayRender("Memuat font"));
  useEffect(() => {
    Promise.all(FACES.map((f) => document.fonts.load(f)))
      .then(() => continueRender(handle))
      .catch(() => continueRender(handle));
  }, [handle]);
};
