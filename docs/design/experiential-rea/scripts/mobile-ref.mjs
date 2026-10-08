import { chromium } from "playwright-core";
const browser = await chromium.launch({ executablePath: "/usr/local/bin/google-chrome", args: ["--no-sandbox"] });
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
const page = await ctx.newPage();
await page.goto("https://platform.experientiallabs.ai/models", { waitUntil: "domcontentloaded" });
await page.waitForSelector("table"); await page.waitForTimeout(2500);
const close = page.getByRole("button", { name: /close sign in/i });
if (await close.isVisible().catch(() => false)) { await close.click(); await page.waitForTimeout(700); }
const r = await page.evaluate(() => {
  const box = (e) => { if (!e) return null; const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return { r: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)], bg: s.backgroundColor, color: s.color, radius: s.borderRadius, border: s.borderTopWidth + " " + s.borderTopColor, fs: s.fontSize, fw: s.fontWeight, label: e.getAttribute("aria-label") || e.getAttribute("title") }; };
  const aside = document.querySelector("aside");
  const liens = [...aside.querySelectorAll("a,button")].filter((e) => e.offsetParent).map(box);
  const filters = [...document.querySelectorAll("main button")].find((b) => /filters/i.test(b.textContent));
  const thVisibles = [...document.querySelectorAll("thead th")].filter((t) => getComputedStyle(t).display !== "none").length;
  const thTotal = document.querySelectorAll("thead th").length;
  const firstCol = document.querySelector("thead th:nth-child(1)");
  return { aside: box(aside), liens, filters: box(filters), filtersExpanded: filters && filters.getAttribute("aria-expanded"), thVisibles, thTotal, firstColDisplay: firstCol && getComputedStyle(firstCol).display, segment: box(document.querySelector("nav[aria-label] button[aria-pressed=true]")), search: box(document.querySelector("input[type=search]")), stickyCol: [...document.querySelectorAll("tbody tr:nth-child(2) td")].map((td) => getComputedStyle(td).position).slice(0, 3) };
});
console.log(JSON.stringify(r, null, 1));
await browser.close();
