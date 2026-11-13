import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import fc from "fast-check";

import { Limiteur } from "./mcp/limite.ts";
import { cookieVisiteur, traiterBalise, type RelaisVue } from "./balise.ts";
import {
  DUREE_COOKIE_VISITEUR_S,
  NOM_COOKIE_VISITEUR,
  estPrechargement,
  estRobot,
  estVoieVueApi,
  formaterVues,
  identifiantValide,
  lireCompte,
  provenanceAcceptee,
} from "./vues.ts";

const NAVIGATEUR =
  "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36";
const SLUG = "x-ens_mp_maths-a_2022";
const ID = "0b7c3a52-5f1e-4c4e-9a4b-2f6f8d1e9c10";

describe("formaterVues", () => {
  it("singulier, pluriel, milliers à la française", () => {
    assert.equal(formaterVues(1), "1 vue");
    assert.equal(formaterVues(2), "2 vues");
    assert.equal(formaterVues(1234), `${(1234).toLocaleString("fr-FR")} vues`);
    assert.match(formaterVues(1234), /^1\s234 vues$/u);
  });

  it("rien pour zéro, négatif ou illisible", () => {
    for (const valeur of [0, -3, 1.5, Number.NaN, null, undefined, "12"]) {
      assert.equal(formaterVues(valeur), "");
    }
  });

  it("propriété : le nombre relu est celui donné, le mot s'accorde", () => {
    fc.assert(
      fc.property(fc.integer({ min: 1, max: 10_000_000 }), (n) => {
        const texte = formaterVues(n);
        const [chiffres, mot] = texte.split(" ");
        assert.equal(Number((chiffres ?? "").replace(/\s/gu, "")), n);
        assert.equal(mot, n === 1 ? "vue" : "vues");
      }),
    );
  });
});

describe("filtres de la balise", () => {
  it("robots et navigateurs", () => {
    for (const ua of ["", null, "Googlebot/2.1", "Mozilla/5.0 HeadlessChrome/141", "curl/8", "GPTBot/1.0"]) {
      assert.ok(estRobot(ua), String(ua));
    }
    for (const ua of [NAVIGATEUR, "Mozilla/5.0 (Linux; Android 14; CUBOT X30) Chrome/141 Mobile"]) {
      assert.ok(!estRobot(ua), ua);
    }
  });

  it("préchargements", () => {
    assert.ok(estPrechargement(new Headers({ "next-router-prefetch": "1" })));
    assert.ok(estPrechargement(new Headers({ "sec-purpose": "prefetch;prerender" })));
    assert.ok(estPrechargement(new Headers({ purpose: "prefetch" })));
    assert.ok(!estPrechargement(new Headers({ accept: "*/*" })));
  });

  it("provenance", () => {
    assert.ok(provenanceAcceptee(new Headers({ "sec-fetch-site": "same-origin" }), "site.fr"));
    assert.ok(!provenanceAcceptee(new Headers({ "sec-fetch-site": "cross-site" }), "site.fr"));
    assert.ok(provenanceAcceptee(new Headers({ origin: "https://site.fr" }), "site.fr"));
    assert.ok(!provenanceAcceptee(new Headers({ origin: "https://autre.fr" }), "site.fr"));
  });

  it("voie Django réservée au serveur", () => {
    assert.ok(estVoieVueApi(`/api/catalog/epreuves/${SLUG}/vue/`));
    assert.ok(estVoieVueApi(`/api/catalog/epreuves/${SLUG}/vue`));
    assert.ok(!estVoieVueApi(`/api/catalog/epreuves/${SLUG}/`));
    assert.ok(!estVoieVueApi("/api/catalog/accueil/"));
  });

  it("identifiants et réponse", () => {
    assert.ok(identifiantValide(ID));
    assert.ok(!identifiantValide("court"));
    assert.ok(!identifiantValide(`${ID};x=1`));
    assert.equal(lireCompte({ nb_vues: 3 }), 3);
    assert.equal(lireCompte({ nb_vues: null }), null);
    assert.equal(lireCompte(null), null);
  });

  it("cookie : HttpOnly, SameSite=Lax, Secure en prod, ≤ 13 mois", () => {
    assert.ok(DUREE_COOKIE_VISITEUR_S <= 396 * 24 * 3600);
    const prod = cookieVisiteur(ID, true);
    assert.match(prod, new RegExp(`^${NOM_COOKIE_VISITEUR}=${ID}; `));
    for (const attribut of ["HttpOnly", "SameSite=Lax", "Secure", "Path=/"]) assert.ok(prod.includes(attribut));
    assert.ok(!cookieVisiteur(ID, false).includes("Secure"));
  });

  it("le proxy refuse la voie Django au navigateur", () => {
    const source = readFileSync(new URL("../proxy.ts", import.meta.url), "utf8");
    assert.ok(source.includes("estVoieVueApi(pathname)"));
  });
});

function requete(entetes: Record<string, string> = {}): Request {
  return new Request(`http://site.fr/vues/${SLUG}`, {
    method: "POST",
    headers: { "user-agent": NAVIGATEUR, "sec-fetch-site": "same-origin", host: "site.fr", ...entetes },
  });
}

function relaisFixe(compte: number, appels: { visiteur: string; ua: string }[] = []): RelaisVue {
  return async (_slug, visiteur, ua) => {
    appels.push({ visiteur, ua });
    return Response.json({ nb_vues: compte, comptee: true });
  };
}

describe("traiterBalise", () => {
  it("premier passage : tire un identifiant, pose le cookie, renvoie le compte", async () => {
    const appels: { visiteur: string; ua: string }[] = [];
    const reponse = await traiterBalise(requete(), SLUG, {
      relais: relaisFixe(5, appels),
      securise: true,
      limiteur: new Limiteur(),
      tirer: () => ID,
    });
    assert.equal(reponse.status, 200);
    assert.deepEqual(await reponse.json(), { nb_vues: 5, comptee: true });
    assert.equal(reponse.headers.get("cache-control"), "no-store");
    assert.match(reponse.headers.get("set-cookie") ?? "", /bc_visiteur=0b7c3a52/);
    assert.deepEqual(appels, [{ visiteur: ID, ua: NAVIGATEUR }]);
  });

  it("visiteur connu : réutilise le cookie, n'en repose pas", async () => {
    const appels: { visiteur: string; ua: string }[] = [];
    const reponse = await traiterBalise(requete({ cookie: `autre=1; ${NOM_COOKIE_VISITEUR}=${ID}` }), SLUG, {
      relais: relaisFixe(6, appels),
      securise: false,
      limiteur: new Limiteur(),
      tirer: () => "jamais-utilise-ici-0000",
    });
    assert.equal(reponse.headers.get("set-cookie"), null);
    assert.equal(appels[0]?.visiteur, ID);
  });

  it("robot, préchargement, autre site : pas de relais", async () => {
    const appels: { visiteur: string; ua: string }[] = [];
    const options = { relais: relaisFixe(1, appels), securise: false, limiteur: new Limiteur() };
    const cas: Record<string, string>[] = [
      { "user-agent": "Googlebot/2.1" },
      { "next-router-prefetch": "1" },
      { "sec-fetch-site": "cross-site" },
    ];
    for (const entetes of cas) {
      const reponse = await traiterBalise(requete(entetes), SLUG, options);
      assert.equal((await reponse.json()).comptee, false);
    }
    assert.equal(appels.length, 0);
  });

  it("débit plafonné par adresse", async () => {
    const options = { relais: relaisFixe(1), securise: false, limiteur: new Limiteur(2, 60_000) };
    const ip = { "x-forwarded-for": "203.0.113.9" };
    assert.equal((await traiterBalise(requete(ip), SLUG, options)).status, 200);
    assert.equal((await traiterBalise(requete(ip), SLUG, options)).status, 200);
    assert.equal((await traiterBalise(requete(ip), SLUG, options)).status, 429);
  });

  it("slug illisible et fiche inconnue : 404", async () => {
    const options = { relais: async () => new Response(null, { status: 404 }), securise: false, limiteur: new Limiteur() };
    assert.equal((await traiterBalise(requete(), "../etc", options)).status, 404);
    assert.equal((await traiterBalise(requete(), SLUG, options)).status, 404);
  });
});
