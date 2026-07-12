import Link from "next/link";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Créer un compte",
  description:
    "Les comptes La Belle Copie arrivent : suivre ses épreuves, garder ses corrigés, " +
    "progresser avec l'IA. La lecture reste gratuite et sans compte.",
};

// ponytail: page vitrine, pas d'auth ni de capture d'e-mail — le bouton « Créer un
// compte » mène ici en attendant l'infra comptes (cf. COMPTES-ET-RENDER.md).
export default function Compte() {
  return (
    <section className="seyes">
      <div className="mx-auto max-w-2xl px-4 py-20 sm:py-28">
        <div className="paper rounded-[3px] px-8 py-12 sm:px-12">
          <p className="eyebrow">Comptes — bientôt</p>
          <h1 className="mt-3 font-serif text-4xl font-semibold tracking-tight text-ink sm:text-5xl">
            Votre espace de travail arrive.
          </h1>
          <p className="mt-5 max-w-lg leading-relaxed text-ink-2">
            Un compte servira à suivre vos épreuves, garder vos corrigés sous la main
            et progresser avec l&apos;IA. On le construit — la lecture, elle, reste
            gratuite et sans compte, dès aujourd&apos;hui.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link href="/epreuves" className="btn btn--primary">
              Commencer à lire
            </Link>
            <Link href="/methode" className="btn btn--ghost">
              Progresser avec l&apos;IA
            </Link>
          </div>
          <p className="mono mt-8 text-xs text-ink-2">
            lecture libre, sans compte · les comptes ouvriront en bêta
          </p>
        </div>
      </div>
    </section>
  );
}
