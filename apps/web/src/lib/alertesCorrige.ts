import { toText } from "hast-util-to-text";
import type { Element, ElementContent, Root, RootContent, Text } from "hast";
import { SKIP, visit } from "unist-util-visit";

/**
 * Encadrés des corrigés (docs/CORRIGES.md) : alertes de style GitHub
 * `> [!INDICATION]`, `> [!METHODE]`, `> [!PIEGE]`, `> [!JURY]`.
 *
 * Passe rehype, après KaTeX et après les ancres / blocs de `htmlCopie` :
 * les formules sont déjà rendues, on ne fait que déplacer des nœuds.
 *
 * - Toujours : chaque alerte devient un encadré `<aside role="note">` titré
 *   (« Méthode », « Piège », « Attentes du jury », « Indication »).
 *   Le marqueur `[!…]` disparaît du rendu ; la vue Source le garde.
 * - Mode guidé : chaque indication est repliée dans un `<details>`
 *   (« Indication 1 », « Indication 2 »…, numérotées par question, la
 *   numérotation repart à chaque titre `h2` / `h3`, et `h4` dans un guidé
 *   à sujets au choix) et chaque `#### Solution` ou `##### Solution` est
 *   repliée (« Voir la solution ») jusqu'au titre suivant. Choix : le repli
 *   s'arrête aussi avant un encadré Méthode / Piège / Jury, pour que ces
 *   encadrés restent toujours visibles comme le veut la doctrine.
 */

export type TypeAlerte = "indication" | "methode" | "piege" | "jury";

export const TITRES_ALERTE: Record<TypeAlerte, string> = {
  indication: "Indication",
  methode: "Méthode",
  piege: "Piège",
  jury: "Attentes du jury",
};

/** Classe posée sur tout ce qui se replie : le bouton « Tout déplier » la vise. */
export const CLASSE_REPLIABLE = "repliable";

const MARQUEUR = /^\s*\[!(INDICATION|METHODE|PIEGE|JURY)\][ \t]*(?:\r?\n)?/i;
const TITRES = new Set(["h1", "h2", "h3", "h4", "h5", "h6"]);

function el(tagName: string, properties: Element["properties"], children: ElementContent[]): Element {
  return { type: "element", tagName, properties, children };
}

function texte(value: string): Text {
  return { type: "text", value };
}

function classes(noeud: Element): string[] {
  const c = noeud.properties.className;
  return Array.isArray(c) ? c.map(String) : typeof c === "string" ? c.split(" ") : [];
}

function estVide(noeud: ElementContent): boolean {
  return noeud.type === "text" ? !noeud.value.trim() : false;
}

/** Type de l'alerte et retrait du marqueur, ou `null` pour une citation ordinaire. */
function lireAlerte(bq: Element): TypeAlerte | null {
  const p = bq.children.find((c): c is Element => c.type === "element");
  if (!p || p.tagName !== "p") return null;
  const premier = p.children[0];
  if (!premier || premier.type !== "text") return null;
  const m = premier.value.match(MARQUEUR);
  if (!m) return null;
  premier.value = premier.value.slice(m[0].length);
  if (!premier.value) p.children.shift();
  // Ligne `[!TYPE]` seule (mode blocs) : le paragraphe vide disparaît.
  if (p.children.every(estVide)) {
    bq.children.splice(bq.children.indexOf(p), 1);
    // Le paragraphe suivant ouvre maintenant l'encadré : ce n'est plus une suite.
    const suivant = bq.children.find((c): c is Element => c.type === "element");
    if (suivant) suivant.properties.className = classes(suivant).filter((c) => c !== "bloc-suite");
  }
  return m[1]!.toLowerCase() as TypeAlerte;
}

function encadre(type: TypeAlerte, corps: ElementContent[]): Element {
  return el(
    "aside",
    { className: ["alerte", `alerte--${type}`], role: "note", ariaLabel: TITRES_ALERTE[type], dataAlerte: type },
    [el("p", { className: ["alerte__titre"], ariaHidden: "true" }, [texte(TITRES_ALERTE[type])]), ...corps],
  );
}

function titreDe(noeud: Element): string {
  // Le titre porte aussi le lien « Commenter » : seul le lien d'ancre compte.
  const ancre = noeud.children.find(
    (c): c is Element => c.type === "element" && classes(c).includes("ancre-titre"),
  );
  return toText(ancre ?? noeud).trim();
}

function estTitre(noeud: RootContent | ElementContent): noeud is Element {
  if (noeud.type !== "element") return false;
  return TITRES.has(noeud.tagName) || classes(noeud).includes("document__titre");
}

function estEncadreVisible(noeud: RootContent | ElementContent): boolean {
  if (noeud.type !== "element" || noeud.tagName !== "aside") return false;
  const type = noeud.properties.dataAlerte;
  return type === "methode" || type === "piege" || type === "jury";
}

function estSolution(noeud: RootContent | ElementContent): noeud is Element {
  return (
    noeud.type === "element" &&
    (noeud.tagName === "h4" || noeud.tagName === "h5") &&
    /^solution\b/i.test(titreDe(noeud))
  );
}

export function alertesCorrige(options?: { guide?: boolean }) {
  const guide = Boolean(options?.guide);
  return (arbre: Root) => {
    visit(arbre, "element", (noeud, index, parent) => {
      if (noeud.tagName !== "blockquote" || !parent || typeof index !== "number") return;
      const type = lireAlerte(noeud);
      if (!type) return;
      parent.children[index] = encadre(type, noeud.children);
      return SKIP;
    });
    if (!guide) return;

    const sortie: RootContent[] = [];
    let numero = 0;
    const enfants = arbre.children;
    const solutionsDecalees = enfants.some((n) => estSolution(n) && n.tagName === "h5");
    for (let i = 0; i < enfants.length; i += 1) {
      const noeud = enfants[i]!;
      if (
        noeud.type === "element" &&
        (noeud.tagName === "h2" || noeud.tagName === "h3" ||
          (solutionsDecalees && noeud.tagName === "h4" && !estSolution(noeud)))
      ) numero = 0;

      if (noeud.type === "element" && noeud.tagName === "aside" && noeud.properties.dataAlerte === "indication") {
        numero += 1;
        const corps = noeud.children.slice(1) as ElementContent[];
        sortie.push(
          el("details", { className: ["alerte", "alerte--indication", CLASSE_REPLIABLE], dataAlerte: "indication" }, [
            el("summary", { className: ["alerte__titre"] }, [texte(`${TITRES_ALERTE.indication} ${numero}`)]),
            el("div", { className: ["alerte__corps"] }, corps),
          ]),
        );
        continue;
      }

      if (estSolution(noeud)) {
        const contenu: ElementContent[] = [noeud];
        let j = i + 1;
        while (j < enfants.length && !estTitre(enfants[j]!) && !estEncadreVisible(enfants[j]!)) {
          contenu.push(enfants[j] as ElementContent);
          j += 1;
        }
        // Les retours à la ligne entre le dernier bloc et l'encadré restent dehors.
        const fin: RootContent[] = [];
        while (contenu.length > 1 && estVide(contenu[contenu.length - 1]!)) fin.unshift(contenu.pop()!);
        sortie.push(
          el("details", { className: ["solution", CLASSE_REPLIABLE] }, [
            el("summary", { className: ["solution__resume"] }, [texte("Voir la solution")]),
            ...contenu,
          ]),
          ...fin,
        );
        i = j - 1;
        continue;
      }
      sortie.push(noeud);
    }
    arbre.children = sortie;
  };
}
