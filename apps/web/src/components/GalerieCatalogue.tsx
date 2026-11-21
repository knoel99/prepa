import Link from "next/link";

import { libelleBanque } from "@/lib/banques";
import { libelleFiliere } from "@/lib/filieres";
import { libelleMatiere } from "@/lib/libelleMatiere";
import { dispoListe } from "@/lib/seo";
import type { EpreuveList } from "@/lib/types";

import { LogoBanque } from "./LogoBanque";
import { Pastille } from "./Pastille";

export function GalerieCatalogue({ epreuves }: { epreuves: EpreuveList[] }) {
  return (
    <ul className="galerie-catalogue" aria-label="Épreuves" role="list">
      {epreuves.map((ep) => {
        const dispo = dispoListe(ep);
        const concours = libelleBanque(ep.concours);
        const filiere = libelleFiliere(ep.filiere);
        return (
          <li key={ep.slug}>
            <Link className="galerie-catalogue__fiche" href={`/epreuves/${ep.slug}`} prefetch={false}>
              <div className="galerie-catalogue__vignette" aria-hidden="true">
                <LogoBanque concours={ep.concours} />
              </div>
              <div className="galerie-catalogue__texte">
                <h3>{libelleMatiere(ep.matiere)}</h3>
                <p>{concours}{filiere !== concours && ` · ${filiere}`} · {ep.annee}</p>
                {(dispo.corrige || dispo.copie || dispo.sujet || dispo.rapport) && (
                  <div className="galerie-catalogue__documents">
                    {dispo.sujet && <Pastille>Sujet</Pastille>}
                    {(dispo.corrige || dispo.copie) && <Pastille ton="accent">Corrigé IA</Pastille>}
                    {dispo.rapport && <Pastille ton="jury">Rapport du jury</Pastille>}
                  </div>
                )}
              </div>
            </Link>
          </li>
        );
      })}
    </ul>
  );
}
