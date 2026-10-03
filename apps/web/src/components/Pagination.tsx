import Link from "next/link";

/**
 * Pagination du catalogue (composant serveur) : liens Précédent / Suivant construits
 * sur les searchParams courants — préchargés par Next, navigation instantanée.
 */
export function Pagination({
  count,
  page,
  pageSize,
  searchParams,
}: {
  count: number;
  page: number;
  pageSize: number;
  searchParams: Record<string, string | string[] | undefined>;
}) {
  const pages = Math.max(1, Math.ceil(count / pageSize));
  if (pages <= 1) return null;

  const lien = (p: number) => {
    const sp = new URLSearchParams();
    for (const [k, v] of Object.entries(searchParams)) {
      if (k === "page" || v === undefined) continue;
      const valeurs = Array.isArray(v) ? v : [v];
      for (const item of valeurs) {
        if (item) sp.append(k, item);
      }
    }
    if (p > 1) sp.set("page", String(p));
    const s = sp.toString();
    return `/${s ? `?${s}` : ""}`;
  };

  return (
    <nav className="mt-3 flex items-center justify-between text-[13px] text-[#737373]" aria-label="Pagination">
      {page > 1 ? (
        <Link href={lien(page - 1)} className="underline hover:text-[#0a0a0a]">
          ← Précédent
        </Link>
      ) : (
        <span />
      )}
      <span className="font-mono text-[11px]">
        Page {page} / {pages}
      </span>
      {page < pages ? (
        <Link href={lien(page + 1)} className="underline hover:text-[#0a0a0a]">
          Suivant →
        </Link>
      ) : (
        <span />
      )}
    </nav>
  );
}
