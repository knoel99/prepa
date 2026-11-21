import Link from "next/link";
import { notFound, permanentRedirect } from "next/navigation";
import type { Metadata } from "next";
import { ApiException, detailEpreuve, lirePrompt, lireTexte, lireVoisines } from "@/lib/api";
import { hrefAliasEpreuve } from "@/lib/adresseEpreuve";
import { libelleBanque } from "@/lib/banques";
import { libelleFiliere } from "@/lib/filieres";
import { CHEMIN_CATALOGUE, hrefFiltres, toutSupprimer } from "@/lib/filtres";
import { libelleMatiere } from "@/lib/libelleMatiere";
import { BoutonPartager } from "@/components/BoutonPartager";
import { PromptPublic } from "@/components/PromptPublic";
import { DOC_PROMPT, hrefPrompt, modePrompt, type PromptPublic as DonneesPrompt } from "@/lib/promptPublic";
import { JsonLd } from "@/components/JsonLd";
import { EpreuveTabs } from "@/components/EpreuveTabs";
import { VoisinesEpreuve } from "@/components/VoisinesEpreuve";
import type { VueDocument } from "@/components/DocumentPanneau";
import { adresseDuDocument, ongletDisponible } from "@/lib/onglets";
import {
  descriptionEpreuve,
  donneesFilAriane,
  metaPage,
  premierParam,
  referencementEpreuve,
  TITRE_CATALOGUE,
  titreEpreuve,
} from "@/lib/seo";

type Props = {
  params: Promise<{ slug: string }>;
  searchParams: Promise<Record<string, string | string[] | undefined>>;
};

export async function generateMetadata({ params, searchParams }: Props): Promise<Metadata> {
  const { slug } = await params;
  const sp = await searchParams;
  try {
    const ep = await detailEpreuve(slug);
    if (premierParam(sp.doc) === DOC_PROMPT) {
      // Variante d'outil de la fiche : lisible, pas proposée à l'indexation.
      return metaPage({
        titre: `Prompt — ${titreEpreuve(ep)}`,
        description: `Documents à joindre et prompts pour rédiger le corrigé de ${titreEpreuve(ep)} avec votre IA.`,
        canonical: hrefPrompt(ep.slug),
        noindex: true,
      });
    }
    const ref = referencementEpreuve(ep.slug, premierParam(sp.doc), ongletDisponible(ep));
    return metaPage({
      titre: titreEpreuve(ep),
      description: descriptionEpreuve(ep),
      canonical: ref.canonical,
      noindex: ref.noindex,
    });
  } catch (error) {
    if (error instanceof ApiException && error.status === 404) notFound();
    return { title: "Épreuve", robots: { index: false, follow: false } };
  }
}

export default async function PageEpreuve({ params, searchParams }: Props) {
  const { slug } = await params;
  const sp = await searchParams;
  const doc = premierParam(sp.doc);
  const vue: VueDocument = premierParam(sp.vue) === "source" ? "source" : "lecture";
  let ep;
  try {
    ep = await detailEpreuve(slug);
  } catch (error) {
    if (error instanceof ApiException && error.status === 404) ep = undefined;
    else throw error;
  }
  if (!ep) notFound();
  const alias = hrefAliasEpreuve(slug, ep.slug, sp);
  if (alias) permanentRedirect(alias);

  const dispo = ongletDisponible(ep);
  const ref = referencementEpreuve(ep.slug, doc, dispo);
  // L'onglet Prompt n'existe que pour une fiche qui a un sujet.
  const ongletPrompt = doc === DOC_PROMPT && dispo.sujet;
  const demandeCorrige = premierParam(sp.corrige);
  const adresse = ongletPrompt ? null : adresseDuDocument(ep, ref.actif, premierParam(sp.mode), demandeCorrige);
  const [corps, donneesPrompt, voisines] = await Promise.all([
    adresse ? lireTexte(ep.slug, adresse) : null,
    ongletPrompt ? lirePrompt(ep.slug).catch((): DonneesPrompt | null => null) : null,
    lireVoisines(ep.slug).catch(() => ({ precedente: null, suivante: null })),
  ]);

  // Copie lue en vue Lecture : la fiche réserve une colonne de marge au sommaire (≥ 1280 px).
  const avecMarge =
    !ongletPrompt && (ref.actif === "copie" || ref.actif === "corrige") && vue === "lecture";
  const banque = libelleBanque(ep.concours);
  const filiere = libelleFiliere(ep.filiere);
  const parBanque = { ...toutSupprimer(), concours: [ep.concours] };

  return (
    <div className="cadre">
      <div className={avecMarge ? "fiche fiche--avec-marge" : "fiche"}>
        {avecMarge ? <div id="fiche-marge" className="fiche__marge" /> : null}
        <div className="min-w-0">
          {!ref.noindex && !ongletPrompt && (
            <JsonLd data={donneesFilAriane(`${libelleMatiere(ep.matiere)} ${ep.annee}`, ref.canonical)} />
          )}
          <nav aria-label="Fil d'Ariane">
            <ol className="fil-ariane">
              <li>
                <Link href={CHEMIN_CATALOGUE}>{TITRE_CATALOGUE}</Link>
              </li>
              <li>
                <Link href={hrefFiltres(parBanque)}>{banque}</Link>
              </li>
              <li>
                <Link href={hrefFiltres({ ...parBanque, filiere: [ep.filiere] })}>{filiere}</Link>
              </li>
            </ol>
          </nav>
          <header className="fiche__entete">
            <h1 className="titre-page">{libelleMatiere(ep.matiere)}</h1>
            <p className="fiche__pastilles">
              <span>Session {ep.annee}</span>
            </p>
          </header>
          <EpreuveTabs
            ep={ep}
            corps={corps}
            actif={ref.actif}
            vue={vue}
            corrige={demandeCorrige}
            mode={premierParam(sp.mode)}
            actionsFiche={
              <>
                <BoutonPartager chemin={ref.canonical} titre={titreEpreuve(ep)} />
                <VoisinesEpreuve precedente={voisines.precedente} suivante={voisines.suivante} />
              </>
            }
            prompt={
              ongletPrompt ? (
                <PromptPublic slug={ep.slug} donnees={donneesPrompt} mode={modePrompt(premierParam(sp.mode))} />
              ) : null
            }
          />
        </div>
      </div>
    </div>
  );
}
