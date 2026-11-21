import Link from "next/link";
import { notFound, permanentRedirect } from "next/navigation";
import type { Metadata } from "next";
import {
  ApiException,
  detailEpreuve,
  lirePrompt,
  lireTexte,
  lireValidations,
  lireVoisines,
  listerFils,
} from "@/lib/api";
import { appliquerValidations } from "@/lib/validationCorrige";
import { hrefAliasEpreuve } from "@/lib/adresseEpreuve";
import { libelleBanque } from "@/lib/banques";
import { libelleFiliere } from "@/lib/filieres";
import { CHEMIN_CATALOGUE, hrefFiltres, toutSupprimer } from "@/lib/filtres";
import { libelleMatiere } from "@/lib/libelleMatiere";
import { DOC_DISCUSSIONS, hrefDiscussions, lireAncreQuestion, lireIdFil } from "@/lib/discussions";
import { lireSessionPublique } from "@/lib/session";
import { BoutonPartager } from "@/components/BoutonPartager";
import { Discussions } from "@/components/Discussions";
import { PromptPublic } from "@/components/PromptPublic";
import { DOC_PROMPT, hrefPrompt, modePrompt, type PromptPublic as DonneesPrompt } from "@/lib/promptPublic";
import { JsonLd } from "@/components/JsonLd";
import { Pastille } from "@/components/Pastille";
import { CompteurVues } from "@/components/CompteurVues";
import { LogoBanque } from "@/components/LogoBanque";
import { EpreuveTabs } from "@/components/EpreuveTabs";
import { VoisinesEpreuve } from "@/components/VoisinesEpreuve";
import type { VueDocument } from "@/components/DocumentPanneau";
import { adresseDuDocument, ongletDisponible, type StockDocuments } from "@/lib/onglets";
import type { EpreuveDetail } from "@/lib/types";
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

function stockDe(ep: EpreuveDetail): StockDocuments {
  return {
    sujetMarkdown: ep.has_sujet_markdown,
    rapportMarkdown: ep.has_rapport_markdown,
    sujetPdf: ep.has_sujet_pdf,
    rapportPdf: ep.has_rapport_pdf,
    copieMarkdown: ep.has_copie_markdown,
    copiePdf: ep.has_copie_pdf,
    corrigeBrutPdf: Boolean(ep.has_corrige_brut_pdf),
    corrigeBrutTex: Boolean(ep.has_corrige_brut_tex),
    corrigeGuidePdf: Boolean(ep.has_corrige_guide_pdf),
    corrigeGuideTex: Boolean(ep.has_corrige_guide_tex),
    sujetTex: Boolean(ep.has_sujet_tex),
  };
}

function dispoDe(ep: EpreuveDetail) {
  return ongletDisponible(
    ep.sujet_url,
    ep.rapport_url,
    ep.copies,
    stockDe(ep),
    ep.copies_commentees,
  );
}

export async function generateMetadata({ params, searchParams }: Props): Promise<Metadata> {
  const { slug } = await params;
  const sp = await searchParams;
  try {
    const ep = await detailEpreuve(slug);
    if (premierParam(sp.doc) === DOC_DISCUSSIONS) {
      // Contenu des membres, vivant et non modéré a priori : pas d'indexation.
      return metaPage({
        titre: `Discussions — ${titreEpreuve(ep)}`,
        description: `Questions et échanges sur ${titreEpreuve(ep)}.`,
        canonical: hrefDiscussions(ep.slug, lireIdFil(sp.thread), lireAncreQuestion(sp.ancre_question)),
        noindex: true,
      });
    }
    if (premierParam(sp.doc) === DOC_PROMPT) {
      // Variante d'outil de la fiche : lisible, pas proposée à l'indexation.
      return metaPage({
        titre: `Prompt — ${titreEpreuve(ep)}`,
        description: `Documents à joindre et prompts pour rédiger le corrigé de ${titreEpreuve(ep)} avec votre IA.`,
        canonical: hrefPrompt(ep.slug),
        noindex: true,
      });
    }
    const ref = referencementEpreuve(ep.slug, premierParam(sp.doc), dispoDe(ep));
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
  const vueDemande = sp.vue;
  const vueBrute = Array.isArray(vueDemande) ? vueDemande[0] : vueDemande;
  const vue: VueDocument = vueBrute === "source" ? "source" : "lecture";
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

  const ref = referencementEpreuve(ep.slug, doc, dispoDe(ep));
  const ongletDiscussions = doc === DOC_DISCUSSIONS;
  // L'onglet Prompt n'existe que pour une fiche qui a un sujet.
  const ongletPrompt = doc === DOC_PROMPT && dispoDe(ep).sujet;
  const panneauAPart = ongletDiscussions || ongletPrompt;
  const demandeCorrige = premierParam(sp.corrige) ?? premierParam(sp.variante);
  const adresse = panneauAPart ? null : adresseDuDocument(ep, ref.actif, premierParam(sp.mode), demandeCorrige);
  const corps = adresse ? await lireTexte(ep.slug, adresse) : null;
  let donneesPrompt: DonneesPrompt | null = null;
  if (ongletPrompt) {
    try {
      donneesPrompt = await lirePrompt(ep.slug);
    } catch {
      donneesPrompt = null;
    }
  }
  const session = await lireSessionPublique();
  let copies = ep.copies;
  if (!panneauAPart && ep.copies.some((copie) => copie.avec_rapport_jury)) {
    try {
      copies = appliquerValidations(ep.copies, await lireValidations(ep.slug));
    } catch {
      copies = ep.copies;
    }
  }
  let nbFils: number | null = null;
  try {
    nbFils = (await listerFils(ep.slug)).count;
  } catch {
    nbFils = null;
  }
  let precedente = null;
  let suivante = null;
  try {
    const voisines = await lireVoisines(ep.slug);
    precedente = voisines.precedente;
    suivante = voisines.suivante;
  } catch {
    precedente = null;
    suivante = null;
  }

  // Copie lue en vue Lecture : la fiche réserve une colonne de marge au sommaire (≥ 1280 px).
  const avecMarge =
    !panneauAPart && (ref.actif === "copie" || ref.actif === "corrige") && vue === "lecture";
  const banque = libelleBanque(ep.concours);
  const filiere = libelleFiliere(ep.filiere);
  const parBanque = { ...toutSupprimer(), concours: [ep.concours] };

  return (
    <div className="cadre">
      <div className={avecMarge ? "fiche fiche--avec-marge" : "fiche"}>
        {avecMarge ? <div id="fiche-marge" className="fiche__marge" /> : null}
        <div className="min-w-0">
          {!ref.noindex && !panneauAPart && (
            <JsonLd data={donneesFilAriane(`${ep.matiere} ${ep.annee}`, ref.canonical)} />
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
            <div className="fiche__titre">
              <h1 className="titre-page">{libelleMatiere(ep.matiere)}</h1>
              <p className="fiche__pastilles">
                <LogoBanque concours={ep.concours} taille="petit" />
                <Pastille>{banque}</Pastille>
                <Pastille>{filiere}</Pastille>
                <Pastille>{ep.annee}</Pastille>
                {/* Un visiteur compte une fois pour toute la fiche, quel que soit l'onglet. */}
                <CompteurVues slug={ep.slug} initial={ep.nb_vues} />
              </p>
            </div>
            <div className="fiche__actions">
              <VoisinesEpreuve precedente={precedente} suivante={suivante} />
              <BoutonPartager chemin={ref.canonical} titre={titreEpreuve(ep)} />
            </div>
          </header>
          <EpreuveTabs
            slug={ep.slug}
            identite={{
              concours: ep.concours,
              filiere: ep.filiere,
              matiere: ep.matiere,
              annee: ep.annee,
            }}
            sujetUrl={ep.sujet_url}
            rapportUrl={ep.rapport_url}
            historique={ep.historique_corrige}
            cleSujetPdf={ep.cle_sujet_pdf}
            cleRapportPdf={ep.cle_rapport_pdf}
            copies={copies}
            session={session}
            copiesCommentees={ep.copies_commentees}
            stock={stockDe(ep)}
            corps={corps}
            actif={ref.actif}
            vue={vue}
            corrige={demandeCorrige}
            mode={premierParam(sp.mode)}
            nbFils={nbFils}
            prompt={
              ongletPrompt ? (
                <PromptPublic slug={ep.slug} donnees={donneesPrompt} mode={modePrompt(premierParam(sp.mode))} />
              ) : null
            }
            discussions={
              ongletDiscussions ? (
                <Discussions
                  slug={ep.slug}
                  fil={lireIdFil(sp.thread)}
                  ancreQuestion={lireAncreQuestion(sp.ancre_question)}
                  session={session}
                />
              ) : null
            }
          />
        </div>
      </div>
    </div>
  );
}
