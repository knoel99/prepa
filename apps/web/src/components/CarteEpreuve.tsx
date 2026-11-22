import Link from "next/link";

import { lignesCarte, type FicheInstantane } from "@/lib/recherche";

import { LogoBanque } from "./LogoBanque";

type OptionsCarte = {
  /** Session la plus récente de l'instantané (`derniereSession`) : ses fiches portent « Nouveau ! ». */
  recente?: number | null;
  /** Liste déjà filtrée sur un seul concours (ou épreuves similaires) : pas de logo, tous identiques. */
  sansBanque?: boolean;
};

/**
 * Carte d'une épreuve, la même partout (catalogue en liste ou en galerie, accueil,
 * épreuves similaires), à la façon d'une offre d'emploi : rien que ce qui la distingue
 * de sa voisine (`lignesCarte`). Toute la carte est un lien vers la fiche.
 */
export function CarteEpreuve({ fiche, recente, sansBanque }: { fiche: FicheInstantane } & OptionsCarte) {
  const carte = lignesCarte(fiche, { recente, sansBanque });
  return (
    <Link className="carte-epreuve" href={`/epreuves/${fiche.slug}`} prefetch={false} data-slug={fiche.slug}>
      {carte.badge ? (
        <span className={`carte-epreuve__badge${fiche.corrige_guide ? "" : " carte-epreuve__badge--neutre"}`}>{carte.badge}</span>
      ) : null}
      <h3 className="carte-epreuve__titre">{carte.titre}</h3>
      <p className="carte-epreuve__meta">
        {carte.filiere ? `${carte.filiere} · ` : null}
        <strong>{carte.session}</strong>
      </p>
      {carte.note || carte.nouveau ? (
        <p className="carte-epreuve__details">
          {carte.note}
          {carte.note && carte.nouveau ? " · " : null}
          {carte.nouveau ? <span className="carte-epreuve__statut">Nouveau !</span> : null}
        </p>
      ) : null}
      {carte.banque ? (
        <p className="carte-epreuve__banque">
          <LogoBanque concours={fiche.concours} />
          <span className="carte-epreuve__banque-nom">{carte.banque}</span>
        </p>
      ) : null}
    </Link>
  );
}

/** Liste de cartes : une colonne (`liste`), une grille (`galerie`) ou une rangée défilante (`carrousel`). */
export function ListeEpreuves({
  fiches,
  galerie = false,
  carrousel = false,
  libelle,
  recente,
  sansBanque,
}: {
  fiches: readonly FicheInstantane[];
  galerie?: boolean;
  carrousel?: boolean;
  libelle: string;
} & OptionsCarte) {
  const classe = carrousel ? " cartes-epreuves--carrousel" : galerie ? " cartes-epreuves--galerie" : "";
  return (
    <ul className={`cartes-epreuves${classe}`} aria-label={libelle} role="list">
      {fiches.map((fiche) => (
        <li key={fiche.slug}>
          <CarteEpreuve fiche={fiche} recente={recente} sansBanque={sansBanque} />
        </li>
      ))}
    </ul>
  );
}
