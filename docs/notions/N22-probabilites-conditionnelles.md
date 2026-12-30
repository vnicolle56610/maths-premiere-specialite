---
title: Probabilités conditionnelles
description: Cours et exercices de Première spécialité pour calculer avec des probabilités conditionnelles et des arbres pondérés.
---

# N22 — Probabilités conditionnelles

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N21-exponentielle-ii/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N21 — Exponentielle II : modèles</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N23-independance-arbres/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N23 — Indépendance et arbres</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N22_PROBABILITES_CONDITIONNELLES.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N22-probabilites-conditionnelles/">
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

Les probabilités conditionnelles permettent de calculer une probabilité en tenant compte d'une information déjà connue. On cherche par exemple la probabilité qu'un événement B se réalise sachant qu'un événement A est déjà réalisé. Les arbres pondérés permettent de représenter simplement ce type de situation.

## Objectifs

!!! objectifs ""

    - Lire et compléter un arbre pondéré.
    - Calculer une probabilité conditionnelle.
    - Utiliser les intersections d'événements dans un raisonnement.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N22 — Probabilités conditionnelles](../cours/COURS_N22_PROBABILITES_CONDITIONNELLES.pdf)
- [TD N22 — Probabilités conditionnelles](../td/TD_N22_PROBABILITES_CONDITIONNELLES.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N22 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N22-probabilites-conditionnelles.md)
<!-- AUTOMATISMES-WEB:END -->

<!-- PARCOURS-GUIDE:START -->
### Parcours guidé

Des fiches pour reprendre la notion en autonomie : à la maison, après une absence ou avant une évaluation. Chaque bloc commence par un **exemple résolu**. Les réponses sont imprimées **à l'envers** dans les cadres « Je vérifie » : répondre d'abord, retourner la feuille ensuite. En cas d'erreur, relire le cadre « Dans mon cours ».

**Pour réviser** : pour chaque bloc, tenter d'abord la dernière question sans aide. Si elle est réussie, passer au bloc suivant ; sinon, lire l'exemple résolu et faire tout le bloc. Terminer par les exercices du TD indiqués à côté des questions.

- 📝 [Fiche 1 — Probabilités et tableau croisé](../parcours-guide/PARCOURS_GUIDE_N22_FICHE_1.pdf) : Lire une probabilité, une intersection et une probabilité conditionnelle dans un tableau, puis utiliser la formule.
- 📝 [Fiche 2 — Construire et utiliser un arbre pondéré](../parcours-guide/PARCOURS_GUIDE_N22_FICHE_2.pdf) : Construire un arbre à partir d'un texte, calculer la probabilité d'un chemin, puis utiliser la formule des probabilités totales.
- 📝 [Fiche 3 — Inverser un conditionnement](../parcours-guide/PARCOURS_GUIDE_N22_FICHE_3.pdf) : Traduire une question par la bonne notation, calculer une probabilité conditionnelle inverse, puis commenter le résultat.
- 📝 [Fiche passerelle — Choisir et décider](../parcours-guide/PARCOURS_GUIDE_N22_FICHE_4.pdf) : Utiliser un arbre à trois branches, retrouver une donnée manquante, puis choisir seul une représentation et décider.

À la maison, ignorer les cases « STOP ». Faire le ticket de sortie seul, à la fin, puis l'apporter au cours suivant pour le faire vérifier.
<!-- PARCOURS-GUIDE:END -->

## Notions essentielles

!!! essentiel ""

    Si P(A)>0, la probabilité de B sachant A se note P<sub>A</sub>(B).

    On a alors :

    **P(A ∩ B) = P(A) × P<sub>A</sub>(B)**

    Dans un arbre pondéré, les probabilités inscrites sur les branches de deuxième niveau sont des probabilités conditionnelles. La probabilité d'un chemin s'obtient en multipliant les probabilités inscrites sur ses branches.

## Exemple

!!! exemple ""

    Si P(A)=0,4 et P<sub>A</sub>(B)=0,25, alors :

    **P(A ∩ B) = 0,4 × 0,25 = 0,10**

    La probabilité que A et B se réalisent est donc égale à 0,10.

## Repère historique — Comment une information modifie-t-elle une probabilité ?

!!! historique ""

    Thomas Bayes, mémoire publié par Richard Price, 1763
    {: .frise data-annee="1763" }

    Au XVIIIe siècle, Thomas Bayes étudie comment tirer une information probabiliste d’observations. Son mémoire, communiqué après sa mort par Richard Price en 1763, devient un jalon de l’histoire de l’inférence probabiliste. Les probabilités conditionnelles du cours fournissent un langage actuel pour distinguer une probabilité initiale d’une probabilité calculée lorsqu’une information est connue.

    **Le lien avec le cours :** prenons un exemple moderne. Une boîte contient trois jetons rouges et deux bleus, tous indiscernables au toucher. On en tire deux sans remise. Notons `A` l’événement « le premier jeton est rouge » et `B` l’événement « le second est rouge ». On a `P(A) = 3/5` et `P_A(B) = 2/4`, car après un premier rouge, il reste deux rouges parmi quatre jetons.

    La probabilité d’obtenir deux rouges vaut donc `(3/5) × (2/4) = 3/10`. L’arbre pondéré organise ces informations successives. Cet exemple illustre le conditionnement, sans reproduire le problème historique de Bayes.

    *Source : [Université de Cambridge — Bayes’ probability, Statistics 1B Interludes](https://www.statslab.cam.ac.uk/Dept/People/djsteaching/interlude-6-bayesian.pdf) (PDF en anglais).*

## Voir aussi

- PROLONGEMENT : [N23](N23-independance-arbres.md) (L’indépendance prolonge les calculs conditionnels.)
