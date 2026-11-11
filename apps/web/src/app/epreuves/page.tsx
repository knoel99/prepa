import type { Metadata } from "next";
import Link from "next/link";
import { compteursDiscussions, listerCatalogueComplet } from "@/lib/api";
import { TITRE_ACCUEIL_VISIBLE } from "@/lib/arbitrages";
import {
  estCatalogueEntier,
  etatDesFiltres,
  filtrerCatalogue,
  hrefFiltres,
  lireFiltres,
  optionsMenus,
  toutSupprimer,
  type OptionsFiltres,
} from "@/lib/filtres";
import { DESCRIPTION_CATALOGUE, TITRE_CATALOGUE, metaPage, numeroPage } from "@/lib/seo";
import type { CompteursDiscussions, EpreuveList } from "@/lib/types";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";
import { TableauCatalogue } from "@/components/TableauCatalogue";
import { MARQUE } from "@/lib/marque";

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

function trier(epreuves: EpreuveList[]): EpreuveList[] {
  return [...epreuves].sort((a, b) => {
    const demo = Number(a.concours !== "Démo") - Number(b.concours !== "Démo");
    if (demo !== 0) return demo;
    return b.annee - a.annee || a.matiere.localeCompare(b.matiere, "fr");
  });
}

export default async function Catalogue({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const sp = await searchParams;
  const lecture = lireFiltres(sp);
  const etat = etatDesFiltres(lecture);

  let count = 0;
  let stockCount = 0;
  let epreuves: EpreuveList[] = [];
  let options: OptionsFiltres = {
    concours: [],
    filieres: [],
    matieres: [],
    annees: [],
    avecCorrige: false,
  };
  let horsLigne = false;
  // Colonne Discussions : un seul appel agrégé. Muet, il laisse des tirets.
  const fils: Promise<CompteursDiscussions> = compteursDiscussions().catch(() => ({}));
  try {
    const stock = await listerCatalogueComplet();
    stockCount = stock.count;
    options = optionsMenus(stock.epreuves, etat);
    if (!lecture.anneeInvalide) {
      epreuves = trier(filtrerCatalogue(stock.epreuves, etat, options.annees));
      count = epreuves.length;
    }
  } catch {
    horsLigne = true;
  }
  const nbFils = await fils;

  return (
    <div className="cadre flex h-full min-h-0 flex-col gap-4">
      <h1 className={TITRE_ACCUEIL_VISIBLE ? "titre-page" : "sr-only"}>{TITRE_CATALOGUE}</h1>
      {horsLigne ? (
        <p className="texte-aide m-0">
          Le catalogue n&apos;a pas répondu. Lancez <code>make dev</code> (API sur le port 8000),
          puis rechargez.
        </p>
      ) : stockCount === 0 ? (
        <p className="texte-aide m-0">
          Aucune épreuve en base. <code>make dev</code> sème la démo et le catalogue Maths A.
        </p>
      ) : (
        <>
          <div className="shrink-0">
            <FiltresCatalogue options={options} etat={etat} nombre={count} />
          </div>
          {epreuves.length === 0 ? (
            <div className="catalogue__etat-vide rounded-lg border border-filet bg-surface">
              <p className="m-0">Aucune épreuve ne correspond à ces critères.</p>
              <Link href={hrefFiltres(toutSupprimer())} className="bouton">
                Effacer les filtres
              </Link>
            </div>
          ) : (
            <div className="min-h-0 w-full min-w-0 flex-1">
              <TableauCatalogue
                epreuves={epreuves}
                nbFils={nbFils}
                annuaireEntier={estCatalogueEntier(etat, options.annees)}
              />
            </div>
          )}
        </>
      )}
    </div>
  );
}
