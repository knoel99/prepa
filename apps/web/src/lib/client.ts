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

/**
 * Adresse du visiteur : hop le plus à droite de X-Forwarded-For qui n'est pas une
 * plage Cloudflare (le client peut préfixer l'en-tête, et le dernier hop peut être
 * un relais). Sans hop utilisable, X-Real-IP, puis « inconnu ».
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
