"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState, type MouseEvent } from "react";

import { libelleFamille } from "@/lib/banques";
import {
  banqueSeule,
  etatBanque,
  etatFamille,
  hrefFiltres,
  nombreFiltres,
  retirerTag,
  tagsActifs,
  TRIS,
  type EtatFiltres,
} from "@/lib/filtres";
import type { Facettes } from "@/lib/recherche";

import { IconeChevron, IconeFiltres } from "./Icones";
import { PanneauFiltres, type RubriqueFiltre } from "./PanneauFiltres";

type Props = {
  etat: EtatFiltres;
  facettes: Facettes;
  nombre: number;
};

/** Puces de la première ligne : chacune ouvre sa rubrique du panneau. */
const PUCES: readonly { rubrique: RubriqueFiltre; libelle: string }[] = [
  { rubrique: "famille", libelle: "Catégorie" },
  { rubrique: "concours", libelle: "Concours" },
  { rubrique: "filiere", libelle: "Filière" },
  { rubrique: "discipline", libelle: "Matière" },
  { rubrique: "annee", libelle: "Session" },
  { rubrique: "documents", libelle: "Documents" },
];

/** Un choix du tri suivi referme son menu (`<details>`). */
function fermerMenu(event: MouseEvent<HTMLElement>) {
  event.currentTarget.closest("details")?.removeAttribute("open");
}

/**
 * Puces du catalogue, façon petites annonces, sur deux rangées qui tiennent dans la
 * largeur (retour à la ligne, libellés longs coupés) et défilent avec la page :
 * 1. Catégorie, Concours, Filière, Matière, Session, Documents, puis le bouton rond des filtres
 *    (pastille du nombre de filtres actifs) ;
 * 2. les filtres actifs, retirables (×), puis le tri (`<details>` de liens `?sort=`, sans JS).
 * La recherche est celle du bandeau ; Liste | Sessions se règle dans le panneau.
 */
export function FiltresCatalogue({ etat, facettes, nombre }: Props) {
  const router = useRouter();
  const [panneau, setPanneau] = useState<RubriqueFiltre | null | false>(false);
  const actifs = nombreFiltres(etat);
  const banque = banqueSeule(etat);
  const retirables = [
    ...(etat.famille ? [{ cle: "famille", libelle: libelleFamille(etat.famille), href: hrefFiltres(etatFamille(etat, undefined)) }] : []),
    ...tagsActifs(etat, facettes).map((tag) => ({
      cle: `${tag.cle}:${tag.valeur}`,
      libelle: tag.libelle,
      href: hrefFiltres(retirerTag(etat, tag)),
    })),
  ];
  const tri = TRIS.find((t) => t.id === (etat.tri ?? "recentes")) ?? TRIS[0];

  return (
    <div className="barre">
      <div className="puces puces--rubriques" role="group" aria-label="Filtres rapides">
        {PUCES.map(({ rubrique, libelle }) => (
          <button key={rubrique} type="button" className="puce" aria-haspopup="dialog" onClick={() => setPanneau(rubrique)}>
            <span className="puce__texte">{libelle}</span>
            <IconeChevron className="puce__chevron" />
          </button>
        ))}
        <button type="button" className="puce puce--ronde" aria-haspopup="dialog"
          aria-label={actifs ? `Filtres, ${actifs} actif${actifs > 1 ? "s" : ""}` : "Filtres"}
          onClick={() => setPanneau(null)}>
          <IconeFiltres />
          {actifs > 0 && <span className="puce__compte" aria-hidden="true">{actifs}</span>}
        </button>
      </div>

      <div className="puces" role="group" aria-label="Filtres actifs et tri">
        {retirables.map(({ cle, libelle, href }) => (
          <Link key={cle} href={href} className="puce puce--pleine" scroll={false} aria-label={`Retirer le filtre ${libelle}`}>
            <span className="puce__texte">{libelle}</span>
            <span aria-hidden="true">×</span>
          </Link>
        ))}
        <details className="tri-catalogue">
          <summary className="puce puce--pleine">
            <span className="puce__texte">Tri : {tri.libelle}</span>
            <IconeChevron className="puce__chevron" />
          </summary>
          <ul className="tri-catalogue__choix" role="list" aria-label="Trier par">
            {TRIS.map((choix) => (
              <li key={choix.id}>
                <Link href={hrefFiltres({ ...etat, tri: choix.id === "recentes" ? undefined : choix.id })} scroll={false}
                  aria-current={choix.id === tri.id ? "true" : undefined} onClick={fermerMenu}>
                  {choix.libelle}
                </Link>
              </li>
            ))}
          </ul>
        </details>
      </div>

      {/* Sans JavaScript, le panneau ne s'ouvre pas : catégories, banques et affichage restent des liens GET. */}
      <noscript>
        <style>{".puces--rubriques{display:none}"}</style>
        <nav className="selecteur barre__familles" aria-label="Famille de concours">
          <Link href={hrefFiltres(etatFamille(etat, undefined))} className="selecteur__option"
            aria-current={etat.famille ? undefined : "page"}>Tous les concours</Link>
          {facettes.famille.map((famille) => (
            <Link key={famille.valeur} href={hrefFiltres(etatFamille(etat, famille.valeur as EtatFiltres["famille"]))}
              className="selecteur__option" aria-current={etat.famille === famille.valeur ? "page" : undefined}>
              {famille.libelle}
            </Link>
          ))}
        </nav>
        {facettes.concours.length > 0 && (
          <details className="barre__banques" open={Boolean(etat.famille || etat.concours.length)}>
            <summary>Banques de concours</summary>
            <nav aria-label="Banque de concours">
              <ul className="badges-banques" role="list">
                {facettes.concours.map(({ valeur }) => (
                  <li key={valeur}>
                    <Link href={hrefFiltres(etatBanque(etat, valeur))} className="badge-banque"
                      aria-current={banque === valeur ? "page" : undefined} data-concours={valeur}>
                      <span className="badge-banque__nom">{valeur}</span>
                    </Link>
                  </li>
                ))}
              </ul>
            </nav>
          </details>
        )}
        <nav className="selecteur" aria-label="Affichage des résultats">
          <Link href={hrefFiltres({ ...etat, affichage: undefined })} className="selecteur__option"
            aria-current={!etat.affichage ? "page" : undefined}>Liste</Link>
          <Link href={hrefFiltres({ ...etat, affichage: "sessions" })} className="selecteur__option"
            aria-current={etat.affichage ? "page" : undefined}>Sessions</Link>
        </nav>
      </noscript>

      {panneau !== false && (
        <PanneauFiltres etat={etat} facettes={facettes} entree={panneau} nombre={nombre}
          fermer={() => setPanneau(false)}
          appliquer={(suivant) => {
            setPanneau(false);
            router.push(hrefFiltres(suivant));
          }} />
      )}
    </div>
  );
}
