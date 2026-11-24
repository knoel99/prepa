import assert from "node:assert/strict";
import { spawn, type ChildProcess } from "node:child_process";
import { createServer, type IncomingMessage, type ServerResponse } from "node:http";
import { once } from "node:events";
import path from "node:path";
import { after, before, describe, it } from "node:test";
import { fileURLToPath } from "node:url";

const SECRET = "secret-test-proxy-slash";
const RACINE_WEB = fileURLToPath(new URL("../..", import.meta.url));

type Recu = {
  method: string;
  url: string;
  front: string | null;
  host: string | null;
  client: string | null;
};
type Saut = { url: string; status: number; location: string | null; front: string | null };

const recus: Recu[] = [];
const journaux = { texte: "" };
let portAmont = 0;
let portFront = 0;
let amont: ReturnType<typeof createServer> | null = null;
let front: ChildProcess | null = null;

function dernierSegment(chemin: string): string {
  const propre = chemin.replace(/\/+$/, "");
  return propre.slice(propre.lastIndexOf("/") + 1);
}

function repondreAmont(req: IncomingMessage, res: ServerResponse) {
  const url = req.url ?? "/";
  const chemin = url.split("?")[0] ?? "/";
  const enteteFront = req.headers["x-bellecopie-front"];
  const enteteClient = req.headers["x-bellecopie-client"];
  recus.push({
    method: req.method ?? "GET",
    url,
    front: typeof enteteFront === "string" ? enteteFront : null,
    client: typeof enteteClient === "string" ? enteteClient : null,
    host: typeof req.headers.host === "string" ? req.headers.host : null,
  });
  const fichier = dernierSegment(chemin).includes(".");
  if (!chemin.endsWith("/") && !fichier) {
    const requete = url.includes("?") ? url.slice(url.indexOf("?")) : "";
    res.writeHead(301, { Location: `${chemin}/${requete}` });
    res.end();
    return;
  }
  const corps = JSON.stringify({ path: chemin });
  res.writeHead(200, { "Content-Type": "application/json", "Content-Length": Buffer.byteLength(corps) });
  if (req.method === "HEAD") res.end();
  else res.end(corps);
}

function portDe(serveur: ReturnType<typeof createServer>): number {
  const adresse = serveur.address();
  if (!adresse || typeof adresse === "string") throw new Error("port introuvable");
  return adresse.port;
}

async function reserverPort(): Promise<number> {
  const serveur = createServer();
  serveur.listen(0, "127.0.0.1");
  await once(serveur, "listening");
  const port = portDe(serveur);
  serveur.close();
  await once(serveur, "close");
  return port;
}

async function attendrePret() {
  const fin = Date.now() + 90_000;
  while (Date.now() < fin) {
    if (journaux.texte.includes("Local:")) return;
    if (front && front.exitCode !== null) {
      throw new Error(`Next s'est arrêté.\n${journaux.texte}`);
    }
    await new Promise((resoudre) => setTimeout(resoudre, 100));
  }
  throw new Error(`Next n'a pas démarré.\n${journaux.texte}`);
}

async function etape(url: string, method = "GET"): Promise<Saut> {
  const controle = new AbortController();
  const minute = setTimeout(() => controle.abort(), 60_000);
  try {
    const reponse = await fetch(url, { method, redirect: "manual", signal: controle.signal });
    await reponse.arrayBuffer();
    return {
      url,
      status: reponse.status,
      location: reponse.headers.get("location"),
      front: reponse.headers.get("x-bellecopie-front"),
    };
  } finally {
    clearTimeout(minute);
  }
}

async function chaine(url: string, method = "GET"): Promise<Saut[]> {
  const sauts: Saut[] = [];
  let courant = url;
  for (let i = 0; i < 5; i += 1) {
    const saut = await etape(courant, method);
    sauts.push(saut);
    if (saut.status < 300 || saut.status >= 400 || !saut.location) return sauts;
    const suivant = new URL(saut.location, courant).href;
    if (sauts.some((vu) => vu.url === suivant)) {
      sauts.push({ url: suivant, status: -1, location: "boucle", front: null });
      return sauts;
    }
    courant = suivant;
  }
  return sauts;
}

function detail(sauts: Saut[]): string {
  return `${JSON.stringify(sauts)}\n${journaux.texte.slice(-2500)}`;
}

describe("slash du proxy /api", { timeout: 180_000 }, () => {
  before(async () => {
    amont = createServer(repondreAmont);
    amont.listen(0, "127.0.0.1");
    await once(amont, "listening");
    portAmont = portDe(amont);
    // Réservé pendant que l'amont écoute : sinon le noyau peut rendre
    // le même port aux deux, et Next s'arrête (EADDRINUSE).
    portFront = await reserverPort();

    front = spawn(
      process.execPath,
      [
        path.join(RACINE_WEB, "node_modules/next/dist/bin/next"),
        "dev",
        "--hostname",
        "127.0.0.1",
        "--port",
        String(portFront),
      ],
      {
        cwd: RACINE_WEB,
        env: {
          ...process.env,
          API_ORIGIN: `http://127.0.0.1:${portAmont}`,
          BELLECOPIE_FRONT_SECRET: SECRET,
          NEXT_TELEMETRY_DISABLED: "1",
        },
        stdio: ["ignore", "pipe", "pipe"],
      },
    );
    front.stdout?.on("data", (morceau: Buffer) => {
      journaux.texte += morceau.toString();
    });
    front.stderr?.on("data", (morceau: Buffer) => {
      journaux.texte += morceau.toString();
    });
    await attendrePret();
  });

  after(async () => {
    if (front && front.exitCode === null) {
      front.kill("SIGTERM");
      await Promise.race([
        once(front, "exit"),
        new Promise((resoudre) => setTimeout(resoudre, 5_000)),
      ]);
      if (front.exitCode === null) front.kill("SIGKILL");
    }
    if (amont) {
      amont.close();
      await once(amont, "close");
    }
  });

  it("ne relaie que la lecture des documents et garde le 308 des pages", async () => {
    const base = `http://127.0.0.1:${portFront}`;

    // Le navigateur ne lit que les fichiers du store : liste, facettes, accueil,
    // instantané et toute voie hors catalogue répondent 404 sans atteindre Django.
    for (const chemin of [
      "/api",
      "/api/schema/",
      "/api/auth/x",
      "/api/auth%2Fjeton/",
      "/api/%61uth/jeton/",
      "/api/catalog",
      "/api/catalog/epreuves/",
      "/api/catalog/epreuves",
      "/api/catalog/epreuves/facettes/?concours=X-ENS",
      "/api/catalog/epreuves/demo/voisines/",
      "/api/catalog/accueil/",
      "/api/catalog/instantane/",
      "/api/catalog/documents",
      "/api/c%61talog/documents/a.pdf",
      "/api/catalog%2Fdocuments/a.pdf",
      "/api/catalog/documents%2Fa.pdf",
      "/api/auth%ZZ/",
    ]) {
      const ferme = await chaine(`${base}${chemin}`);
      assert.deepEqual(ferme.map((saut) => saut.status), [404], `${chemin} ${detail(ferme)}`);
    }
    // Les documents se lisent seulement : un POST ne part pas.
    const ecriture = await chaine(`${base}/api/catalog/documents/a.pdf`, "POST");
    assert.deepEqual(ecriture.map((saut) => saut.status), [405], detail(ecriture));
    assert.equal(recus.length, 0, "ni voie fermée ni écriture ne doit atteindre Django");

    const document = await chaine(`${base}/api/catalog/documents/a.pdf`);
    assert.deepEqual(document.map((saut) => saut.status), [200], detail(document));
    // L'hôte privé de l'API ne s'affiche pas au navigateur (plus de rewrite du proxy).
    const brute = await fetch(`${base}/api/catalog/documents/a.pdf`);
    await brute.arrayBuffer();
    assert.equal(brute.headers.get("x-middleware-rewrite"), null);
    assert.equal(document[0]?.front, null);
    const vu = recus.find((recu) => recu.url === "/api/catalog/documents/a.pdf");
    assert.ok(vu, JSON.stringify(recus));
    assert.equal(vu.front, SECRET);
    assert.equal(vu.host, `127.0.0.1:${portAmont}`);

    const entete = await chaine(`${base}/api/catalog/documents/annales/x/sujet.tex?x=1`, "HEAD");
    assert.deepEqual(entete.map((saut) => saut.status), [200], detail(entete));

    // L'adresse du visiteur accompagne le secret ; celle que le navigateur prétend est remplacée.
    const usurpe = await fetch(`${base}/api/catalog/documents/b.pdf`, {
      headers: { "x-bellecopie-client": "6.6.6.6", "x-forwarded-for": "198.51.100.7" },
    });
    await usurpe.arrayBuffer();
    const vuClient = recus.find((recu) => recu.url === "/api/catalog/documents/b.pdf");
    assert.equal(vuClient?.client, "198.51.100.7", JSON.stringify(recus));

    const pageSlash = await chaine(`${base}/methode/`);
    assert.equal(pageSlash[0]?.status, 308, detail(pageSlash));
    assert.equal(new URL(pageSlash[0]?.location ?? "", base).pathname, "/methode");
    assert.equal(pageSlash.at(-1)?.status, 200, detail(pageSlash));
    assert.notEqual(pageSlash.at(-1)?.location, "boucle");

    const page = await chaine(`${base}/methode`);
    assert.equal(page[0]?.status, 200, detail(page));
    assert.equal(page.length, 1);

    const fichier = await chaine(`${base}/llms.txt/`);
    assert.equal(fichier[0]?.status, 308, detail(fichier));
    assert.equal(new URL(fichier[0]?.location ?? "", base).pathname, "/llms.txt");
    assert.equal(fichier.at(-1)?.status, 200, detail(fichier));

    const racine = await chaine(`${base}/`);
    assert.equal(racine.length, 1, detail(racine));
    assert.equal(racine[0]?.status, 200);
  });
});
