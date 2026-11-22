import Link from "next/link";

import { libelleBanque } from "@/lib/banques";
import { lignesCarte, type FicheInstantane } from "@/lib/recherche";

import { LogoBanque } from "./LogoBanque";

/**
 * Carte d'une épreuve, la même partout (catalogue en liste ou en galerie, accueil,
 * épreuves similaires), à la façon d'une offre d'emploi : matière en gras, corrigé
 * publié, filière et session en gris, statut vert, puis le logo et le nom de la banque.
 * Toute la carte est un lien vers la fiche.
 */
export function CarteEpreuve({ fiche }: { fiche: FicheInstantane }) {
  const banque = libelleBanque(fiche.concours);
  const filiere = fiche.filiere_libelle && fiche.filiere_libelle !== banque ? `${fiche.filiere_libelle} · ` : "";
  const { nature, details, statut } = lignesCarte(fiche);
  return (
    <Link className="carte-epreuve" href={`/epreuves/${fiche.slug}`} prefetch={false} data-slug={fiche.slug}>
      <h3 className="carte-epreuve__titre">{fiche.matiere_libelle}</h3>
      <p className="carte-epreuve__nature">{nature}</p>
      <p className="carte-epreuve__meta">
        {filiere}
        {fiche.annee}
      </p>
      {details.length > 0 || statut ? (
        <p className="carte-epreuve__details">
          {details.join(" · ")}
          {details.length > 0 && statut ? " · " : null}
          {statut ? <span className="carte-epreuve__statut">{statut}</span> : null}
        </p>
      ) : null}
      <p className="carte-epreuve__banque">
        <LogoBanque concours={fiche.concours} />
        <span className="carte-epreuve__banque-nom">{banque}</span>
      </p>
    </Link>
  );
}

/** Liste de cartes : une colonne (`liste`), une grille (`galerie`) ou une rangée défilante (`carrousel`). */
export function ListeEpreuves({
  fiches,
  galerie = false,
  carrousel = false,
  libelle,
}: {
  fiches: readonly FicheInstantane[];
  galerie?: boolean;
  carrousel?: boolean;
  libelle: string;
}) {
  const classe = carrousel ? " cartes-epreuves--carrousel" : galerie ? " cartes-epreuves--galerie" : "";
  return (
    <ul className={`cartes-epreuves${classe}`} aria-label={libelle} role="list">
      {fiches.map((fiche) => (
        <li key={fiche.slug}>
          <CarteEpreuve fiche={fiche} />
        </li>
      ))}
    </ul>
  );
}
