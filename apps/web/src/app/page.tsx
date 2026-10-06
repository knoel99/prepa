import type { Metadata } from "next";
import Link from "next/link";
import { compteursDiscussions, listerCatalogueComplet } from "@/lib/api";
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
import { DESCRIPTION_SITE, donneesOrganisation, metaPage, numeroPage } from "@/lib/seo";
import type { CompteursDiscussions, EpreuveList } from "@/lib/types";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";
import { JsonLd } from "@/components/JsonLd";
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
    // Sans année dans l'adresse, la liste est celle de 2026.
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
    <div className="flex h-full min-h-0 flex-col bg-[#fafafa] sm:flex-row">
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
        <p className="m-0 mt-1">
          <Link
            href="/entrainement"
            className="inline-flex min-h-8 items-center rounded-md px-2.5 text-[13px]"
          >
            S&apos;entraîner
          </Link>
        </p>
      </aside>
      <div className="flex min-h-0 min-w-0 flex-1 flex-col px-0 py-4 text-[13px] leading-normal sm:px-6 sm:py-5">
        {horsLigne ? (
          <p className="px-4 text-[#737373] sm:px-0">
            Le catalogue n&apos;a pas répondu. Lancez <code>make dev</code> (API sur le port 8000),
            puis rechargez.
          </p>
        ) : stockCount === 0 ? (
          <p className="px-4 text-[#737373] sm:px-0">
            Aucune épreuve en base. <code>make dev</code> sème la démo et le catalogue Maths A.
          </p>
        ) : (
          <>
            <div className="shrink-0 px-4 sm:px-0">
              <FiltresCatalogue options={options} etat={etat} nombre={count} />
            </div>
            {epreuves.length === 0 ? (
              <p className="mt-6 px-4 text-[#737373] sm:px-0">
                Aucune épreuve ne correspond à ces critères.{" "}
                <Link href={hrefFiltres(toutSupprimer())} className="underline">
                  Tout supprimer
                </Link>
              </p>
            ) : (
              <div className="mt-2 min-h-0 w-full min-w-0 flex-1">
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
    </div>
  );
}
