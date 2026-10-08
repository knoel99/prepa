const SIGLES = new Set([
  "mp",
  "mpi",
  "pc",
  "psi",
  "pt",
  "tsi",
  "tpc",
  "bcpst",
  "tb",
  "ecg",
  "ect",
  "lv1",
  "lv2",
  "esh",
  "hggmc",
  "svt",
  "si",
]);

/**
 * Identifiants, parmi les matières publiées, dont le repli mot à mot est faux.
 * Accents perdus par le slug, ou tirets vides (`physique-b---chimie`) que le
 * motif de slug refuse. Tout autre identifiant suit le repli.
 */
const EXCEPTIONS: Readonly<Record<string, string>> = {
  "composition-francaise": "Composition française",
  "culture-generale": "Culture générale",
  francais: "Français",
  "francais-a": "Français A",
  "francais-b": "Français B",
  "francais-philosophie": "Français philosophie",
  "genie-civil": "Génie civil",
  geologie: "Géologie",
  humanites: "Humanités",
  "informatique-et-modelisation": "Informatique et modélisation",
  "maths-2-appliquees": "Maths 2 appliquées",
  "maths-appliquees": "Maths appliquées",
  "methodes-de-calcul-et-raisonnement": "Méthodes de calcul et raisonnement",
  modelisation: "Modélisation",
  "modelisation-de-systemes-physiques-ou-chimiques":
    "Modélisation de systèmes physiques ou chimiques",
  "modelisation-et-ingenierie-numerique": "Modélisation et ingénierie numérique",
  "modelisation-mathematique-et-informatique": "Modélisation mathématique et informatique",
  "physique-b---chimie": "Physique B – Chimie",
  "physique-b---thermodynamique": "Physique B – Thermodynamique",
  redaction: "Rédaction",
  "synthese-de-textes": "Synthèse de textes",
};

/**
 * Libellé lisible d'une matière que l'API renvoie en slug (« chimie-a »,
 * « maths-pc ») : espaces, capitale initiale, lettre d'épreuve et sigle
 * de filière en capitales. Un nom déjà rédigé passe tel quel.
 */
export function libelleMatiere(matiere: string): string {
  const exception = EXCEPTIONS[matiere];
  if (exception) return exception;
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(matiere)) return matiere;
  return matiere
    .split("-")
    .map((mot, i) => {
      if (mot.length === 1 || SIGLES.has(mot)) return mot.toUpperCase();
      return i === 0 ? mot[0].toUpperCase() + mot.slice(1) : mot;
    })
    .join(" ");
}
