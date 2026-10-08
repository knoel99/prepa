import { chromium } from "playwright-core";
import fs from "node:fs";

const URL_REF = "https://platform.experientiallabs.ai/models";
const browser = await chromium.launch({ executablePath: "/usr/local/bin/google-chrome", args: ["--no-sandbox"] });
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, locale: "en-US" });
const page = await ctx.newPage();
await page.goto(URL_REF, { waitUntil: "domcontentloaded" }); await page.waitForSelector("table", { timeout: 30000 });
await page.waitForTimeout(3000);
const modal = page.getByRole("dialog");
console.log("dialog visible:", await modal.isVisible().catch(() => false));
const close = page.getByRole("button", { name: /close sign in/i });
if (await close.isVisible().catch(() => false)) await close.click();
await page.waitForTimeout(600);
console.log("dialog after close:", await modal.isVisible().catch(() => false), "url", page.url());

const data = await page.evaluate(() => {
  const out = {};
  out.htmlAttrs = [...document.documentElement.attributes].map((a) => `${a.name}=${a.value}`);
  out.bodyClass = document.body.className;
  // CSS custom properties sur :root
  const vars = {};
  const media = new Set();
  const keyframes = [];
  const fontFaces = [];
  const supports = [];
  for (const sheet of document.styleSheets) {
    let rules;
    try { rules = sheet.cssRules; } catch { continue; }
    const walk = (list, ctxMedia) => {
      for (const r of list) {
        if (r instanceof CSSMediaRule) { media.add(r.conditionText); walk(r.cssRules, r.conditionText); }
        else if (r instanceof CSSKeyframesRule) keyframes.push(r.name);
        else if (r instanceof CSSFontFaceRule) fontFaces.push(r.style.getPropertyValue("font-family") + " " + r.style.getPropertyValue("font-weight") + " " + r.style.getPropertyValue("font-style"));
        else if (r instanceof CSSSupportsRule) { supports.push(r.conditionText); walk(r.cssRules, ctxMedia); }
        else if (r.cssRules && r.cssRules.length) walk(r.cssRules, ctxMedia);
        if (r.style && r.selectorText && /(^|,)\s*(:root|:host|html)\b/.test(r.selectorText)) {
          for (const p of r.style) if (p.startsWith("--")) vars[p] = r.style.getPropertyValue(p).trim();
        }
      }
    };
    walk(rules, null);
  }
  out.vars = vars;
  out.media = [...media];
  out.keyframes = keyframes;
  out.fontFaces = fontFaces;
  out.supports = supports;
  // structure
  const desc = (el, depth = 0, max = 5) => {
    if (depth > max) return "";
    const r = el.getBoundingClientRect();
    let s = "  ".repeat(depth) + el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + (el.getAttribute("class") ? " ." + el.getAttribute("class").slice(0, 160) : "") + ` [${Math.round(r.x)},${Math.round(r.y)} ${Math.round(r.width)}x${Math.round(r.height)}]\n`;
    for (const c of el.children) if (!["SCRIPT", "STYLE", "svg", "SVG", "path"].includes(c.tagName)) s += desc(c, depth + 1, max);
    return s;
  };
  out.tree = desc(document.body, 0, 7);
  return out;
});
fs.writeFileSync("/tmp/rea-out/explore.json", JSON.stringify(data, null, 2));
fs.writeFileSync("/tmp/rea-out/tree.txt", data.tree);
console.log("vars", Object.keys(data.vars).length, "media", data.media, "keyframes", data.keyframes, "fonts", data.fontFaces);
await page.screenshot({ path: "/tmp/rea-out/ref-desktop-1440.png" });
await browser.close();
