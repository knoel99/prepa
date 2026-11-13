/**
 * Limiteur de débit du serveur MCP, en mémoire du processus (fenêtre glissante).
 *
 * L'API Django limite par adresse IP, mais elle ne voit que le front : tous les
 * appels MCP lui arrivent de la même adresse. Le plafond se pose donc ici, par
 * client. Un seul processus Next sert le site : pas d'état partagé nécessaire.
 */

export const FENETRE_MS = 60_000;
export const MAX_PAR_FENETRE = 60;
const MAX_CLES = 5_000;

export type Verdict = { autorise: true } | { autorise: false; reessayerDansS: number };

export class Limiteur {
  private readonly appels = new Map<string, number[]>();

  private readonly max: number;
  private readonly fenetreMs: number;

  constructor(max: number = MAX_PAR_FENETRE, fenetreMs: number = FENETRE_MS) {
    this.max = max;
    this.fenetreMs = fenetreMs;
  }

  verifier(cle: string, maintenant: number = Date.now()): Verdict {
    const debut = maintenant - this.fenetreMs;
    const recents = (this.appels.get(cle) ?? []).filter((t) => t > debut);
    if (recents.length >= this.max) {
      this.appels.set(cle, recents);
      const plusAncien = recents[0] ?? maintenant;
      return {
        autorise: false,
        reessayerDansS: Math.max(1, Math.ceil((plusAncien + this.fenetreMs - maintenant) / 1000)),
      };
    }
    recents.push(maintenant);
    this.appels.set(cle, recents);
    if (this.appels.size > MAX_CLES) this.purger(debut);
    return { autorise: true };
  }

  private purger(debut: number): void {
    for (const [cle, temps] of this.appels) {
      if (temps.every((t) => t <= debut)) this.appels.delete(cle);
    }
    // Toujours trop de clés actives : on oublie les plus anciennes plutôt que de grossir.
    while (this.appels.size > MAX_CLES) {
      const premiere = this.appels.keys().next().value;
      if (premiere === undefined) break;
      this.appels.delete(premiere);
    }
  }
}

/**
 * Plages anycast de Cloudflare, relevées le 2026-11-13.
 * https://www.cloudflare.com/ips-v4
 * https://www.cloudflare.com/ips-v6
 */
const PLAGES_CLOUDFLARE = [
  "173.245.48.0/20",
  "103.21.244.0/22",
  "103.22.200.0/22",
  "103.31.4.0/22",
  "141.101.64.0/18",
  "108.162.192.0/18",
  "190.93.240.0/20",
  "188.114.96.0/20",
  "197.234.240.0/22",
  "198.41.128.0/17",
  "162.158.0.0/15",
  "104.16.0.0/13",
  "104.24.0.0/14",
  "172.64.0.0/13",
  "131.0.72.0/22",
  "2400:cb00::/32",
  "2606:4700::/32",
  "2803:f800::/32",
  "2405:b500::/32",
  "2405:8100::/32",
  "2a06:98c0::/29",
  "2c0f:f248::/32",
] as const;

type Plage = { v: 4; reseau: number; bits: number } | { v: 6; reseau: number[]; bits: number };

function entierV4(ip: string): number | null {
  const parties = ip.split(".");
  if (parties.length !== 4) return null;
  let n = 0;
  for (const partie of parties) {
    if (!/^\d{1,3}$/.test(partie)) return null;
    const octet = Number(partie);
    if (octet > 255) return null;
    n = (n * 256 + octet) >>> 0;
  }
  return n;
}

function motsV6(ip: string): number[] | null {
  const brut = ip.toLowerCase();
  if (brut.includes(".")) return null;
  const moities = brut.split("::");
  if (moities.length > 2) return null;
  const gauche = moities[0] ? moities[0].split(":") : [];
  const droite = moities.length === 2 && moities[1] ? moities[1].split(":") : [];
  if (moities.length === 1 && gauche.length !== 8) return null;
  const trou = moities.length === 2 ? 8 - gauche.length - droite.length : 0;
  if (trou < 0) return null;
  const groupes = moities.length === 2 ? [...gauche, ...Array<string>(trou).fill("0"), ...droite] : gauche;
  if (groupes.length !== 8) return null;
  const mots: number[] = [];
  for (const groupe of groupes) {
    if (!/^[0-9a-f]{1,4}$/.test(groupe)) return null;
    mots.push(Number.parseInt(groupe, 16));
  }
  return mots;
}

function dansV4(ip: number, reseau: number, bits: number): boolean {
  const masque = bits <= 0 ? 0 : bits >= 32 ? 0xffffffff : (0xffffffff << (32 - bits)) >>> 0;
  return (ip & masque) === (reseau & masque);
}

function dansV6(ip: number[], reseau: number[], bits: number): boolean {
  let reste = bits;
  for (let i = 0; i < 8; i++) {
    const prendre = Math.min(16, Math.max(reste, 0));
    const masque = prendre === 0 ? 0 : prendre >= 16 ? 0xffff : (0xffff << (16 - prendre)) & 0xffff;
    if (((ip[i] ?? 0) & masque) !== ((reseau[i] ?? 0) & masque)) return false;
    reste -= 16;
  }
  return true;
}

function compilerPlage(cidr: string): Plage {
  const [adresse, bitsTexte] = cidr.split("/");
  const bits = Number(bitsTexte);
  if (!adresse || !Number.isInteger(bits)) throw new Error(`plage Cloudflare illisible : ${cidr}`);
  const v4 = entierV4(adresse);
  if (v4 !== null) {
    if (bits < 0 || bits > 32) throw new Error(`plage Cloudflare illisible : ${cidr}`);
    return { v: 4, reseau: v4, bits };
  }
  const v6 = motsV6(adresse);
  if (v6 === null || bits < 0 || bits > 128) throw new Error(`plage Cloudflare illisible : ${cidr}`);
  return { v: 6, reseau: v6, bits };
}

const PLAGES: Plage[] = PLAGES_CLOUDFLARE.map(compilerPlage);

function estRelaisCloudflare(hop: string): boolean {
  const v4 = entierV4(hop);
  if (v4 !== null) return PLAGES.some((plage) => plage.v === 4 && dansV4(v4, plage.reseau, plage.bits));
  const v6 = motsV6(hop);
  if (v6 === null) return false;
  return PLAGES.some((plage) => plage.v === 6 && dansV6(v6, plage.reseau, plage.bits));
}

/**
 * Hop le plus à droite de X-Forwarded-For qui n'est pas une plage Cloudflare.
 * Le client peut préfixer l'en-tête, et le dernier hop peut être un relais.
 * Sans hop utilisable, X-Real-IP, puis « inconnu ».
 */
export function cleClient(entetes: Headers): string {
  const hops = (entetes.get("x-forwarded-for") ?? "")
    .split(",")
    .map((hop) => hop.trim())
    .filter((hop) => hop.length > 0);
  for (let i = hops.length - 1; i >= 0; i--) {
    const hop = hops[i];
    if (hop !== undefined && !estRelaisCloudflare(hop)) return hop;
  }
  return entetes.get("x-real-ip")?.trim() || "inconnu";
}
