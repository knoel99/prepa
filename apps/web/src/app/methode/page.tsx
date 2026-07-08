import Link from "next/link";

export const metadata = {
  title: "La méthode",
  description:
    "Comment La Belle Copie choisit ce qu'elle publie : quatre paliers de préparation, un banc d'essai qui départage les modèles d'IA, et un seul corrigé retenu par épreuve — le meilleur au coût le plus juste.",
  alternates: { canonical: "/methode" },
};

const PALIERS = [
  {
    n: "01",
    nom: "Touriste",
    ajoute: "Le sujet seul",
    detail:
      "Le modèle nu affronte l'énoncé, sans aide. Le point de départ : ce que « sait » l'IA avant préparation.",
  },
  {
    n: "02",
    nom: "Programme",
    ajoute: "+ le programme officiel",
    detail:
      "On injecte le programme MP/MPSI du bon millésime. La copie ne mobilise plus que des outils autorisés.",
  },
  {
    n: "03",
    nom: "Annales",
    ajoute: "+ les annales antérieures",
    detail:
      "Sujets, rapports et copies des sessions passées. L'IA-candidate apprend le style et les attentes de l'épreuve.",
  },
  {
    n: "04",
    nom: "Jury",
    ajoute: "+ le rapport de jury de l'épreuve",
    detail:
      "Le seul palier qui produit un vrai corrigé : la copie est relue à l'aune de ce que le jury a effectivement reproché.",
  },
];

export default function PageMethode() {
  return (
    <div>
      {/* ── Intro ────────────────────────────────────────────── */}
      <section className="border-b border-rule">
        <div className="mx-auto max-w-4xl px-4 py-16 sm:py-20">
          <p className="eyebrow">La méthode</p>
          <h1 className="mt-3 max-w-2xl font-serif text-4xl font-medium leading-[1.1] tracking-tight text-ink sm:text-5xl">
            Un corrigé ne vaut que par la rigueur qui le produit.
          </h1>
          <p className="mt-6 max-w-xl text-lg leading-relaxed text-ink-2">
            Derrière chaque document publié, il y a un banc d&apos;essai. On met
            plusieurs modèles d&apos;IA à l&apos;épreuve sur les mêmes annales,
            on note leurs copies sur la grille des rapports X / X-ENS, et on ne
            garde qu&apos;un corrigé par épreuve. Voici comment.
          </p>
        </div>
      </section>

      {/* ── Les 4 paliers ────────────────────────────────────── */}
      <section className="border-b border-rule bg-panel/50">
        <div className="mx-auto max-w-5xl px-4 py-16">
          <p className="eyebrow">Étape 1 — préparer l&apos;IA-candidate</p>
          <h2 className="mt-3 max-w-2xl font-serif text-3xl font-medium leading-tight text-ink">
            Quatre paliers cumulatifs
          </h2>
          <p className="mt-3 max-w-xl text-ink-2">
            À chaque marche, on ajoute un document du corpus — et la copie se
            rapproche de l&apos;attendu. C&apos;est notre levier expérimental
            principal.
          </p>

          <ol className="mt-10 grid gap-px overflow-hidden rounded-lg border border-rule bg-rule sm:grid-cols-2 lg:grid-cols-4">
            {PALIERS.map((p) => (
              <li key={p.n} className="flex flex-col bg-paper p-5">
                <div className="flex items-baseline justify-between">
                  <span className="mono text-2xl font-semibold text-marge">
                    {p.n}
                  </span>
                  <span className="eyebrow">{p.nom}</span>
                </div>
                <p className="mono mt-4 text-[0.8rem] text-ink">{p.ajoute}</p>
                <p className="mt-2 text-sm leading-relaxed text-ink-2">
                  {p.detail}
                </p>
              </li>
            ))}
          </ol>
          <p className="mono mt-6 text-xs text-ink-2">
            Palier 04 injecte le rapport de l&apos;épreuve étudiée → seul niveau
            qui produit un « corrigé ». Les autres restent des copies IA.
          </p>
        </div>
      </section>

      {/* ── Le banc d'essai : départager les modèles ─────────── */}
      <section className="border-b border-rule">
        <div className="mx-auto max-w-4xl px-4 py-16">
          <p className="eyebrow">Étape 2 — départager les modèles</p>
          <h2 className="mt-3 font-serif text-3xl font-medium leading-tight text-ink">
            Le modèle le moins cher capable du meilleur corrigé
          </h2>
          <p className="mt-4 max-w-xl text-ink-2">
            On génère la même copie avec plusieurs modèles et à plusieurs
            paliers, puis on la note sur une grille de 6+1 critères / 20 calée
            sur les rapports X / X-ENS. L&apos;objectif n&apos;est pas le modèle
            le plus prestigieux : c&apos;est le meilleur rapport qualité / coût.
          </p>

          <div className="mt-8 grid gap-px overflow-hidden rounded-lg border border-rule bg-rule sm:grid-cols-3">
            {[
              {
                t: "Générer",
                d: "La même épreuve, plusieurs modèles, plusieurs paliers. Un protocole identique pour tous.",
              },
              {
                t: "Noter",
                d: "Grille /20 alignée sur les attentes du jury. Question par question, ce qui vaut des points.",
              },
              {
                t: "Retenir",
                d: "Le meilleur corrigé au coût le plus juste. Un seul document par épreuve passe en catalogue.",
              },
            ].map((e, i) => (
              <div key={e.t} className="bg-paper p-5">
                <span className="mono text-2xl font-semibold text-marge">
                  {String(i + 1).padStart(2, "0")}
                </span>
                <p className="mono mt-3 text-[0.9rem] font-medium text-ink">
                  {e.t}
                </p>
                <p className="mt-2 text-sm leading-relaxed text-ink-2">{e.d}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── En coulisse vs côté client ───────────────────────── */}
      <section className="border-b border-rule bg-panel/50">
        <div className="mx-auto max-w-5xl px-4 py-16">
          <p className="eyebrow">La séparation</p>
          <h2 className="mt-3 max-w-2xl font-serif text-3xl font-medium leading-tight text-ink">
            Vous lisez le résultat, pas le banc d&apos;essai
          </h2>
          <p className="mt-3 max-w-xl text-ink-2">
            Le choix du modèle est une décision d&apos;ingénierie. Elle reste en
            coulisse pour que le catalogue expose un produit net : le corrigé.
          </p>

          <div className="mt-8 grid gap-6 sm:grid-cols-2">
            <article className="paper rounded-lg p-6">
              <span className="chip chip--marge">Côté client</span>
              <h3 className="mt-4 font-serif text-xl font-medium text-ink">
                Le corrigé, net
              </h3>
              <ul className="mt-3 space-y-2 text-[0.95rem] leading-relaxed text-ink-2">
                <li className="flex gap-2">
                  <span className="text-marge">✓</span> Un seul document par
                  épreuve — le meilleur.
                </li>
                <li className="flex gap-2">
                  <span className="text-marge">✓</span> Calé sur le rapport de
                  jury, suivant la numérotation du sujet.
                </li>
                <li className="flex gap-2">
                  <span className="text-marge">✓</span> Aucun jargon de modèle,
                  aucun coût de génération.
                </li>
              </ul>
            </article>
            <article className="paper rounded-lg p-6">
              <span className="chip">En interne</span>
              <h3 className="mt-4 font-serif text-xl font-medium text-ink">
                Le banc d&apos;essai
              </h3>
              <ul className="mt-3 space-y-2 text-[0.95rem] leading-relaxed text-ink-2">
                <li className="flex gap-2">
                  <span className="text-ink-2">·</span> Modèle × palier × coût,
                  comparés sur les mêmes annales.
                </li>
                <li className="flex gap-2">
                  <span className="text-ink-2">·</span> Grille de notation / 20
                  et note jury.
                </li>
                <li className="flex gap-2">
                  <span className="text-ink-2">·</span> Pare-feu doctrinal :
                  matériau X / X-ENS uniquement.
                </li>
              </ul>
            </article>
          </div>
        </div>
      </section>

      {/* ── Pare-feu doctrinal ───────────────────────────────── */}
      <section className="border-b border-rule">
        <div className="mx-auto max-w-4xl px-4 py-16">
          <p className="eyebrow">Le pare-feu doctrinal</p>
          <h2 className="mt-3 font-serif text-3xl font-medium leading-tight text-ink">
            Une épreuve de l&apos;X ne se réfère qu&apos;à l&apos;X
          </h2>
          <p className="mt-4 max-w-xl text-ink-2">
            Une copie X / X-ENS ne se note ni ne se rédige avec du matériau
            d&apos;une autre banque (Centrale, Mines…). Chaque corrigé reste
            ancré sur le programme officiel du bon millésime et sur les rapports
            de jury de la même filière. Pas de mélange, pas de faux-amis.
          </p>
        </div>
      </section>

      {/* ── CTA ──────────────────────────────────────────────── */}
      <section>
        <div className="mx-auto max-w-3xl px-4 py-20 text-center">
          <h2 className="font-serif text-3xl font-medium text-ink">
            Le résultat est en lecture libre.
          </h2>
          <p className="mx-auto mt-3 max-w-md text-ink-2">
            Ouvrez une épreuve : vous ne verrez que le corrigé retenu. Le banc
            d&apos;essai, lui, reste dans nos carnets.
          </p>
          <div className="mt-8 flex justify-center">
            <Link href="/epreuves" className="btn btn--primary">
              Parcourir le catalogue
            </Link>
          </div>
        </div>
      </section>
    </div>
  );
}
