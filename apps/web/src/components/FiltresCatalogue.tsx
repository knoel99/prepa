"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";

import { libelleFamille } from "@/lib/banques";
import {
  banqueSeule,
  etatBanque,
  etatFamille,
  hrefFiltres,
  hrefPage,
  nombreFiltres,
  retirerTag,
  serialiserFiltres,
  tagsActifs,
  TRIS,
  validerPanneau,
  type EtatFiltres,
  type TagFiltre,
} from "@/lib/filtres";
import type { Facettes } from "@/lib/recherche";

import { IconeFiltres } from "./Icones";
import { PanneauFiltres, type RubriqueFiltre } from "./PanneauFiltres";

type Props = {
  etat: EtatFiltres;
  facettes: Facettes;
  nombre: number;
  page: number;
};

const DOCUMENTS: readonly TagFiltre["cle"][] = ["sujet", "rapport", "corrige", "format_corrige"];

/** Puces de filtres rapides, chacune ouvre sa rubrique ; une puce active se retire d'un clic (×). */
const PUCES: readonly { rubrique: RubriqueFiltre; libelle: string }[] = [
  { rubrique: "famille", libelle: "Catégorie" },
  { rubrique: "concours", libelle: "Concours" },
  { rubrique: "filiere", libelle: "Filière" },
  { rubrique: "annee", libelle: "Session" },
  { rubrique: "documents", libelle: "Documents" },
];

function sansRubrique(etat: EtatFiltres, rubrique: RubriqueFiltre): EtatFiltres {
  if (rubrique === "famille") return etatFamille(etat, undefined);
  if (rubrique === "documents") return { ...etat, corrige: false, formatsCorrige: undefined, sujet: undefined, rapport: undefined };
  return validerPanneau(etat, rubrique, []);
}

function resume(valeurs: readonly string[]): string | null {
  if (valeurs.length === 0) return null;
  return valeurs.length > 1 ? `${valeurs[0]} +${valeurs.length - 1}` : valeurs[0]!;
}

/**
 * Barre de résultats du catalogue, façon petites annonces : puces de filtres rapides,
 * bouton « Filtres » (pastille du nombre de filtres actifs), nombre d'épreuves, tri
 * et bascule Liste | Galerie. La recherche est celle du bandeau.
 */
export function FiltresCatalogue({ etat, facettes, nombre, page }: Props) {
  const router = useRouter();
  const [panneau, setPanneau] = useState<RubriqueFiltre | null | false>(false);
  const tags = tagsActifs(etat, facettes);
  const valeursDe = (rubrique: RubriqueFiltre): string[] => {
    if (rubrique === "famille") return etat.famille ? [libelleFamille(etat.famille)] : [];
    if (rubrique === "documents") return tags.filter((t) => DOCUMENTS.includes(t.cle)).map((t) => t.libelle);
    return tags.filter((t) => t.cle === rubrique).map((t) => t.libelle);
  };
  // Matière et recherche n'ont pas de puce rapide : elles s'affichent en filtres retirables.
  const autres = tags.filter((t) => t.cle === "matiere" || t.cle === "q");
  const actifs = nombreFiltres(etat);
  const banque = banqueSeule(etat);
  const parametresTri = new URLSearchParams(serialiserFiltres({ ...etat, tri: undefined }));

  return (
    <div className="barre">
      <div className="pastilles-filtres" role="group" aria-label="Filtres rapides">
        <button type="button" className="pastille-filtre pastille-filtre--principale" aria-haspopup="dialog"
          onClick={() => setPanneau(null)}>
          <IconeFiltres /> Filtres
          {actifs > 0 && (
            <span className="pastille-filtre__compte" aria-label={`${actifs} actif${actifs > 1 ? "s" : ""}`}>{actifs}</span>
          )}
        </button>
        {PUCES.map(({ rubrique, libelle }) => {
          const choix = resume(valeursDe(rubrique));
          return (
            <span key={rubrique} className={`pastille-filtre pastille-filtre--composee${choix ? " pastille-filtre--active" : ""}`}>
              <button type="button" aria-haspopup="dialog" onClick={() => setPanneau(rubrique)}>
                {choix ?? libelle}
                {!choix && <span aria-hidden="true">⌄</span>}
              </button>
              {choix && (
                <Link href={hrefFiltres(sansRubrique(etat, rubrique))} scroll={false}
                  aria-label={`Retirer le filtre ${libelle}`}>
                  <span aria-hidden="true">×</span>
                </Link>
              )}
            </span>
          );
        })}
        {autres.map((tag) => (
          <Link key={`${tag.cle}:${tag.valeur}`} href={hrefFiltres(retirerTag(etat, tag))}
            className="pastille-filtre pastille-filtre--active" scroll={false}
            aria-label={`Retirer le filtre ${tag.libelle}`}>
            {tag.libelle} <span aria-hidden="true">×</span>
          </Link>
        ))}
      </div>

      {/* Sans JavaScript, le panneau ne s'ouvre pas : catégories et banques restent des liens GET. */}
      <noscript>
        <style>{".pastilles-filtres button,.pastille-filtre--composee{display:none}"}</style>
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

      <div className="resultats-catalogue">
        <h2 className="resultats-catalogue__nombre">
          <span role="status">{nombre.toLocaleString("fr-FR")} {nombre === 1 ? "épreuve" : "épreuves"}</span>
        </h2>
        <div className="resultats-catalogue__outils">
          <form action="/epreuves" method="get" className="tri-catalogue">
            {Array.from(parametresTri.entries(), ([nom, valeur], index) => (
              <input key={index} type="hidden" name={nom} value={valeur} />
            ))}
            <label htmlFor="tri-catalogue">Trier par</label>
            <select id="tri-catalogue" name="sort" className="tri-catalogue__choix" value={etat.tri ?? "recentes"}
              onChange={(event) => {
                const tri = event.target.value;
                router.push(hrefFiltres({ ...etat, tri: tri === "anciennes" || tri === "concours" ? tri : undefined }), { scroll: false });
              }}>
              {TRIS.map((tri) => (
                <option key={tri.id} value={tri.id}>{tri.libelle}</option>
              ))}
            </select>
            <noscript>
              <button type="submit" className="bouton">Trier</button>
            </noscript>
          </form>
          <nav className="selecteur" aria-label="Affichage des résultats">
            <Link href={hrefPage({ ...etat, affichage: undefined }, page)} scroll={false} className="selecteur__option"
              aria-current={!etat.affichage ? "page" : undefined}>
              Liste
            </Link>
            <Link href={hrefPage({ ...etat, affichage: "galerie" }, page)} scroll={false} className="selecteur__option"
              aria-current={etat.affichage ? "page" : undefined}>
              Galerie
            </Link>
          </nav>
        </div>
      </div>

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
