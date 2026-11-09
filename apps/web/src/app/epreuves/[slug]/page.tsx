import Link from "next/link";
import { notFound, permanentRedirect } from "next/navigation";
import type { Metadata } from "next";
import {
  ApiException,
  detailEpreuve,
  lirePrompt,
  lireValidations,
  listerEpreuvesToutes,
  listerFils,
} from "@/lib/api";
import { appliquerValidations } from "@/lib/validationCorrige";
import { hrefAliasEpreuve } from "@/lib/adresseEpreuve";
import { libelleBanque } from "@/lib/banques";
import { libelleFiliere } from "@/lib/filieres";
import { CHEMIN_CATALOGUE, hrefFiltres, toutSupprimer } from "@/lib/filtres";
import { libelleMatiere } from "@/lib/libelleMatiere";
import { voisinesDansLaFamille } from "@/lib/groupesCatalogue";
import { DOC_DISCUSSIONS, hrefDiscussions, lireAncreQuestion, lireIdFil } from "@/lib/discussions";
import { aideActive } from "@/lib/aideServeur";
import { lireSessionPublique } from "@/lib/session";
import { BoutonPartager } from "@/components/BoutonPartager";
import { Discussions } from "@/components/Discussions";
import { PromptPublic } from "@/components/PromptPublic";
import { DOC_PROMPT, hrefPrompt, modePrompt, type PromptPublic as DonneesPrompt } from "@/lib/promptPublic";
import { JsonLd } from "@/components/JsonLd";
import { Pastille } from "@/components/Pastille";
import { EpreuveTabs } from "@/components/EpreuveTabs";
import { VoisinesEpreuve } from "@/components/VoisinesEpreuve";
import type { VueDocument } from "@/components/DocumentPanneau";
import { ongletDisponible, type Onglet, type StockDocuments } from "@/lib/onglets";
import { copiesOrigine } from "@/lib/corriges";
import type { EpreuveDetail, EpreuveList } from "@/lib/types";
import {
  descriptionEpreuve,
  donneesFilAriane,
  metaPage,
  premierParam,
  referencementEpreuve,
  titreEpreuve,
} from "@/lib/seo";

type Props = {
  params: Promise<{ slug: string }>;
  searchParams: Promise<Record<string, string | string[] | undefined>>;
};

function texteOuRien(valeur: string | null | undefined): string | null {
  if (typeof valeur !== "string" || !valeur.trim()) return null;
  return valeur;
}

function stockDe(ep: EpreuveDetail): StockDocuments {
  return {
    sujetMarkdown: ep.has_sujet_markdown || Boolean(texteOuRien(ep.sujet_markdown)),
    rapportMarkdown: ep.has_rapport_markdown || Boolean(texteOuRien(ep.rapport_markdown)),
    sujetPdf: ep.has_sujet_pdf,
    rapportPdf: ep.has_rapport_pdf,
    copieMarkdown: ep.has_copie_markdown || Boolean(texteOuRien(ep.copie_markdown)),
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

function texteActif(ep: EpreuveDetail, actif: Onglet | null): string | null {
  if (actif === "sujet") return texteOuRien(ep.sujet_markdown);
  if (actif === "rapport") return texteOuRien(ep.rapport_markdown);
  if ((actif === "copie" || actif === "corrige") && ep.copies_commentees.length === 0) {
    if (!copiesOrigine(ep.copies).some((c) => c.contenu.trim())) {
      return texteOuRien(ep.copie_markdown);
    }
  }
  return null;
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
  const texteStocke = panneauAPart ? null : texteActif(ep, ref.actif);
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
  let precedente: EpreuveList | null = null;
  let suivante: EpreuveList | null = null;
  try {
    const famille = await listerEpreuvesToutes({ concours: ep.concours });
    const voisines = voisinesDansLaFamille(famille, ep.slug);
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
                <Link href={CHEMIN_CATALOGUE}>Sujets et corrigés</Link>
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
                <Pastille>{banque}</Pastille>
                <Pastille>{filiere}</Pastille>
                <Pastille>{ep.annee}</Pastille>
              </p>
            </div>
            <div className="fiche__actions">
              <VoisinesEpreuve precedente={precedente} suivante={suivante} />
              <BoutonPartager chemin={ref.canonical} titre={titreEpreuve(ep)} />
              <Link
                href={`/compte/depots/nouveau?epreuve=${encodeURIComponent(ep.slug)}`}
                // Pas de préchargement au viewport : la vue de fiche ne rend pas le dépôt.
                prefetch={false}
                className="capsule"
              >
                Déposer ma copie
              </Link>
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
            cleSujetPdf={ep.cle_sujet_pdf}
            cleRapportPdf={ep.cle_rapport_pdf}
            copies={copies}
            session={session}
            copiesCommentees={ep.copies_commentees}
            stock={stockDe(ep)}
            texteStocke={texteStocke}
            actif={ref.actif}
            vue={vue}
            corrige={premierParam(sp.corrige) ?? premierParam(sp.variante)}
            mode={premierParam(sp.mode)}
            nbFils={nbFils}
            aideActive={await aideActive()}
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
