import { chromium } from "playwright-core";
const browser = await chromium.launch({ executablePath: "/usr/local/bin/google-chrome", args: ["--no-sandbox"] });
for (const [vp, w, h, dpr, m] of [["desktop", 1440, 900, 1, false], ["mobile", 390, 844, 2, true]]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dpr, isMobile: m, hasTouch: m, locale: "fr-FR" });
  const page = await ctx.newPage();
  await page.goto("https://labellecopie.fr/compte", { waitUntil: "networkidle" });
  await page.screenshot({ path: `/tmp/rea-out/nous/compte-${vp}.png` });
  if (vp === "desktop") {
    await page.goto("https://labellecopie.fr/compte/connexion", { waitUntil: "networkidle" });
    console.log(JSON.stringify(await page.evaluate(() => {
      const f = (s) => { const e = document.querySelector(s); if (!e) return null; const c = getComputedStyle(e); const r = e.getBoundingClientRect(); return { h: Math.round(r.height), w: Math.round(r.width), radius: c.borderRadius, border: c.borderTopWidth + " " + c.borderTopColor, bg: c.backgroundColor, fs: c.fontSize, ff: c.fontFamily.split(",")[0], fw: c.fontWeight }; };
      return { h1: f("h1"), h2: f("h2"), input: f("input[type=email]"), label: f("label"), submit: f("form button[type=submit]"), google: f("a[href*=google], button:has(svg)") };
    })));
  }
  await ctx.close();
}
await browser.close();
