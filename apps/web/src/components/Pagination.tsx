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
  searchParams: Record<string, string | undefined>;
}) {
  const pages = Math.max(1, Math.ceil(count / pageSize));
  if (pages <= 1) return null;

  const lien = (p: number) => {
    const sp = new URLSearchParams();
    for (const [k, v] of Object.entries(searchParams)) {
      if (v && k !== "page") sp.set(k, v);
    }
    if (p > 1) sp.set("page", String(p));
    const s = sp.toString();
    return `/epreuves${s ? `?${s}` : ""}`;
  };

  const classe =
    "mono rounded-md border border-rule px-3 py-1.5 text-[0.78rem] text-ink-2 transition hover:border-ink hover:text-ink";

  return (
    <nav className="mt-10 flex items-center justify-between border-t border-rule pt-5" aria-label="Pagination">
      {page > 1 ? (
        <Link href={lien(page - 1)} className={classe}>
          ← Précédent
        </Link>
      ) : (
        <span />
      )}
      <span className="mono text-xs text-ink-2">
        Page {page} / {pages} · {count} épreuve{count > 1 ? "s" : ""}
      </span>
      {page < pages ? (
        <Link href={lien(page + 1)} className={classe}>
          Suivant →
        </Link>
      ) : (
        <span />
      )}
    </nav>
  );
}
