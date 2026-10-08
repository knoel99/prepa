import { chromium } from "playwright-core";
import fs from "node:fs";

const URL_REF = "https://platform.experientiallabs.ai/models";
const OUT = "/tmp/rea-out/ref";
fs.mkdirSync(OUT, { recursive: true });
const PROPS = [
  "font-family", "font-size", "font-weight", "line-height", "letter-spacing", "text-transform",
  "color", "background-color", "border-top-width", "border-top-style", "border-top-color", "border-bottom-color",
  "border-radius", "padding-top", "padding-right", "padding-bottom", "padding-left",
  "height", "width", "min-height", "box-shadow", "outline-style", "outline-color", "outline-width", "outline-offset",
  "transition-property", "transition-duration", "transition-timing-function", "gap", "cursor", "text-align",
  "font-variant-numeric", "position", "top", "z-index", "backdrop-filter", "opacity", "text-decoration-line",
];
const log = {};

async function css(loc, label, props = PROPS) {
  const n = await loc.count().catch(() => 0);
  if (!n) { log[label] = { absent: true }; return null; }
  const v = await loc.first().evaluate((el, props) => {
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const o = { _tag: el.tagName.toLowerCase(), _rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)] };
    for (const p of props) o[p] = s.getPropertyValue(p);
    for (const a of ["role", "aria-current", "aria-pressed", "aria-sort", "aria-expanded", "data-state", "href", "type"]) if (el.hasAttribute(a)) o["@" + a] = el.getAttribute(a);
    return o;
  }, props);
  log[label] = v;
  return v;
}

async function ouvrir(page, w, h, opts = {}) {
  await page.setViewportSize({ width: w, height: h });
  await page.goto(URL_REF, { waitUntil: "domcontentloaded" });
  await page.waitForSelector("table", { timeout: 30000 });
  await page.waitForTimeout(2500);
  const close = page.getByRole("button", { name: /close sign in/i });
  if (await close.isVisible().catch(() => false)) { await close.click(); await page.waitForTimeout(700); }
}

const browser = await chromium.launch({ executablePath: "/usr/local/bin/google-chrome", args: ["--no-sandbox"] });

// ---------- Bureau 1440 ----------
{
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, locale: "en-US" });
  const page = await ctx.newPage();
  await ouvrir(page, 1440, 900);
  await page.mouse.move(5, 895);
  await page.screenshot({ path: `${OUT}/01-desktop-1440.png` });

  await css(page.locator("body"), "body");
  await css(page.locator("aside"), "rail");
  await css(page.locator("aside a").first(), "rail.marque");
  await css(page.getByRole("button", { name: /collapse sidebar/i }), "rail.replier");
  const navLinks = page.locator("aside nav").first().locator("a");
  await css(navLinks.nth(0), "rail.lien.actif");
  await css(navLinks.nth(1), "rail.lien.inactif");
  await css(page.locator("aside nav").nth(1).locator("a").first(), "rail.lien.secondaire");
  await css(page.getByRole("button", { name: /^log in$/i }), "rail.connexion");
  await css(page.locator("main"), "main");
  await css(page.locator("main > div").first(), "main.cadre");
  await css(page.getByRole("searchbox"), "recherche");
  await css(page.getByRole("navigation", { name: /prices at plan/i }), "segments");
  await css(page.getByRole("button", { name: "Ultra" }), "segments.actif");
  await css(page.getByRole("button", { name: "Free" }), "segments.inactif");
  await css(page.getByRole("link", { name: /^compare$/i }), "bouton.secondaire");
  await css(page.getByRole("button", { name: /add model/i }), "bouton.primaire?");
  await css(page.getByRole("button", { name: "Provider" }), "filtre.pastille");
  await css(page.locator("main span.ml-auto").last(), "compteur");
  await css(page.locator("main div.overflow-auto").first(), "tableau.cadre");
  await css(page.locator("table thead"), "thead");
  await css(page.locator("table thead th").nth(1), "th");
  await css(page.locator("table thead th button").first(), "th.bouton-tri");
  await css(page.locator("table thead th").nth(3), "th.numerique");
  const rows = page.locator("table tbody tr");
  log._rowCount = await rows.count();
  // ligne de groupe = 1re ligne
  await css(rows.nth(0), "groupe.tr");
  await css(rows.nth(0).locator("td,th").first(), "groupe.cellule");
  await css(rows.nth(0).locator("button").first(), "groupe.bouton");
  await css(rows.nth(1), "ligne.tr");
  await css(rows.nth(1).locator("td").nth(1), "ligne.td.nom");
  await css(rows.nth(1).locator("td").nth(3), "ligne.td.num");
  await css(rows.nth(1).locator("td a").first(), "ligne.lien-nom");
  await css(rows.nth(1).locator("input[type=checkbox], button[role=checkbox]").first(), "ligne.case");
  // pastilles : petits éléments arrondis dans la cellule nom
  const pastilles = await rows.nth(1).locator("td").nth(1).evaluate((td) => {
    return [...td.querySelectorAll("span,div")].filter((e) => {
      const s = getComputedStyle(e);
      return parseFloat(s.borderTopLeftRadius) >= 3 && e.textContent.trim().length > 0 && e.textContent.trim().length < 14 && e.children.length <= 1;
    }).slice(0, 4).map((e) => {
      const s = getComputedStyle(e); const r = e.getBoundingClientRect();
      return { text_len: e.textContent.trim().length, rect: [Math.round(r.width), Math.round(r.height)], font: s.fontFamily.split(",")[0], size: s.fontSize, weight: s.fontWeight, color: s.color, bg: s.backgroundColor, border: s.borderTopWidth + " " + s.borderTopColor, radius: s.borderRadius, pad: s.padding, tt: s.textTransform, ls: s.letterSpacing };
    });
  });
  log["pastilles.ligne1"] = pastilles;
  const pastillesAll = await page.locator("table tbody").evaluate((tb) => {
    const seen = new Map();
    for (const e of tb.querySelectorAll("span")) {
      const s = getComputedStyle(e);
      if (parseFloat(s.borderTopLeftRadius) < 3 || !e.textContent.trim() || e.textContent.trim().length > 12) continue;
      if (s.backgroundColor === "rgba(0, 0, 0, 0)" && s.borderTopWidth === "0px") continue;
      const key = [s.backgroundColor, s.color, s.borderTopColor, s.borderRadius, s.fontSize, s.fontFamily.split(",")[0], s.fontWeight].join("|");
      if (!seen.has(key)) { const r = e.getBoundingClientRect(); seen.set(key, { n: 0, h: Math.round(r.height), pad: s.padding, tt: s.textTransform, ls: s.letterSpacing }); }
      seen.get(key).n++;
    }
    return [...seen.entries()].map(([k, v]) => ({ style: k, ...v }));
  });
  log["pastilles.variantes"] = pastillesAll;
  // del (prix barré) style, seulement typographie
  await css(page.locator("table del").first(), "ligne.del", ["color", "font-size", "text-decoration-line", "text-decoration-color"]);
  // icônes modalités/fournisseurs
  await css(rows.nth(1).locator("td").nth(2).locator("*").first(), "ligne.icone-fournisseur");

  // ----- Survol -----
  const hov = {};
  async function survol(loc, label, file) {
    const before = await loc.first().evaluate((e) => { const s = getComputedStyle(e); return { bg: s.backgroundColor, color: s.color, border: s.borderTopColor, shadow: s.boxShadow }; });
    await loc.first().hover();
    await page.waitForTimeout(350);
    const after = await loc.first().evaluate((e) => { const s = getComputedStyle(e); return { bg: s.backgroundColor, color: s.color, border: s.borderTopColor, shadow: s.boxShadow, cursor: s.cursor }; });
    hov[label] = { before, after };
    if (file) await loc.first().screenshot({ path: `${OUT}/${file}` }).catch(() => {});
  }
  await survol(navLinks.nth(1), "rail.lien.inactif");
  await survol(page.getByRole("button", { name: "Provider" }), "filtre.pastille", "survol-pastille.png");
  await survol(page.getByRole("link", { name: /^compare$/i }), "bouton.secondaire");
  await survol(page.getByRole("button", { name: /add model/i }), "bouton.add");
  await survol(rows.nth(2), "ligne.tr");
  await page.locator("table").screenshot({ path: `${OUT}/03-survol-ligne.png`, clip: undefined }).catch(() => {});
  const box = await rows.nth(2).boundingBox();
  if (box) await page.screenshot({ path: `${OUT}/03-survol-ligne.png`, clip: { x: box.x - 10, y: box.y - 60, width: Math.min(1100, box.width), height: 160 } });
  await survol(page.locator("table thead th button").nth(1), "th.bouton-tri");
  log._hover = hov;

  // ----- Focus clavier -----
  await page.mouse.move(5, 895);
  await page.locator("body").click({ position: { x: 700, y: 5 } }).catch(() => {});
  await page.evaluate(() => document.activeElement && document.activeElement.blur());
  await page.evaluate(() => window.scrollTo(0, 0));
  const foc = [];
  await page.keyboard.press("Tab");
  for (let i = 0; i < 16; i++) {
    const f = await page.evaluate(() => {
      const e = document.activeElement; if (!e) return null;
      const s = getComputedStyle(e);
      return { tag: e.tagName.toLowerCase(), name: (e.getAttribute("aria-label") || e.textContent || "").trim().slice(0, 30), outline: `${s.outlineStyle} ${s.outlineWidth} ${s.outlineColor} off ${s.outlineOffset}`, shadow: s.boxShadow, border: s.borderTopColor, bg: s.backgroundColor };
    });
    foc.push(f);
    if (i === 0) await page.screenshot({ path: `${OUT}/04-focus-premier.png`, clip: { x: 0, y: 0, width: 700, height: 160 } });
    if (f && f.tag === "input") await page.screenshot({ path: `${OUT}/04-focus-recherche.png`, clip: { x: 240, y: 0, width: 700, height: 130 } });
    await page.keyboard.press("Tab");
  }
  log._focusOrder = foc;
  await page.keyboard.press("Escape");

  // ----- Recherche : saisie -----
  await page.getByRole("searchbox").fill("claude");
  await page.waitForTimeout(1200);
  log._recherche = { url: page.url(), rows: await rows.count() };
  await page.screenshot({ path: `${OUT}/05-recherche.png` });
  await page.getByRole("searchbox").fill("");
  await page.waitForTimeout(1000);

  // ----- Filtre ouvert (popover listbox) -----
  await page.getByRole("button", { name: "Provider" }).click();
  await page.waitForTimeout(500);
  const lb = page.getByRole("listbox");
  log._listbox = { visible: await lb.isVisible().catch(() => false) };
  await css(page.getByRole("button", { name: "Provider" }), "filtre.pastille.ouverte");
  await css(lb, "popover");
  await css(lb.getByRole("option").first(), "popover.option");
  log._popoverOptions = await lb.getByRole("option").count().catch(() => 0);
  log._popoverHasSearch = await page.locator("[role=listbox] input, [role=dialog] input").count().catch(() => 0);
  await page.screenshot({ path: `${OUT}/06-filtre-ouvert.png`, clip: { x: 240, y: 0, width: 900, height: 520 } });
  // cocher une option
  const opt = lb.getByRole("option").first();
  if (await opt.isVisible().catch(() => false)) {
    await opt.click(); await page.waitForTimeout(900);
    log._apresOption = { url: page.url(), rows: await rows.count() };
    await css(page.getByRole("button", { name: /provider/i }).first(), "filtre.pastille.active");
    await page.screenshot({ path: `${OUT}/07-filtre-actif.png`, clip: { x: 240, y: 0, width: 1200, height: 260 } });
  }
  await page.keyboard.press("Escape");
  await page.waitForTimeout(400);
  log._apresEscape = { listbox: await lb.isVisible().catch(() => false), url: page.url() };

  // ----- Tri -----
  await ouvrir(page, 1440, 900);
  const tri = page.getByRole("button", { name: /sort by context/i });
  const avant = await page.locator("table thead th").evaluateAll((ths) => ths.map((t) => t.getAttribute("aria-sort")));
  await tri.click(); await page.waitForTimeout(1000);
  const apres = await page.locator("table thead th").evaluateAll((ths) => ths.map((t) => t.getAttribute("aria-sort")));
  log._tri = { avant, apres, url: page.url(), groupRowsAfter: await page.locator("table tbody tr button[aria-expanded]").count() };
  await css(tri, "th.bouton-tri.actif");
  await page.screenshot({ path: `${OUT}/08-tri-actif.png`, clip: { x: 240, y: 90, width: 1200, height: 260 } });
  await tri.click(); await page.waitForTimeout(800);
  log._tri2 = { url: page.url(), aria: await page.locator("table thead th").evaluateAll((ths) => ths.map((t) => t.getAttribute("aria-sort"))) };

  // ----- Groupe replié -----
  await ouvrir(page, 1440, 900);
  const g = page.locator("table tbody tr button[aria-expanded]").first();
  const n0 = await rows.count();
  await g.click(); await page.waitForTimeout(700);
  log._groupe = { avant: n0, apres: await rows.count(), expanded: await g.getAttribute("aria-expanded") };
  await page.screenshot({ path: `${OUT}/09-groupe-replie.png`, clip: { x: 240, y: 90, width: 1200, height: 300 } });

  // ----- Rail replié -----
  const rep = page.getByRole("button", { name: /collapse sidebar/i });
  await rep.click(); await page.waitForTimeout(600);
  await css(page.locator("aside"), "rail.replie");
  await page.screenshot({ path: `${OUT}/10-rail-replie.png` });
  log._railStorage = await page.evaluate(() => ({ ls: Object.keys(localStorage), cookie: document.cookie.split(";").map((c) => c.split("=")[0].trim()) }));
  const exp = page.getByRole("button", { name: /expand sidebar/i });
  if (await exp.isVisible().catch(() => false)) await exp.click();

  // ----- Pied de page / plein écran du tableau -----
  log._doc = await page.evaluate(() => ({
    lang: document.documentElement.lang,
    skip: [...document.querySelectorAll("a")].filter((a) => /skip|contenu|content/i.test(a.textContent)).length,
    h1: [...document.querySelectorAll("h1,h2")].map((h) => h.tagName + ":" + h.textContent.trim().length),
    tableCaption: !!document.querySelector("table caption"),
    thScope: [...document.querySelectorAll("thead th")].map((t) => t.getAttribute("scope")),
    rowsWithRoleLink: document.querySelectorAll("tr[role=link], tr[onclick], tr a[class*='absolute']").length,
    nestedInteractive: [...document.querySelectorAll("tbody tr")].slice(0, 30).filter((tr) => tr.querySelectorAll("a,button,input").length > 1).length,
    reduceMotionRules: [...document.styleSheets].flatMap((s) => { try { return [...s.cssRules]; } catch { return []; } }).filter((r) => r.conditionText && r.conditionText.includes("reduced-motion")).length,
    themeColor: document.querySelector("meta[name=theme-color]")?.content,
    viewportMeta: document.querySelector("meta[name=viewport]")?.content,
  }));
  await ctx.close();
}

// ---------- Points de rupture ----------
const tailles = [
  ["1280", 1280, 800, 1, false],
  ["1024", 1024, 768, 1, false],
  ["901", 901, 800, 1, false],
  ["900", 900, 800, 1, false],
  ["768", 768, 1024, 1, true],
  ["390", 390, 844, 2, true],
];
log._responsive = {};
for (const [nom, w, h, dpr, mobile] of tailles) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dpr, isMobile: mobile, hasTouch: mobile, locale: "en-US" });
  const page = await ctx.newPage();
  await ouvrir(page, w, h);
  await page.screenshot({ path: `${OUT}/bp-${nom}.png` });
  log._responsive[nom] = await page.evaluate(() => {
    const q = (s) => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); const st = getComputedStyle(e); return { rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)], display: st.display, flexDir: st.flexDirection, pos: st.position }; };
    const filtres = [...document.querySelectorAll("main div")].find((d) => d.className.includes("max-sm:hidden"));
    const sc = document.querySelector("main div.overflow-auto");
    return {
      aside: q("aside"), main: q("main"), search: q("input[type=search], [role=searchbox]"),
      filtresVisibles: filtres ? getComputedStyle(filtres).display !== "none" : null,
      table: q("table"), scroller: sc ? { clientW: sc.clientWidth, scrollW: sc.scrollWidth } : null,
      boutonsFiltreMobile: [...document.querySelectorAll("main button")].filter((b) => b.offsetParent && /filter|filtre/i.test(b.textContent + (b.getAttribute("aria-label") || ""))).map((b) => (b.getAttribute("aria-label") || b.textContent).trim().slice(0, 20)),
      bodyScrollW: document.documentElement.scrollWidth,
      fontBody: getComputedStyle(document.body).fontSize,
      firstTd: (() => { const td = document.querySelector("tbody tr:nth-child(2) td"); if (!td) return null; const r = td.parentElement.getBoundingClientRect(); return Math.round(r.height); })(),
    };
  });
  if (nom === "390") {
    // bouton filtres mobile éventuel
    const btn = page.locator("main button").filter({ hasText: /filter/i }).first();
    if (await btn.isVisible().catch(() => false)) {
      await btn.click(); await page.waitForTimeout(600);
      await page.screenshot({ path: `${OUT}/bp-390-filtres.png` });
      log._mobileFiltres = "ouvert";
    }
    await page.evaluate(() => { const sc = document.querySelector("main div.overflow-auto"); if (sc) sc.scrollLeft = 300; });
    await page.waitForTimeout(300);
    await page.screenshot({ path: `${OUT}/bp-390-defilement-h.png` });
  }
  await ctx.close();
}

// ---------- Mouvement réduit ----------
{
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: "reduce" });
  const page = await ctx.newPage();
  await ouvrir(page, 1440, 900);
  log._reduced = await page.locator("aside").evaluate((e) => getComputedStyle(e).transitionDuration);
  await ctx.close();
}

fs.writeFileSync("/tmp/rea-out/measure-ref.json", JSON.stringify(log, null, 2));
console.log("ok", Object.keys(log).length);
await browser.close();
