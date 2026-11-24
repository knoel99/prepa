import type { Metadata } from "next";

import { metadataCatalogue, PageCatalogue } from "./catalogue";

// Catalogue avec recherche libre (`q`) ou ancienne adresse `affichage=galerie` : rendu
// à chaque requête. Sans eux, le proxy sert `liste/[cle]` (ISR, `lib/cleVue.ts`).
type Props = { searchParams: Promise<Record<string, string | string[] | undefined>> };

export async function generateMetadata({ searchParams }: Props): Promise<Metadata> {
  return metadataCatalogue(await searchParams);
}

export default async function Catalogue({ searchParams }: Props) {
  return <PageCatalogue sp={await searchParams} />;
}
