import Link from "next/link";
import type { ReactNode } from "react";
import { hrefDocument } from "@/lib/api";
import { hrefPdfAnnale, type IdentiteEpreuve } from "@/lib/clePdf";
import { hoteDocument, type LienPdf } from "@/lib/affichageFiche";
import { badgeVariante, hrefSignalerErreur, texteBadgeIa } from "@/lib/badgeCorrige";
import { corrigeOuvert, hrefCorrige, libelleCorrige, modeAffichageCopies } from "@/lib/copiesAffichage";
import {
  LIBELLES_MODE,
  MODES_CORRIGE,
  USAGE_MODE_CORRIGE,
  aDesCorrigesPublies,
  copiesOrigine,
  corrigesPublies,
  exportsCorrige,
  hrefModeCorrige,
  modeCorrige,
} from "@/lib/corriges";
import { hrefDiscussions } from "@/lib/discussions";
import { hrefPrompt } from "@/lib/promptPublic";
import {
  ongletDisponible,
  sourceLatexSujet,
  type Onglet,
  type StockDocuments,
} from "@/lib/onglets";
import type { SessionPublique } from "@/lib/session";
import type { CopieCommentee, CopieDetail } from "@/lib/types";
import { DemandeAide } from "./DemandeAide";
import { PanneauValidation } from "./ValidationCorrige";
import { DocumentOuPdf, type EnteteCorrige, type VueDocument } from "./DocumentPanneau";
import { OngletsClavier } from "./OngletsClavier";

export type { Onglet } from "@/lib/onglets";
export { ongletActif, ongletDisponible } from "@/lib/onglets";

function LienDocument({ href, label }: { href: string; label: string }) {
  return (
    <p className="mt-4 mb-0 text-[13px]">
      <a href={href} target="_blank" rel="noopener noreferrer" className="lien">
        {label}
      </a>
    </p>
  );
}

function enteteCorrige(slug: string, badge: string | null): EnteteCorrige {
  return { badge, signalement: hrefSignalerErreur(slug) };
}

type ChoixCorrige = { cle: string; libelle: string; pdf: boolean };

/**
 * Sélecteur des corrigés d'une épreuve : un lien par fichier
 * (`?doc=copie&corrige=<stem>`), le corrigé ouvert est marqué.
 * Jamais affiché pour un seul fichier.
 */
function SelecteurCorriges({
  slug,
  choix,
  ouvert,
}: {
  slug: string;
  choix: ChoixCorrige[];
  ouvert: string | null;
}) {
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

function pdfDe(cle: string | null | undefined): LienPdf | null {
  if (!cle) return null;
  return { href: hrefDocument(cle), label: "Ouvrir le PDF" };
}

export function EpreuveTabs({
  slug,
  identite,
  sujetUrl,
  rapportUrl,
  cleSujetPdf,
  cleRapportPdf,
  copies,
  copiesCommentees = [],
  stock,
  texteStocke,
  actif,
  vue,
  corrige,
  mode,
  nbFils = null,
  discussions = null,
  prompt = null,
  session = null,
  aideActive = false,
}: {
  slug: string;
  identite: IdentiteEpreuve;
  sujetUrl?: string | null;
  rapportUrl?: string | null;
  cleSujetPdf?: string | null;
  cleRapportPdf?: string | null;
  copies: CopieDetail[];
  copiesCommentees?: CopieCommentee[];
  stock: StockDocuments;
  texteStocke: string | null;
  actif: Onglet | null;
  vue: VueDocument;
  /** Stem demandé (`?corrige=`). */
  corrige?: string;
  /** Mode du corrigé publié demandé (`?mode=brut|guide`). */
  mode?: string;
  /** Nombre de fils de l'épreuve, affiché dans l'onglet. Null : inconnu (API muette). */
  nbFils?: number | null;
  /** Panneau Discussions quand `?doc=discussions` est demandé, sinon null. */
  discussions?: ReactNode;
  /** Panneau Prompt quand `?doc=prompt` est demandé, sinon null. */
  prompt?: ReactNode;
  /** Session publique : le bouton de validation ne s'affiche que pour le rôle vérifié. */
  session?: SessionPublique | null;
  /** Aide armée (clé OpenRouter présente). Sinon le formulaire reste éteint. */
  aideActive?: boolean;
}) {
  // Discussions et Prompt sont des panneaux à part : l'un ou l'autre, jamais les deux.
  const discussionsOuvertes = discussions !== null && discussions !== undefined;
  const promptOuvert = !discussionsOuvertes && prompt !== null && prompt !== undefined;
  const panneauAPart = discussionsOuvertes || promptOuvert;
  const dispo = ongletDisponible(sujetUrl, rapportUrl, copies, stock, copiesCommentees);
  const modeCopies = modeAffichageCopies(copiesCommentees.length);
  // Corrigés brut / guidé publiés : un seul onglet « Corrigé IA » à deux modes
  // (l'ancienne copie d'origine faisait doublon). Sinon, l'affichage historique,
  // sous le même libellé.
  const publies = aDesCorrigesPublies(copies);
  const origine = publies ? copiesOrigine(copies) : copies;
  const voirCopie = dispo.copie || dispo.corrige;
  const onglets: [Onglet, string, boolean, string][] = (
    publies
      ? [
          ["sujet", "Sujet", dispo.sujet, `/epreuves/${slug}?doc=sujet`],
          ["rapport", "Rapport", dispo.rapport, `/epreuves/${slug}?doc=rapport`],
          ["corrige", "Corrigé IA", dispo.corrige, `/epreuves/${slug}?doc=corrige`],
        ]
      : [
          ["sujet", "Sujet", dispo.sujet, `/epreuves/${slug}?doc=sujet`],
          ["rapport", "Rapport", dispo.rapport, `/epreuves/${slug}?doc=rapport`],
          [
            "copie",
            "Corrigé IA",
            voirCopie,
            dispo.copie ? `/epreuves/${slug}?doc=copie` : `/epreuves/${slug}?doc=corrige`,
          ],
        ]
  ).filter(([, , present]) => present) as [Onglet, string, boolean, string][];
  const libelleDiscussions = nbFils ? `Discussions ${nbFils}` : "Discussions";

  const sectionCorrige = !panneauAPart && publies && actif === "corrige";
  const sectionCopie =
    !panneauAPart && (actif === "copie" || (!publies && actif === "corrige"));
  const ongletChoisi = (id: Onglet) => (id === "copie" ? sectionCopie : actif === id);
  const aucunChoisi = !panneauAPart && !onglets.some(([id]) => ongletChoisi(id));
  const href = (id: Onglet) => `/epreuves/${slug}?doc=${id}`;
  const connecte = session !== null;
  const aUnCorrige = origine.some((copie) => copie.avec_rapport_jury && copie.contenu.trim());
  const pdfStock: LienPdf | null = stock.copiePdf
    ? { href: hrefDocument(`copies/${slug}.pdf`), label: "Ouvrir le PDF de la copie" }
    : null;

  return (
    <div className="mt-5">
      <OngletsClavier>
        {onglets.map(([id, label, , lien], index) => {
          const choisi = !panneauAPart && ongletChoisi(id);
          // Sans onglet choisi, le premier reste atteignable au clavier.
          const atteignable = choisi || (index === 0 && aucunChoisi);
          return (
            <Link
              key={id}
              href={lien}
              role="tab"
              aria-selected={choisi}
              tabIndex={atteignable ? 0 : -1}
              className="selecteur__option"
            >
              {label}
            </Link>
          );
        })}
        {dispo.sujet ? (
          <Link
            href={hrefPrompt(slug)}
            role="tab"
            aria-selected={promptOuvert}
            tabIndex={promptOuvert ? 0 : -1}
            className="selecteur__option"
          >
            Prompt
          </Link>
        ) : null}
        <Link
          href={hrefDiscussions(slug)}
          role="tab"
          aria-selected={discussionsOuvertes}
          tabIndex={discussionsOuvertes ? 0 : -1}
          className="selecteur__option"
        >
          {libelleDiscussions}
        </Link>
      </OngletsClavier>

      {discussionsOuvertes ? (
        <div role="tabpanel" className="pt-4" data-doc="discussions">
          {discussions}
        </div>
      ) : promptOuvert ? (
        <div role="tabpanel" className="pt-4" data-doc="prompt">
          {prompt}
        </div>
      ) : !actif || onglets.length === 0 ? (
        <p className="texte-aide mt-6">Aucun document pour cette épreuve.</p>
      ) : (
      <div role="tabpanel" className="pt-4" data-doc={sectionCopie ? "copie" : actif}>
        {sectionCorrige && (
          <>
            <CorrigesPublies
              slug={slug}
              copies={copies}
              demande={mode}
              vue={vue}
              connecte={connecte}
              stock={stock}
            />
            <DemandeAide slug={slug} cible="corrige" active={aideActive} connecte={connecte} />
          </>
        )}
        {actif === "sujet" && (
          <>
            <DocumentOuPdf
              corps={texteStocke}
              pdf={
                stock.sujetPdf
                  ? {
                      href: hrefPdfAnnale(cleSujetPdf, identite, "sujet"),
                      label: "Ouvrir le PDF du sujet",
                    }
                  : null
              }
              latex={sourceLatexSujet(slug, stock)}
              baseHref={href("sujet")}
              vue={vue}
            />
            {texteStocke ? (
              <DemandeAide slug={slug} cible="question" active={aideActive} connecte={connecte} />
            ) : null}
            {sujetUrl && (
              <LienDocument href={sujetUrl} label={`Ouvrir le sujet (${hoteDocument(sujetUrl)})`} />
            )}
          </>
        )}
        {actif === "rapport" && (
          <>
            <DocumentOuPdf
              corps={texteStocke}
              pdf={
                stock.rapportPdf
                  ? {
                      href: hrefPdfAnnale(cleRapportPdf, identite, "rapport"),
                      label: "Ouvrir le PDF du rapport",
                    }
                  : null
              }
              baseHref={href("rapport")}
              vue={vue}
            />
            {rapportUrl && (
              <LienDocument
                href={rapportUrl}
                label={`Ouvrir le rapport du jury (${hoteDocument(rapportUrl)})`}
              />
            )}
          </>
        )}
        {sectionCopie && (
          <PanneauValidation
            slug={slug}
            copies={origine.map(({ id, avec_rapport_jury, validation }) => ({
              id,
              avec_rapport_jury,
              validation,
            }))}
            role={session?.role ?? null}
          />
        )}
        {sectionCopie && modeCopies === "direct" && (
          <VarianteDirecte
            slug={slug}
            variante={copiesCommentees[0]}
            copies={origine}
            baseHref={href("copie")}
            vue={vue}
            connecte={session !== null}
          />
        )}
        {sectionCopie && modeCopies === "liste" && (
          <ListeVariantes
            slug={slug}
            copies={origine}
            copiesCommentees={copiesCommentees}
            demandee={corrige}
            vue={vue}
            connecte={session !== null}
          />
        )}
        {sectionCopie && modeCopies === "aucune" && (
          <CopiesSansCle
            slug={slug}
            copies={origine}
            texteStocke={texteStocke}
            pdf={pdfStock}
            demandee={corrige}
            baseHref={href(actif === "corrige" ? "corrige" : "copie")}
            vue={vue}
            connecte={session !== null}
          />
        )}
        {sectionCopie && aUnCorrige ? (
          <DemandeAide slug={slug} cible="corrige" active={aideActive} connecte={connecte} />
        ) : null}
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
  slug,
  copies,
  demande,
  vue,
  connecte,
  stock,
}: {
  slug: string;
  copies: CopieDetail[];
  demande: string | undefined;
  vue: VueDocument;
  connecte: boolean;
  stock: StockDocuments;
}) {
  const dispo = corrigesPublies(copies);
  const mode = modeCorrige(demande, dispo);
  if (!mode) return null;
  const choisi = dispo[mode]!;
  // PDF et source LaTeX du mode affiché (`bellecopie exporter-corriges`), s'ils existent.
  const exports = exportsCorrige(slug, mode, stock);
  return (
    <>
      <div className="bascule-corrige">
        <div className="selecteur" role="group" aria-label="Type de corrigé">
          {MODES_CORRIGE.map((m) =>
            dispo[m] ? (
              <Link
                key={m}
                href={hrefModeCorrige(slug, m)}
                aria-current={m === mode ? "page" : undefined}
                className="selecteur__option"
              >
                {LIBELLES_MODE[m]}
              </Link>
            ) : (
              <span
                key={m}
                aria-disabled="true"
                className="selecteur__option selecteur__option--absent"
                title="Pas encore publié pour cette épreuve"
              >
                {LIBELLES_MODE[m]}
              </span>
            ),
          )}
        </div>
        <p className="bascule-corrige__usage">{USAGE_MODE_CORRIGE[mode]}</p>
      </div>
      <DocumentOuPdf
        key={mode}
        corps={choisi.contenu}
        pdf={exports.pdf}
        latex={exports.latex}
        baseHref={hrefModeCorrige(slug, mode)}
        vue={vue}
        slug={slug}
        connecte={connecte}
        guide={mode === "guide"}
        entete={enteteCorrige(slug, texteBadgeIa(choisi))}
      />
    </>
  );
}

function VarianteDirecte({
  slug,
  variante,
  copies,
  baseHref,
  vue,
  connecte,
}: {
  slug: string;
  variante: CopieCommentee | undefined;
  copies: CopieDetail[];
  baseHref: string;
  vue: VueDocument;
  connecte: boolean;
}) {
  if (!variante) return null;
  const corps = variante.markdown?.trim() ? variante.markdown : null;
  const pdf = pdfDe(variante.cle_pdf);
  return (
    <DocumentOuPdf
      corps={corps}
      pdf={pdf}
      baseHref={baseHref}
      vue={vue}
      slug={slug}
      connecte={connecte}
      entete={enteteCorrige(slug, badgeVariante(variante.variante, copies))}
    />
  );
}

function ListeVariantes({
  slug,
  copies,
  copiesCommentees,
  demandee,
  vue,
  connecte,
}: {
  slug: string;
  copies: CopieDetail[];
  copiesCommentees: CopieCommentee[];
  demandee: string | undefined;
  vue: VueDocument;
  connecte: boolean;
}) {
  const ouverte = corrigeOuvert(copiesCommentees, demandee);
  const choisie = copiesCommentees.find((item) => item.variante === ouverte) ?? null;
  const corps = choisie?.markdown?.trim() ? choisie.markdown : null;
  const masques = copies.flatMap((copie) => [copie.provider, copie.model]);
  const choix = copiesCommentees.map((item, index) => ({
    cle: item.variante,
    libelle: libelleCorrige(item.variante, index, copiesCommentees.length, masques),
    pdf: Boolean(item.cle_pdf),
  }));
  return (
    <>
      <SelecteurCorriges slug={slug} choix={choix} ouvert={ouverte} />
      {choisie && (
        <DocumentOuPdf
          corps={corps}
          pdf={pdfDe(choisie.cle_pdf)}
          baseHref={hrefCorrige(slug, choisie.variante)}
          vue={vue}
          slug={slug}
          connecte={connecte}
          entete={enteteCorrige(slug, badgeVariante(choisie.variante, copies))}
        />
      )}
    </>
  );
}

function CopiesSansCle({
  slug,
  copies,
  texteStocke,
  pdf,
  demandee,
  baseHref,
  vue,
  connecte,
}: {
  slug: string;
  copies: CopieDetail[];
  texteStocke: string | null;
  pdf: LienPdf | null;
  demandee: string | undefined;
  baseHref: string;
  vue: VueDocument;
  connecte: boolean;
}) {
  const avecTexte = copies.filter((copie) => copie.contenu.trim());
  if (avecTexte.length > 1) {
    const cles = avecTexte.map((copie) => ({ variante: String(copie.id) }));
    const ouverte = corrigeOuvert(cles, demandee);
    const choisie = avecTexte.find((copie) => String(copie.id) === ouverte) ?? null;
    const choix = avecTexte.map((copie, index) => ({
      cle: String(copie.id),
      libelle: libelleCorrige("", index, avecTexte.length),
      pdf: false,
    }));
    return (
      <>
        <SelecteurCorriges slug={slug} choix={choix} ouvert={ouverte} />
        {choisie && (
          <DocumentOuPdf
            corps={choisie.contenu}
            pdf={pdf}
            baseHref={hrefCorrige(slug, String(choisie.id))}
            vue={vue}
            slug={slug}
            connecte={connecte}
            entete={enteteCorrige(slug, texteBadgeIa(choisie))}
          />
        )}
      </>
    );
  }

  const corps = avecTexte[0]?.contenu ?? texteStocke;
  if (!corps && !pdf) return null;
  return (
    <DocumentOuPdf
      corps={corps}
      pdf={pdf}
      baseHref={baseHref}
      vue={vue}
      slug={slug}
      connecte={connecte}
      entete={enteteCorrige(slug, avecTexte[0] ? texteBadgeIa(avecTexte[0]) : null)}
    />
  );
}
