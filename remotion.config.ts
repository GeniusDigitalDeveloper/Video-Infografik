import fs from "node:fs";
import { Config } from "@remotion/cli/config";

// Dalam sesi cloud Claude, guna Chromium yang sudah dipasang (tak perlu muat turun).
// Di komputer lain, Remotion muat turun browser sendiri.
const CLOUD_BROWSER =
  "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
if (fs.existsSync(CLOUD_BROWSER)) {
  Config.setBrowserExecutable(CLOUD_BROWSER);
}

Config.setVideoImageFormat("jpeg");
Config.setJpegQuality(92);
Config.setCodec("h264");
Config.setCrf(18);
Config.setPixelFormat("yuv420p");
