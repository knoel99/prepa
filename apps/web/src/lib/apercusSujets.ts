const attributionEduscol = {
  organisme: "Ministère de l’Éducation nationale · éduscol",
  libelleLicence: "Licence ouverte Etalab 2.0",
  urlLicence: "https://eduscol.education.gouv.fr/4656/mentions-legales",
};

const attributions = {
  "Mines-Ponts": {
    organisme: "GIP Concours commun Mines-Ponts",
    libelleLicence: "CC BY-NC-ND 4.0",
    urlLicence: "https://creativecommons.org/licenses/by-nc-nd/4.0/",
  },
  INSP: {
    organisme: "Institut national du service public",
    libelleLicence: "Licence ouverte Etalab 2.0",
    urlLicence: "https://www.insp.gouv.fr/mentions-legales",
  },
  ENM: {
    organisme: "École nationale de la magistrature",
    libelleLicence: "Licence ouverte Etalab 2.0",
    urlLicence: "https://www.enm.justice.fr/mentions-legales",
  },
  DNB: attributionEduscol,
  "Bac général": attributionEduscol,
  "Bac technologique": attributionEduscol,
  "Concours général": attributionEduscol,
  Douanes: {
    organisme: "Ministère de l’Économie et des Finances · Douanes",
    libelleLicence: "Licence ouverte Etalab 2.0",
    urlLicence: "https://www.economie.gouv.fr/mentions-legales",
  },
  DGFiP: {
    organisme: "Direction générale des finances publiques",
    libelleLicence: "Licence ouverte Etalab 2.0",
    urlLicence: "https://rejoindrelesfinancespubliques.economie.gouv.fr/mentions-legales",
  },
};

const attributionDevenirEnseignant = {
  organisme: "Ministère de l’Éducation nationale · Devenir enseignant",
  libelleLicence: "Mentions légales de la source",
  urlLicence: "https://www.devenirenseignant.gouv.fr/mentions-legales-1044",
};

const attributionsParEpreuve: Readonly<Record<string, (typeof attributions)[keyof typeof attributions]>> = {
  "agregation_maths_analyse-et-probabilites_2025": attributionDevenirEnseignant,
  "agregation_maths_analyse-et-probabilites_2026": attributionDevenirEnseignant,
  "agregation_maths_mathematiques-generales_2025": attributionDevenirEnseignant,
  "agregation_maths_mathematiques-generales_2026": attributionDevenirEnseignant,
  "capes_maths_epreuve-d-admissibilite-1-bac-3_2026": attributionDevenirEnseignant,
  "capes_maths_epreuve-d-admissibilite-2-bac-3_2026": attributionDevenirEnseignant,
  "capes_maths_epreuve-disciplinaire-appliquee-bac-5_2025": attributionDevenirEnseignant,
  "capes_maths_epreuve-disciplinaire-appliquee-bac-5_2026": attributionDevenirEnseignant,
  "capes_maths_epreuve-disciplinaire-bac-5_2025": attributionDevenirEnseignant,
  "capes_maths_epreuve-disciplinaire-bac-5_2026": attributionDevenirEnseignant,
  "crpe_groupement-1_mathematiques_2026": attributionDevenirEnseignant,
  "x-ens_mp_allemand_2026": {
    organisme: "École polytechnique, ESPCI et ENS",
    libelleLicence: "Mentions légales de la source",
    urlLicence: "https://www.polytechnique.edu/admission-cycle-ingenieur/mentions-legales",
  },
};

const datesSources: Readonly<Record<string, string>> = {
  "x-ens_mp_allemand_2026": "27 janvier 2026",
  "insp_externe_question-contemporaine_2025": "24 mars 2025",
  "insp_externe_economie_2025": "26 mars 2025",
  "insp_externe_droit-public_2025": "27 mars 2025",
  "insp_externe_questions-a-reponses-courtes_2025": "28 mars 2025",
  "insp_externe_cas-pratique_2025": "28 mars 2025",
  "insp_externe_question-contemporaine_2026": "16 mars 2026",
  "insp_externe_economie_2026": "17 mars 2026",
  "insp_externe_droit-public_2026": "18 mars 2026",
  "insp_externe_questions-a-reponses-courtes_2026": "19 mars 2026",
  "insp_externe_cas-pratique_2026": "20 mars 2026",
  "enm_auditeurs_cas-pratique-de-droit-civil-2e-3e-concours_2025": "3 juin 2025",
  "enm_auditeurs_cas-pratique-de-droit-penal-1er-concours_2025": "4 juin 2025",
  "enm_auditeurs_cas-pratique-de-droit-penal-2e-3e-concours_2025": "4 juin 2025",
  "enm_auditeurs_composition-de-droit-civil-1er-concours_2025": "12 juin 2025",
  "enm_auditeurs_droit-public-1er-concours_2025": "6 juin 2025",
  "enm_auditeurs_note-de-synthese-1er-2e-3e-concours_2025": "11 février 2026",
  "enm_auditeurs_question-de-societe-1er-2e-concours_2025": "12 juin 2025",
  "enm_auditeurs_qrc-de-droit-civil-3e-concours_2025": "12 juin 2025",
  "enm_auditeurs_qrc-de-droit-penal-3e-concours_2025": "11 juin 2025",
  "dnb_generale_mathematiques-amerique-du-nord_2025": "5 février 2025",
  "dnb_generale_mathematiques-asie_2025": "19 mars 2025",
  "dnb_generale_mathematiques-centres-etrangers-groupe-1_2025": "17 juin 2025",
  "dnb_generale_mathematiques-decembre_2025": "26 septembre 2025",
  "dnb_generale_mathematiques-metropole-antilles-guyane_2025": "19 juin 2025",
  "dnb_generale_mathematiques-polynesie_2025": "16 octobre 2025",
  "dnb_generale_mathematiques-septembre_2025": "5 septembre 2025",
  "dnb_professionnelle_mathematiques-decembre_2025": "26 septembre 2025",
  "dnb_professionnelle_mathematiques-metropole-antilles-guyane_2025": "19 juin 2025",
  "dnb_professionnelle_mathematiques-polynesie_2025": "11 mars 2025",
  "dnb_professionnelle_mathematiques-septembre_2025": "5 septembre 2025",
  "dgfip_controleur-externe_analyse-de-dossier_2026": "19 décembre 2025",
  "dgfip_inspecteur-externe_qrc---mathematiques-statistiques-et-probabilites_2026": "28 octobre 2025",
  "douanes_agent-de-constatation-externe-surveillance_cas-pratique---concours-commun-de-categorie-c_2025": "19 août 2025",
  "douanes_controleur-externe-operations-commerciales_epreuve-2---economie-option-c_2026": "21 janvier 2026",
  "douanes_controleur-externe-surveillance_epreuve-2---economie-option-c_2026": "21 janvier 2026",
  "douanes_inspecteur-externe_epreuve-2---institutions-droit-et-politiques-communautaires-option-b_2026": "2 décembre 2025",
};

export function attributionApercuSujet(concours: string, slug: string) {
  if (Object.hasOwn(attributionsParEpreuve, slug)) return attributionsParEpreuve[slug];
  return Object.hasOwn(attributions, concours) ? attributions[concours as keyof typeof attributions] : null;
}

export function dateSourceApercu(slug: string): string | undefined {
  return Object.hasOwn(datesSources, slug) ? datesSources[slug] : undefined;
}
