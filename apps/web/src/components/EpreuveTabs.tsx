import Link from "next/link";
import type { ReactNode } from "react";
import { hrefDocument } from "@/lib/api";
import { ANCRE_MARKDOWN, type LienPdf } from "@/lib/affichageFiche";
import { corrigeOuvert, hrefCorrige, modeAffichageCopies } from "@/lib/copiesAffichage";
import { hrefDiscussions } from "@/lib/discussions";
import { ongletDisponible, type Onglet, type StockDocuments } from "@/lib/onglets";
import type { SessionPublique } from "@/lib/session";
import type { CopieCommentee, CopieDetail } from "@/lib/types";
import { PanneauValidation } from "./ValidationCorrige";
import { DocumentPanneau, type VueDocument } from "./DocumentPanneau";
import { OptionsAffichage } from "./OptionsAffichage";

export type { Onglet } from "@/lib/onglets";
export { ongletActif, ongletDisponible } from "@/lib/onglets";

function LienDocument({ href, label }: { href: string; label: string }) {
  return (
    <p className="mt-4">
      <a href={href} target="_blank" rel="noopener noreferrer" className="underline">
        {label}
      </a>
    </p>
  );
}

function libellePublic(nom: string, index: number, total: number): string {
  const bas = nom.trim().toLocaleLowerCase("fr");
  if (!nom.trim() || bas.includes("corrig") || bas.includes("copie ia") || bas === "ia") {
    return total === 1 ? "Corrigé" : `Corrigé ${index + 1}`;
  }
  return nom.trim();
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
  nbFils = null,
  discussions = null,
  session = null,
}: {
  slug: string;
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
  /** Nombre de fils de l'épreuve, affiché dans l'onglet. Null : inconnu (API muette). */
  nbFils?: number | null;
  /** Panneau Discussions quand `?doc=discussions` est demandé, sinon null. */
  discussions?: ReactNode;
  /** Session publique : le bouton de validation ne s'affiche que pour le rôle vérifié. */
  session?: SessionPublique | null;
}) {
  const discussionsOuvertes = discussions !== null && discussions !== undefined;
  const dispo = ongletDisponible(sujetUrl, rapportUrl, copies, stock, copiesCommentees);
  const modeCopies = modeAffichageCopies(copiesCommentees.length);
  const voirCopie = dispo.copie || dispo.corrige;
  const onglets = (
    [
      ["sujet", "Sujet", dispo.sujet, `/epreuves/${slug}?doc=sujet`],
      ["rapport", "Rapport", dispo.rapport, `/epreuves/${slug}?doc=rapport`],
      [
        "copie",
        "Corrigés",
        voirCopie,
        dispo.copie ? `/epreuves/${slug}?doc=copie` : `/epreuves/${slug}?doc=corrige`,
      ],
    ] as const
  ).filter(([, , present]) => present);
  const libelleDiscussions = nbFils ? `Discussions ${nbFils}` : "Discussions";

  const sectionCopie = !discussionsOuvertes && (actif === "copie" || actif === "corrige");
  const href = (id: Onglet) => `/epreuves/${slug}?doc=${id}`;
  const pdfStock: LienPdf | null = stock.copiePdf
    ? { href: hrefDocument(`copies/${slug}.pdf`), label: "Ouvrir le PDF de la copie" }
    : null;

  return (
    <div className="mt-4">
      <div role="tablist" aria-label="Documents" className="segments">
        {onglets.map(([id, label, , lien]) => (
          <Link
            key={id}
            href={lien}
            role="tab"
            aria-selected={!discussionsOuvertes && (id === "copie" ? sectionCopie : actif === id)}
            className="segments__btn"
          >
            {label}
          </Link>
        ))}
        <Link
          href={hrefDiscussions(slug)}
          role="tab"
          aria-selected={discussionsOuvertes}
          className="segments__btn"
        >
          {libelleDiscussions}
        </Link>
      </div>

      {discussionsOuvertes ? (
        <div role="tabpanel" className="pt-2" data-doc="discussions">
          {discussions}
        </div>
      ) : !actif || onglets.length === 0 ? (
        <p className="mt-6 text-[13px] text-[#737373]">Aucun document pour cette épreuve.</p>
      ) : (
      <div role="tabpanel" className="pt-2" data-doc={sectionCopie ? "copie" : actif}>
        {actif === "sujet" && (
          <>
            <OptionsAffichage
              corps={texteStocke}
              pdf={
                stock.sujetPdf
                  ? {
                      href: hrefDocument(cleSujetPdf || `annales/${slug}/sujet.pdf`),
                      label: "Ouvrir le PDF du sujet",
                    }
                  : null
              }
            />
            {texteStocke && (
              <div id={ANCRE_MARKDOWN}>
                <DocumentPanneau contenu={texteStocke} baseHref={href("sujet")} vue={vue} />
              </div>
            )}
            {sujetUrl && <LienDocument href={sujetUrl} label="Ouvrir le sujet (banque d'origine)" />}
          </>
        )}
        {actif === "rapport" && (
          <>
            <OptionsAffichage
              corps={texteStocke}
              pdf={
                stock.rapportPdf
                  ? {
                      href: hrefDocument(cleRapportPdf || `annales/${slug}/rapport.pdf`),
                      label: "Ouvrir le PDF du rapport",
                    }
                  : null
              }
            />
            {texteStocke && (
              <div id={ANCRE_MARKDOWN}>
                <DocumentPanneau contenu={texteStocke} baseHref={href("rapport")} vue={vue} />
              </div>
            )}
            {rapportUrl && (
              <LienDocument href={rapportUrl} label="Ouvrir le rapport de jury (banque d'origine)" />
            )}
          </>
        )}
        {sectionCopie && (
          <PanneauValidation slug={slug} copies={copies} role={session?.role ?? null} />
        )}
        {sectionCopie && modeCopies === "direct" && (
          <VarianteDirecte
            slug={slug}
            variante={copiesCommentees[0]}
            baseHref={href("copie")}
            vue={vue}
            connecte={session !== null}
          />
        )}
        {sectionCopie && modeCopies === "liste" && (
          <ListeVariantes
            slug={slug}
            copiesCommentees={copiesCommentees}
            demandee={corrige}
            vue={vue}
            connecte={session !== null}
          />
        )}
        {sectionCopie && modeCopies === "aucune" && (
          <CopiesSansCle
            slug={slug}
            copies={copies}
            texteStocke={texteStocke}
            pdf={pdfStock}
            demandee={corrige}
            baseHref={href(actif === "corrige" ? "corrige" : "copie")}
            vue={vue}
            connecte={session !== null}
          />
        )}
      </div>
      )}
    </div>
  );
}

function VarianteDirecte({
  slug,
  variante,
  baseHref,
  vue,
  connecte,
}: {
  slug: string;
  variante: CopieCommentee | undefined;
  baseHref: string;
  vue: VueDocument;
  connecte: boolean;
}) {
  if (!variante) return null;
  const corps = variante.markdown?.trim() ? variante.markdown : null;
  const pdf = pdfDe(variante.cle_pdf);
  return (
    <>
      <OptionsAffichage corps={corps} pdf={pdf} />
      {corps && (
        <div id={ANCRE_MARKDOWN}>
          <DocumentPanneau contenu={corps} baseHref={baseHref} vue={vue} slug={slug} connecte={connecte} />
        </div>
      )}
    </>
  );
}

function ListeVariantes({
  slug,
  copiesCommentees,
  demandee,
  vue,
  connecte,
}: {
  slug: string;
  copiesCommentees: CopieCommentee[];
  demandee: string | undefined;
  vue: VueDocument;
  connecte: boolean;
}) {
  const ouverte = corrigeOuvert(copiesCommentees, demandee);
  const choisie = copiesCommentees.find((item) => item.variante === ouverte) ?? null;
  const corps = choisie?.markdown?.trim() ? choisie.markdown : null;
  const choix = copiesCommentees.map((item, index) => ({
    cle: item.variante,
    libelle: libellePublic(item.variante, index, copiesCommentees.length),
    pdf: Boolean(item.cle_pdf),
  }));
  return (
    <>
      <SelecteurCorriges slug={slug} choix={choix} ouvert={ouverte} />
      {choisie && (
        <>
          <OptionsAffichage corps={corps} pdf={pdfDe(choisie.cle_pdf)} />
          {corps && (
            <div id={ANCRE_MARKDOWN}>
              <DocumentPanneau
                contenu={corps}
                baseHref={hrefCorrige(slug, choisie.variante)}
                vue={vue}
                slug={slug}
                connecte={connecte}
              />
            </div>
          )}
        </>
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
      libelle: libellePublic(copie.provider, index, avecTexte.length),
      pdf: false,
    }));
    return (
      <>
        <SelecteurCorriges slug={slug} choix={choix} ouvert={ouverte} />
        {choisie && (
          <>
            <OptionsAffichage corps={choisie.contenu} pdf={pdf} />
            <div id={ANCRE_MARKDOWN}>
              <DocumentPanneau
                contenu={choisie.contenu}
                baseHref={hrefCorrige(slug, String(choisie.id))}
                vue={vue}
                slug={slug}
                connecte={connecte}
              />
            </div>
          </>
        )}
      </>
    );
  }

  const corps = avecTexte[0]?.contenu ?? texteStocke;
  if (!corps && !pdf) return null;
  return (
    <>
      <OptionsAffichage corps={corps} pdf={pdf} />
      {corps && (
        <div id={ANCRE_MARKDOWN}>
          <DocumentPanneau contenu={corps} baseHref={baseHref} vue={vue} slug={slug} connecte={connecte} />
        </div>
      )}
    </>
  );
}
