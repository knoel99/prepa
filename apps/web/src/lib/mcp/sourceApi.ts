import { detailEpreuve, lireTexte, listerEpreuves } from "../api";
import type { SourceCatalogue } from "./serveur.ts";

/** Lecture du catalogue par les appels serveur existants (secret front posé par `lib/api`). */
export const sourceApi: SourceCatalogue = {
  lister: (params) => listerEpreuves(params),
  detail: (slug) => detailEpreuve(slug),
  texte: (slug, adresse) => lireTexte(slug, adresse),
};
