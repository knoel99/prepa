import Link from "next/link";
import { HeroCopie } from "@/components/HeroCopie";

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
              Chaque corrigé est rédigé au programme officiel du bon millésime,
              puis confronté au rapport de jury de l&apos;épreuve. Vous lisez ce
              qu&apos;il fallait écrire — et pourquoi.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link href="/epreuves" className="btn btn--primary">
                Parcourir le catalogue
              </Link>
              <Link href="#methode" className="btn btn--ghost">
                Comment ça marche
              </Link>
            </div>
            <p className="mono mt-8 text-xs text-ink-2">
              4 matières · 15 millésimes · catalogue gratuit
            </p>
          </div>

          <HeroCopie />
        </div>
      </section>

      {/* ── Deux termes : corrigé vs copie IA ───────────────── */}
      <section className="mx-auto max-w-5xl px-4 py-16">
        <div className="grid gap-6 sm:grid-cols-2">
          <article className="paper rounded-lg p-6">
            <span className="stamp">✓ Vu — jury</span>
            <h2 className="mt-4 font-serif text-xl font-medium text-ink">
              Corrigé
            </h2>
            <p className="mt-2 text-[0.95rem] leading-relaxed text-ink-2">
              Généré avec le rapport de jury de l&apos;épreuve. La copie répond à
              la numérotation du sujet et intègre, question par question, ce que
              le jury a valorisé ou sanctionné.
            </p>
          </article>
          <article className="paper rounded-lg p-6">
            <span className="chip">Copie IA</span>
            <h2 className="mt-4 font-serif text-xl font-medium text-ink">
              Copie IA
            </h2>
            <p className="mt-2 text-[0.95rem] leading-relaxed text-ink-2">
              Produite sans le rapport de l&apos;épreuve — au programme et sur
              annales. Une candidate sérieuse, mais qui n&apos;a pas lu le
              verdict du jury. Un point de comparaison.
            </p>
          </article>
        </div>
      </section>

      {/* ── Méthode : les 4 paliers ─────────────────────────── */}
      <section id="methode" className="border-y border-rule bg-panel/50">
        <div className="mx-auto max-w-5xl px-4 py-16">
          <p className="eyebrow">La méthode</p>
          <h2 className="mt-3 max-w-2xl font-serif text-3xl font-medium leading-tight text-ink">
            Comment l&apos;IA-candidate se prépare
          </h2>
          <p className="mt-3 max-w-xl text-ink-2">
            Quatre paliers cumulatifs. À chaque marche, on ajoute un document du
            corpus — et la copie se rapproche de l&apos;attendu.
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

      {/* ── Tuteur ──────────────────────────────────────────── */}
      <section className="mx-auto max-w-5xl px-4 py-20">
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
                Essayer le tuteur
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
