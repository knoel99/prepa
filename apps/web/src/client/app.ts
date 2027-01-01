/**
 * Script client minimal (TS vanille, sans React) pour les interactions progressives :
 * - menu latéral `<dialog>` ;
 * - sélecteur de thème (`localStorage`, `data-theme`, `meta[name="theme-color"]`) ;
 * - menus `<details>` (`.menu-outils`, `.tri-catalogue`) ;
 * - partage natif / copie dans le presse-papiers ;
 * - panneau des filtres du catalogue (`/epreuves/compte`) ;
 * - import différé de KaTeX + sommaire uniquement si `[data-copie-viewer]` est présent.
 */
import { libelleBanque, libelleFamille, type Famille } from "../lib/banques.ts";
import {
  AFFICHAGES,
  choixPanneau,
  comparerLibellesFiltres,
  correspondFiltreListe,
  effacerFiltres,
  etatFamille,
  FORMATS_CORRIGE,
  hrefFiltres,
  LIBELLES_FORMAT_CORRIGE,
  resumeSelection,
  selectionRubrique,
  serialiserFiltres,
  validerPanneau,
  type CleFiltre,
  type EtatFiltres,
  type RubriqueFiltre,
} from "../lib/filtres.ts";
import { normaliser, type Facettes, type OptionFacette } from "../lib/recherche.ts";
import {
  attributTheme,
  CHOIX_THEME_DEFAUT,
  CLE_THEME,
  COULEUR_FOND_CLAIR,
  COULEUR_FOND_SOMBRE,
  lireChoixTheme,
  schemaCouleurs,
  type ChoixTheme,
} from "../lib/theme.ts";

// ------------------------------------------------------------ Thème

function choixMemorise(): ChoixTheme {
  try {
    return lireChoixTheme(localStorage.getItem(CLE_THEME));
  } catch {
    return CHOIX_THEME_DEFAUT;
  }
}

function appliquerTheme(choix: ChoixTheme): void {
  const racine = document.documentElement;
  const attribut = attributTheme(choix);
  if (attribut) racine.dataset.theme = attribut;
  else delete racine.dataset.theme;
  document.querySelector('meta[name="color-scheme"]')?.setAttribute("content", schemaCouleurs(choix));
  for (const meta of document.querySelectorAll<HTMLMetaElement>('meta[name="theme-color"]')) {
    const sombre = choix === "sombre" || (choix === "systeme" && meta.media.includes("dark"));
    meta.content = sombre ? COULEUR_FOND_SOMBRE : COULEUR_FOND_CLAIR;
  }
  for (const bouton of document.querySelectorAll<HTMLButtonElement>("[data-choix-theme]")) {
    bouton.setAttribute("aria-pressed", String(bouton.dataset.choixTheme === choix));
  }
}

function initTheme(): void {
  appliquerTheme(choixMemorise());
  document.addEventListener("click", (event) => {
    const cible = event.target instanceof Element ? event.target.closest<HTMLButtonElement>("[data-choix-theme]") : null;
    if (!cible) return;
    const option = lireChoixTheme(cible.dataset.choixTheme);
    try {
      localStorage.setItem(CLE_THEME, option);
    } catch {
      // Stockage refusé : le choix vaut pour la page affichée.
    }
    appliquerTheme(option);
  });
}

// ------------------------------------------------------------ Menu latéral

function initMenuLateral(): void {
  const declencheur = document.querySelector<HTMLElement>("[data-ouvrir-menu]");
  if (!declencheur) return;
  const menuId = declencheur.dataset.ouvrirMenu;
  const dialogue = menuId ? document.getElementById(menuId) : null;
  if (!(dialogue instanceof HTMLDialogElement)) return;

  const ouvrir = () => {
    if (!dialogue.open) dialogue.showModal();
  };

  declencheur.addEventListener("click", (event) => {
    event.preventDefault();
    ouvrir();
  });
  declencheur.addEventListener("keydown", (event) => {
    if (event.key !== " ") return;
    event.preventDefault();
    ouvrir();
  });
  dialogue.addEventListener("click", (event) => {
    const cible = event.target;
    if (cible === dialogue || (cible instanceof Element && cible.closest("a"))) {
      dialogue.close();
    }
  });
  dialogue.addEventListener("close", () => {
    declencheur.focus();
  });
}

// ------------------------------------------------------------ Menus <details> (Outils & Tri)

function initMenusDetails(): void {
  document.addEventListener("pointerdown", (event) => {
    const cible = event.target instanceof Node ? event.target : null;
    for (const details of document.querySelectorAll<HTMLDetailsElement>("details.menu-outils[open], details.tri-catalogue[open]")) {
      if (!cible || !details.contains(cible)) details.open = false;
    }
  });
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    for (const details of document.querySelectorAll<HTMLDetailsElement>("details.menu-outils[open]")) {
      details.open = false;
      details.querySelector<HTMLElement>("summary")?.focus();
    }
  });
  document.addEventListener("click", (event) => {
    const lien = event.target instanceof Element ? event.target.closest("details.tri-catalogue .tri-catalogue__choix a") : null;
    if (lien) lien.closest("details")?.removeAttribute("open");
  });
}

// ------------------------------------------------------------ Partager & Copier

const MOBILE_PARTAGE = "(max-width: 899.98px)";
const minuteries = new WeakMap<HTMLElement, number>();

function marquerRetour(bouton: HTMLButtonElement, etat: "copie" | "erreur", texteRetour: string, restaurer: () => void): void {
  const prev = minuteries.get(bouton);
  if (prev) window.clearTimeout(prev);
  bouton.className = etat === "copie" ? "bouton bouton--valide" : "bouton bouton--erreur";
  bouton.textContent = texteRetour;
  const id = window.setTimeout(() => {
    bouton.className = "bouton";
    restaurer();
    minuteries.delete(bouton);
  }, 2000);
  minuteries.set(bouton, id);
}

async function copierTexte(texte: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(texte);
    return true;
  } catch {
    return false;
  }
}

function initActionsCopiePartage(): void {
  document.addEventListener("click", async (event) => {
    const cible = event.target instanceof Element ? event.target : null;
    if (!cible) return;

    const btnPartager = cible.closest<HTMLButtonElement>("[data-partager-chemin]");
    if (btnPartager) {
      const chemin = btnPartager.dataset.partagerChemin ?? "/";
      const titre = btnPartager.dataset.partagerTitre ?? document.title;
      const url = new URL(chemin, window.location.origin).href;
      if (window.matchMedia(MOBILE_PARTAGE).matches && typeof navigator.share === "function") {
        try {
          await navigator.share({ title: titre, url });
          return;
        } catch (error) {
          if (error instanceof DOMException && error.name === "AbortError") return;
        }
      }
      const ok = await copierTexte(url);
      marquerRetour(btnPartager, ok ? "copie" : "erreur", ok ? "Lien copié" : "Échec de la copie", () => {
        btnPartager.textContent = "Partager";
      });
      return;
    }

    const btnCopier = cible.closest<HTMLButtonElement>("[data-copier-label]");
    if (btnCopier) {
      const label = btnCopier.dataset.copierLabel ?? "Copier";
      const cibleSr = btnCopier.dataset.copierCible ?? "la source Markdown";
      let texte: string | null = null;
      if (btnCopier.dataset.copierTexte !== undefined) {
        texte = btnCopier.dataset.copierTexte;
      } else if (btnCopier.dataset.copierSelecteur) {
        texte = document.querySelector(btnCopier.dataset.copierSelecteur)?.textContent ?? null;
      } else if (btnCopier.dataset.copierUrl) {
        try {
          const rep = await fetch(btnCopier.dataset.copierUrl);
          if (rep.ok) {
            const doc = new DOMParser().parseFromString(await rep.text(), "text/html");
            texte = doc.querySelector("#source-markdown-brut")?.textContent ?? null;
          }
        } catch {
          texte = null;
        }
      }
      const ok = texte !== null && (await copierTexte(texte));
      marquerRetour(btnCopier, ok ? "copie" : "erreur", ok ? "Copié ✓" : "Échec de la copie", () => {
        btnCopier.textContent = label;
        const sr = document.createElement("span");
        sr.className = "sr-only";
        sr.textContent = ` ${cibleSr}`;
        btnCopier.appendChild(sr);
      });
    }
  });
}

// ------------------------------------------------------------ Panneau Filtres (/epreuves)

const RUBRIQUES: readonly RubriqueFiltre[] = ["famille", "concours", "filiere", "discipline", "matiere", "annee", "documents"];
const TITRES_RUBRIQUE: Record<RubriqueFiltre, string> = {
  famille: "Catégorie",
  concours: "Concours ou examen",
  filiere: "Filière ou voie",
  discipline: "Matière",
  matiere: "Épreuve",
  annee: "Session",
  documents: "Documents disponibles",
};
const DOCUMENTS_FILTRE = [
  ["corrige", "Avec corrigé"],
  ["rapport", "Avec rapport du jury"],
  ["sujet", "Avec sujet"],
] as const;

function libelleRubrique(rubrique: RubriqueFiltre, famille: Famille | undefined): string {
  if (rubrique === "filiere" && famille === "enseignement") return "Discipline";
  return TITRES_RUBRIQUE[rubrique];
}

function casesCochees(etat: EtatFiltres, rubrique: CleFiltre, options: readonly OptionFacette[]): string[] {
  const valeurs = rubrique === "annee" ? etat.annees : (etat[rubrique] ?? []);
  const cle = (v: string) => normaliser(rubrique === "concours" ? libelleBanque(v) : v);
  return [
    ...new Set(
      valeurs.map((v) => options.find((o) => cle(o.valeur) === cle(v) || normaliser(o.libelle) === cle(v))?.valeur ?? v),
    ),
  ];
}

type DonneesCatalogue = { etat: EtatFiltres; facettes: Facettes; nombre: number };
type Mesure = { adresse: string; nombre: number; facettes: Facettes } | { adresse: string; nombre: null };

function initFiltresCatalogue(): void {
  const conteneur = document.querySelector<HTMLElement>("[data-filtres-catalogue]");
  const scriptEtat = conteneur?.querySelector<HTMLScriptElement>("script[data-etat-catalogue]");
  if (!conteneur || !scriptEtat?.textContent) return;

  let initial: DonneesCatalogue;
  try {
    initial = JSON.parse(scriptEtat.textContent) as DonneesCatalogue;
  } catch {
    return;
  }

  let dialogue: HTMLDialogElement | null = null;
  let brouillon: EtatFiltres = structuredClone(initial.etat);
  let rubrique: RubriqueFiltre | null = null;
  let rechercheListe = "";
  let mesure: Mesure | undefined;
  let abandon: AbortController | null = null;
  let minuteurFetch: number | null = null;
  const adresseInitiale = serialiserFiltres(initial.etat);

  const annulerFetch = () => {
    if (minuteurFetch !== null) {
      window.clearTimeout(minuteurFetch);
      minuteurFetch = null;
    }
    abandon?.abort();
    abandon = null;
  };

  const fermer = () => {
    annulerFetch();
    if (dialogue) {
      const d = dialogue;
      dialogue = null;
      if (d.open) d.close();
      d.remove();
    }
  };

  const planifierCompte = (immediat: boolean) => {
    annulerFetch();
    const adresse = serialiserFiltres(brouillon);
    if (mesure?.adresse === adresse && mesure.nombre !== null) return;
    const ctrl = new AbortController();
    abandon = ctrl;
    minuteurFetch = window.setTimeout(() => {
      fetch(`/epreuves/compte?${adresse}`, { signal: ctrl.signal })
        .then((r) => (r.ok ? (r.json() as Promise<{ nombre: number; facettes: Facettes }>) : Promise.reject(new Error(String(r.status)))))
        .then((corps) => {
          if (ctrl.signal.aborted) return;
          mesure = { adresse, nombre: corps.nombre, facettes: corps.facettes };
          rendreContenu(false);
        })
        .catch(() => {
          if (!ctrl.signal.aborted) {
            mesure = { adresse, nombre: null };
            rendreContenu(false);
          }
        });
    }, immediat ? 0 : 150);
  };

  const el = <K extends keyof HTMLElementTagNameMap>(
    tag: K,
    attrs?: Record<string, string>,
    texte?: string,
  ): HTMLElementTagNameMap[K] => {
    const noeud = document.createElement(tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) noeud.setAttribute(k, v);
    }
    if (texte !== undefined) noeud.textContent = texte;
    return noeud;
  };

  const ajouterNombre = (parent: HTMLElement, n: number | undefined) => {
    if (n === undefined) return;
    parent.appendChild(el("span", { class: "panneau-filtres__nombre", "aria-hidden": "true" }, n.toLocaleString("fr-FR")));
  };

  const majBrouillon = (suivant: EtatFiltres, focusTitre = false) => {
    brouillon = suivant;
    planifierCompte(false);
    rendreContenu(focusTitre);
  };

  const changerRubrique = (suivante: RubriqueFiltre | null) => {
    rubrique = suivante;
    rechercheListe = "";
    rendreContenu(true);
  };

  const rendreContenu = (focusTitre: boolean) => {
    if (!dialogue) return;
    const adresse = serialiserFiltres(brouillon);
    const estInitial = adresse === adresseInitiale;
    const aJour = mesure?.adresse === adresse ? mesure : undefined;
    const total = estInitial ? initial.nombre : (aJour?.nombre ?? null);
    const complets = aJour && aJour.nombre !== null ? aJour.facettes : undefined;
    const menus = complets ?? initial.facettes;
    const idTitre = "panneau-filtres-titre";

    // Préserve le focus et la position du curseur dans le champ de recherche interne si actif.
    const champActif = dialogue.querySelector<HTMLInputElement>('input[type="search"]');
    const garderFocusRecherche = !focusTitre && champActif !== null && document.activeElement === champActif;
    const posCurseur = garderFocusRecherche ? champActif.selectionStart : null;

    dialogue.replaceChildren();

    // En-tête
    const entete = el("header", { class: "panneau-filtres__entete" });
    if (rubrique) {
      const btnRetour = el("button", { type: "button", class: "panneau-filtres__icone", "aria-label": "Retour aux filtres" }, "←");
      btnRetour.addEventListener("click", () => changerRubrique(null));
      entete.appendChild(btnRetour);
    }
    const titreRub = rubrique ? libelleRubrique(rubrique, brouillon.famille) : "Filtres";
    const h2 = el("h2", { id: idTitre, tabindex: "-1" }, titreRub);
    entete.appendChild(h2);
    const btnFermer = el("button", { type: "button", class: "panneau-filtres__icone", "aria-label": "Fermer les filtres" }, "×");
    btnFermer.addEventListener("click", () => dialogue?.close());
    entete.appendChild(btnFermer);
    dialogue.appendChild(entete);

    // Corps
    const corps = el("div", { class: "panneau-filtres__corps" });

    if (rubrique === null) {
      const ul = el("ul", { class: "panneau-filtres__rubriques", role: "list" });
      for (const cle of RUBRIQUES) {
        const li = el("li");
        const btn = el("button", { type: "button" });
        btn.appendChild(el("span", undefined, libelleRubrique(cle, brouillon.famille)));
        const sel = resumeSelection(selectionRubrique(brouillon, cle, menus));
        btn.appendChild(el("span", { class: "panneau-filtres__valeur" }, sel ?? (cle === "annee" ? "Toutes" : "")));
        btn.appendChild(el("span", { "aria-hidden": "true" }, "›"));
        btn.addEventListener("click", () => changerRubrique(cle));
        li.appendChild(btn);
        ul.appendChild(li);
      }
      corps.appendChild(ul);

      const fsAff = el("fieldset", { class: "panneau-filtres__affichage" });
      fsAff.appendChild(el("legend", undefined, "Affichage"));
      const selDiv = el("div", { class: "selecteur" });
      for (const { valeur, libelle } of AFFICHAGES) {
        const lbl = el("label", { class: "selecteur__option" });
        const radio = el("input", { type: "radio", name: "affichage", class: "sr-only" });
        radio.checked = brouillon.affichage === valeur;
        radio.addEventListener("change", () => majBrouillon({ ...brouillon, affichage: valeur }));
        lbl.appendChild(radio);
        lbl.appendChild(document.createTextNode(libelle));
        selDiv.appendChild(lbl);
      }
      fsAff.appendChild(selDiv);
      corps.appendChild(fsAff);
    } else if (rubrique === "famille") {
      const familles = [...menus.famille];
      if (brouillon.famille && !familles.some((f) => f.valeur === brouillon.famille)) {
        familles.push({ valeur: brouillon.famille, libelle: libelleFamille(brouillon.famille), nombre: 0 });
      }
      familles.sort((a, b) => comparerLibellesFiltres(a.libelle, b.libelle));

      const fs = el("fieldset", { class: "panneau-filtres__choix" });
      fs.appendChild(el("legend", { class: "sr-only" }, "Catégorie"));

      const lblTous = el("label", { class: "panneau-filtres__option" });
      lblTous.appendChild(el("span", undefined, "Toutes les catégories"));
      const radTous = el("input", { type: "radio", name: "categorie" });
      radTous.checked = !brouillon.famille;
      radTous.addEventListener("change", () => majBrouillon(etatFamille(brouillon, undefined)));
      lblTous.appendChild(radTous);
      fs.appendChild(lblTous);

      for (const fam of familles) {
        const lbl = el("label", { class: "panneau-filtres__option" });
        lbl.appendChild(el("span", undefined, fam.libelle));
        ajouterNombre(lbl, fam.nombre);
        const rad = el("input", { type: "radio", name: "categorie" });
        rad.checked = brouillon.famille === fam.valeur;
        rad.addEventListener("change", () => majBrouillon(etatFamille(brouillon, fam.valeur as Famille)));
        lbl.appendChild(rad);
        fs.appendChild(lbl);
      }
      corps.appendChild(fs);
    } else if (rubrique === "documents") {
      const fs = el("fieldset", { class: "panneau-filtres__choix" });
      fs.appendChild(el("legend", { class: "sr-only" }, "Documents disponibles"));
      for (const [cleDoc, libelle] of DOCUMENTS_FILTRE) {
        const lbl = el("label", { class: "panneau-filtres__option" });
        lbl.appendChild(el("span", undefined, libelle));
        const cb = el("input", { type: "checkbox" });
        cb.checked = Boolean(brouillon[cleDoc]);
        cb.addEventListener("change", () => {
          const coche = cb.checked;
          majBrouillon(
            cleDoc === "corrige"
              ? { ...brouillon, corrige: coche, formatsCorrige: undefined }
              : { ...brouillon, [cleDoc]: coche || undefined },
          );
        });
        lbl.appendChild(cb);
        fs.appendChild(lbl);
      }
      if (brouillon.corrige) {
        const fsFmt = el("fieldset", { class: "panneau-filtres__choix panneau-filtres__formats" });
        fsFmt.appendChild(el("legend", undefined, "Format du corrigé"));
        for (const format of FORMATS_CORRIGE) {
          const lbl = el("label", { class: "panneau-filtres__option" });
          lbl.appendChild(el("span", undefined, LIBELLES_FORMAT_CORRIGE[format]));
          const cb = el("input", { type: "checkbox" });
          cb.checked = brouillon.formatsCorrige?.includes(format) ?? false;
          cb.addEventListener("change", () => {
            const formats = (brouillon.formatsCorrige ?? []).filter((item) => item !== format);
            if (cb.checked) formats.push(format);
            majBrouillon({ ...brouillon, formatsCorrige: formats });
          });
          lbl.appendChild(cb);
          fsFmt.appendChild(lbl);
        }
        fs.appendChild(fsFmt);
      }
      corps.appendChild(fs);
    } else if (rubrique === "matiere" && !complets) {
      corps.appendChild(
        el(
          "p",
          { class: "texte-aide", role: "status" },
          aJour ? "Liste des épreuves indisponible pour le moment." : "Chargement des épreuves…",
        ),
      );
    } else {
      const cle = rubrique as CleFiltre;
      const options = menus[cle];
      const cochees = casesCochees(brouillon, cle, options);
      const choix = choixPanneau(cle, options, cochees);
      const visibles = choix.filter(({ libelle, valeur }) => correspondFiltreListe(libelle, valeur, rechercheListe));

      if (choix.length > 8) {
        const champ = el("input", {
          type: "search",
          class: "champ",
          placeholder: "Chercher dans la liste…",
          "aria-label": "Chercher dans la liste",
        });
        champ.value = rechercheListe;
        champ.addEventListener("input", () => {
          rechercheListe = champ.value;
          rendreContenu(false);
        });
        corps.appendChild(champ);
      }

      const fs = el("fieldset", { class: "panneau-filtres__choix" });
      fs.appendChild(el("legend", { class: "sr-only" }, libelleRubrique(cle, brouillon.famille)));
      if (visibles.length === 0) {
        fs.appendChild(el("p", { class: "texte-aide" }, choix.length ? "Aucun choix trouvé." : "Aucun choix disponible."));
      }
      for (const { valeur, libelle, nombre } of visibles) {
        const lbl = el("label", { class: "panneau-filtres__option" });
        lbl.appendChild(el("span", undefined, libelle));
        ajouterNombre(lbl, nombre);
        const cb = el("input", { type: "checkbox" });
        cb.checked = cochees.includes(valeur);
        cb.addEventListener("change", () => {
          const selection = cochees.filter((item) => item !== valeur);
          if (cb.checked) selection.push(valeur);
          majBrouillon(validerPanneau(brouillon, cle, selection));
        });
        lbl.appendChild(cb);
        fs.appendChild(lbl);
      }
      corps.appendChild(fs);
    }

    dialogue.appendChild(corps);

    // Pied
    const pied = el("footer", { class: "panneau-filtres__pied" });
    if (rubrique) {
      const btnValider = el("button", { type: "button", class: "capsule" }, "Valider la sélection");
      btnValider.addEventListener("click", () => changerRubrique(null));
      pied.appendChild(btnValider);
    } else {
      const btnEffacer = el("button", { type: "button", class: "bouton" }, "Effacer");
      btnEffacer.addEventListener("click", () => majBrouillon(effacerFiltres(brouillon)));
      pied.appendChild(btnEffacer);

      const libelleAfficher =
        total === null
          ? "Afficher les épreuves"
          : total === 1
            ? "Afficher 1 épreuve"
            : `Afficher ${total.toLocaleString("fr-FR")} épreuves`;
      const btnAfficher = el("button", { type: "button", class: "capsule", "aria-live": "polite" }, libelleAfficher);
      btnAfficher.addEventListener("click", () => {
        const cibleUrl = hrefFiltres(brouillon);
        fermer();
        window.location.assign(cibleUrl);
      });
      pied.appendChild(btnAfficher);
    }
    dialogue.appendChild(pied);

    if (focusTitre) {
      h2.focus();
    } else if (garderFocusRecherche) {
      const nouveauChamp = dialogue.querySelector<HTMLInputElement>('input[type="search"]');
      if (nouveauChamp) {
        nouveauChamp.focus();
        if (posCurseur !== null) nouveauChamp.setSelectionRange(posCurseur, posCurseur);
      }
    }
  };

  const ouvrir = (entree: RubriqueFiltre | null) => {
    fermer();
    brouillon = structuredClone(initial.etat);
    rubrique = entree;
    rechercheListe = "";
    mesure = undefined;

    const d = el("dialog", { class: "panneau-filtres", "aria-labelledby": "panneau-filtres-titre" });
    dialogue = d;
    d.addEventListener("close", () => {
      annulerFetch();
      if (dialogue === d) dialogue = null;
      d.remove();
    });
    d.addEventListener("click", (event) => {
      if (event.target !== d) return;
      const cadre = d.getBoundingClientRect();
      const dedans =
        event.clientX >= cadre.left &&
        event.clientX <= cadre.right &&
        event.clientY >= cadre.top &&
        event.clientY <= cadre.bottom;
      if (!dedans) d.close();
    });
    conteneur.appendChild(d);
    rendreContenu(false);
    d.showModal();
    d.querySelector<HTMLElement>("#panneau-filtres-titre")?.focus();
    planifierCompte(true);
  };

  conteneur.addEventListener("click", (event) => {
    const bouton = event.target instanceof Element ? event.target.closest<HTMLButtonElement>("[data-ouvrir-filtres]") : null;
    if (!bouton) return;
    const brut = bouton.dataset.ouvrirFiltres ?? "";
    ouvrir(brut ? (brut as RubriqueFiltre) : null);
  });
}

// ------------------------------------------------------------ Curseur synchronisé (/statistiques)

type SerieGrafanaClient = {
  libelle: string;
  couleur: string;
  pts: [number, number][];
};

type DonneesGrafanaClient = {
  debutMs: number;
  finMs: number;
  unite: string;
  decimales: number;
  series: SerieGrafanaClient[];
  evenements: { tsMs: number; type: "deploy" | "restart" | "oom" }[];
};

type PanneauGrafana = {
  groupe: string;
  zone: HTMLElement;
  curseur: SVGLineElement;
  bulle: HTMLElement;
  donnees: DonneesGrafanaClient;
};

const LIBELLES_EV_CLIENT: Record<"deploy" | "restart" | "oom", string> = {
  deploy: "Déploiement",
  restart: "Redémarrage",
  oom: "OOM (mémoire saturée)",
};

function pointLePlusProche(pts: [number, number][], cibleMs: number): [number, number] | null {
  if (pts.length === 0) return null;
  let lo = 0;
  let hi = pts.length - 1;
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (pts[mid]![0] < cibleMs) lo = mid + 1;
    else hi = mid;
  }
  const droite = pts[lo]!;
  if (lo === 0) return droite;
  const gauche = pts[lo - 1]!;
  return Math.abs(cibleMs - gauche[0]) <= Math.abs(droite[0] - cibleMs) ? gauche : droite;
}

function fmtUtcBulle(tsMs: number): string {
  const d = new Date(tsMs);
  const mois = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."];
  const p2 = (n: number) => (n < 10 ? `0${n}` : String(n));
  return `${d.getUTCDate()} ${mois[d.getUTCMonth()]} ${p2(d.getUTCHours())}:${p2(d.getUTCMinutes())} UTC`;
}

function creerEl<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  attrs: Record<string, string>,
  ...enfants: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const noeud = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) noeud.setAttribute(k, v);
  for (const e of enfants) noeud.append(e);
  return noeud;
}

function initGraphiquesTemporels(): void {
  const noeuds = document.querySelectorAll<HTMLElement>("[data-grafana-panneau]");
  if (noeuds.length === 0) return;

  const parGroupe = new Map<string, PanneauGrafana[]>();
  for (const noeud of noeuds) {
    const script = noeud.querySelector<HTMLScriptElement>("script[data-grafana-serie]");
    const zone = noeud.querySelector<HTMLElement>("[data-grafana-zone]");
    const curseur = noeud.querySelector<SVGLineElement>("[data-grafana-curseur]");
    const bulle = noeud.querySelector<HTMLElement>("[data-grafana-bulle]");
    if (!script?.textContent || !zone || !curseur || !bulle) continue;
    let donnees: DonneesGrafanaClient;
    try {
      donnees = JSON.parse(script.textContent) as DonneesGrafanaClient;
    } catch {
      continue;
    }
    const groupe = noeud.dataset.grafanaGroupe || "defaut";
    const panneau: PanneauGrafana = { groupe, zone, curseur, bulle, donnees };
    const liste = parGroupe.get(groupe) ?? [];
    liste.push(panneau);
    parGroupe.set(groupe, liste);
  }

  const afficherInstant = (panneau: PanneauGrafana, cibleMs: number, avecBulle: boolean): void => {
    const { debutMs, finMs, unite, decimales, series, evenements } = panneau.donnees;
    const span = Math.max(1, finMs - debutMs);
    const ratio = Math.max(0, Math.min(1, (cibleMs - debutMs) / span));
    const xSvg = (ratio * 1000).toFixed(1);
    panneau.curseur.setAttribute("x1", xSvg);
    panneau.curseur.setAttribute("x2", xSvg);
    panneau.curseur.setAttribute("visibility", "visible");

    if (!avecBulle) {
      panneau.bulle.hidden = true;
      return;
    }

    let tsAffiche = cibleMs;
    const lignes: { libelle: string; couleur: string; texte: string }[] = [];
    for (const s of series) {
      const proche = pointLePlusProche(s.pts, cibleMs);
      if (!proche) continue;
      tsAffiche = proche[0];
      const val = proche[1].toLocaleString("fr-FR", { maximumFractionDigits: decimales });
      lignes.push({ libelle: s.libelle, couleur: s.couleur, texte: unite ? `${val} ${unite}` : val });
    }
    if (lignes.length === 0) {
      panneau.bulle.hidden = true;
      return;
    }

    panneau.bulle.replaceChildren();
    panneau.bulle.appendChild(creerEl("div", { class: "grafana-bulle__heure" }, fmtUtcBulle(tsAffiche)));
    for (const l of lignes) {
      const pastille = creerEl("span", {
        class: "inline-block size-2 shrink-0 rounded-sm",
        "aria-hidden": "true",
      });
      pastille.style.background = l.couleur;
      const nom = creerEl("span", { class: "grafana-bulle__nom" }, pastille, l.libelle);
      panneau.bulle.appendChild(creerEl("div", { class: "grafana-bulle__ligne" }, nom, creerEl("strong", {}, l.texte)));
    }
    const tolMs = Math.max(600_000, span * 0.025);
    const evProche = evenements.find((e) => Math.abs(e.tsMs - tsAffiche) <= tolMs);
    if (evProche) {
      panneau.bulle.appendChild(
        creerEl("div", { class: "grafana-bulle__evenement" }, `${LIBELLES_EV_CLIENT[evProche.type]} (${fmtUtcBulle(evProche.tsMs)})`),
      );
    }

    // Place la bulle à droite du curseur sur la moitié gauche, et à gauche sinon.
    if (ratio > 0.55) {
      panneau.bulle.style.left = "";
      panneau.bulle.style.right = `${Math.max(4, (1 - ratio) * 100 + 2)}%`;
    } else {
      panneau.bulle.style.right = "";
      panneau.bulle.style.left = `${Math.max(4, ratio * 100 + 2)}%`;
    }
    panneau.bulle.hidden = false;
  };

  for (const [, liste] of parGroupe) {
    const masquerGroupe = () => {
      for (const p of liste) {
        p.curseur.setAttribute("visibility", "hidden");
        p.bulle.hidden = true;
      }
    };
    for (const panneau of liste) {
      const surDeplacement = (clientX: number) => {
        const rect = panneau.zone.getBoundingClientRect();
        if (rect.width <= 0) return;
        const ratio = Math.max(0, Math.min(1, (clientX - rect.left) / rect.width));
        const cibleMs = panneau.donnees.debutMs + ratio * (panneau.donnees.finMs - panneau.donnees.debutMs);
        for (const autre of liste) {
          afficherInstant(autre, cibleMs, autre === panneau);
        }
      };
      panneau.zone.addEventListener("pointermove", (e) => surDeplacement(e.clientX));
      panneau.zone.addEventListener("pointerdown", (e) => surDeplacement(e.clientX));
      panneau.zone.addEventListener("pointerleave", masquerGroupe);
    }
  }
}

// ------------------------------------------------------------ Initialisation

function demarrer(): void {
  initTheme();
  initMenuLateral();
  initMenusDetails();
  initActionsCopiePartage();
  initFiltresCatalogue();
  initGraphiquesTemporels();

  // Chargement différé : KaTeX n'est importé que sur les pages contenant un document à formules.
  if (document.querySelector("[data-copie-viewer]")) {
    void import("./katex-client.ts");
  }
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", demarrer, { once: true });
} else {
  demarrer();
}
