import { ImageResponse } from "next/og";

import { detailEpreuve } from "@/lib/api";
import { libelleBanque } from "@/lib/banques";
import { libelleFiliere } from "@/lib/filieres";
import { libelleMatiere } from "@/lib/libelleMatiere";
import { MARQUE } from "@/lib/marque";

export const alt = `Fiche d'épreuve — ${MARQUE}`;
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";
export const revalidate = 86_400;

function tailleTitre(matiere: string): number {
  if (matiere.length > 42) return 48;
  if (matiere.length > 26) return 60;
  return 76;
}

function Pastille({ children }: { children: string }) {
  return (
    <div
      style={{
        display: "flex",
        alignItems: "center",
        marginRight: 12,
        padding: "10px 18px",
        borderRadius: 999,
        background: "#f5f5f5",
        color: "#6b6b6b",
        fontSize: 26,
        lineHeight: 1.2,
      }}
    >
      {children}
    </div>
  );
}

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  // Mêmes libellés que la fiche ; fiche introuvable ou API muette : vignette générique.
  const ep = await detailEpreuve(slug).catch(() => null);
  const matiere = ep ? libelleMatiere(ep.matiere) : "Épreuve";
  const pastilles = ep ? [libelleBanque(ep.concours), libelleFiliere(ep.filiere), String(ep.annee)] : [];

  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          flexDirection: "column",
          justifyContent: "space-between",
          background: "#fafafa",
          color: "#0a0a0a",
          padding: "56px 64px",
          fontFamily: "geist",
        }}
      >
        <div style={{ display: "flex", alignItems: "center" }}>
          <div
            style={{
              width: 36,
              height: 36,
              marginRight: 14,
              borderRadius: 8,
              background: "#168a49",
            }}
          />
          <div style={{ fontSize: 28, letterSpacing: "-0.025em" }}>{MARQUE}</div>
        </div>
        <div style={{ display: "flex", flexDirection: "column" }}>
          <div
            style={{
              fontSize: tailleTitre(matiere),
              letterSpacing: "-0.025em",
              lineHeight: 1.15,
              marginBottom: 28,
            }}
          >
            {matiere}
          </div>
          <div style={{ display: "flex" }}>
            {pastilles.map((texte) => (
              <Pastille key={texte}>{texte}</Pastille>
            ))}
          </div>
        </div>
        <div style={{ fontSize: 24, color: "#6b6b6b" }}>
          Énoncé, rapport de jury et documents du catalogue.
        </div>
      </div>
    ),
    { ...size },
  );
}
