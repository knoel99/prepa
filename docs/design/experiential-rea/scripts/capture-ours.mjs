import { chromium } from "playwright-core";
import fs from "node:fs";

const BASE = "https://labellecopie.fr";
const OUT = "/tmp/rea-out/nous";
fs.mkdirSync(OUT, { recursive: true });
const SLUG = "x-ens_mp_maths-a_2026";
const PAGES = [
  ["accueil", "/"],
  ["catalogue", "/?q=maths"],
  ["fiche", `/epreuves/${SLUG}?doc=sujet`],
  ["copie", `/epreuves/${SLUG}?doc=corrige`],
  ["compte-connexion", "/compte/connexion"],
  ["compte-inscription", "/compte/inscription"],
];
const PROPS = ["font-family", "font-size", "font-weight", "line-height", "letter-spacing", "text-transform", "color", "background-color", "border-top-width", "border-top-color", "border-bottom-color", "border-radius", "padding-top", "padding-right", "padding-bottom", "padding-left", "height", "box-shadow", "outline-style", "outline-color", "transition-property", "transition-duration", "text-align", "position"];
const log = {};

async function css(page, sel, label) {
  const loc = page.locator(sel).first();
  if (!(await loc.count())) { log[label] = { absent: true }; return; }
  log[label] = await loc.evaluate((el, props) => {
    const s = getComputedStyle(el); const r = el.getBoundingClientRect();
    const o = { _tag: el.tagName.toLowerCase(), _rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)] };
    for (const p of props) { const v = s.getPropertyValue(p); if (!["none", "normal", "0px", "auto", "static", "rgba(0, 0, 0, 0)", "start", "0s", "all"].includes(v)) o[p] = p === "font-family" ? v.split(",")[0] : v; }
    return o;
  }, PROPS);
}

async function docInfo(page) {
  return page.evaluate(() => ({
    title: document.title,
    lang: document.documentElement.lang,
    h1: [...document.querySelectorAll("h1")].map((h) => h.textContent.trim().slice(0, 60)),
    skip: [...document.querySelectorAll("a")].filter((a) => /aller au contenu|skip/i.test(a.textContent)).length,
    bodyBg: getComputedStyle(document.body).backgroundColor,
    mainBg: (() => { const m = document.querySelector("main"); return m ? getComputedStyle(m).backgroundColor : null; })(),
    fontBody: getComputedStyle(document.body).fontFamily.split(",")[0] + " " + getComputedStyle(document.body).fontSize,
    scrollW: document.documentElement.scrollWidth,
    tables: document.querySelectorAll("table").length,
    rows: document.querySelectorAll("tbody tr").length,
    rowH: (() => { const tr = document.querySelector("tr.catalogue__ligne"); return tr ? Math.round(tr.getBoundingClientRect().height) : null; })(),
    groupH: (() => { const tr = document.querySelector("tr.catalogue__groupe"); return tr ? Math.round(tr.getBoundingClientRect().height) : null; })(),
    aside: (() => { const a = document.querySelector("aside"); if (!a) return null; const r = a.getBoundingClientRect(); return [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]; })(),
    header: (() => { const a = document.querySelector("header"); if (!a) return null; const r = a.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; })(),
    ariaSort: document.querySelectorAll("[aria-sort]").length,
    reduceMotion: [...document.styleSheets].flatMap((s) => { try { return [...s.cssRules]; } catch { return []; } }).filter((r) => r.conditionText && r.conditionText.includes("reduced-motion")).length,
    media: [...new Set([...document.styleSheets].flatMap((s) => { try { return [...s.cssRules]; } catch { return []; } }).filter((r) => r.conditionText && /width/.test(r.conditionText)).map((r) => r.conditionText))],
    darkRules: [...document.styleSheets].flatMap((s) => { try { return [...s.cssRules]; } catch { return []; } }).filter((r) => r.conditionText && r.conditionText.includes("color-scheme")).length,
  }));
}

const browser = await chromium.launch({ executablePath: "/usr/local/bin/google-chrome", args: ["--no-sandbox"] });
for (const [vp, w, h, dpr, mobile] of [["desktop", 1440, 900, 1, false], ["mobile", 390, 844, 2, true]]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dpr, isMobile: mobile, hasTouch: mobile, locale: "fr-FR" });
  const page = await ctx.newPage();
  for (const [nom, chemin] of PAGES) {
    await page.goto(BASE + chemin, { waitUntil: "networkidle" });
    await page.waitForTimeout(800);
    if (nom === "catalogue") {
      const btn = page.getByRole("button", { name: /^Concours/ });
      if (await btn.isVisible().catch(() => false)) { await btn.click(); await page.waitForTimeout(500); }
    }
    await page.screenshot({ path: `${OUT}/${nom}-${vp}.png` });
    log[`${nom}.${vp}.doc`] = await docInfo(page);
    log[`${nom}.${vp}.url`] = page.url();
  }
  if (vp === "desktop") {
    await page.goto(BASE + "/", { waitUntil: "networkidle" });
    await css(page, "body", "body");
    await css(page, "header", "entete");
    await css(page, "header nav a, header nav button", "entete.bouton");
    await css(page, "aside", "rail");
    await css(page, "aside a[aria-current=page]", "rail.actif");
    await css(page, "aside p a", "rail.inactif");
    await css(page, "input[type=search]", "recherche");
    await css(page, "form[role=search] button[aria-expanded]", "filtre.pastille");
    await css(page, "form[role=search] span.ml-auto", "compteur");
    await css(page, ".catalogue", "tableau.cadre");
    await css(page, ".catalogue__entete", "th");
    await css(page, "tr.catalogue__groupe", "groupe.tr");
    await css(page, "tr.catalogue__groupe button", "groupe.bouton");
    await css(page, "tr.catalogue__ligne", "ligne.tr");
    await css(page, "tr.catalogue__ligne td", "ligne.td");
    await css(page, "tr.catalogue__ligne a.catalogue__matiere-lien", "ligne.lien-nom");
    await css(page, "tr.catalogue__ligne td.catalogue__sujet a", "ligne.lien-piece");
    // focus clavier
    await page.keyboard.press("Tab");
    const foc = [];
    for (let i = 0; i < 10; i++) {
      foc.push(await page.evaluate(() => { const e = document.activeElement; const s = getComputedStyle(e); return { tag: e.tagName.toLowerCase(), name: (e.getAttribute("aria-label") || e.textContent || "").trim().slice(0, 30), outline: `${s.outlineStyle} ${s.outlineWidth} ${s.outlineColor}`, border: s.borderTopColor }; }));
      if (i === 0) await page.screenshot({ path: `${OUT}/focus-premier-desktop.png`, clip: { x: 0, y: 0, width: 1440, height: 140 } });
      await page.keyboard.press("Tab");
    }
    log._focus = foc;
    const sb = page.locator("input[type=search]");
    await sb.focus();
    await page.screenshot({ path: `${OUT}/focus-recherche-desktop.png`, clip: { x: 0, y: 40, width: 800, height: 120 } });
    await css(page, "input[type=search]", "recherche.focus");
    const ligne = page.locator("tr.catalogue__ligne").nth(1);
    await ligne.hover(); await page.waitForTimeout(200);
    const b = await ligne.boundingBox();
    if (b) await page.screenshot({ path: `${OUT}/survol-ligne-desktop.png`, clip: { x: b.x, y: b.y - 60, width: Math.min(1100, b.width), height: 150 } });
    // fiche : onglets
    await page.goto(BASE + `/epreuves/${SLUG}`, { waitUntil: "networkidle" });
    await css(page, "h1", "fiche.h1");
    await css(page, "header p", "fiche.surtitre");
    await css(page, ".segments__btn[aria-selected=true]", "onglet.actif");
    await css(page, ".segments__btn[aria-selected=false]", "onglet.inactif");
    await css(page, ".choix-corriges__lien", "pastille.corrige");
    await css(page, ".capsule", "capsule");
    await css(page, ".copie-prose", "prose");
    await css(page, ".copie-prose h2", "prose.h2");
  }
  await ctx.close();
}
fs.writeFileSync("/tmp/rea-out/capture-ours.json", JSON.stringify(log, null, 2));
console.log("ok");
await browser.close();
