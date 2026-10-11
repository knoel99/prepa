/**
 * Points de style en attente d'arbitrage par Kim
 * (docs/design/experiential-rea.md, §14). Chaque valeur garde le
 * comportement d'avant la refonte ; la basculer suffit.
 *
 * Deux points ne vivent pas ici :
 * - police Geist (T4) : token `--font-sans` de `app/globals.css` ;
 * - retours à la ligne de la prose (CO5) : découpage « une ligne
 *   Markdown = un bloc » de `lib/blocsCopie.ts` (#147), non modifié.
 */

/** A4 / #118 : « compacte » garde les lignes à ~27 px ; « aeree » les passe à ~40 px. */
export const DENSITE_CATALOGUE: "compacte" | "aeree" = "compacte";

/** A1 : titre « Catalogue » de la page des épreuves visible, ou réservé au lecteur d'écran. */
export const TITRE_ACCUEIL_VISIBLE = true;

/** CP5 : la mention d'information RGPD précède le formulaire d'inscription. */
export const MENTION_RGPD_AVANT_FORMULAIRE = true;
