import Link from "next/link";
import { notFound, permanentRedirect } from "next/navigation";
import type { Metadata } from "next";
import { ApiException, detailEpreuve, lirePrompt, lireTexte } from "@/lib/api";
import { hrefAliasEpreuve } from "@/lib/adresseEpreuve";
import { attributionApercuSujet, dateSourceApercu } from "@/lib/apercusSujets";
import { familleBanque, libelleBanque, libelleConcoursSession, libelleFamille } from "@/lib/banques";
import { corrigesPublies, modeCorrige } from "@/lib/corriges";
import { CHEMIN_CATALOGUE, hrefFiltres, toutSupprimer, type EtatFiltres } from "@/lib/filtres";
import { lireInstantane } from "@/lib/instantane";
import { DEPOT_CORRIGES_URL } from "@/lib/marque";
import { hrefMarkdown } from "@/lib/markdownFiche";
import { documentsFiche, similaires } from "@/lib/recherche";
import { BoutonPartager } from "@/components/BoutonPartager";
import { ListeEpreuves } from "@/components/CarteEpreuve";
import { Pastille } from "@/components/Pastille";
import { PromptPublic } from "@/components/PromptPublic";
import { DOC_PROMPT, hrefPrompt, modePrompt, type PromptPublic as DonneesPrompt } from "@/lib/promptPublic";
import { JsonLd } from "@/components/JsonLd";
import { EpreuveTabs } from "@/components/EpreuveTabs";
import type { VueDocument } from "@/components/DocumentPanneau";
import { adresseDuDocument, ongletDisponible } from "@/lib/onglets";
import {
  descriptionEpreuve,
  donneesFilAriane,
  donneesRessource,
  metaPage,
  premierParam,
  referencementEpreuve,
  TITRE_CATALOGUE,
  titreEpreuve,
  titreVueEpreuve,
  vueFiche,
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
    const publies = corrigesPublies(ep.copies);
    const ref = referencementEpreuve(ep.slug, premierParam(sp.doc), ongletDisponible(ep), {
      demande: premierParam(sp.mode),
      publies,
    });
    const vueAffichee = vueFiche(ref.actif, modeCorrige(premierParam(sp.mode), publies));
    return metaPage({
      titre: titreVueEpreuve(ep, vueAffichee),
      titrePartage: titreEpreuve(ep),
      description: descriptionEpreuve(ep, vueAffichee),
      canonical: ref.canonical,
      markdown: hrefMarkdown(ep.slug),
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
  const publies = corrigesPublies(ep.copies);
  const ref = referencementEpreuve(ep.slug, doc, dispo, { demande: premierParam(sp.mode), publies });
  const vueAffichee = vueFiche(ref.actif, modeCorrige(premierParam(sp.mode), publies));
  // L'onglet Prompt n'existe que pour une fiche qui a un sujet.
  const ongletPrompt = doc === DOC_PROMPT && dispo.sujet;
  const demandeCorrige = premierParam(sp.corrige);
  const adresse = ongletPrompt ? null : adresseDuDocument(ep, ref.actif, premierParam(sp.mode), demandeCorrige);
  const [corps, donneesPrompt, fiches] = await Promise.all([
    adresse ? lireTexte(ep.slug, adresse) : null,
    ongletPrompt ? lirePrompt(ep.slug).catch((): DonneesPrompt | null => null) : null,
    lireInstantane(),
  ]);
  const proches = fiches ? similaires(fiches, ep.slug) : [];
  const ficheApercu = fiches?.find((fiche) => fiche.slug === ep.slug);
  const attribution = ficheApercu?.apercu_sujet
    ? attributionApercuSujet(ep.concours, ep.slug)
    : null;
  const dateSource = attribution ? dateSourceApercu(ep.slug) : undefined;

  // Copie lue en vue Lecture : la fiche réserve une colonne de marge au sommaire (≥ 1280 px).
  const avecMarge =
    !ongletPrompt && (ref.actif === "copie" || ref.actif === "corrige") && vue === "lecture";
  // Fil d'Ariane : Annales › Famille › Concours › Filière, chaque niveau vers le catalogue filtré.
  const banque = libelleBanque(ep.concours);
  const concours = libelleConcoursSession(ep.concours, ep.annee);
  const famille = familleBanque(ep.concours);
  const base: EtatFiltres = { ...toutSupprimer(), ...(famille ? { famille } : {}) };
  const niveaux = [
    { nom: TITRE_CATALOGUE, chemin: CHEMIN_CATALOGUE },
    ...(famille ? [{ nom: libelleFamille(famille), chemin: hrefFiltres(base) }] : []),
    { nom: banque, chemin: hrefFiltres({ ...base, concours: [banque] }) },
    { nom: ep.filiere_libelle, chemin: hrefFiltres({ ...base, concours: [banque], filiere: [ep.filiere_libelle] }) },
  ];
  const pieces = documentsFiche({
    ...ep,
    sujet: dispo.sujet,
    rapport: dispo.rapport,
    corrige_brut: Boolean(publies.brut),
    corrige_guide: Boolean(publies.guide),
    copie_ia: dispo.copie,
  });

  return (
    <div className="cadre">
      <div className={avecMarge ? "fiche fiche--avec-marge" : "fiche"}>
        {avecMarge ? <div id="fiche-marge" className="fiche__marge" /> : null}
        <div className="min-w-0">
          {!ref.noindex && !ongletPrompt && (
            <>
              <JsonLd data={donneesFilAriane([...niveaux, { nom: `${ep.matiere_libelle} ${ep.annee}`, chemin: ref.canonical }])} />
              <JsonLd data={donneesRessource(ep, vueAffichee, ref.canonical)} />
            </>
          )}
          <nav aria-label="Fil d'Ariane">
            <ol className="fil-ariane">
              {niveaux.map((niveau) => (
                <li key={niveau.chemin}>
                  <Link href={niveau.chemin}>{niveau.nom}</Link>
                </li>
              ))}
            </ol>
          </nav>
          <header className="fiche__entete">
            <h1 className="titre-page">
              {ep.matiere_libelle}
              {/* Le titre lu par les robots et les lecteurs d'écran nomme toute l'épreuve ; les critères la détaillent à l'écran. */}
              <span className="sr-only">{` — ${concours} ${ep.filiere_libelle} ${ep.annee}`}</span>
            </h1>
            <dl className="fiche__criteres">
              <div>
                <dt>Concours</dt>
                <dd>{concours}</dd>
              </div>
              <div>
                <dt>Filière</dt>
                <dd>{ep.filiere_libelle}</dd>
              </div>
              <div>
                <dt>Session</dt>
                <dd>{ep.annee}</dd>
              </div>
              {pieces.length > 0 && (
                <div>
                  <dt>Documents</dt>
                  <dd className="fiche__documents">
                    {pieces.map((p) => (
                      <Pastille key={p.libelle} ton={p.ton}>
                        {p.libelle}
                      </Pastille>
                    ))}
                  </dd>
                </div>
              )}
            </dl>
          </header>
          <EpreuveTabs
            ep={ep}
            corps={corps}
            actif={ref.actif}
            vue={vue}
            corrige={demandeCorrige}
            mode={premierParam(sp.mode)}
            actionsFiche={<BoutonPartager chemin={ref.canonical} titre={titreEpreuve(ep)} />}
            prompt={
              ongletPrompt ? (
                <PromptPublic slug={ep.slug} donnees={donneesPrompt} mode={modePrompt(premierParam(sp.mode))} />
              ) : null
            }
          />
          {attribution ? (
            <p className="text-gris text-sm">
              Aperçu du sujet officiel publié par {attribution.organisme}, session {ep.annee}.
              {dateSource ? ` PDF mis à jour le ${dateSource}.` : ""}
              {ep.sujet_url ? <>{" "}<a className="underline" href={ep.sujet_url}>Source officielle</a>.</> : null}
              {" "}<a className="underline" href={attribution.urlLicence}>{attribution.libelleLicence}</a>.
            </p>
          ) : null}
          {ficheApercu?.apercu_corrige && !ficheApercu.apercu_sujet ? (
            <p className="text-gris text-sm">
              Schéma du corrigé adapté en vignette.{" "}
              <a className="underline" href={DEPOT_CORRIGES_URL}>Corrigés de concours, sujet-corriges.ai</a>{" · "}
              <a className="underline" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.
            </p>
          ) : null}
          {proches.length > 0 && (
            <section className="similaires" aria-labelledby="similaires">
              <h2 id="similaires" className="similaires__titre">Épreuves similaires</h2>
              <ListeEpreuves fiches={proches} carrousel libelle="Épreuves similaires" sansBanque />
            </section>
          )}
        </div>
      </div>
    </div>
  );
}
