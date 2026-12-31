---
title: Géométrie repérée
description: Cours et exercices de Première spécialité pour résoudre des problèmes dans un repère avec droites, cercles et distances.
---

# N19 — Géométrie repérée

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N18-produit-scalaire-ii/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N18 — Produit scalaire II</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N20-fonction-exponentielle/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N20 — Fonction exponentielle I</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N19_GEOMETRIE_REPEREE.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N19-geometrie-reperee/">
      <strong>Je m’entraîne</strong>
      <span class="notion-work-advice">Essayer une série courte, puis vérifier ma réponse.</span>
      <span class="notion-work-action">Lancer un entraînement <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="#parcours-guide">
      <strong>Je reprends les bases</strong>
      <span class="notion-work-advice">Choisir une fiche avec un exemple résolu.</span>
      <span class="notion-work-action">Voir les fiches guidées <span aria-hidden="true">→</span></span>
    </a>
  </div>
</nav>
<!-- CHOIX-RESSOURCES:END -->

La géométrie repérée rassemble les outils de coordonnées, droites, distances et produit scalaire. Les exercices demandent de choisir une représentation, de calculer avec précision et de conclure géométriquement. Cette synthèse prépare les problèmes mêlant plusieurs méthodes.

## Objectifs

!!! objectifs ""

    - Modéliser une configuration dans un repère.
    - Calculer distances, milieux, droites ou orthogonalités.
    - Rédiger une conclusion géométrique à partir de calculs.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N19 — Géométrie repérée](../cours/COURS_N19_GEOMETRIE_REPEREE.pdf)
- [TD N19 — Géométrie repérée](../td/TD_N19_GEOMETRIE_REPEREE.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N19 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N19-geometrie-reperee.md)
<!-- AUTOMATISMES-WEB:END -->

<!-- PARCOURS-GUIDE:START -->
### Parcours guidé

Des fiches pour reprendre la notion en autonomie : à la maison, après une absence ou avant une évaluation. Chaque bloc commence par un **exemple résolu**. Les réponses sont imprimées **à l'envers** dans les cadres « Je vérifie » : répondre d'abord, retourner la feuille ensuite. En cas d'erreur, relire le cadre « Dans mon cours ».

**Pour réviser** : pour chaque bloc, tenter d'abord la dernière question sans aide. Si elle est réussie, passer au bloc suivant ; sinon, lire l'exemple résolu et faire tout le bloc. Terminer par les exercices du TD indiqués à côté des questions.

- 📝 [Fiche 1 — Droite et vecteur normal](../parcours-guide/PARCOURS_GUIDE_N19_FICHE_1.pdf) : Lire un vecteur normal, écrire une équation de droite, tester si un point est sur une droite.
- 📝 [Fiche 2 — Perpendiculaire et projeté orthogonal](../parcours-guide/PARCOURS_GUIDE_N19_FICHE_2.pdf) : Écrire une équation d'une perpendiculaire, calculer les coordonnées d'un projeté orthogonal, trouver une médiatrice.
- 📝 [Fiche 3 — Équation de cercle](../parcours-guide/PARCOURS_GUIDE_N19_FICHE_3.pdf) : Écrire une équation de cercle, lire son centre et son rayon, tester si un point est sur un cercle.
- 📝 [Fiche 4 — Reconnaître un cercle](../parcours-guide/PARCOURS_GUIDE_N19_FICHE_4.pdf) : Compléter un carré, trouver le centre et le rayon à partir d'une équation développée, conclure.
- 📝 [Fiche passerelle — Choisir la bonne équation](../parcours-guide/PARCOURS_GUIDE_N19_FICHE_5.pdf) : Trouver le cercle de diamètre [AB], couper un cercle par une droite, puis résoudre seul un problème.

À la maison, ignorer les cases « STOP ». Faire le ticket de sortie seul, à la fin, puis l'apporter au cours suivant pour le faire vérifier.
<!-- PARCOURS-GUIDE:END -->

## Notions essentielles

!!! essentiel ""

    Dans un repère orthonormé, si une droite `d` a pour équation `ax+by+c=0`, alors `n⃗(a ; b)` est un vecteur normal à `d`, et un point `M(x ; y)` appartient à `d` si et seulement si `ax+by+c=0`.

    Le **projeté orthogonal** de `M` sur `d` est le point `H∈d` tel que `(MH)⊥d` — c'est aussi le point de `d` le plus proche de `M`.

    Le cercle de centre `Ω(a ; b)` et de rayon `r>0` a pour équation `(x-a)²+(y-b)²=r²`. Une équation de la forme `x²+y²+αx+βy+γ=0` se ramène à cette forme en complétant les carrés ; l'ensemble n'est un cercle que si le carré du rayon obtenu est strictement positif.

    Pour étudier une configuration dans un repère : identifier les objets (points, droites, cercles), choisir l'outil adapté (vecteurs, produit scalaire, équations, projection), effectuer les calculs, puis conclure géométriquement.

## Exemple

!!! exemple ""

    Le cercle de centre `Ω(3 ; -2)` et de rayon `4` a pour équation `(x-3)²+(y+2)²=16`.

    Le point `A(7 ; -2)` appartient à ce cercle, car `(7-3)² + (-2+2)² = 16`.

## Repère historique — Pourquoi chercher les intersections de deux courbes ?

!!! historique ""

    Pierre de Fermat, Toulouse, XVIIe siècle
    {: .frise data-annee="1640" data-etiquette="XVIIe s." }

    Au XVIIe siècle, Fermat utilise des courbes pour résoudre des problèmes géométriques et algébriques. Il montre notamment comment certaines équations peuvent se résoudre à l’aide des intersections d’une parabole et d’un cercle. Cette approche permet de passer d’une relation entre nombres à une construction géométrique, puis de revenir au calcul.

    **Le lien avec le cours :** avec nos notations actuelles, cherchons les points communs au cercle `x² + y² = 25` et à la droite `y = 3`. Remplacer `y` par 3 donne `x² + 9 = 25`, donc `x = −4` ou `x = 4`. Les deux points d’intersection sont `(−4 ; 3)` et `(4 ; 3)`.

    Pour vérifier la réponse, leurs coordonnées doivent satisfaire les deux équations. Cet exemple réunit plusieurs outils de l’année : équation de cercle, équation de droite et résolution algébrique. Le dessin aide à prévoir les intersections ; le calcul permet de les déterminer exactement et de justifier la conclusion.

    *Source : [Dictionary of Scientific Biography — Pierre de Fermat, texte hébergé par l’université de St Andrews](https://mathshistory.st-andrews.ac.uk/DSB/Fermat.pdf) (PDF en anglais).*

## Voir aussi

- PRÉREQUIS : [N15](N15-droites-equations.md) (Les équations de droites sont fréquemment utilisées.)
- PRÉREQUIS : [N18](N18-produit-scalaire-ii.md) (Le produit scalaire complète les outils.)
