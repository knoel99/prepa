# Revue — X PC — Physique A 2021

## Périmètre

Relecture des 31 questions de l’épreuve « Imagerie par tomographie photoacoustique », du formulaire et des deux versions du corrigé. Le brut présent au départ s’arrêtait à Q12. Les réponses Q1 à Q12 ont été vérifiées et complétées, puis Q13 à Q31, le guidé et la revue ont été rédigés. Les appréciations pédagogiques s’appuient sur le sujet, le formulaire et les calculs.

## Énoncé et figures

L’extraction textuelle conserve les légendes des figures, les questions et une partie des symboles. Les données graphiques ci-dessous ont été vérifiées dans le PDF local du même sujet. Les pages indiquées sont celles du fichier PDF, couverture comprise.

| Questions | Constat | Traitement dans les corrigés |
| --- | --- | --- |
| Q1 | Le diagramme et la fraction de la constante de Planck sont illisibles dans le texte extrait. | La figure 1, page PDF 4, indique une transition de $1{,}45$ à $0{,}20\,\mathrm{eV}$. Le PDF imprime $h\simeq(20/3)\times10^{-34}\,\mathrm{J\,s}$. La fraction a été rétablie dans le calcul. |
| Q3, Q6 | Les courbes d’absorption de la figure 2 manquent dans l’extraction. La question ne fixe aucun seuil pour délimiter la fenêtre. | La page PDF 4 justifie le voisinage de $1\,\mu\mathrm m$ et le faible dépôt optique dans l’eau à l’échelle de la nanoparticule. Les bornes approchées de la fenêtre dépendent du niveau d’absorption retenu. |
| Q17–Q18 | La forme du signal et les graduations de la figure 3 ne figurent pas dans le texte. | La page PDF 7 donne deux extrema proches de $\pm3\,\mathrm{kPa}$, séparés d’environ $5\,\mathrm{ns}$. La fréquence est estimée en assimilant cet écart à une demi-période caractéristique. La largeur et l’amplitude du tracé au capteur découlent de cette lecture et du modèle sphérique. |
| Q24 | Le schéma de visée est absent du texte extrait, alors qu’il fixe le signe du décalage. | La page PDF 8 montre la nanoparticule s’éloignant de la sonde dans la configuration dessinée. Le décalage y est négatif. |
| Q29 | Le texte imprimé à la page PDF 8 omet le facteur $\Delta P$ au numérateur de la définition de Darcy–Weisbach. L’expression imprimée a une unité inverse de pression. | L’encadré de la figure 4, page PDF 9, rétablit $\xi=2D\Delta P/(\rho\bar v^2L)$. Cette définition adimensionnelle mène à $64/\mathrm{Re}$. |
| Q30 | Le diagramme de Moody est absent de l’extraction. Le Reynolds de l’aorte se situe près de la transition. | Sur la page PDF 9, la branche turbulente de conduite lisse donne $\xi$ de l’ordre de $0{,}04$. La perte de charge correspondante dépend du régime et de l’hypothèse de paroi lisse. |

## Hypothèses et contrôles de fond

- **Q2–Q4.** La liste des harmoniques suit le modèle quadratique idéal. La puissance crête de Q4 utilise la surface du disque central d’Airy, une irradiance moyenne sur cette surface et une durée équivalente d’impulsion. Le profil spatial et le profil temporel du faisceau détermineraient une estimation plus détaillée.
- **Q8, Q11–Q12.** Les temps $80\,\mathrm{ps}$ et $80\,\mathrm{ns}$ sont des temps de diffusion sur une longueur $a$. Le calcul donne une pénétration thermique d’environ $25\,\mathrm{nm}$ pendant l’impulsion. Le profil en fonction de $r$ est donné pour une marche de température à l’interface et, par superposition, pour une évolution de surface quelconque dans le modèle linéaire. L’amplitude réelle demanderait la puissance absorbée et l’évolution thermique de l’interface.
- **Q16–Q23.** La propagation retenue est sphérique, sans absorption ni réponse instrumentale, et appliquée dès la surface pour estimer l’amplitude de Q18. Le signal de Q17 est transitoire et sa fréquence caractéristique approximative. La résolution de Q20 porte sur un écart de distances au capteur et dépend de la largeur temporelle retenue. Q23 donne le délai exact pour un nombre quelconque d’éléments et précise la condition de l’estimation numérique avec un élément central ou un réseau dense.
- **Q25–Q31.** Le Doppler donne une vitesse locale. Les applications numériques utilisent cette mesure comme estimation de la vitesse moyenne, faute de profil mesuré ou de position radiale chiffrée. Dans le capillaire, la résistance issue de Poiseuille est indépendante de ce choix. L’aorte est représentée par une conduite rigide au point de fonctionnement considéré.
- **Q27–Q28.** L’expression « irrotationnel selon l’axe » est comprise comme une vorticité axiale nulle. Le profil de Poiseuille possède une vorticité azimutale. Imposer un rotationnel totalement nul avec adhérence à la paroi donnerait un fluide immobile, incompatible avec une différence de pression non nulle. L’écoulement est considéré pleinement développé dans le capillaire long.
- **Q31.** Le nombre de capillaires est obtenu en égalant deux résistances hydrauliques selon le montage idéalisé demandé. Il s’agit d’un ordre de grandeur propre à cette hypothèse.

**Couverture.** Les deux versions traitent Q1 à Q31, dans l’ordre du sujet. Le guidé fournit des indications avant chaque solution et les résultats quantitatifs concordent avec le brut.
