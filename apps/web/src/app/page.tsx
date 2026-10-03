import type { Metadata } from "next";
import Link from "next/link";
import { listerCatalogueComplet, listerEpreuves } from "@/lib/api";
import {
  anneePourListe,
  etatDesFiltres,
  filtrerCatalogue,
  hrefFiltres,
  lireFiltres,
  optionsFiltres,
  plusieursValeurs,
  toutSupprimer,
  type OptionsFiltres,
} from "@/lib/filtres";
import { DESCRIPTION_SITE, donneesOrganisation, metaPage, numeroPage } from "@/lib/seo";
import type { EpreuveList } from "@/lib/types";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";
import { JsonLd } from "@/components/JsonLd";
import { Pagination } from "@/components/Pagination";
import { TableauCatalogue } from "@/components/TableauCatalogue";

export async function generateMetadata({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}): Promise<Metadata> {
  const sp = await searchParams;
  const page = numeroPage(sp.page);
  if (page > 1) {
    return metaPage({
      titre: `Catalogue, page ${page} — La Belle Copie`,
      titreAbsolu: true,
      description: DESCRIPTION_SITE,
      canonical: `/?page=${page}`,
    });
  }
  return metaPage({
    titre: "La Belle Copie",
    titreAbsolu: true,
    description: DESCRIPTION_SITE,
    canonical: "/",
  });
}

// Miroir de PAGE_SIZE de l'API (apps/api/config/settings.py) — un test Django vérifie l'alignement.
const PAGE_SIZE = 100;

function trier(epreuves: EpreuveList[]): EpreuveList[] {
  return [...epreuves].sort((a, b) => {
    const demo = Number(a.concours !== "Démo") - Number(b.concours !== "Démo");
    if (demo !== 0) return demo;
    return b.annee - a.annee || a.matiere.localeCompare(b.matiere, "fr");
  });
}

export default async function Accueil({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const sp = await searchParams;
  const page = numeroPage(sp.page);
  const lecture = lireFiltres(sp);
  const etat = etatDesFiltres(lecture);
  // Plusieurs valeurs d'une même clé : on filtre le catalogue déjà chargé
  // pour les options. Une seule valeur part vers l'API, comme avant.
  const local = plusieursValeurs(lecture);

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
  try {
    const pageApi = page > 1 ? page : undefined;
    if (!lecture.anneeInvalide && !local && lecture.api.annee) {
      const [data, stock] = await Promise.all([
        listerEpreuves({ ...lecture.api, page: pageApi }),
        listerCatalogueComplet(),
      ]);
      epreuves = trier(data.results);
      count = data.count;
      stockCount = stock.count;
      options = optionsFiltres(stock.epreuves);
    } else {
      const stock = await listerCatalogueComplet();
      stockCount = stock.count;
      options = optionsFiltres(stock.epreuves);
      if (!lecture.anneeInvalide && local) {
        const tous = trier(filtrerCatalogue(stock.epreuves, etat, options.annees));
        count = tous.length;
        const debut = (page - 1) * PAGE_SIZE;
        epreuves = tous.slice(debut, debut + PAGE_SIZE);
      } else if (!lecture.anneeInvalide) {
        // Sans année dans l'adresse, le filtre se place sur la plus récente.
        const annee = anneePourListe(lecture.annee, false, options.annees);
        if (annee !== undefined) {
          const data = await listerEpreuves({ ...lecture.api, annee, page: pageApi });
          epreuves = trier(data.results);
          count = data.count;
        }
      }
    }
  } catch {
    horsLigne = true;
  }

  return (
    <div className="flex min-h-[calc(100dvh-4.5rem)] flex-col bg-[#fafafa] sm:flex-row">
      {page === 1 && <JsonLd data={donneesOrganisation()} />}
      <aside className="shrink-0 border-b border-[#ededed] px-4 py-3 sm:w-40 sm:border-r sm:border-b-0 sm:px-3 sm:py-4">
        <h1 className="m-0 text-[13px] font-medium">
          <Link
            href="/"
            aria-current="page"
            className="inline-flex min-h-8 items-center rounded-md bg-[#eafaf0] px-2.5 text-[13px] font-medium text-[#168a49]"
          >
            Catalogue
          </Link>
        </h1>
      </aside>
      <div className="min-w-0 flex-1 px-4 py-4 text-[13px] leading-normal sm:px-6 sm:py-5">
        {horsLigne ? (
          <p className="text-[#737373]">
            Le catalogue n&apos;a pas répondu. Lancez <code>make dev</code> (API sur le port 8000),
            puis rechargez.
          </p>
        ) : stockCount === 0 ? (
          <p className="text-[#737373]">
            Aucune épreuve en base. <code>make dev</code> sème la démo et le catalogue Maths A.
          </p>
        ) : (
          <>
            <FiltresCatalogue options={options} etat={etat} nombre={count} />
            {epreuves.length === 0 ? (
              <p className="mt-6 text-[#737373]">
                Aucune épreuve ne correspond à ces critères.{" "}
                <Link href={hrefFiltres(toutSupprimer(options.annees))} className="underline">
                  Tout supprimer
                </Link>
              </p>
            ) : (
              <>
                <TableauCatalogue epreuves={epreuves} />
                {count > PAGE_SIZE && (
                  <Pagination count={count} page={page} pageSize={PAGE_SIZE} searchParams={sp} />
                )}
              </>
            )}
          </>
        )}
      </div>
    </div>
  );
}
