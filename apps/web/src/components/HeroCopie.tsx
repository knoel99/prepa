"use client";

import ReactMarkdown from "react-markdown";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";

// La réponse répond à la question sans réénoncer le sujet (ligne légale :
// le corrigé est notre œuvre, l'énoncé reste chez son éditeur).
const REPONSE = String.raw`Soit $(x_n)$ une suite maximisante. $K$ étant compact, on en extrait une sous-suite convergente vers $x_0 \in K$ ; la continuité de $f$ transporte la limite :

$$\exists\, x_0 \in K, \quad f(x_0) = M = \sup_{x \in K} f(x).$$`;

/**
 * Signature de la home : une copie corrigée, montrée littéralement.
 * Feuilles superposées, réglure Seyès bleue, filet de marge rouge,
 * cachet vert du jury, annotation rouge du correcteur, note tamponnée.
 */
export function HeroCopie() {
  return (
    <div className="relative">
      {/* Feuille du dessous */}
      <div
        className="absolute rounded-[3px] border border-rule bg-panel"
        style={{ inset: "20px -14px -14px 14px", transform: "rotate(1.3deg)" }}
        aria-hidden
      />
      <figure
        className="paper relative overflow-hidden rounded-[3px]"
        style={{ transform: "rotate(-0.5deg)" }}
      >
        <div className="flex items-center justify-between gap-3 border-b border-rule/70 px-5 py-3">
          <span className="mono text-[0.7rem] font-medium tracking-[0.1em] text-ink-2">
            X / X-ENS · MATHS A · 2022
          </span>
          <span className="stamp" aria-label="Corrigé calé sur le rapport de jury">
            ✓ Vu — jury
          </span>
        </div>

        <div className="marge seyes relative px-5 py-6 sm:px-7">
          <p className="font-serif text-[1.02rem] font-bold text-ink">
            Question 1a — l&apos;atteinte de la borne supérieure
          </p>

          <div className="copie-prose mt-2 text-[0.95rem] leading-relaxed text-ink">
            <ReactMarkdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>
              {REPONSE}
            </ReactMarkdown>
          </div>

          <p className="mt-4 max-w-[85%] font-serif text-[0.85rem] italic leading-snug text-marge">
            ↳ Rapport 2022 : l&apos;existence de la borne ne suffit pas — il faut
            montrer qu&apos;elle est <u>atteinte</u>. Ici, c&apos;est fait.
          </p>

          <span className="note-stamp absolute bottom-4 right-4 text-[1.05rem]">
            16,5 / 20
          </span>
        </div>
      </figure>
      <p className="mono mt-4 text-center text-[0.68rem] text-ink-2/80">
        Maths A 2022, question 1a — corrigé relu à l&apos;aune du rapport de jury
      </p>
    </div>
  );
}
