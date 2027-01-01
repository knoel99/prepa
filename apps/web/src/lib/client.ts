import { BlockList, isIPv6 } from "node:net";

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

const RELAIS = new BlockList();
for (const plage of PLAGES_CLOUDFLARE) {
  const [reseau, bits] = plage.split("/");
  RELAIS.addSubnet(reseau!, Number(bits), isIPv6(reseau!) ? "ipv6" : "ipv4");
}

function estRelaisCloudflare(hop: string): boolean {
  try {
    return RELAIS.check(hop, isIPv6(hop) ? "ipv6" : "ipv4");
  } catch {
    // Pas une adresse IP : ce n'est pas un relais.
    return false;
  }
}

/** En-tête qui porte la clé du visiteur jusqu'à l'API (plafonds de débit par visiteur). */
export const ENTETE_CLIENT = "x-bellecopie-client";

/**
 * Une adresse IPv6 devient son préfixe /64 : un abonné reçoit tout un /64 et pourrait,
 * sinon, changer d'adresse à chaque requête pour échapper aux plafonds. IPv4 inchangée.
 */
export function prefixeClient(ip: string): string {
  if (!isIPv6(ip)) return ip;
  const v4 = /^::ffff:(\d+\.\d+\.\d+\.\d+)$/i.exec(ip);
  if (v4?.[1]) return v4[1];
  const [tete = "", queue = ""] = ip.toLowerCase().split("::");
  const debut = tete ? tete.split(":") : [];
  const fin = ip.includes("::") ? (queue ? queue.split(":") : []) : [];
  const groupes = [...debut, ...Array(8 - debut.length - fin.length).fill("0"), ...fin];
  return `${groupes.slice(0, 4).map((g) => g.replace(/^0+(?=.)/, "")).join(":")}::/64`;
}

/**
 * Adresse du visiteur : hop le plus à droite de X-Forwarded-For qui n'est pas une
 * plage Cloudflare (le client peut préfixer l'en-tête, et le dernier hop peut être
 * un relais). Sans hop utilisable, X-Real-IP, puis « inconnu ». IPv6 regroupée par /64.
 */
export type LecteurEntetes = { get(nom: string): string | null };

export function cleClient(entetes: LecteurEntetes): string {
  const hops = (entetes.get("x-forwarded-for") ?? "")
    .split(",")
    .map((hop) => hop.trim())
    .filter((hop) => hop.length > 0);
  for (let i = hops.length - 1; i >= 0; i--) {
    const hop = hops[i];
    if (hop !== undefined && !estRelaisCloudflare(hop)) return prefixeClient(hop);
  }
  const reel = entetes.get("x-real-ip")?.trim();
  return reel ? prefixeClient(reel) : "inconnu";
}
