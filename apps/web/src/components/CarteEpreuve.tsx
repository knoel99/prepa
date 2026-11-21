import Link from "next/link";

import { libelleBanque } from "@/lib/banques";
import { documentsFiche, type FicheInstantane } from "@/lib/recherche";

import { LogoBanque } from "./LogoBanque";
import { Pastille } from "./Pastille";

/**
 * Carte d'une épreuve, la même partout (catalogue en liste ou en galerie, accueil,
 * épreuves similaires) : toute la carte est un lien vers la fiche.
 */
export function CarteEpreuve({ fiche }: { fiche: FicheInstantane }) {
  const banque = libelleBanque(fiche.concours);
  const filiere = fiche.filiere_libelle && fiche.filiere_libelle !== banque ? ` · ${fiche.filiere_libelle}` : "";
  const pieces = documentsFiche(fiche);
  return (
    <Link className="carte-epreuve" href={`/epreuves/${fiche.slug}`} prefetch={false} data-slug={fiche.slug}>
      <div className="carte-epreuve__vignette" aria-hidden="true">
        <LogoBanque concours={fiche.concours} />
      </div>
      <div className="carte-epreuve__texte">
        <h3 className="carte-epreuve__titre">{fiche.matiere_libelle}</h3>
        <p className="carte-epreuve__meta">
          {banque}
          {filiere} · {fiche.annee}
        </p>
        {pieces.length > 0 && (
          <p className="carte-epreuve__pieces">
            {pieces.map((p) => (
              <Pastille key={p.libelle} ton={p.ton}>
                {p.libelle}
              </Pastille>
            ))}
          </p>
        )}
      </div>
    </Link>
  );
}

/** Liste de cartes : une colonne (`liste`) ou une grille (`galerie`). */
export function ListeEpreuves({
  fiches,
  galerie = false,
  libelle,
}: {
  fiches: readonly FicheInstantane[];
  galerie?: boolean;
  libelle: string;
}) {
  return (
    <ul className={galerie ? "cartes-epreuves cartes-epreuves--galerie" : "cartes-epreuves"} aria-label={libelle} role="list">
      {fiches.map((fiche) => (
        <li key={fiche.slug}>
          <CarteEpreuve fiche={fiche} />
        </li>
      ))}
    </ul>
  );
}
