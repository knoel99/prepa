import Link from "next/link";

import { ApiException, detailFil, listerFils, listerMessages } from "@/lib/api";
import {
  dateCourte,
  hrefAncreCopie,
  hrefBlocCopie,
  hrefDiscussions,
  libelleAuteur,
  libelleNbFils,
  libelleNbMessages,
} from "@/lib/discussions";
import { blocsDuFil, libelleBlocs } from "@/lib/questionBlocs";
import { estModerateur } from "@/lib/moderation";
import type { SessionPublique } from "@/lib/session";
import type { DiscussionFil, DiscussionMessage } from "@/lib/types";

import {
  FormulaireNouveauFil,
  FormulaireReponse,
  SignalerMessage,
  SupprimerFil,
  SupprimerMessage,
} from "./FormulairesDiscussion";

const LIEN = "underline decoration-[#e0e0e0] underline-offset-2 hover:decoration-[#0a0a0a]";
const DISCRET = "text-[12px] text-[#737373]";

function Indisponible() {
  return <p className={`mt-4 ${DISCRET}`}>Les discussions n&apos;ont pas répondu. Rechargez la page.</p>;
}

function LienBlocs({ slug, blocs }: { slug: string; blocs: string[] }) {
  if (blocs.length === 0) return null;
  const premier = blocs[0];
  if (!premier) return null;
  return (
    <Link href={hrefBlocCopie(slug, premier)} className={LIEN}>
      {libelleBlocs(blocs)}
    </Link>
  );
}

function InviteConnexion({ action }: { action: string }) {
  return (
    <p className={`mt-4 ${DISCRET}`}>
      <Link href="/compte/connexion" className={LIEN}>
        Connectez-vous
      </Link>{" "}
      ou{" "}
      <Link href="/compte/inscription" className={LIEN}>
        créez un compte
      </Link>{" "}
      pour {action}. La lecture reste ouverte à tous.
    </p>
  );
}

/**
 * Onglet Discussions d'une fiche, sur le modèle Discord : la liste des fils de
 * l'épreuve, puis `?doc=discussions&thread=<id>` pour lire un fil et y répondre.
 * Lecture publique ; écriture avec un compte (Server Actions, jeton côté serveur).
 */
export async function Discussions({
  slug,
  fil,
  ancreQuestion = null,
  session,
}: {
  slug: string;
  fil: number | null;
  /** Titre de la copie visé par `?ancre_question=`. */
  ancreQuestion?: string | null;
  session: SessionPublique | null;
}) {
  if (fil !== null) return <FilOuvert slug={slug} id={fil} session={session} />;
  return <ListeFils slug={slug} session={session} ancreQuestion={ancreQuestion} />;
}

async function ListeFils({
  slug,
  session,
  ancreQuestion,
}: {
  slug: string;
  session: SessionPublique | null;
  ancreQuestion: string | null;
}) {
  let fils: DiscussionFil[];
  let total: number;
  try {
    const page = await listerFils(slug, ancreQuestion);
    fils = page.results;
    total = page.count;
  } catch {
    return <Indisponible />;
  }
  const surTitre = ancreQuestion
    ? total === 0
      ? "Aucun fil sur ce titre."
      : `${libelleNbFils(total)} sur ce titre, le plus actif d'abord.`
    : total === 0
      ? "Aucun fil pour cette épreuve. Posez la première question."
      : `${libelleNbFils(total)}, le plus actif d'abord.`;
  return (
    <section className="mt-3" aria-label="Fils de discussion">
      {ancreQuestion && (
        <p className={DISCRET}>
          Titre{" "}
          <Link href={hrefAncreCopie(slug, ancreQuestion)} className={LIEN}>
            {ancreQuestion}
          </Link>
          .{" "}
          <Link href={hrefDiscussions(slug)} className={LIEN}>
            Tous les fils
          </Link>
        </p>
      )}
      <p className={DISCRET}>{surTitre}</p>
      {fils.length > 0 && (
        <ul className="mt-2 divide-y divide-[#ededed] overflow-hidden rounded-lg border border-[#ededed] bg-white">
          {fils.map((f) => (
            <li key={f.id}>
              <Link
                href={hrefDiscussions(slug, f.id)}
                className="flex items-baseline justify-between gap-3 px-3 py-2 hover:bg-[#efefef]"
              >
                <span className="min-w-0">
                  <span className="block truncate font-medium text-[#0a0a0a]"># {f.titre}</span>
                  {f.ancre_question ? (
                    <span className="block truncate font-mono text-[11px] text-[#8a8a8a]">
                      {f.ancre_question}
                    </span>
                  ) : null}
                  {blocsDuFil(f.blocs).length > 0 ? (
                    <span className="block truncate text-[11px] text-[#8a8a8a]">
                      {libelleBlocs(blocsDuFil(f.blocs))}
                    </span>
                  ) : null}
                </span>
                <span className="shrink-0 font-mono text-[11px] text-[#8a8a8a] tabular-nums">
                  {libelleNbMessages(f.nb_messages)} · {dateCourte(f.dernier_message_a)}
                </span>
              </Link>
            </li>
          ))}
        </ul>
      )}
      {total > fils.length && (
        <p className={`mt-2 ${DISCRET}`}>Seuls les {fils.length} fils les plus actifs sont listés.</p>
      )}
      <h2 className="mt-6 text-[13px] font-medium">Nouveau fil</h2>
      {session ? (
        <FormulaireNouveauFil slug={slug} ancreQuestion={ancreQuestion} />
      ) : (
        <InviteConnexion action="ouvrir un fil" />
      )}
    </section>
  );
}

async function FilOuvert({
  slug,
  id,
  session,
}: {
  slug: string;
  id: number;
  session: SessionPublique | null;
}) {
  const retour = (
    <Link href={hrefDiscussions(slug)} className={`${LIEN} text-[12px] text-[#737373]`}>
      ← Tous les fils
    </Link>
  );
  let fil: DiscussionFil;
  let messages: DiscussionMessage[];
  try {
    [fil, messages] = await Promise.all([detailFil(id), listerMessages(id)]);
  } catch (error) {
    if (error instanceof ApiException && error.status === 404) {
      return (
        <section className="mt-3">
          {retour}
          <p className={`mt-4 ${DISCRET}`}>Ce fil n&apos;existe pas ou a été supprimé.</p>
        </section>
      );
    }
    return (
      <section className="mt-3">
        {retour}
        <Indisponible />
      </section>
    );
  }
  if (fil.epreuve_slug !== slug) {
    return (
      <section className="mt-3">
        {retour}
        <p className={`mt-4 ${DISCRET}`}>
          Ce fil appartient à une autre épreuve.{" "}
          <Link href={hrefDiscussions(fil.epreuve_slug, fil.id)} className={LIEN}>
            L&apos;ouvrir
          </Link>
        </p>
      </section>
    );
  }

  const moi = session?.id ?? null;
  const moderateur = session ? await estModerateur() : false;
  const peutSupprimerFil = moderateur || (moi !== null && fil.auteur_id === moi);

  return (
    <section className="mt-3" aria-label={`Fil : ${fil.titre}`}>
      {retour}
      <header className="mt-3 flex items-baseline justify-between gap-3">
        <h2 className="min-w-0 text-[14px] font-medium break-words"># {fil.titre}</h2>
        {peutSupprimerFil && <SupprimerFil slug={slug} fil={fil.id} />}
      </header>
      <p className={DISCRET}>
        Ouvert par {libelleAuteur(fil.auteur_id, moi)} · {dateCourte(fil.cree_a)} ·{" "}
        {libelleNbMessages(fil.nb_messages)}
        {fil.ancre_question ? (
          <>
            {" "}
            ·{" "}
            <Link href={hrefAncreCopie(slug, fil.ancre_question)} className={LIEN}>
              {fil.ancre_question}
            </Link>
          </>
        ) : null}
        {blocsDuFil(fil.blocs).length > 0 ? (
          <>
            {" "}
            · <LienBlocs slug={slug} blocs={blocsDuFil(fil.blocs)} />
          </>
        ) : null}
      </p>
      {messages.length === 0 ? (
        <p className={`mt-4 ${DISCRET}`}>Tous les messages de ce fil ont été supprimés.</p>
      ) : (
        <ol className="mt-3 divide-y divide-[#ededed] overflow-hidden rounded-lg border border-[#ededed] bg-white">
          {messages.map((m) => {
            const auteur = moi !== null && m.auteur_id === moi;
            return (
              <li key={m.id} id={`message-${m.id}`} className="px-3 py-2">
                <div className="flex flex-wrap items-baseline justify-between gap-x-3">
                  <p className="text-[12px]">
                    <span className="font-medium text-[#0a0a0a]">
                      {libelleAuteur(m.auteur_id, moi)}
                    </span>{" "}
                    <span className="font-mono text-[11px] text-[#8a8a8a]">
                      {dateCourte(m.cree_a)}
                    </span>
                  </p>
                  {(auteur || moderateur) && (
                    <span className="flex items-baseline gap-3">
                      <SupprimerMessage slug={slug} fil={fil.id} message={m.id} />
                      {moderateur && <SignalerMessage slug={slug} fil={fil.id} message={m.id} />}
                    </span>
                  )}
                </div>
                <p className="mt-1 text-[13px] break-words whitespace-pre-wrap">{m.corps}</p>
              </li>
            );
          })}
        </ol>
      )}
      {session ? (
        <FormulaireReponse slug={slug} fil={fil.id} />
      ) : (
        <InviteConnexion action="répondre" />
      )}
    </section>
  );
}
