/**
 * Build de production du front léger (`apps/web`) :
 * 1. Pré-rend le spécimen KaTeX de `/methode` (`dist/specimen.json`) au build.
 * 2. Compile Tailwind v4 + CSS maison (`dist/static/app.css`) et copie KaTeX CSS/fonts.
 * 3. Bundle les îlots client en ESM avec code-splitting (`dist/static/app.js` + chunk KaTeX différé).
 * 4. Bundle le serveur HTTP SSR Node 22 en un unique fichier (`dist/server.mjs`).
 */
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { cpSync, mkdirSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

import * as esbuild from "esbuild";

import { lireSpecimen } from "../src/lib/specimenCorrige.ts";

const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const DIST = path.join(RACINE, "dist");
const STATIC = path.join(DIST, "static");

const debut = Date.now();

rmSync(DIST, { recursive: true, force: true });
mkdirSync(path.join(STATIC, "katex"), { recursive: true });

// 1. Spécimen KaTeX pré-calculé au build (zéro `katex` ni `unified` au runtime serveur).
const specimen = lireSpecimen();
writeFileSync(path.join(DIST, "specimen.json"), JSON.stringify(specimen));

// 2. Feuille de style KaTeX et polices servies sous `/_next/static/katex/`.
const katexDist = path.join(RACINE, "node_modules/katex/dist");
cpSync(path.join(katexDist, "katex.min.css"), path.join(STATIC, "katex/katex.min.css"));
cpSync(path.join(katexDist, "fonts"), path.join(STATIC, "katex/fonts"), { recursive: true });

// 3. Compilation CSS Tailwind v4.
const twBin = path.join(RACINE, "node_modules/.bin/tailwindcss");
execFileSync(
  twBin,
  ["-i", path.join(RACINE, "src/styles/app.css"), "-o", path.join(STATIC, "app.css"), "--minify"],
  { cwd: RACINE, stdio: "inherit" },
);

// 4. Bundle client ESM avec chunk différé pour KaTeX (`import("./katex-client.ts")`).
await esbuild.build({
  entryPoints: [path.join(RACINE, "src/client/app.ts")],
  outdir: STATIC,
  bundle: true,
  format: "esm",
  splitting: true,
  minify: true,
  target: ["es2022"],
  chunkNames: "chunks/[name]-[hash]",
  logLevel: "warning",
});

// 5. Bundle serveur SSR Node 22 (unique fichier autonome).
await esbuild.build({
  entryPoints: [path.join(RACINE, "src/serveur/index.ts")],
  outfile: path.join(DIST, "server.mjs"),
  bundle: true,
  platform: "node",
  target: "node22",
  format: "esm",
  minify: true,
  logLevel: "warning",
});

// 6. Empreinte de version des assets pour le cache immuable.
const empreinte = createHash("sha256")
  .update(readFileSync(path.join(STATIC, "app.css")))
  .update(readFileSync(path.join(STATIC, "app.js")))
  .digest("hex")
  .slice(0, 8);
writeFileSync(path.join(DIST, "manifest.json"), JSON.stringify({ version: empreinte }));

const tailleKo = (fichier) => `${(statSync(fichier).size / 1024).toFixed(1)} Ko`;
console.log(
  `✓ Build web terminé en ${Date.now() - debut} ms ` +
    `(server.mjs ${tailleKo(path.join(DIST, "server.mjs"))}, ` +
    `app.css ${tailleKo(path.join(STATIC, "app.css"))}, ` +
    `app.js ${tailleKo(path.join(STATIC, "app.js"))}, v=${empreinte})`,
);
