// Ambil tangkapan skrin pada masa tertentu untuk semakan pantas.
// Guna: node scripts/snapshot.js 3 12 25 40 58
const path = require("path");
const { chromium } = require("playwright");

(async () => {
  const times = process.argv.slice(2).map(Number);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  page.on("pageerror", (e) => console.error("pageerror:", e.message));
  await page.goto("file://" + path.resolve(__dirname, "../video/index.html") + "?render");
  await page.evaluate(() => window.ready);
  const outDir = process.env.OUT || path.resolve(__dirname, "../output/snapshots");
  require("fs").mkdirSync(outDir, { recursive: true });
  for (const t of times) {
    await page.evaluate((t) => window.renderFrame(t), t);
    await page.screenshot({ path: path.join(outDir, `t${String(t).padStart(5, "0")}.png`) });
  }
  await browser.close();
})();
