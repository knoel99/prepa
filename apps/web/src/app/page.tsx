import type { Metadata } from "next";
import Link from "next/link";
import { listerCatalogueComplet, listerEpreuves } from "@/lib/api";
import {
  anneePourListe,
  anneeRetenue,
  lireFiltres,
  optionsFiltres,
  type OptionsFiltres,
} from "@/lib/filtres";
import { DESCRIPTION_SITE, donneesOrganisation, metaPage, numeroPage } from "@/lib/seo";
import type { EpreuveList } from "@/lib/types";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";
import { JsonLd } from "@/components/JsonLd";
import { Pagination } from "@/components/Pagination";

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

function etiquettes(ep: EpreuveList): string {
  const docs: string[] = [];
  if (ep.sujet_url || ep.has_sujet || ep.has_sujet_markdown || ep.has_sujet_pdf) docs.push("Sujet");
  if (ep.rapport_url || ep.has_rapport || ep.has_rapport_markdown || ep.has_rapport_pdf) {
    docs.push("Rapport");
  }
  if (ep.has_corrige) docs.push("Corrigé");
  const autresCopies = ep.nb_copies - (ep.has_corrige ? 1 : 0);
  if (autresCopies > 0) docs.push("Copie");
  return docs.join(" · ");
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
  const paramsPlats: Record<string, string | undefined> = {};
  for (const [cle, valeur] of Object.entries(sp)) {
    paramsPlats[cle] = Array.isArray(valeur) ? valeur[0] : valeur;
  }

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
  // Sans année dans l'adresse, le filtre se place sur la plus récente du catalogue.
  let anneeSelect = anneeRetenue(lecture.annee, []);
  let horsLigne = false;
  try {
    const pageApi = page > 1 ? page : undefined;
    if (!lecture.anneeInvalide && lecture.annee) {
      const annee = anneePourListe(lecture.annee, false, []);
      const [data, stock] = await Promise.all([
        listerEpreuves({ ...lecture.api, annee, page: pageApi }),
        listerCatalogueComplet(),
      ]);
      epreuves = trier(data.results);
      count = data.count;
      stockCount = stock.count;
      options = optionsFiltres(stock.epreuves);
      anneeSelect = anneeRetenue(lecture.annee, options.annees);
    } else {
      const stock = await listerCatalogueComplet();
      stockCount = stock.count;
      options = optionsFiltres(stock.epreuves);
      anneeSelect = anneeRetenue(lecture.annee, options.annees);
      const annee = anneePourListe(lecture.annee, lecture.anneeInvalide, options.annees);
      if (annee !== undefined) {
        const data = await listerEpreuves({ ...lecture.api, annee, page: pageApi });
        epreuves = trier(data.results);
        count = data.count;
      }
    }
  } catch {
    horsLigne = true;
  }

  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
      {page === 1 && <JsonLd data={donneesOrganisation()} />}
      <h1 className="font-serif text-3xl tracking-tight">Catalogue</h1>
      <p className="mt-3 max-w-xl text-neutral-600">
        Sujets, rapports de jury, corrigés et copies. Lecture seule.
      </p>

      {horsLigne ? (
        <p className="mt-10 text-neutral-600">
          Le catalogue n&apos;a pas répondu. Lancez <code>make dev</code> (API sur le port 8000),
          puis rechargez.
        </p>
      ) : stockCount === 0 ? (
        <p className="mt-10 text-neutral-600">
          Aucune épreuve en base. <code>make dev</code> sème la démo et le catalogue Maths A.
        </p>
      ) : (
        <>
          <FiltresCatalogue
            options={options}
            concours={lecture.concours}
            filiere={lecture.filiere}
            matiere={lecture.matiere}
            annee={anneeSelect}
            q={lecture.q}
            corrige={lecture.corrige}
          />
          {epreuves.length === 0 ? (
            <p className="mt-10 text-neutral-600">
              Aucune épreuve ne correspond à ces critères.{" "}
              <Link href="/" className="underline">
                Réinitialiser les filtres
              </Link>
            </p>
          ) : (
            <div className="mt-10">
              <ul className="divide-y divide-neutral-200 border-y border-neutral-200">
                {epreuves.map((ep) => (
                  <li key={ep.slug}>
                    <Link href={`/epreuves/${ep.slug}`} className="block py-4 hover:bg-neutral-50">
                      <span className="text-sm text-neutral-500">
                        {ep.annee} · {ep.concours} · {ep.filiere}
                      </span>
                      <span className="mt-0.5 block text-xl">{ep.matiere}</span>
                      <span className="text-sm text-neutral-500">
                        {etiquettes(ep) || "Aucun document"}
                      </span>
                    </Link>
                  </li>
                ))}
              </ul>
              {count > PAGE_SIZE && (
                <Pagination
                  count={count}
                  page={page}
                  pageSize={PAGE_SIZE}
                  searchParams={paramsPlats}
                />
              )}
            </div>
          )}
        </>
      )}
    </div>
  );
}
