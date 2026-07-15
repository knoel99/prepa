"use client";

import ReactMarkdown from "react-markdown";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";

/** Slug d'ancre partagé avec le sommaire (CopieSelector). */
export function ancre(texte: string): string {
  return texte
    .toLowerCase()
    .replace(/[^\wÀ-ɏ]+/g, "-")
    .replace(/^-|-$/g, "");
}

/** Rendu d'un document sur la feuille : encre plume sur papier, accents sanguine. */
export function CopieViewer({ contenu }: { contenu: string }) {
  return (
    <article className="copie-prose max-w-none text-[1rem] leading-relaxed text-plume">
      <ReactMarkdown
        remarkPlugins={[remarkMath]}
        rehypePlugins={[[rehypeKatex, { errorColor: "#b93a2b" }]]}
        components={{
          h2: ({ children, ...props }) => {
            const id = ancre(String(children));
            return (
              <h2
                id={id}
                className="scroll-mt-24 mt-10 border-t border-plume/10 pt-6 font-display text-xl font-semibold text-plume"
                {...props}
              >
                {children}
              </h2>
            );
          },
          h3: ({ children, ...props }) => (
            <h3 className="mt-5 font-display text-lg font-medium text-plume" {...props}>
              {children}
            </h3>
          ),
          p: ({ ...props }) => <p className="my-3.5 leading-[1.75]" {...props} />,
          ul: ({ ...props }) => <ul className="my-3.5 list-disc pl-6" {...props} />,
          ol: ({ ...props }) => <ol className="my-3.5 list-decimal pl-6" {...props} />,
          strong: ({ ...props }) => <strong className="font-semibold" {...props} />,
          blockquote: ({ ...props }) => (
            <blockquote
              className="my-4 border-l-2 border-sanguine pl-4 italic text-plume/70"
              {...props}
            />
          ),
          hr: () => <hr className="my-8 border-plume/10" />,
        }}
      >
        {contenu}
      </ReactMarkdown>
    </article>
  );
}
