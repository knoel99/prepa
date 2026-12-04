import Link from "next/link";
import type { ReactNode } from "react";

import { hrefDocument } from "@/lib/api";
import { estMp3, hoteDocument } from "@/lib/affichageFiche";
import { corrigeOuvert, hrefCorrige, libelleCorrige } from "@/lib/copiesAffichage";
import {
  USAGE_MODE_CORRIGE,
  aDesCorrigesPublies,
  copiesOrigine,
  corrigesPublies,
  exportsCorrige,
  hrefModeCorrige,
  modeCorrige,
} from "@/lib/corriges";
import { hrefContributions, hrefEditerCorrige, hrefProposerCorrige, hrefSignalerErreur } from "@/lib/github";
import { hrefPrompt } from "@/lib/promptPublic";
import { ongletDisponible, sourceLatexSujet, type Onglet } from "@/lib/onglets";
import type { EpreuveDetail } from "@/lib/types";

import { BasculeMode } from "./BasculeMode";
import { DocumentOuPdf, type VueDocument } from "./DocumentPanneau";

function LienDocument({ href, label }: { href: string; label: string }) {
  return (
    <p className="mt-4 mb-0 text-[13px]">
      <a href={href} target="_blank" rel="noopener noreferrer" className="lien">
        {label}
      </a>
    </p>
  );
}

const pdfDe = (cle: string | null, label = "Ouvrir le PDF") => (cle ? { href: hrefDocument(cle), label } : null);

type ChoixCorrige = { cle: string; libelle: string; pdf: boolean };

/**
 * Sélecteur des corrigés d'une épreuve : un lien par fichier
 * (`?doc=copie&corrige=<stem>`), le corrigé ouvert est marqué.
 * Jamais affiché pour un seul fichier.
 */
function SelecteurCorriges({ slug, choix, ouvert }: { slug: string; choix: ChoixCorrige[]; ouvert: string | null }) {
  if (choix.length < 2) return null;
  return (
    <nav className="choix-corriges" aria-label="Choisir un corrigé">
      <span className="choix-corriges__titre">{choix.length} corrigés</span>
      <ul className="choix-corriges__liste">
        {choix.map((item) => (
          <li key={item.cle}>
            <Link
              href={hrefCorrige(slug, item.cle)}
              aria-current={item.cle === ouvert ? "page" : undefined}
              className="choix-corriges__lien"
            >
              {item.libelle}
              {item.pdf ? <span className="choix-corriges__pdf">PDF</span> : null}
            </Link>
          </li>
        ))}
      </ul>
    </nav>
  );
}

export function EpreuveTabs({
  ep,
  corps,
  actif,
  vue,
  corrige,
  mode,
  actionsFiche,
  prompt,
}: {
  ep: EpreuveDetail;
  corps: string | null;
  actif: Onglet | null;
  vue: VueDocument;
  /** Stem demandé (`?corrige=`). */
  corrige?: string;
  /** Mode du corrigé publié demandé (`?mode=brut|guide`). */
  mode?: string;
  /** Actions rendues par la page (partage), ajoutées à l'encadré d'actions. */
  actionsFiche: ReactNode;
  /** Panneau Prompt quand `?doc=prompt` est demandé, sinon null. */
  prompt: ReactNode | null;
}) {
  const { slug } = ep;
  const dispo = ongletDisponible(ep);
  const sujetAudio = ep.sujet_url && estMp3(ep.sujet_url);
  // Corrigés brut / guidé publiés : un seul onglet « Corrigé IA » à deux modes
  // (la copie d'origine fait doublon). Sinon, les anciennes copies sous le même libellé.
  const publies = aDesCorrigesPublies(ep.copies);
  const voirCopie = dispo.copie || dispo.corrige;
  const href = (id: Onglet) => `/epreuves/${slug}?doc=${id}`;
  const onglets = [
    { id: "sujet" as const, libelle: "Sujet", present: dispo.sujet },
    { id: "rapport" as const, libelle: "Rapport", present: dispo.rapport },
    publies
      ? { id: "corrige" as const, libelle: "Corrigé IA", present: dispo.corrige }
      : { id: "copie" as const, libelle: "Corrigé IA", present: voirCopie },
  ].filter((onglet) => onglet.present);

  const sectionCorrige = prompt === null && publies && actif === "corrige";
  const sectionCopie = prompt === null && (actif === "copie" || (!publies && actif === "corrige"));
  const ongletChoisi = (id: Onglet) => prompt === null && (id === "copie" ? sectionCopie : actif === id);
  // « Signaler une erreur » sur toute fiche qui a un corrigé ou une copie, depuis chaque
  // onglet ; le document est prérempli quand un corrigé publié est affiché, et ce fichier
  // s'édite alors directement sur le dépôt public. Sans corrigé publié, on propose d'en rédiger un.
  const corriges = corrigesPublies(ep.copies);
  const modeAffiche = sectionCorrige ? modeCorrige(mode, corriges) : null;
  const affiche = modeAffiche ? corriges[modeAffiche] : null;
  // Pas de lien d'édition sans dossier publié, ni pour une ancienne copie qui tient lieu de brut.
  const hrefEdition =
    modeAffiche && affiche?.nature === `corrige_${modeAffiche}` && ep.historique_corrige?.dossier
      ? hrefEditerCorrige(ep.historique_corrige.dossier, modeAffiche)
      : null;
  // PDF du document affiché, s'il existe dans le store.
  const pdfCorrige = modeAffiche ? exportsCorrige(slug, modeAffiche, ep).pdf : null;
  let pdf: { href: string; label: string } | null = null;
  if (prompt === null && actif === "sujet" && ep.has_sujet_pdf) pdf = pdfDe(ep.cle_sujet_pdf, "PDF du sujet");
  if (prompt === null && actif === "rapport" && ep.has_rapport_pdf) pdf = pdfDe(ep.cle_rapport_pdf, "PDF du rapport");
  if (pdfCorrige) pdf = { href: pdfCorrige.href, label: "PDF du corrigé" };

  return (
    <div className="mt-5">
      {/* Encadré d'actions toujours visible (rendu serveur, sans JavaScript pour les liens). */}
      <div className="fiche-actions" role="group" aria-label="Actions sur l'épreuve">
        {pdf ? (
          <a href={pdf.href} target="_blank" rel="noopener noreferrer" className="bouton">
            {pdf.label}
          </a>
        ) : null}
        {actionsFiche}
        {voirCopie ? (
          <a href={hrefSignalerErreur(slug, modeAffiche)} className="bouton">
            Signaler une erreur
          </a>
        ) : null}
        {hrefEdition ? (
          <a href={hrefEdition} className="bouton">
            Proposer une correction
          </a>
        ) : null}
        {publies ? null : (
          <a href={hrefProposerCorrige(slug)} className="bouton">
            Proposer un corrigé
          </a>
        )}
        <a href={hrefContributions(slug)} className="lien fiche-actions__lien">
          Contributions sur GitHub
        </a>
      </div>

      <div className="fiche-commandes">
        <nav className="selecteur" aria-label="Documents de l'épreuve">
          {onglets.map(({ id, libelle }) => (
            <Link key={id} href={href(id)} aria-current={ongletChoisi(id) ? "page" : undefined} className="selecteur__option">
              {libelle}
            </Link>
          ))}
          {dispo.sujet ? (
            <Link href={hrefPrompt(slug)} aria-current={prompt !== null ? "page" : undefined} className="selecteur__option">
              Prompt
            </Link>
          ) : null}
        </nav>
      </div>

      {prompt !== null ? (
        <div className="pt-4" data-doc="prompt">
          {prompt}
        </div>
      ) : !actif || onglets.length === 0 ? (
        <p className="texte-aide mt-6">Aucun document pour cette épreuve.</p>
      ) : (
        <div className="pt-4" data-doc={sectionCopie ? "copie" : actif}>
          {sectionCorrige && <CorrigesPublies ep={ep} demande={mode} corps={corps} vue={vue} />}
          {actif === "sujet" && (
            <>
              <DocumentOuPdf
                corps={corps}
                pdf={ep.has_sujet_pdf ? pdfDe(ep.cle_sujet_pdf, "Ouvrir le PDF du sujet") : null}
                latex={sourceLatexSujet(ep)}
                baseHref={href("sujet")}
                vue={vue}
              />
              {sujetAudio && ep.sujet_provenance && <p>{ep.sujet_provenance}</p>}
              {ep.sujet_url && (
                <LienDocument
                  href={ep.sujet_url}
                  label={sujetAudio ? "Écouter le sujet audio (MP3)" : ep.sujet_provenance ?? `Ouvrir le sujet (${hoteDocument(ep.sujet_url)})`}
                />
              )}
            </>
          )}
          {actif === "rapport" && (
            <>
              <DocumentOuPdf
                corps={corps}
                pdf={ep.has_rapport_pdf ? pdfDe(ep.cle_rapport_pdf, "Ouvrir le PDF du rapport") : null}
                baseHref={href("rapport")}
                vue={vue}
              />
              {ep.rapport_url && (
                <LienDocument
                  href={ep.rapport_url}
                  label={`Ouvrir le rapport du jury (${hoteDocument(ep.rapport_url)})`}
                />
              )}
            </>
          )}
          {ep.documents_complementaires?.filter((piece) => piece.onglet === actif).map((piece) => (
            <LienDocument key={piece.url} href={piece.url} label={piece.libelle} />
          ))}
          {sectionCopie && <ListeVariantes ep={ep} demandee={corrige} corps={corps} vue={vue} />}
        </div>
      )}
    </div>
  );
}

/**
 * Onglet Corrigé à deux modes : bascule segmentée Brut | Guidé
 * (`?doc=corrige&mode=brut|guide`, `brut` par défaut). Un mode absent
 * reste affiché, désactivé, et la page montre l'autre.
 */
function CorrigesPublies({
  ep,
  demande,
  corps,
  vue,
}: {
  ep: EpreuveDetail;
  demande: string | undefined;
  corps: string | null;
  vue: VueDocument;
}) {
  const dispo = corrigesPublies(ep.copies);
  const mode = modeCorrige(demande, dispo);
  if (!mode) return null;
  // PDF et source LaTeX du mode affiché (compilés depuis corriges-concours), s'ils existent.
  const exports = exportsCorrige(ep.slug, mode, ep);
  return (
    <>
      <BasculeMode
        libelle="Type de corrigé"
        mode={mode}
        hrefDe={(m) => hrefModeCorrige(ep.slug, m)}
        usage={USAGE_MODE_CORRIGE[mode]}
        presents={dispo}
      />
      <DocumentOuPdf
        key={mode}
        corps={corps}
        pdf={exports.pdf}
        latex={exports.latex}
        baseHref={hrefModeCorrige(ep.slug, mode)}
        vue={vue}
        sommaire
        guide={mode === "guide"}
        entete={{ historique: ep.historique_corrige }}
      />
    </>
  );
}

/** Anciennes copies : leurs variantes enregistrées, un sélecteur s'il y en a plusieurs. */
function ListeVariantes({
  ep,
  demandee,
  corps,
  vue,
}: {
  ep: EpreuveDetail;
  demandee: string | undefined;
  corps: string | null;
  vue: VueDocument;
}) {
  const variantes = ep.copies_commentees;
  const ouverte = corrigeOuvert(variantes, demandee);
  const choisie = variantes.find((item) => item.variante === ouverte);
  if (!choisie) return <p className="texte-aide mt-6">Aucun document pour cette épreuve.</p>;
  const copies = copiesOrigine(ep.copies);
  const masques = copies.flatMap((copie) => [copie.provider, copie.model]);
  const choix = variantes.map((item, index) => ({
    cle: item.variante,
    libelle: libelleCorrige(item.variante, index, variantes.length, masques),
    pdf: Boolean(item.cle_pdf),
  }));
  return (
    <>
      <SelecteurCorriges slug={ep.slug} choix={choix} ouvert={ouverte} />
      <DocumentOuPdf
        corps={corps}
        pdf={pdfDe(choisie.cle_pdf)}
        baseHref={hrefCorrige(ep.slug, choisie.variante)}
        vue={vue}
        sommaire
        entete={{}}
      />
    </>
  );
}
