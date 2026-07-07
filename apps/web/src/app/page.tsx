import Link from "next/link";
import { HeroCopie } from "@/components/HeroCopie";

// Preuves honnêtes (aucune statistique inventée) : ce qui distingue un corrigé.
const PREUVES = [
  {
    t: "Calé sur le rapport de jury",
    d: "Chaque corrigé est relu à l'aune de ce que le jury a réellement reproché.",
  },
  {
    t: "Au programme du bon millésime",
    d: "Réforme 2021 gérée : programme 2013 ou 2021 selon la session.",
  },
  {
    t: "Pare-feu doctrinal X / X-ENS",
    d: "Aucun mélange de banques. Une épreuve de l'X ne se réfère qu'à l'X.",
  },
];

// Comment se fabrique un corrigé — côté lecteur (le banc d'essai reste en coulisse, cf. /methode).
const ETAPES = [
  {
    n: "01",
    t: "On rassemble le dossier",
    d: "Le sujet, le programme officiel du bon millésime et le rapport de jury de l'épreuve.",
  },
  {
    n: "02",
    t: "L'IA rédige au programme",
    d: "La copie suit la numérotation du sujet et ne mobilise que des outils autorisés.",
  },
  {
    n: "03",
    t: "Relu par le jury",
    d: "Chaque question est confrontée au rapport : ce qui valait des points, ce qui en coûtait.",
  },
];

const FAQ = [
  {
    q: "Pourquoi pas simplement demander à ChatGPT ?",
    r: "Un modèle nu ne connaît ni le programme du bon millésime, ni les attentes du jury. Nos corrigés injectent les trois documents — sujet, programme, rapport — et sont relus question par question à l'aune du rapport.",
  },
  {
    q: "C'est un corrigé officiel ?",
    r: "Non. C'est une copie rédigée par une IA, calée sur les rapports de jury officiels et le programme. On distingue clairement un « corrigé » (avec le rapport de l'épreuve) d'une simple « copie IA ».",
  },
  {
    q: "Combien ça coûte de lire ?",
    r: "Rien. Tout le catalogue — copies et corrigés — est en lecture libre, sans compte. Les jetons ne servent qu'au tuteur conversationnel.",
  },
  {
    q: "Quelles épreuves sont couvertes ?",
    r: "X / X-ENS, filière MP, sessions 2010 à 2024 : Maths A, Maths B, Physique et Informatique A.",
  },
];

export default function Accueil() {
  return (
    <div>
      {/* ── Hero ─────────────────────────────────────────────── */}
      <section className="seyes border-b border-rule">
        <div className="mx-auto grid max-w-5xl items-center gap-12 px-4 py-16 sm:py-24 lg:grid-cols-[1.05fr_0.95fr]">
          <div>
            <p className="eyebrow">X / X-ENS · filière MP · 2010–2024</p>
            <h1 className="mt-4 font-serif text-4xl font-medium leading-[1.05] tracking-tight text-ink sm:text-5xl">
              La copie que le
              <br />
              jury attendait.
            </h1>
            <p className="mt-6 max-w-md text-lg leading-relaxed text-ink-2">
              Pour chaque épreuve, un corrigé rédigé au programme du bon
              millésime, puis relu à l&apos;aune du rapport de jury. Vous lisez
              ce qu&apos;il fallait écrire — et pourquoi vous perdiez des points.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link href="/epreuves" className="btn btn--primary">
                Ouvrir un corrigé gratuit
              </Link>
              <Link href="/methode" className="btn btn--ghost">
                Comment on garantit la qualité
              </Link>
            </div>
            <p className="mono mt-8 text-xs text-ink-2">
              4 matières · 15 millésimes · lecture libre, sans compte
            </p>
          </div>

          <HeroCopie />
        </div>
      </section>

      {/* ── Preuves (bandeau de confiance) ───────────────────── */}
      <section className="border-b border-rule bg-panel/50">
        <div className="mx-auto grid max-w-5xl gap-px px-4 sm:grid-cols-3">
          {PREUVES.map((p) => (
            <div key={p.t} className="px-2 py-8 sm:px-5">
              <p className="mono text-[0.9rem] font-medium text-ink">{p.t}</p>
              <p className="mt-1.5 text-sm leading-relaxed text-ink-2">{p.d}</p>
            </div>
          ))}
        </div>
      </section>

      {/* ── Deux termes : corrigé vs copie IA ───────────────── */}
      <section className="mx-auto max-w-5xl px-4 py-16">
        <p className="eyebrow">Ce que vous lisez</p>
        <h2 className="mt-3 max-w-2xl font-serif text-3xl font-medium leading-tight text-ink">
          Un corrigé, ou une copie IA — et la différence est nette
        </h2>
        <div className="mt-8 grid gap-6 sm:grid-cols-2">
          <article className="paper rounded-lg p-6">
            <span className="stamp">✓ Vu — jury</span>
            <h3 className="mt-4 font-serif text-xl font-medium text-ink">
              Corrigé
            </h3>
            <p className="mt-2 text-[0.95rem] leading-relaxed text-ink-2">
              Généré avec le rapport de jury de l&apos;épreuve. La copie répond à
              la numérotation du sujet et intègre, question par question, ce que
              le jury a valorisé ou sanctionné.
            </p>
          </article>
          <article className="paper rounded-lg p-6">
            <span className="chip">Copie IA</span>
            <h3 className="mt-4 font-serif text-xl font-medium text-ink">
              Copie IA
            </h3>
            <p className="mt-2 text-[0.95rem] leading-relaxed text-ink-2">
              Produite sans le rapport de l&apos;épreuve — au programme et sur
              annales. Une candidate sérieuse, mais qui n&apos;a pas lu le
              verdict du jury. Un point de comparaison.
            </p>
          </article>
        </div>
      </section>

      {/* ── Comment se fabrique un corrigé ──────────────────── */}
      <section className="border-y border-rule bg-panel/50">
        <div className="mx-auto max-w-5xl px-4 py-16">
          <p className="eyebrow">Comment ça marche</p>
          <h2 className="mt-3 max-w-2xl font-serif text-3xl font-medium leading-tight text-ink">
            Trois documents, une copie relue par le jury
          </h2>
          <p className="mt-3 max-w-xl text-ink-2">
            Pas de modèle nu lâché sur l&apos;énoncé. On lui donne le dossier
            complet — puis on confronte sa copie au verdict du jury.
          </p>

          <ol className="mt-10 grid gap-px overflow-hidden rounded-lg border border-rule bg-rule sm:grid-cols-3">
            {ETAPES.map((e) => (
              <li key={e.n} className="flex flex-col bg-paper p-6">
                <span className="mono text-2xl font-semibold text-marge">
                  {e.n}
                </span>
                <p className="mono mt-4 text-[0.9rem] font-medium text-ink">
                  {e.t}
                </p>
                <p className="mt-2 text-sm leading-relaxed text-ink-2">{e.d}</p>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* ── Sélection du modèle : la preuve, séparée du produit ─ */}
      <section className="mx-auto max-w-5xl px-4 py-16">
        <div className="paper rounded-lg p-8 sm:p-10">
          <div className="grid items-center gap-8 lg:grid-cols-[1fr_0.85fr]">
            <div>
              <p className="eyebrow">Le banc d&apos;essai</p>
              <h2 className="mt-3 font-serif text-3xl font-medium leading-tight text-ink">
                On teste plusieurs modèles. Vous n&apos;en voyez qu&apos;un.
              </h2>
              <p className="mt-4 max-w-lg text-ink-2">
                En coulisse, on met plusieurs modèles d&apos;IA à l&apos;épreuve
                sur les mêmes annales, on note leurs copies sur la grille des
                rapports X / X-ENS, et on ne publie qu&apos;un corrigé par
                épreuve : le meilleur, au coût le plus juste. Le catalogue vous
                épargne le banc d&apos;essai — il ne montre que son résultat.
              </p>
              <Link
                href="/methode"
                className="link mono mt-6 inline-block text-sm"
              >
                Voir la méthode →
              </Link>
            </div>
            <ul className="space-y-3 border-l border-rule pl-6 text-sm">
              <li className="text-ink-2">
                <span className="mono text-ink">Générer</span> — la même épreuve,
                plusieurs modèles.
              </li>
              <li className="text-ink-2">
                <span className="mono text-ink">Noter</span> — grille / 20 calée
                sur le jury.
              </li>
              <li className="text-ink-2">
                <span className="mono text-ink">Retenir</span> — un seul corrigé,
                le meilleur au coût le plus juste.
              </li>
            </ul>
          </div>
        </div>
      </section>

      {/* ── Tuteur ──────────────────────────────────────────── */}
      <section className="border-t border-rule">
        <div className="mx-auto max-w-5xl px-4 py-20">
          <div className="grid items-center gap-10 lg:grid-cols-[1fr_0.8fr]">
            <div>
              <p className="eyebrow">Sur abonnement</p>
              <h2 className="mt-3 font-serif text-3xl font-medium leading-tight text-ink">
                Un tuteur qui a lu le même corpus que vous
              </h2>
              <p className="mt-4 max-w-lg text-ink-2">
                Ouvrez une conversation depuis n&apos;importe quelle épreuve. Le
                tuteur connaît le programme et les attentes du jury, et répond en
                streaming. Un jeton par message ; vingt jetons offerts à
                l&apos;inscription.
              </p>
              <div className="mt-6 flex flex-wrap gap-3">
                <Link href="/inscription" className="btn btn--marge">
                  Essayer le tuteur — 20 jetons offerts
                </Link>
                <Link href="/tarifs" className="link mono self-center text-sm">
                  Voir les tarifs
                </Link>
              </div>
            </div>

            <div className="paper rounded-lg p-5">
              <div className="flex justify-end">
                <p className="max-w-[80%] rounded-2xl rounded-br-sm bg-ink px-4 py-2.5 text-sm text-paper">
                  Pourquoi la domination doit-elle être explicite à la question 4 ?
                </p>
              </div>
              <div className="mt-3 flex justify-start">
                <p className="max-w-[85%] rounded-2xl rounded-bl-sm bg-panel px-4 py-2.5 text-sm leading-relaxed text-ink">
                  Parce que le jury 2021 a sanctionné les copies qui écrivaient «
                  majoré » sans exhiber la borne. Il faut nommer la série de
                  comparaison…
                </p>
              </div>
              <p className="mono mt-4 text-right text-[0.7rem] text-ink-2">
                1 jeton · streaming
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* ── FAQ / objections ────────────────────────────────── */}
      <section className="border-t border-rule bg-panel/50">
        <div className="mx-auto max-w-4xl px-4 py-16">
          <p className="eyebrow">Questions fréquentes</p>
          <h2 className="mt-3 font-serif text-3xl font-medium leading-tight text-ink">
            Avant de vous lancer
          </h2>
          <div className="mt-8 divide-y divide-rule border-y border-rule">
            {FAQ.map((f) => (
              <details key={f.q} className="group py-4">
                <summary className="flex cursor-pointer items-center justify-between gap-4 font-serif text-lg text-ink">
                  {f.q}
                  <span className="mono text-marge transition group-open:rotate-45">
                    +
                  </span>
                </summary>
                <p className="mt-3 max-w-2xl text-ink-2">{f.r}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* ── CTA final ───────────────────────────────────────── */}
      <section className="border-t border-rule">
        <div className="mx-auto max-w-3xl px-4 py-20 text-center">
          <h2 className="font-serif text-3xl font-medium text-ink">
            Ouvrez une copie. Lisez le corrigé.
          </h2>
          <p className="mx-auto mt-3 max-w-md text-ink-2">
            Le catalogue est gratuit et sans compte. Commencez par une épreuve
            que vous connaissez.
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
