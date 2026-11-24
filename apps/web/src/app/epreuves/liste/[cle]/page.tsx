import type { Metadata } from "next";

import { parametresDepuisCle } from "@/lib/cleVue";

import { metadataCatalogue, PageCatalogue } from "../../catalogue";

// Catalogue filtré sans recherche libre : le proxy range filtres, tri, affichage et page
// dans `cle` (`lib/cleVue.ts`). Next garde la page en cache et ne la recalcule qu'au plus
// une fois toutes les 5 minutes, comme les données (`lib/api.ts`).
export const revalidate = 300;

/** Aucune combinaison au build : chacune est rendue à sa première visite, puis gardée. */
export function generateStaticParams(): { cle: string }[] {
  return [];
}

type Props = { params: Promise<{ cle: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  return metadataCatalogue(parametresDepuisCle((await params).cle));
}

export default async function CatalogueFiltre({ params }: Props) {
  return <PageCatalogue sp={parametresDepuisCle((await params).cle)} />;
}
