import Link from "next/link";

export const metadata = {
  title: "La méthode",
  description:
    "Comment La Belle Copie choisit ce qu'elle publie : quatre paliers de préparation, une grille /20 calée sur les rapports de jury, un pare-feu doctrinal et un banc d'essai qui départage les modèles.",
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
      "On injecte le programme MP/MPSI du bon millésime — 2013 ou 2021 selon la session, résolu automatiquement. La copie ne mobilise plus que des outils autorisés.",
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

// La grille /20 — docs/BAREME.md, pondération calée sur la doctrine des rapports.
const GRILLE = [
  { critere: "Exactitude", def: "Résultats corrects ; bornes : existence et atteinte.", poids: "30 %" },
  { critere: "Rigueur & justification", def: "Hypothèses vérifiées avant d'invoquer un théorème — pas de « boîte noire ».", poids: "25 %" },
  { critere: "Complétude & profondeur", def: "Anti-grappillage : les questions pivots traitées à fond.", poids: "15 %" },
  { critere: "Honnêteté intellectuelle", def: "Pas de bluff, pas d'inégalité maquillée, pas de théorème inventé.", poids: "10 %" },
  { critere: "Maîtrise du cours & périmètre", def: "Outils du programme uniquement, théorèmes nommés avec leurs hypothèses.", poids: "10 %" },
  { critere: "Rédaction, structure & concision", def: "Quantificateurs explicites, structure lisible, français correct.", poids: "10 %" },
];

export default function PageMethode() {
  return (
    <div>
      {/* ── Intro ────────────────────────────────────────────── */}
      <section className="border-b border-rule">
        <div className="mx-auto max-w-4xl px-4 py-16 sm:py-20">
          <p className="eyebrow">La méthode</p>
          <h1 className="mt-3 max-w-2xl font-serif text-4xl font-semibold leading-[1.05] tracking-tight text-ink sm:text-5xl">
            Quatre paliers, une grille, un pare-feu.
          </h1>
          <p className="mt-6 max-w-xl text-lg leading-relaxed text-ink-2">
            Pas de modèle nu lâché sur l&apos;énoncé. L&apos;IA-candidate reçoit un
            dossier, sa copie est notée sur la grille des rapports de jury, et seule
            la meilleure est publiée. Voici comment.
          </p>
        </div>
      </section>

      {/* ── Les 4 paliers ────────────────────────────────────── */}
      <section className="border-b border-rule bg-panel">
        <div className="mx-auto max-w-5xl px-4 py-16">
          <p className="eyebrow">Étape 1 — préparer l&apos;IA-candidate</p>
          <h2 className="mt-3 max-w-2xl font-serif text-3xl font-semibold leading-tight text-ink">
            Quatre paliers cumulatifs
          </h2>
          <p className="mt-3 max-w-xl text-ink-2">
            À chaque marche, on ajoute un document du corpus — et la copie se
            rapproche de l&apos;attendu.
          </p>

          <ol className="mt-10 grid gap-px overflow-hidden rounded-[3px] border border-rule bg-rule sm:grid-cols-2 lg:grid-cols-4">
            {PALIERS.map((p, i) => (
              <li
                key={p.n}
                className={`flex flex-col p-5 ${i === 3 ? "bg-[#fbf6ee]" : "bg-white"}`}
              >
                <div className="flex items-baseline justify-between">
                  <span className={`mono text-2xl font-semibold ${i === 3 ? "text-marge" : "text-ink-2"}`}>
                    {p.n}
                  </span>
                  <span className="eyebrow eyebrow--muted">{p.nom}</span>
                </div>
                <p className="mono mt-4 text-[0.8rem] text-ink">{p.ajoute}</p>
                <p className="mt-2 text-sm leading-relaxed text-ink-2">{p.detail}</p>
              </li>
            ))}
          </ol>
          <p className="mono mt-6 text-xs text-ink-2">
            Palier 04 injecte le rapport de l&apos;épreuve étudiée → seul niveau qui
            produit un « corrigé ». Les autres restent des copies IA, signalées comme telles.
          </p>
        </div>
      </section>

      {/* ── La grille /20 ────────────────────────────────────── */}
      <section className="border-b border-rule">
        <div className="mx-auto max-w-4xl px-4 py-16">
          <p className="eyebrow">Étape 2 — noter comme le jury</p>
          <h2 className="mt-3 font-serif text-3xl font-semibold leading-tight text-ink">
            La grille /20 — six critères, pondérés comme le jury
          </h2>
          <p className="mt-4 max-w-xl text-ink-2">
            Exactitude et rigueur pèsent 55 % : « une erreur prime sur toute qualité
            de forme », « une affirmation n&apos;est pas une preuve ». La forme, 10 % —
            l&apos;ordre de grandeur d&apos;un malus de présentation.
          </p>

          <div className="paper mt-8 overflow-hidden rounded-[3px]">
            <div className="grid grid-cols-[1fr_5rem] gap-4 border-b border-rule bg-panel px-5 py-3">
              <span className="mono text-[0.68rem] font-semibold uppercase tracking-[0.13em] text-ink-2">
                Critère
              </span>
              <span className="mono text-right text-[0.68rem] font-semibold uppercase tracking-[0.13em] text-ink-2">
                Poids
              </span>
            </div>
            {GRILLE.map((g) => (
              <div
                key={g.critere}
                className="grid grid-cols-[1fr_5rem] items-baseline gap-4 border-b border-rule/60 px-5 py-3.5 last:border-b-0"
              >
                <span className="text-[0.98rem] leading-snug text-ink">
                  <strong className="font-semibold">{g.critere}</strong>
                  <span className="text-ink-2"> — {g.def}</span>
                </span>
                <span className="mono text-right text-[0.85rem] font-semibold text-encre">
                  {g.poids}
                </span>
              </div>
            ))}
          </div>
          <p className="mono mt-4 text-xs leading-relaxed text-ink-2">
            + axe séparé : fidélité au rapport, /10 — évalué seulement si le rapport
            est injecté · le score /20 est recalculé par le script, jamais par le modèle.
          </p>
        </div>
      </section>

      {/* ── Le banc d'essai ──────────────────────────────────── */}
      <section className="border-b border-rule bg-panel">
        <div className="mx-auto max-w-4xl px-4 py-16">
          <p className="eyebrow">Étape 3 — départager les modèles</p>
          <h2 className="mt-3 font-serif text-3xl font-semibold leading-tight text-ink">
            Plusieurs modèles concourent. Un seul est publié.
          </h2>
          <p className="mt-4 max-w-xl text-ink-2">
            La même épreuve, plusieurs modèles, la même grille. On publie le meilleur
            corrigé au coût le plus juste — le banc d&apos;essai reste en coulisse, le
            catalogue n&apos;expose que son résultat.
          </p>

          <div className="mt-8 grid gap-px overflow-hidden rounded-[3px] border border-rule bg-rule sm:grid-cols-3">
            {[
              { t: "Générer", d: "La même épreuve, plusieurs modèles, plusieurs paliers. Un protocole identique pour tous." },
              { t: "Noter", d: "Grille /20 alignée sur les attentes du jury. Question par question, ce qui vaut des points." },
              { t: "Retenir", d: "Le meilleur corrigé au coût le plus juste. Un seul document par épreuve passe en catalogue." },
            ].map((e, i) => (
              <div key={e.t} className="bg-white p-5">
                <span className="mono text-2xl font-semibold text-encre">
                  {String(i + 1).padStart(2, "0")}
                </span>
                <p className="mono mt-3 text-[0.9rem] font-medium text-ink">{e.t}</p>
                <p className="mt-2 text-sm leading-relaxed text-ink-2">{e.d}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── Pare-feu doctrinal & cadre ───────────────────────── */}
      <section className="border-b border-rule">
        <div className="mx-auto max-w-4xl px-4 py-16">
          <p className="eyebrow">Le pare-feu doctrinal</p>
          <h2 className="mt-3 font-serif text-3xl font-semibold leading-tight text-ink">
            Une épreuve ne se réfère qu&apos;à sa banque
          </h2>
          <p className="mt-4 max-w-xl text-ink-2">
            Une copie X / X-ENS ne se rédige ni ne se note avec du matériau
            d&apos;une autre banque. Chaque corrigé reste ancré sur le programme
            officiel du bon millésime et sur les rapports de jury de la même
            filière. Le pare-feu est mécanique : le script refuse tout rapport
            étranger à la banque.
          </p>

          <div className="mt-8 rounded-[3px] border border-[#e7c0b6] bg-marge-wash px-6 py-5">
            <p className="mono text-[0.68rem] font-semibold uppercase tracking-[0.13em] text-marge">
              Le cadre
            </p>
            <p className="mt-2 leading-relaxed text-ink">
              Les corrigés sont notre œuvre : ils répondent à la numérotation du
              sujet sans le réénoncer. Les énoncés ne sont pas rehébergés — chaque
              épreuve renvoie au PDF officiel de sa banque. Les rapports de jury
              reproduits (X / X-ENS) sont des documents administratifs, réutilisés
              au titre du CRPA avec attribution.
            </p>
          </div>
        </div>
      </section>

      {/* ── CTA ──────────────────────────────────────────────── */}
      <section>
        <div className="mx-auto max-w-3xl px-4 py-20 text-center">
          <h2 className="font-serif text-3xl font-semibold text-ink">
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
