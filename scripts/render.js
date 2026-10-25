// Render video/index.html bingkai demi bingkai (deterministik) kepada MP4 1080p 30fps,
// kemudian gabungkan dengan runut bunyi output/zakat-emas-audio.m4a.
// Guna: node scripts/render.js [--workers 4] [--fps 30]
const path = require("path");
const fs = require("fs");
const os = require("os");
const { spawn, execFileSync } = require("child_process");
const { chromium } = require("playwright");

const args = Object.fromEntries(
  process.argv.slice(2).reduce((acc, a, i, arr) => (a.startsWith("--") ? [...acc, [a.slice(2), arr[i + 1]]] : acc), [])
);
const FPS = Number(args.fps || 30);
const WORKERS = Number(args.workers || Math.max(1, Math.min(4, os.cpus().length)));
const ROOT = path.resolve(__dirname, "..");
const OUT = path.join(ROOT, "output");
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), "zakat-render-"));

async function renderRange(browser, idx, from, to) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  page.on("pageerror", (e) => console.error(`[w${idx}] pageerror:`, e.message));
  await page.goto("file://" + path.join(ROOT, "video/index.html") + "?render");
  await page.evaluate(() => window.ready);
  const segPath = path.join(TMP, `seg${idx}.mp4`);
  const ff = spawn("ffmpeg", [
    "-y", "-v", "error", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "png", "-i", "-",
    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), segPath,
  ], { stdio: ["pipe", "inherit", "inherit"] });
  const done = new Promise((res, rej) => ff.on("close", (c) => (c === 0 ? res() : rej(new Error(`ffmpeg ${c}`)))));
  for (let f = from; f < to; f++) {
    await page.evaluate((t) => window.renderFrame(t), f / FPS);
    const buf = await page.screenshot({ type: "png" });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
    if ((f - from) % 150 === 0) console.log(`[w${idx}] bingkai ${f}/${to - 1}`);
  }
  ff.stdin.end();
  await done;
  await page.close();
  return segPath;
}

(async () => {
  const t0 = Date.now();
  const html = fs.readFileSync(path.join(ROOT, "video/main.js"), "utf8");
  const duration = Number(/const DURATION = (\d+(?:\.\d+)?)/.exec(html)[1]);
  const total = Math.round(duration * FPS);
  const browser = await chromium.launch();
  const per = Math.ceil(total / WORKERS);
  const segs = await Promise.all(
    Array.from({ length: WORKERS }, (_, i) => renderRange(browser, i, i * per, Math.min(total, (i + 1) * per)))
  );
  await browser.close();

  const list = path.join(TMP, "list.txt");
  fs.writeFileSync(list, segs.map((s) => `file '${s}'`).join("\n"));
  fs.mkdirSync(OUT, { recursive: true });
  const silent = path.join(TMP, "video.mp4");
  execFileSync("ffmpeg", ["-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", list, "-c", "copy", silent]);
  const final = path.join(OUT, "zakat-emas.mp4");
  execFileSync("ffmpeg", [
    "-y", "-v", "error", "-i", silent, "-i", path.join(OUT, "zakat-emas-audio.m4a"),
    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-movflags", "+faststart", "-shortest", final,
  ]);
  fs.rmSync(TMP, { recursive: true, force: true });
  console.log(`Siap: ${final} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
})().catch((e) => { console.error(e); process.exit(1); });
