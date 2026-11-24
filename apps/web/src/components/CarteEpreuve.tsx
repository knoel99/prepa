import Image from "next/image";
import Link from "next/link";

import { attributionApercuSujet } from "@/lib/apercusSujets";
import { lignesCarte, type FicheInstantane } from "@/lib/recherche";

import { LogoBanque } from "./LogoBanque";

type OptionsCarte = {
  /** Liste déjà filtrée sur un seul concours (ou épreuves similaires) : pas de logo, tous identiques. */
  sansBanque?: boolean;
  /** Vue Liste du catalogue : une ligne par épreuve, sans aperçu du sujet. */
  compacte?: boolean;
};

/**
 * Carte d'une épreuve, la même partout (catalogue en liste, accueil,
 * épreuves similaires), à la façon d'une offre d'emploi : rien que ce qui la distingue
 * de sa voisine (`lignesCarte`). Toute la carte est un lien vers la fiche.
 */
export function CarteEpreuve({ fiche, sansBanque, compacte }: { fiche: FicheInstantane } & OptionsCarte) {
  const carte = lignesCarte(fiche, { sansBanque });
  const ficheSujet = !compacte && fiche.sujet && !fiche.apercu_sujet;
  const attribution = fiche.apercu_sujet ? attributionApercuSujet(fiche.concours, fiche.slug) : null;
  const href = `/epreuves/${fiche.slug}${ficheSujet ? "?doc=sujet" : ""}`;

  return (
    <Link className="carte-epreuve" href={href} prefetch={false} data-slug={fiche.slug}>
      {carte.badge ? (
        <span className={`carte-epreuve__badge${fiche.corrige_guide ? "" : " carte-epreuve__badge--neutre"}`}>{carte.badge}</span>
      ) : null}
      <div className={`carte-epreuve__identite${ficheSujet ? " carte-epreuve__fiche-sujet" : ""}`}>
        <h3 className="carte-epreuve__titre">{carte.titre}</h3>
        <p className="carte-epreuve__meta">
          {carte.filiere ? `${carte.filiere} · ` : null}
          <strong>{carte.session}</strong>
        </p>
        {ficheSujet ? <span className="carte-epreuve__ouvrir-sujet">Consulter le sujet</span> : null}
      </div>
      {carte.note ? <p className="carte-epreuve__details">{carte.note}</p> : null}
      {fiche.apercu_sujet && !compacte ? (
        <figure className="carte-epreuve__apercu">
          <Image
            src={`/api/catalog/documents/apercus/sujets/${encodeURIComponent(fiche.slug)}.webp`}
            width={640}
            height={360}
            alt=""
            unoptimized
          />
          <figcaption>
            Aperçu du sujet officiel{attribution ? ` · ${attribution.organisme}` : ""}
          </figcaption>
        </figure>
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

/** Liste de cartes : une grille, une liste compacte (`compacte`) ou une rangée défilante (`carrousel`). */
export function ListeEpreuves({
  fiches,
  carrousel = false,
  libelle,
  sansBanque,
  compacte,
}: {
  fiches: readonly FicheInstantane[];
  carrousel?: boolean;
  libelle: string;
} & OptionsCarte) {
  const classe = carrousel ? " cartes-epreuves--carrousel" : compacte ? " cartes-epreuves--liste" : "";
  return (
    <ul className={`cartes-epreuves${classe}`} aria-label={libelle} role="list">
      {fiches.map((fiche) => (
        <li key={fiche.slug}>
          <CarteEpreuve fiche={fiche} sansBanque={sansBanque} compacte={compacte} />
        </li>
      ))}
    </ul>
  );
}
