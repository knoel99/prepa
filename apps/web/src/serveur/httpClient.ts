/**
 * Client HTTP/HTTPS natif (`node:http` / `node:https`) sans `undici` (économie
 * d'environ 8 Mio RSS au démarrage) et cache LRU mémoire borné en entrées et en octets.
 */
import http from "node:http";
import https from "node:https";
import { createGunzip, createInflate, createBrotliDecompress } from "node:zlib";
import type { Readable } from "node:stream";

const agentHttp = new http.Agent({ keepAlive: true, maxSockets: 16, keepAliveMsecs: 30_000 });
const agentHttps = new https.Agent({ keepAlive: true, maxSockets: 16, keepAliveMsecs: 30_000 });

export type ReponseHttp = {
  status: number;
  headers: http.IncomingHttpHeaders;
  corps: Buffer;
};

export type ReponseFlux = {
  status: number;
  headers: http.IncomingHttpHeaders;
  flux: Readable;
  detruire: () => void;
};

export type OptionsRequete = {
  method?: string;
  headers?: Record<string, string>;
  delaiMs?: number;
  signal?: AbortSignal;
  decompresser?: boolean;
  maxOctets?: number;
};

function erreurAbandon(raison?: unknown): Error {
  if (raison instanceof Error) return raison;
  const err = new Error(typeof raison === "string" ? raison : "Requête interrompue");
  err.name = "AbortError";
  return err;
}

/** Ouvre une connexion HTTP(S) et rend le flux brut ou décompressé (sans `undici`). */
export function ouvrirFluxHttp(urlStr: string, opts: OptionsRequete = {}): Promise<ReponseFlux> {
  return new Promise((resoudre, rejeter) => {
    if (opts.signal?.aborted) {
      rejeter(erreurAbandon(opts.signal.reason));
      return;
    }
    const url = new URL(urlStr);
    const estHttps = url.protocol === "https:";
    const mod = estHttps ? https : http;
    const headers: Record<string, string> = { ...(opts.headers ?? {}) };
    if (opts.decompresser !== false && !("accept-encoding" in headers) && !("Accept-Encoding" in headers)) {
      headers["Accept-Encoding"] = "gzip";
    }

    let fini = false;
    let minuteur: ReturnType<typeof setTimeout> | undefined;

    const req = mod.request(
      {
        protocol: url.protocol,
        hostname: url.hostname,
        port: url.port || (estHttps ? 443 : 80),
        path: `${url.pathname}${url.search}`,
        method: opts.method ?? "GET",
        headers,
        agent: estHttps ? agentHttps : agentHttp,
      },
      (res) => {
        if (fini) {
          res.resume();
          return;
        }
        fini = true;
        if (minuteur) clearTimeout(minuteur);
        opts.signal?.removeEventListener("abort", surAbandon);

        let flux: Readable = res;
        if (opts.decompresser !== false && opts.method !== "HEAD") {
          const enc = String(res.headers["content-encoding"] ?? "").toLowerCase().trim();
          if (enc === "gzip") {
            const g = createGunzip();
            res.on("error", (err) => g.destroy(err));
            res.pipe(g);
            flux = g;
          } else if (enc === "br") {
            const b = createBrotliDecompress();
            res.on("error", (err) => b.destroy(err));
            res.pipe(b);
            flux = b;
          } else if (enc === "deflate") {
            const d = createInflate();
            res.on("error", (err) => d.destroy(err));
            res.pipe(d);
            flux = d;
          }
        }
        resoudre({
          status: res.statusCode ?? 502,
          headers: res.headers,
          flux,
          detruire: () => {
            res.destroy();
            if (flux !== res) flux.destroy();
            req.destroy();
          },
        });
      },
    );

    const echouer = (err: unknown) => {
      if (fini) return;
      fini = true;
      if (minuteur) clearTimeout(minuteur);
      opts.signal?.removeEventListener("abort", surAbandon);
      req.destroy();
      rejeter(err instanceof Error ? err : new Error(String(err)));
    };

    // Toujours attacher l'écouteur d'erreur avant toute destruction éventuelle.
    req.on("error", echouer);

    const surAbandon = () => echouer(erreurAbandon(opts.signal?.reason));
    if (opts.signal) {
      opts.signal.addEventListener("abort", surAbandon, { once: true });
    }
    if (opts.delaiMs && opts.delaiMs > 0) {
      minuteur = setTimeout(() => {
        const err = new Error(`Délai dépassé (${opts.delaiMs} ms)`);
        err.name = "TimeoutError";
        echouer(err);
      }, opts.delaiMs);
    }

    req.end();
  });
}

/** Exécute une requête HTTP(S) complète et lit son corps (borné si `maxOctets` est fourni). */
export async function requeteHttp(urlStr: string, opts: OptionsRequete = {}): Promise<ReponseHttp> {
  const rep = await ouvrirFluxHttp(urlStr, opts);
  const max = opts.maxOctets ?? 16 * 1024 * 1024;
  return new Promise((resoudre, rejeter) => {
    const morceaux: Buffer[] = [];
    let total = 0;
    let depasse = false;
    let minuteur: ReturnType<typeof setTimeout> | undefined;

    const nettoyer = () => {
      if (minuteur) clearTimeout(minuteur);
      opts.signal?.removeEventListener("abort", surAbandon);
    };
    const surAbandon = () => {
      nettoyer();
      rep.detruire();
      rejeter(erreurAbandon(opts.signal?.reason));
    };
    if (opts.signal) {
      if (opts.signal.aborted) {
        surAbandon();
        return;
      }
      opts.signal.addEventListener("abort", surAbandon, { once: true });
    }
    if (opts.delaiMs && opts.delaiMs > 0) {
      minuteur = setTimeout(() => {
        nettoyer();
        rep.detruire();
        const err = new Error(`Délai lecture dépassé (${opts.delaiMs} ms)`);
        err.name = "TimeoutError";
        rejeter(err);
      }, opts.delaiMs);
    }

    rep.flux.on("data", (morceau: Buffer) => {
      total += morceau.length;
      if (total > max) {
        depasse = true;
        nettoyer();
        rep.detruire();
        rejeter(new Error("Réponse trop volumineuse"));
        return;
      }
      morceaux.push(morceau);
    });
    rep.flux.on("error", (err) => {
      if (depasse) return;
      nettoyer();
      rejeter(err);
    });
    rep.flux.on("end", () => {
      if (depasse) return;
      nettoyer();
      resoudre({
        status: rep.status,
        headers: rep.headers,
        corps: morceaux.length === 1 ? morceaux[0]! : Buffer.concat(morceaux, total),
      });
    });
  });
}

/**
 * Cache LRU borné en nombre d'entrées et en octets estimés, avec TTL et
 * mutualisation des lectures concurrentes. Remplace le cache disque illimité de Next.
 */
export class CacheLru<T> {
  private readonly entrees = new Map<string, { valeur: T; expireA: number; poids: number }>();
  private readonly enCours = new Map<string, Promise<T>>();
  private poidsTotal = 0;
  private readonly maxEntrees: number;
  private readonly maxOctets: number;

  constructor(maxEntrees: number, maxOctets: number) {
    this.maxEntrees = maxEntrees;
    this.maxOctets = maxOctets;
  }

  lire(cle: string, maintenant = Date.now()): T | undefined {
    const e = this.entrees.get(cle);
    if (!e) return undefined;
    if (maintenant >= e.expireA) {
      this.entrees.delete(cle);
      this.poidsTotal -= e.poids;
      return undefined;
    }
    // Touche LRU : déplace en fin de Map.
    this.entrees.delete(cle);
    this.entrees.set(cle, e);
    return e.valeur;
  }

  ecrire(cle: string, valeur: T, ttlMs: number, poids: number, maintenant = Date.now()): void {
    const ancien = this.entrees.get(cle);
    if (ancien) {
      this.entrees.delete(cle);
      this.poidsTotal -= ancien.poids;
    }
    if (poids > this.maxOctets) return;
    while (this.entrees.size >= this.maxEntrees || this.poidsTotal + poids > this.maxOctets) {
      const plusAncienne = this.entrees.keys().next().value;
      if (plusAncienne === undefined) break;
      const e = this.entrees.get(plusAncienne)!;
      this.entrees.delete(plusAncienne);
      this.poidsTotal -= e.poids;
    }
    this.entrees.set(cle, { valeur, expireA: maintenant + ttlMs, poids });
    this.poidsTotal += poids;
  }

  async obtenir(
    cle: string,
    ttlMs: number,
    calculer: () => Promise<T>,
    estimerPoids: (valeur: T) => number,
  ): Promise<T> {
    const deja = this.lire(cle);
    if (deja !== undefined) return deja;
    const promesse = this.enCours.get(cle);
    if (promesse) return promesse;
    const tache = calculer()
      .then((valeur) => {
        this.ecrire(cle, valeur, ttlMs, estimerPoids(valeur));
        return valeur;
      })
      .finally(() => {
        this.enCours.delete(cle);
      });
    this.enCours.set(cle, tache);
    return tache;
  }

  vider(): void {
    this.entrees.clear();
    this.poidsTotal = 0;
  }
}
