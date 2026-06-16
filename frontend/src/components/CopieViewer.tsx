"use client";

import ReactMarkdown from "react-markdown";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";
import "katex/dist/katex.min.css";

export function CopieViewer({ contenu }: { contenu: string }) {
  return (
    <article className="copie-prose max-w-none text-stone-800">
      <ReactMarkdown
        remarkPlugins={[remarkMath]}
        rehypePlugins={[rehypeKatex]}
        components={{
          h2: ({ children, ...props }) => {
            const text = String(children);
            const id = text
              .toLowerCase()
              .replace(/[^\w\u00C0-\u024f]+/g, "-")
              .replace(/^-|-$/g, "");
            return (
              <h2 id={id} className="scroll-mt-20 border-t border-stone-100 pt-6 mt-8 font-serif text-xl font-semibold text-stone-900" {...props}>
                {children}
              </h2>
            );
          },
          h3: ({ children, ...props }) => (
            <h3 className="mt-4 font-serif text-lg font-medium text-stone-800" {...props}>
              {children}
            </h3>
          ),
          p: ({ ...props }) => <p className="my-3 leading-relaxed font-serif" {...props} />,
          ul: ({ ...props }) => <ul className="my-3 list-disc pl-6 font-serif" {...props} />,
          ol: ({ ...props }) => <ol className="my-3 list-decimal pl-6 font-serif" {...props} />,
          strong: ({ ...props }) => <strong className="font-semibold text-stone-900" {...props} />,
          hr: () => <hr className="my-8 border-stone-200" />,
        }}
      >
        {contenu}
      </ReactMarkdown>
    </article>
  );
}