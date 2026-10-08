import { chromium } from "playwright-core";
const browser = await chromium.launch({ executablePath: "/usr/local/bin/google-chrome", args: ["--no-sandbox"] });
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
const page = await ctx.newPage();
for (const u of ["/", "/?q=maths"]) {
  await page.goto("https://labellecopie.fr" + u, { waitUntil: "networkidle" });
  console.log(u, JSON.stringify(await page.evaluate(() => {
    const m = document.querySelector("main"); const c = document.querySelector(".catalogue"); const t = document.querySelector(".catalogue__table");
    return { main: [m.clientWidth, m.scrollWidth, getComputedStyle(m).overflowX], cat: c && [c.clientWidth, c.scrollWidth, getComputedStyle(c).overflowX], table: t && Math.round(t.getBoundingClientRect().width), doc: [document.documentElement.clientWidth, document.documentElement.scrollWidth], body: getComputedStyle(document.body).overflow };
  })));
}
await browser.close();
