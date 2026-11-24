"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useRef, useState, type MouseEvent } from "react";

import {
  AFFICHAGES,
  banqueSeule,
  etatBanque,
  etatFamille,
  hrefFiltres,
  nombreFiltres,
  resumeSelection,
  retirerTag,
  selectionRubrique,
  tagsActifs,
  TRIS,
  viderRubrique,
  type EtatFiltres,
  type RubriqueFiltre,
} from "@/lib/filtres";
import type { Facettes } from "@/lib/recherche";

import { IconeChevron, IconeFiltres } from "./Icones";
import { PanneauFiltres } from "./PanneauFiltres";

type Props = {
  etat: EtatFiltres;
  facettes: Facettes;
  nombre: number;
};

/** Puces de la première ligne : chacune ouvre sa rubrique du panneau et affiche ce qui y est choisi. */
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
 * 1. Catégorie, Concours, Filière, Matière, Session, Documents : un bouton par rubrique,
 *    qui porte lui-même la valeur choisie (« CCINP +1 », puce pleine) et son × de retrait,
 *    puis le bouton rond des filtres (pastille du nombre de filtres actifs) ;
 * 2. les filtres sans bouton (épreuve, recherche), retirables (×), le tri (`<details>` de
 *    liens `?sort=`, sans JS, refermé par un clic ailleurs) et l'affichage Grille | Liste | Sessions.
 */
export function FiltresCatalogue({ etat, facettes, nombre }: Props) {
  const router = useRouter();
  const [panneau, setPanneau] = useState<RubriqueFiltre | null | false>(false);
  const menuTri = useRef<HTMLDetailsElement>(null);
  const actifs = nombreFiltres(etat);
  const banque = banqueSeule(etat);
  // Filtres sans bouton propre : l'épreuve précise et la recherche du bandeau.
  const retirables = tagsActifs(etat, facettes)
    .filter((tag) => tag.cle === "matiere" || tag.cle === "q")
    .map((tag) => ({ cle: `${tag.cle}:${tag.valeur}`, libelle: tag.libelle, href: hrefFiltres(retirerTag(etat, tag)) }));
  const tri = TRIS.find((t) => t.id === (etat.tri ?? "recentes")) ?? TRIS[0];

  // Un clic hors du menu de tri le referme, comme un menu déroulant.
  useEffect(() => {
    function dehors(event: PointerEvent) {
      const menu = menuTri.current;
      if (menu?.open && !menu.contains(event.target as Node)) menu.removeAttribute("open");
    }
    document.addEventListener("pointerdown", dehors);
    return () => document.removeEventListener("pointerdown", dehors);
  }, []);

  return (
    <div className="barre">
      <div className="puces puces--rubriques" role="group" aria-label="Filtres rapides">
        {PUCES.map(({ rubrique, libelle }) => {
          const valeur = resumeSelection(selectionRubrique(etat, rubrique, facettes));
          if (!valeur) {
            return (
              <button key={rubrique} type="button" className="puce" aria-haspopup="dialog" onClick={() => setPanneau(rubrique)}>
                <span className="puce__texte">{libelle}</span>
                <IconeChevron className="puce__chevron" />
              </button>
            );
          }
          return (
            <span key={rubrique} className="puce-choix" data-rubrique={rubrique}>
              <button type="button" className="puce puce--pleine puce-choix__valeur" aria-haspopup="dialog"
                aria-label={`${libelle} : ${valeur}, modifier`} title={libelle} onClick={() => setPanneau(rubrique)}>
                <span className="puce__texte">{valeur}</span>
              </button>
              <Link href={hrefFiltres(viderRubrique(etat, rubrique))} className="puce puce--pleine puce-choix__retirer"
                scroll={false} aria-label={`Retirer le filtre ${libelle}`}>
                <span aria-hidden="true">×</span>
              </Link>
            </span>
          );
        })}
        <button type="button" className="puce puce--ronde" aria-haspopup="dialog"
          aria-label={actifs ? `Filtres, ${actifs} actif${actifs > 1 ? "s" : ""}` : "Filtres"}
          onClick={() => setPanneau(null)}>
          <IconeFiltres />
          {actifs > 0 && <span className="puce__compte" aria-hidden="true">{actifs}</span>}
        </button>
      </div>

      <div className="puces" role="group" aria-label="Autres filtres, tri et affichage">
        {retirables.map(({ cle, libelle, href }) => (
          <Link key={cle} href={href} className="puce puce--pleine" scroll={false} aria-label={`Retirer le filtre ${libelle}`}>
            <span className="puce__texte">{libelle}</span>
            <span aria-hidden="true">×</span>
          </Link>
        ))}
        <details className="tri-catalogue" ref={menuTri}>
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
        <nav className="selecteur affichage-catalogue" aria-label="Affichage des résultats">
          {AFFICHAGES.map(({ valeur, libelle }) => (
            <Link key={libelle} href={hrefFiltres({ ...etat, affichage: valeur })} className="selecteur__option"
              scroll={false} aria-current={etat.affichage === valeur ? "page" : undefined}>{libelle}</Link>
          ))}
        </nav>
      </div>

      {/* Sans JavaScript, le panneau ne s'ouvre pas : catégories et banques restent des liens GET (l'affichage en est déjà). */}
      <noscript>
        <style>{".puces--rubriques button{display:none}"}</style>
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
