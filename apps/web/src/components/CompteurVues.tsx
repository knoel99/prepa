"use client";

import { useEffect, useState } from "react";

import { cheminBalise, formaterVues, lireCompte } from "@/lib/vues";

/** Même fenêtre que Django : au-delà, une nouvelle balise peut compter. */
const FENETRE_MS = 30 * 60 * 1000;

// État du module : survit aux changements d'onglet (navigation client) et au
// double effet de React en développement, qui sans cela enverrait deux balises
// sans cookie, donc deux visiteurs.
const envoyees = new Map<string, number>();
const comptes = new Map<string, number>();

/**
 * Nombre de vues de la fiche, dans son en-tête (visible de tous les onglets).
 * La page arrive du cache serveur avec un compte possiblement ancien ; la
 * balise, envoyée une fois par fiche depuis le navigateur, renvoie le compte
 * à jour. Rien n'est envoyé pour un navigateur piloté (`navigator.webdriver`).
 */
export function CompteurVues({ slug, initial }: { slug: string; initial: number | undefined }) {
  const [nombre, setNombre] = useState<number>(() => comptes.get(slug) ?? initial ?? 0);

  useEffect(() => {
    const maintenant = Date.now();
    const derniere = envoyees.get(slug);
    if (derniere !== undefined && maintenant - derniere < FENETRE_MS) return;
    if (typeof navigator !== "undefined" && navigator.webdriver) return;
    envoyees.set(slug, maintenant);
    fetch(cheminBalise(slug), {
      method: "POST",
      credentials: "same-origin",
      keepalive: true,
      cache: "no-store",
    })
      .then((reponse) => (reponse.ok ? reponse.json() : null))
      .then((corps: unknown) => {
        const compte = lireCompte(corps);
        if (compte === null) return;
        comptes.set(slug, compte);
        // Pas de garde « monté » : sous le double effet de développement, la
        // première promesse est la seule à porter la réponse.
        setNombre(compte);
      })
      .catch(() => undefined);
  }, [slug]);

  const texte = formaterVues(nombre);
  return (
    <span className="compteur-vues" data-vues={nombre} hidden={!texte}>
      {texte}
    </span>
  );
}
