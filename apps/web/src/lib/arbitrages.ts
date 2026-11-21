/**
 * Points de style en attente d'arbitrage par Kim
 * (docs/design/experiential-rea.md, §14). Chaque valeur garde le
 * comportement d'avant la refonte ; la basculer suffit.
 *
 * La police Geist (T4) ne vit pas ici : token `--font-sans` de `app/globals.css`.
 */

/** A4 / #118 : « compacte » garde les lignes à ~27 px ; « aeree » les passe à ~40 px. */
export const DENSITE_CATALOGUE: "compacte" | "aeree" = "compacte";

/** A1 : titre « Annales corrigées » de la page des épreuves visible, ou réservé au lecteur d'écran. */
export const TITRE_ACCUEIL_VISIBLE = true;
