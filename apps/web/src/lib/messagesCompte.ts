export const TEXTES_ERREUR: Record<string, string> = {
  fournisseur:
    "Ce fournisseur est indisponible. L'e-mail et le mot de passe restent utilisables.",
  verification: "La connexion avec ce fournisseur a échoué.",
  rattachement:
    "Un compte existe déjà avec cette adresse. Le rattachement d'un fournisseur à un compte existant n'est pas implémenté.",
  email: "Le fournisseur n'a pas transmis d'e-mail. Aucun compte n'a été créé.",
  etat: "La connexion n'a pas pu être vérifiée. Recommencez.",
  annulation: "La connexion a été annulée.",
};

export function codeDepuisApi(corps: unknown): string {
  if (!corps || typeof corps !== "object" || !("code" in corps)) return "verification";
  const code = (corps as { code?: unknown }).code;
  if (code === "fournisseur_absent") return "fournisseur";
  if (code === "rattachement_non_implemente") return "rattachement";
  if (code === "email_absent") return "email";
  return "verification";
}

export function texteErreur(code: string | undefined): string | null {
  if (!code) return null;
  return TEXTES_ERREUR[code] ?? null;
}
