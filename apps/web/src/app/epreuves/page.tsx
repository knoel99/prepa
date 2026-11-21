import type { Metadata } from "next";
import Link from "next/link";
import { lireFacettes, lirePageCatalogue } from "@/lib/api";
import { TITRE_ACCUEIL_VISIBLE } from "@/lib/arbitrages";
import {
  estCatalogueEntier,
  etatDesFiltres,
  hrefFiltres,
  hrefPage,
  lireFiltres,
  optionsPourFamille,
  toutSupprimer,
  type OptionsFiltres,
} from "@/lib/filtres";
import { famillesPresentes } from "@/lib/banques";
import { DESCRIPTION_CATALOGUE, TITRE_CATALOGUE, metaPage, numeroPage } from "@/lib/seo";
import type { EpreuveList, Paginated } from "@/lib/types";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";
import { GalerieCatalogue } from "@/components/GalerieCatalogue";
import { TableauCatalogue } from "@/components/TableauCatalogue";
import { MARQUE } from "@/lib/marque";
import { MENTION_LOGOS } from "@/lib/logos";

export async function generateMetadata({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}): Promise<Metadata> {
  const sp = await searchParams;
  const page = numeroPage(sp.page);
  if (page > 1) {
    return metaPage({
      titre: `${TITRE_CATALOGUE}, page ${page} — ${MARQUE}`,
      titreAbsolu: true,
      description: DESCRIPTION_CATALOGUE,
      canonical: `/epreuves?page=${page}`,
    });
  }
  return metaPage({
    titre: `${TITRE_CATALOGUE} — ${MARQUE}`,
    titreAbsolu: true,
    description: DESCRIPTION_CATALOGUE,
    canonical: "/epreuves",
  });
}

function PagesCatalogue({
  etat,
  page,
  fenetre,
}: {
  etat: ReturnType<typeof etatDesFiltres>;
  page: number;
  fenetre: Paginated<EpreuveList>;
}) {
  if (page <= 1 && !fenetre.next) return null;
  return (
    <nav className="flex shrink-0 gap-4" aria-label="Pages du catalogue">
      {page > 1 ? (
        <Link href={hrefPage(etat, page - 1)} className="lien">
          Page précédente
        </Link>
      ) : null}
      {fenetre.next ? (
        <Link href={hrefPage(etat, page + 1)} className="lien">
          Page suivante
        </Link>
      ) : null}
    </nav>
  );
}

export default async function Catalogue({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const sp = await searchParams;
  const lecture = lireFiltres(sp);
  const etat = etatDesFiltres(lecture);
  const page = numeroPage(sp.page);
  const vue = await lirePageCatalogue(etat, page);
  // Familles calculées sur toutes les banques publiées ; le menu Concours, sur la famille choisie.
  // Un filtre de filière ne doit pas faire disparaître les autres familles.
  const banquesPubliees = etat.filiere.length
    ? await lireFacettes([], []).then((facettes) => facettes.concours).catch(() => vue.facettes.concours)
    : vue.facettes.concours;
  const familles = famillesPresentes(banquesPubliees);
  const options: OptionsFiltres = optionsPourFamille(vue.facettes, etat.famille);
  const epreuves = vue.fenetre?.results ?? [];
  const count = vue.fenetre?.count ?? 0;
  const galerie = etat.affichage === "galerie";
  const baseVide =
    vue.facettes.annees.length === 0 && vue.facettes.concours.length === 0 && !vue.facettes.avecCorrige;

  return (
    <div className="cadre page-catalogue">
      <h1 className={TITRE_ACCUEIL_VISIBLE ? "titre-page" : "sr-only"}>{TITRE_CATALOGUE}</h1>
      {vue.horsLigne ? (
        <p className="texte-aide m-0">
          Le catalogue n&apos;a pas répondu. Lancez <code>make dev</code> (API sur le port 8000),
          puis rechargez.
        </p>
      ) : baseVide ? (
        <p className="texte-aide m-0">
          Aucune épreuve en base. <code>make dev</code> sème la démo et le catalogue Maths A.
        </p>
      ) : (
        <>
          <FiltresCatalogue options={options} familles={familles} etat={etat} nombre={count} page={page} />
          {epreuves.length === 0 ? (
            <div className="catalogue__etat-vide border-t border-filet">
              <p className="m-0">Aucune épreuve ne correspond à ces critères.</p>
              <Link href={hrefFiltres({ ...toutSupprimer(), affichage: etat.affichage })} className="bouton">
                Effacer les filtres
              </Link>
            </div>
          ) : galerie ? (
            <GalerieCatalogue epreuves={epreuves} />
          ) : (
            <TableauCatalogue
              epreuves={epreuves}
              nbFils={vue.fils}
              annuaireEntier={estCatalogueEntier(etat, options.annees)}
            />
          )}
          {vue.fenetre ? <PagesCatalogue etat={etat} page={page} fenetre={vue.fenetre} /> : null}
          <p className="catalogue__mention-logos">{MENTION_LOGOS}</p>
        </>
      )}
    </div>
  );
}
