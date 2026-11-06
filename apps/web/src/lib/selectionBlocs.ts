/**
 * Sélection multiple des blocs d'une copie (issue #85).
 *
 * Geste, calqué sur Notion et une liste système :
 * - clic — ce bloc seul ;
 * - maj+clic — la plage depuis l'ancre ;
 * - glisser en majuscule — la même plage, jusqu'au bloc sous le pointeur ;
 * - cmd+clic (macOS) ou ctrl+clic — ajoute ou retire ce bloc ;
 * - cmd/ctrl+maj+clic — ajoute la plage ;
 * - au doigt, un appui long équivaut au cmd+clic ;
 * - flèches — déplacent le bloc actif ; maj+flèche étend la plage ;
 * - Échap (où que soit le foyer), un clic hors de la copie et de la barre,
 *   ou le bouton « Fermer » de la barre — efface.
 *
 * Un lien « Commenter » (ou tout lien autre que l'ancre du titre) garde
 * son comportement. Glisser pour sélectionner du texte ne change pas
 * les blocs.
 *
 * Note pour #86, #87 et #88
 * --------------------------
 * Lire les ids choisis (valeurs `data-bloc`, ordre du document) tant
 * que la vue Lecture est montée. Rien n'est mis dans l'URL : quitter
 * la vue Lecture efface la sélection.
 *
 * 1. `article.dataset.blocsSelectionnes` — `"l12 l15-18"`. L'attribut
 *    est absent quand rien n'est choisi. `blocsSelectionnes(article)`
 *    renvoie la même liste.
 * 2. L'événement `bellecopie:selection-blocs` (constante
 *    `EVENEMENT_SELECTION_BLOCS`) bulle depuis `article.copie-prose`.
 *    `detail.ids` est la liste, y compris `[]` quand on efface.
 * 3. Chaque bloc choisi porte `data-selectionne="true"`.
 *
 * Les ids sont ceux de #84 : `l12` (ligne 12) ou `l13-17` (lignes 13 à 17).
 *
 * #88 (`QuestionBlocs`) écoute l'événement et enregistre ces ids sur le
 * fil (`DiscussionThread.blocs`). #86 (« Modifier ») enregistre une
 * modification humaine, pas un fil. #87 (« Demander à l'IA ») ouvre un
 * chat de rédaction sur ces mêmes ids : ni fil, ni URL.
 */

export const EVENEMENT_SELECTION_BLOCS = "bellecopie:selection-blocs";

/** À envoyer sur l'article pour tout désélectionner (bouton « Fermer » de la barre). */
export const EVENEMENT_VIDER_SELECTION = "bellecopie:vider-selection";

/** Posé sur la barre des blocs (portée dans `body`) : un clic dedans garde la sélection. */
export const ATTRIBUT_BARRE_SELECTION = "data-barre-selection";

/**
 * Un clic ou un Échap reçu par le document (hors de l'article) efface-t-il la sélection ?
 * Non s'il vient de la barre, si rien n'est choisi, ou pour un clic modifié/secondaire.
 * `chemin` est `composedPath()` : figé à l'envoi, il reste juste quand React retire le
 * bouton cliqué (« Poser une question », « Annuler ») avant que le clic n'atteigne le document.
 */
export function effacerDepuisDocument(
  chemin: readonly EventTarget[],
  article: EventTarget,
  ev: { selection: number; bouton?: number; modifie?: boolean },
): boolean {
  if (ev.selection === 0) return false;
  if ((ev.bouton ?? 0) !== 0 || ev.modifie) return false;
  for (const noeud of chemin) {
    if (noeud === article) return false;
    const el = noeud as { hasAttribute?: (nom: string) => boolean };
    if (typeof el.hasAttribute === "function" && el.hasAttribute(ATTRIBUT_BARRE_SELECTION)) return false;
  }
  return true;
}

export type DetailSelectionBlocs = {
  /** Valeurs `data-bloc`, ordre du document. */
  ids: readonly string[];
};

export type EtatSelection = {
  /** `data-bloc`, ordre du document. */
  ids: readonly string[];
  /** Point fixe du maj+clic et du maj+flèche. */
  ancre: string | null;
  /** Bloc actif (foyer clavier). */
  actif: string | null;
};

export const SELECTION_VIDE: EtatSelection = { ids: [], ancre: null, actif: null };

export type GesteSelection =
  | { type: "remplacer"; id: string }
  | { type: "basculer"; id: string }
  | { type: "plage"; id: string }
  | { type: "plage-ajouter"; id: string }
  | { type: "deplacer"; sens: -1 | 1; etendre: boolean; depuis: string | null }
  | { type: "tout" }
  | { type: "vider" };

/** Cmd sur macOS. Ctrl ou Cmd ailleurs — Ctrl sur macOS ouvre le menu contextuel. */
export function modificateurBascule(mod: { metaKey: boolean; ctrlKey: boolean }, mac: boolean): boolean {
  return mac ? mod.metaKey : mod.metaKey || mod.ctrlKey;
}

export function gestePointeur(id: string, mod: { shift: boolean; toggle: boolean }): GesteSelection {
  if (mod.shift && mod.toggle) return { type: "plage-ajouter", id };
  if (mod.shift) return { type: "plage", id };
  if (mod.toggle) return { type: "basculer", id };
  return { type: "remplacer", id };
}

/**
 * Avec majuscule ou cmd/ctrl, le clic sélectionne les blocs même si du texte est surligné.
 * Un glisser sans modificateur, qui ne fait que surligner, ne change pas les blocs.
 */
export function ignorerClicPourTexte(mod: { shift: boolean; toggle: boolean }, texteEtendu: boolean): boolean {
  return texteEtendu && !mod.shift && !mod.toggle;
}

/**
 * Geste modifié, du bloc pressé au bloc relâché (ils diffèrent si l'on glisse).
 * Sans sélection, la majuscule ancre le bloc pressé puis étend jusqu'au relâché.
 */
export function preparerGesteModifie(
  etat: EtatSelection,
  ordre: readonly string[],
  presse: string,
  relache: string | null,
  mod: { shift: boolean; toggle: boolean },
): EtatSelection {
  const cible = relache && ordre.includes(relache) ? relache : presse;
  let base = etat;
  if (mod.shift && etat.ids.length === 0) {
    base = reduireSelection(base, ordre, { type: "remplacer", id: presse });
  }
  return reduireSelection(base, ordre, gestePointeur(cible, mod));
}

function libelleBloc(id: string): string {
  const m = /^l(\d+)(?:-(\d+))?$/.exec(id);
  if (!m) return id;
  if (!m[2]) return `ligne ${m[1]}`;
  return `lignes ${m[1]} à ${m[2]}`;
}

/** Texte de la zone aria-live. Au-delà de 8 blocs, on ne liste plus les lignes. */
export function messageSelection(ids: readonly string[]): string {
  if (ids.length === 0) return "Sélection effacée";
  if (ids.length === 1) return `1 bloc sélectionné, ${libelleBloc(ids[0]!)}`;
  if (ids.length > 8) return `${ids.length} blocs sélectionnés`;
  return `${ids.length} blocs sélectionnés, ${ids.map((id) => libelleBloc(id)).join(", ")}`;
}

function memeIds(a: readonly string[], b: readonly string[]): boolean {
  return a.length === b.length && a.every((id, i) => id === b[i]);
}

function poser(etat: EtatSelection, suivant: EtatSelection): EtatSelection {
  if (etat.ancre === suivant.ancre && etat.actif === suivant.actif && memeIds(etat.ids, suivant.ids)) return etat;
  return suivant;
}

function plage(ordre: readonly string[], a: string, b: string): string[] {
  const i = ordre.indexOf(a);
  const j = ordre.indexOf(b);
  if (i < 0 || j < 0) return [];
  const [d, f] = i <= j ? [i, j] : [j, i];
  return ordre.slice(d, f + 1);
}

function ancreValide(etat: EtatSelection, ordre: readonly string[], repli: string): string {
  return etat.ancre && ordre.includes(etat.ancre) ? etat.ancre : repli;
}

/**
 * Passe d'un état au suivant. `ordre` est la liste des `data-bloc`
 * dans l'ordre du document. Un id absent de `ordre` est ignoré.
 * L'état rendu n'est pas muté ; s'il est inchangé, c'est le même objet.
 */
export function reduireSelection(
  etat: EtatSelection,
  ordre: readonly string[],
  geste: GesteSelection,
): EtatSelection {
  if ("id" in geste && !ordre.includes(geste.id)) return etat;

  switch (geste.type) {
    case "vider":
      return etat.ids.length === 0 && etat.ancre === null && etat.actif === null ? etat : SELECTION_VIDE;
    case "remplacer":
      return poser(etat, { ids: [geste.id], ancre: geste.id, actif: geste.id });
    case "basculer": {
      const ensemble = new Set(etat.ids);
      if (ensemble.has(geste.id)) ensemble.delete(geste.id);
      else ensemble.add(geste.id);
      return poser(etat, {
        ids: ordre.filter((id) => ensemble.has(id)),
        ancre: geste.id,
        actif: geste.id,
      });
    }
    case "plage": {
      const ancre = ancreValide(etat, ordre, geste.id);
      return poser(etat, { ids: plage(ordre, ancre, geste.id), ancre, actif: geste.id });
    }
    case "plage-ajouter": {
      const ancre = ancreValide(etat, ordre, geste.id);
      const ensemble = new Set(etat.ids.filter((id) => ordre.includes(id)));
      for (const id of plage(ordre, ancre, geste.id)) ensemble.add(id);
      return poser(etat, {
        ids: ordre.filter((id) => ensemble.has(id)),
        ancre,
        actif: geste.id,
      });
    }
    case "deplacer": {
      if (ordre.length === 0) return etat;
      const courant = indiceCourant(ordre, geste.depuis ?? etat.actif);
      if (courant < 0) {
        const id = geste.sens < 0 ? ordre[ordre.length - 1]! : ordre[0]!;
        return poser(etat, { ids: [id], ancre: id, actif: id });
      }
      const j = Math.min(ordre.length - 1, Math.max(0, courant + geste.sens));
      const id = ordre[j]!;
      if (!geste.etendre) return poser(etat, { ids: [id], ancre: id, actif: id });
      const ancre = ancreValide(etat, ordre, ordre[courant]!);
      return poser(etat, { ids: plage(ordre, ancre, id), ancre, actif: id });
    }
    case "tout":
      if (ordre.length === 0) return etat;
      return poser(etat, {
        ids: [...ordre],
        ancre: ordre[0]!,
        actif: etat.actif && ordre.includes(etat.actif) ? etat.actif : ordre[ordre.length - 1]!,
      });
    default:
      return etat;
  }
}

function indiceCourant(ordre: readonly string[], id: string | null): number {
  if (!id) return -1;
  return ordre.indexOf(id);
}

/** Ids choisis, ordre du document. Attribut d'abord, sinon les blocs marqués. */
export function blocsSelectionnes(racine: ParentNode): string[] {
  if (racine instanceof HTMLElement) {
    const brut = racine.dataset.blocsSelectionnes;
    if (brut) return brut.split(" ").filter(Boolean);
  }
  return [...racine.querySelectorAll("[data-selectionne='true']")]
    .map((el) => el.getAttribute("data-bloc") ?? "")
    .filter(Boolean);
}

type OptionsBranchement = {
  /** Annonce pour la zone aria-live. Absente : pas d'annonce. */
  annoncer?: (message: string) => void;
};

function ordreBlocs(article: ParentNode): string[] {
  const ids: string[] = [];
  for (const el of article.querySelectorAll("[data-bloc]")) {
    const id = el.getAttribute("data-bloc");
    if (id) ids.push(id);
  }
  return ids;
}

function blocSousLePointeur(
  article: HTMLElement,
  e: { clientX: number; clientY: number; target: EventTarget | null },
): HTMLElement | null {
  const vu = document.elementFromPoint(e.clientX, e.clientY);
  const direct = vu ? blocDuPointeur(article, vu) : null;
  if (direct) return direct;
  return blocDuPointeur(article, e.target);
}

function blocDuPointeur(article: HTMLElement, cible: EventTarget | null): HTMLElement | null {
  const el = cible instanceof Element ? cible : cible instanceof Node ? cible.parentElement : null;
  if (!el || !article.contains(el)) return null;
  const lien = el.closest("a, button, input, textarea, select, label");
  if (lien && !lien.classList.contains("ancre-titre")) return null;
  const bloc = el.closest<HTMLElement>("[data-bloc]");
  if (!bloc || !article.contains(bloc)) return null;
  return bloc;
}

function appareilMac(): boolean {
  const nav = navigator as Navigator & { userAgentData?: { platform?: string } };
  const plateforme = nav.userAgentData?.platform || navigator.platform || navigator.userAgent;
  return /Mac|iPhone|iPad|iPod/i.test(plateforme);
}

const APPUI_LONG_MS = 500;

/**
 * Écoute les clics et le clavier sur l'article, peint `data-selectionne`
 * et publie les ids. Renvoie le débranchement.
 * Sujet et rapport n'ont pas de `[data-bloc]` : les gestes ne font rien.
 */
export function brancherSelectionBlocs(article: HTMLElement, options: OptionsBranchement = {}): () => void {
  let etat: EtatSelection = SELECTION_VIDE;
  const mac = appareilMac();
  let gesteEnAttente: { id: string; shift: boolean; toggle: boolean } | null = null;
  let dernierBloc: string | null = null;
  /** Clic nu qui suit un geste modifié : il ne doit pas réduire la plage à un bloc. */
  let avalerClicNu = false;
  let avalerClic = false;
  let avalerProchainClic = false;
  let bloquerMenu = false;
  let appuiAnnule = false;
  let ignorerBasculeJusqua = 0;
  let minuteur: ReturnType<typeof setTimeout> | undefined;
  let suivreDoigt: ((ev: PointerEvent) => void) | null = null;
  let sessionTactile = false;

  const peindre = (courant: EtatSelection) => {
    const blocs = [...article.querySelectorAll<HTMLElement>("[data-bloc]")];
    const choisis = new Set(courant.ids);
    const foyer = courant.actif && blocs.some((b) => b.dataset.bloc === courant.actif) ? courant.actif : null;
    blocs.forEach((bloc, i) => {
      const id = bloc.dataset.bloc ?? "";
      if (choisis.has(id)) bloc.setAttribute("data-selectionne", "true");
      else bloc.removeAttribute("data-selectionne");
      const tab = foyer ? id === foyer : i === 0;
      bloc.tabIndex = tab ? 0 : -1;
    });
    if (courant.ids.length > 0) article.dataset.blocsSelectionnes = courant.ids.join(" ");
    else delete article.dataset.blocsSelectionnes;
  };

  const publier = (courant: EtatSelection) => {
    peindre(courant);
    const ids = [...courant.ids];
    article.dispatchEvent(
      new CustomEvent<DetailSelectionBlocs>(EVENEMENT_SELECTION_BLOCS, {
        bubbles: true,
        detail: { ids },
      }),
    );
    options.annoncer?.(messageSelection(ids));
  };

  const appliquer = (suivant: EtatSelection, preventScroll: boolean) => {
    if (suivant === etat) return;
    etat = suivant;
    publier(etat);
    if (!etat.actif) return;
    const bloc = article.querySelector<HTMLElement>(`[data-bloc="${CSS.escape(etat.actif)}"]`);
    bloc?.focus({ preventScroll });
  };

  const annulerAppui = () => {
    if (minuteur !== undefined) clearTimeout(minuteur);
    minuteur = undefined;
    if (suivreDoigt) article.removeEventListener("pointermove", suivreDoigt);
    suivreDoigt = null;
  };

  const basculerLong = (id: string) => {
    if (appuiAnnule || performance.now() < ignorerBasculeJusqua) return;
    ignorerBasculeJusqua = performance.now() + 700;
    avalerProchainClic = true;
    bloquerMenu = true;
    window.setTimeout(() => {
      bloquerMenu = false;
    }, 800);
    window.getSelection()?.removeAllRanges();
    appliquer(reduireSelection(etat, ordreBlocs(article), { type: "basculer", id }), true);
  };

  const surPointeurBas = (e: PointerEvent) => {
    if (e.button !== 0) return;
    avalerClicNu = false;
    const bloc = blocDuPointeur(article, e.target);
    if (!bloc?.dataset.bloc) return;
    const id = bloc.dataset.bloc;
    const tactile = e.pointerType === "touch" || e.pointerType === "pen";
    if (tactile) {
      sessionTactile = true;
      appuiAnnule = false;
      annulerAppui();
      const x = e.clientX;
      const y = e.clientY;
      suivreDoigt = (ev: PointerEvent) => {
        if (Math.hypot(ev.clientX - x, ev.clientY - y) > 10) {
          appuiAnnule = true;
          annulerAppui();
        }
      };
      article.addEventListener("pointermove", suivreDoigt);
      minuteur = setTimeout(() => {
        minuteur = undefined;
        annulerAppui();
        basculerLong(id);
      }, APPUI_LONG_MS);
      return;
    }
    const toggle = modificateurBascule(e, mac);
    if (!e.shiftKey && !toggle) return;
    e.preventDefault();
    avalerClic = true;
    dernierBloc = id;
    gesteEnAttente = { id, shift: e.shiftKey, toggle };
  };

  const surPointeurBouge = (e: PointerEvent) => {
    if (!gesteEnAttente) return;
    const bloc = blocSousLePointeur(article, e);
    if (bloc?.dataset.bloc) dernierBloc = bloc.dataset.bloc;
  };

  const surPointeurHaut = (e: PointerEvent) => {
    annulerAppui();
    sessionTactile = false;
    const attendu = gesteEnAttente;
    const vu = dernierBloc;
    gesteEnAttente = null;
    dernierBloc = null;
    if (attendu && e.type !== "pointercancel") {
      const bloc = blocSousLePointeur(article, e);
      avalerClicNu = true;
      appliquer(
        preparerGesteModifie(etat, ordreBlocs(article), attendu.id, bloc?.dataset.bloc ?? vu, {
          shift: attendu.shift,
          toggle: attendu.toggle,
        }),
        true,
      );
      window.getSelection()?.removeAllRanges();
    }
    if (avalerClic) {
      requestAnimationFrame(() => {
        avalerClic = false;
      });
    }
  };

  const surClic = (e: MouseEvent) => {
    const toggle = modificateurBascule(e, mac);
    if (avalerClic || avalerProchainClic || (avalerClicNu && !e.shiftKey && !toggle)) {
      avalerClic = false;
      avalerProchainClic = false;
      avalerClicNu = false;
      e.preventDefault();
      return;
    }
    if (e.button !== 0) return;
    const sel = window.getSelection();
    const texteEtendu = Boolean(sel && !sel.isCollapsed && sel.anchorNode && article.contains(sel.anchorNode));
    if (ignorerClicPourTexte({ shift: e.shiftKey, toggle }, texteEtendu)) return;
    const bloc = blocDuPointeur(article, e.target);
    if (!bloc?.dataset.bloc) {
      if (e.target instanceof Element && e.target.closest("a, button, input, textarea, select")) return;
      appliquer(reduireSelection(etat, ordreBlocs(article), { type: "vider" }), true);
      return;
    }
    if (e.shiftKey || toggle) {
      e.preventDefault();
      sel?.removeAllRanges();
    }
    appliquer(
      preparerGesteModifie(etat, ordreBlocs(article), bloc.dataset.bloc, bloc.dataset.bloc, {
        shift: e.shiftKey,
        toggle,
      }),
      true,
    );
  };

  const surMenu = (e: MouseEvent) => {
    if (appuiAnnule || (!sessionTactile && !bloquerMenu)) return;
    const bloc = blocDuPointeur(article, e.target);
    if (!bloc?.dataset.bloc) return;
    e.preventDefault();
    annulerAppui();
    basculerLong(bloc.dataset.bloc);
  };

  const surClavier = (e: KeyboardEvent) => {
    if (e.key === "Escape") {
      if (etat.ids.length === 0 && etat.actif === null) return;
      e.preventDefault();
      appliquer(SELECTION_VIDE, true);
      return;
    }
    const cible = e.target instanceof Element ? e.target : null;
    if (!cible?.matches("[data-bloc]")) return;
    const ordre = ordreBlocs(article);
    const depuis = cible.getAttribute("data-bloc");
    if ((e.metaKey || e.ctrlKey) && !e.shiftKey && e.key.toLowerCase() === "a") {
      e.preventDefault();
      appliquer(reduireSelection(etat, ordre, { type: "tout" }), true);
      return;
    }
    if (e.key === " " || e.key === "Enter") {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      e.preventDefault();
      if (!depuis) return;
      appliquer(reduireSelection(etat, ordre, gestePointeur(depuis, { shift: e.shiftKey, toggle: false })), true);
      return;
    }
    if (e.key === "Home" || e.key === "End") {
      const id = e.key === "Home" ? ordre[0] : ordre[ordre.length - 1];
      if (!id) return;
      e.preventDefault();
      const geste: GesteSelection = e.shiftKey ? { type: "plage", id } : { type: "remplacer", id };
      appliquer(reduireSelection(etat, ordre, geste), false);
      return;
    }
    if (e.key !== "ArrowDown" && e.key !== "ArrowUp") return;
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    e.preventDefault();
    appliquer(
      reduireSelection(etat, ordre, {
        type: "deplacer",
        sens: e.key === "ArrowDown" ? 1 : -1,
        etendre: e.shiftKey,
        depuis,
      }),
      false,
    );
  };

  const vider = () => appliquer(reduireSelection(etat, ordreBlocs(article), { type: "vider" }), true);

  const surVider = () => vider();

  /** Clic n'importe où hors de la copie et de la barre : la barre se ferme. */
  const surClicDocument = (e: MouseEvent) => {
    const modifie = e.shiftKey || e.metaKey || e.ctrlKey || e.altKey;
    if (!effacerDepuisDocument(e.composedPath(), article, { selection: etat.ids.length, bouton: e.button, modifie })) {
      return;
    }
    vider();
  };

  /** Échap hors de l'article (foyer sur la page, un lien, la barre sans panneau ouvert). */
  const surClavierDocument = (e: KeyboardEvent) => {
    if (e.key !== "Escape" || e.defaultPrevented) return;
    if (!effacerDepuisDocument(e.composedPath(), article, { selection: etat.ids.length })) return;
    const cible = e.target instanceof Element ? e.target : null;
    if (cible?.closest("input, textarea, select, [contenteditable='true'], dialog")) return;
    vider();
  };

  peindre(etat);
  article.addEventListener(EVENEMENT_VIDER_SELECTION, surVider);
  document.addEventListener("click", surClicDocument);
  document.addEventListener("keydown", surClavierDocument);
  article.addEventListener("pointerdown", surPointeurBas);
  article.addEventListener("pointermove", surPointeurBouge);
  article.addEventListener("pointerup", surPointeurHaut);
  article.addEventListener("pointercancel", surPointeurHaut);
  article.addEventListener("click", surClic);
  article.addEventListener("contextmenu", surMenu);
  article.addEventListener("keydown", surClavier);

  return () => {
    annulerAppui();
    article.removeEventListener(EVENEMENT_VIDER_SELECTION, surVider);
    document.removeEventListener("click", surClicDocument);
    document.removeEventListener("keydown", surClavierDocument);
    article.removeEventListener("pointerdown", surPointeurBas);
    article.removeEventListener("pointermove", surPointeurBouge);
    article.removeEventListener("pointerup", surPointeurHaut);
    article.removeEventListener("pointercancel", surPointeurHaut);
    article.removeEventListener("click", surClic);
    article.removeEventListener("contextmenu", surMenu);
    article.removeEventListener("keydown", surClavier);
  };
}
