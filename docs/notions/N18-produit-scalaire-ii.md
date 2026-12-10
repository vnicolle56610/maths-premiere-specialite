---
title: Produit scalaire II
description: Cours et exercices de Première spécialité pour utiliser identités, théorème d’Al-Kashi et lieux de points.
---

# N18 — Produit scalaire II

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N17-produit-scalaire-i/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N17 — Produit scalaire I</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N19-geometrie-reperee/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N19 — Géométrie repérée</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N18_PRODUIT_SCALAIRE_II.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N18-produit-scalaire-ii/">
      <strong>Je m’entraîne</strong>
      <span class="notion-work-advice">Essayer une série courte, puis vérifier ma réponse.</span>
      <span class="notion-work-action">Lancer un entraînement <span aria-hidden="true">→</span></span>
    </a>
  </div>
</nav>
<!-- CHOIX-RESSOURCES:END -->

Cette seconde partie du produit scalaire développe les identités utiles et les applications aux problèmes. Les ressources mobilisent Al-Kashi, les calculs de longueurs, les angles et certains lieux de points. On apprend à choisir une formule selon la configuration.

## Objectifs

!!! objectifs ""

    - Utiliser les identités du produit scalaire.
    - Appliquer le théorème d’Al-Kashi.
    - Résoudre des problèmes de géométrie avec un choix de formule.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N18 — Produit scalaire II](../cours/COURS_N18_PRODUIT_SCALAIRE_II.pdf)
- [TD N18 — Produit scalaire II](../td/TD_N18_PRODUIT_SCALAIRE_II.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N18 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N18-produit-scalaire-ii.md)
<!-- AUTOMATISMES-WEB:END -->

## Notions essentielles

!!! essentiel ""

    Pour tous vecteurs `u⃗` et `v⃗` : `‖u⃗+v⃗‖² = ‖u⃗‖² + 2×u⃗·v⃗ + ‖v⃗‖²` et `‖u⃗-v⃗‖² = ‖u⃗‖² - 2×u⃗·v⃗ + ‖v⃗‖²`.

    Dans un triangle `ABC`, avec `a=BC`, `b=AC`, `c=AB`, la **formule d'Al-Kashi** généralise Pythagore : `BC² = AB² + AC² - 2×AB×AC×cos(Â)`. Elle permet aussi de calculer un angle à partir des trois longueurs : `cos(Â) = (AB²+AC²-BC²) / (2×AB×AC)`.

    Pour deux points distincts `A` et `B`, l'ensemble des points `M` tels que `MA⃗·MB⃗=0` est le cercle de diamètre `[AB]` (`A` et `B` inclus) : cela revient à dire que le triangle `AMB` est rectangle en `M`.

## Exemple

!!! exemple ""

    Dans un triangle `ABC` avec `AB=6`, `AC=5` et `Â=60°` :

    `BC² = 6² + 5² - 2×6×5×cos 60° = 36+25-60×0,5 = 31`, donc `BC = √31`.

## Repère historique — Comment calculer au-delà du triangle rectangle ?

!!! historique ""

    Al-Kashi, *Clé de l’arithmétique*, Samarcande, 1427
    {: .frise data-annee="1427" }

    Au XVe siècle, Jamshid Al-Kashi travaille sur l’astronomie et sur des méthodes de calcul très précises. Sa *Clé de l’arithmétique*, achevée en 1427, traite notamment de la mesure des figures et répond aux besoins de calculateurs, d’astronomes et d’arpenteurs. Ce contexte rappelle que relier longueurs et angles permet de déterminer des mesures inconnues à partir de données accessibles.

    **Le lien avec le cours :** la formule appelée « formule d’Al-Kashi » dans ce chapitre s’écrit aujourd’hui `a² = b² + c² − 2bc × cos A`, où `A` est l’angle entre les côtés de longueurs `b` et `c`. L’écriture vectorielle du cours en fournit une démonstration moderne, sans attribuer ce langage à Al-Kashi.

    Si `A = 90°`, le cosinus est nul et l’on retrouve Pythagore. Pour un angle aigu, le terme soustrait est positif ; pour un angle obtus, il est négatif. La formule traite ainsi les triangles non rectangles et peut aussi servir à retrouver un angle lorsque les trois côtés sont connus.

    *Source : [Dictionary of Scientific Biography — Al-Kashi, texte hébergé par l’université de St Andrews](https://mathshistory.st-andrews.ac.uk/DSB/Al-Kashi.pdf) (PDF en anglais).*

## Voir aussi

- PRÉREQUIS : [N17](N17-produit-scalaire-i.md) (Les définitions du produit scalaire sont nécessaires.)
- PROLONGEMENT : [N19](N19-geometrie-reperee.md) (La géométrie repérée combine ces outils.)
