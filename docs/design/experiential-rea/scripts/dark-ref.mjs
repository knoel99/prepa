import { chromium } from "playwright-core";
const browser = await chromium.launch({ executablePath: "/usr/local/bin/google-chrome", args: ["--no-sandbox"] });
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: "dark" });
const page = await ctx.newPage();
await page.goto("https://platform.experientiallabs.ai/models", { waitUntil: "domcontentloaded" });
await page.waitForSelector("table");
await page.waitForTimeout(2500);
const close = page.getByRole("button", { name: /close sign in/i });
if (await close.isVisible().catch(() => false)) { await close.click(); await page.waitForTimeout(700); }
console.log(await page.evaluate(() => ({ bg: getComputedStyle(document.body).backgroundColor, fg: getComputedStyle(document.body).color })));
await page.screenshot({ path: "/tmp/rea-out/ref/11-sombre.png" });
// Temps de chargement indicatifs (Navigation Timing)
console.log(JSON.stringify(await page.evaluate(() => { const n = performance.getEntriesByType("navigation")[0]; return { ttfb: Math.round(n.responseStart), dcl: Math.round(n.domContentLoadedEventEnd), load: Math.round(n.loadEventEnd), transfer: n.transferSize }; })));
await browser.close();
