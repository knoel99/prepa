"use client";

import ReactMarkdown from "react-markdown";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";

const REPONSE = String.raw`Pour tout $n \geq 1$, on a $0 \leq u_n \leq \dfrac{1}{n^2}$. Or la série de Riemann $\sum 1/n^2$ converge $(\alpha = 2 > 1)$, donc par comparaison la série $\sum u_n$ converge, et

$$\sum_{n=1}^{\infty} \frac{1}{n^{2}} = \frac{\pi^{2}}{6}.$$`;

/**
 * Signature de la home : une copie corrigée, montrée littéralement.
 * Papier Seyès, marge dorée, question numérotée, réponse en LaTeX,
 * cachet et annotation du jury.
 */
export function HeroCopie() {
  return (
    <figure className="paper seyes relative overflow-hidden rounded-lg">
      <div className="marge px-5 py-6 sm:px-7 sm:py-8">
        <div className="flex items-center justify-between gap-3">
          <span className="eyebrow">Maths A · X-ENS · 2021</span>
          <span className="stamp" aria-label="Corrigé calé sur le rapport de jury">
            ✓ Vu — jury
          </span>
        </div>

        <p className="mono mt-5 text-sm text-ink-2">
          <span className="text-marge">4.</span> Montrer que la série de terme
          général <span className="italic">u_n</span> converge.
        </p>

        <div className="copie-prose mt-3 text-[0.95rem] leading-relaxed text-ink">
          <ReactMarkdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>
            {REPONSE}
          </ReactMarkdown>
        </div>

        <div className="mt-5 rounded border-l-2 border-marge bg-marge-wash/60 px-3 py-2">
          <p className="mono text-[0.72rem] leading-relaxed text-marge">
            ↳ Le jury attend la justification explicite de la domination —
            écrire « majoré » sans la borne ne suffit pas.
          </p>
        </div>
      </div>
    </figure>
  );
}
