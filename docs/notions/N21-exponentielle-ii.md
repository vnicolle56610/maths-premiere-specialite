---
title: "Exponentielle II : modèles"
description: Cours et exercices de Première spécialité pour utiliser l’exponentielle dans des modèles et équations.
---

# N21 — Exponentielle II : modèles

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N20-fonction-exponentielle/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N20 — Fonction exponentielle I</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N22-probabilites-conditionnelles/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N22 — Probabilités conditionnelles</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N21_EXPONENTIELLE_II.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N21-exponentielle-ii/">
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

Cette notion prolonge l’exponentielle dans les modèles d’évolution. Les ressources travaillent les équations, les inéquations simples, les variations et l’interprétation de situations concrètes. L’objectif est de relier calcul, graphique et modélisation.

## Objectifs

!!! objectifs ""

    - Résoudre des équations simples avec l’exponentielle.
    - Étudier des variations impliquant l’exponentielle.
    - Interpréter un modèle exponentiel.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N21 — Exponentielle II : modèles](../cours/COURS_N21_EXPONENTIELLE_II.pdf)
- [TD N21 — Exponentielle II : modèles](../td/TD_N21_EXPONENTIELLE_II.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N21 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N21-exponentielle-ii.md)
<!-- AUTOMATISMES-WEB:END -->

<!-- PARCOURS-GUIDE:START -->
### Parcours guidé

Des fiches pour reprendre la notion en autonomie : à la maison, après une absence ou avant une évaluation. Chaque bloc commence par un **exemple résolu**. Les réponses sont imprimées **à l'envers** dans les cadres « Je vérifie » : répondre d'abord, retourner la feuille ensuite. En cas d'erreur, relire le cadre « Dans mon cours ».

**Pour réviser** : pour chaque bloc, tenter d'abord la dernière question sans aide. Si elle est réussie, passer au bloc suivant ; sinon, lire l'exemple résolu et faire tout le bloc. Terminer par les exercices du TD indiqués à côté des questions.

- 📝 [Fiche 1 — Écrire et interpréter un modèle exponentiel](../parcours-guide/PARCOURS_GUIDE_N21_FICHE_1.pdf) : Écrire un modèle par étapes à partir d'un pourcentage ; lire et utiliser un modèle continu ; choisir entre les deux.
- 📝 [Fiche 2 — Chercher un seuil](../parcours-guide/PARCOURS_GUIDE_N21_FICHE_2.pdf) : Trouver quand une quantité dépasse un seuil : avec un tableau, sur un graphique, puis avec un programme.
- 📝 [Fiche passerelle — Passer du discret au continu](../parcours-guide/PARCOURS_GUIDE_N21_FICHE_3.pdf) : Relier une suite géométrique et une fonction exponentielle, retrouver un pourcentage, puis comparer deux modèles.

À la maison, ignorer les cases « STOP ». Faire le ticket de sortie seul, à la fin, puis l'apporter au cours suivant pour le faire vérifier.
<!-- PARCOURS-GUIDE:END -->

## Notions essentielles

!!! essentiel ""

    Un **modèle discret** d'évolution exponentielle s'écrit `u_n=C×q^n`, où `C` est la valeur initiale et `q>0` le coefficient multiplicateur à chaque étape. Une hausse de `t %` par étape correspond à `q=1+t/100` ; une baisse à `q=1-t/100`.

    Un **modèle continu** est une fonction `f(t)=C×e^(kt)`, avec `C>0`. Si `k>0`, `f` est croissante ; si `k<0`, `f` est décroissante. On a toujours `f′(t) = k×f(t)` : la vitesse d'évolution est proportionnelle à la quantité présente.

    Si `q>0` et si `k` vérifie `e^k=q`, alors pour tout entier `n`, `q^n=e^(kn)` : la suite `u_n=C×q^n` s'écrit aussi `u_n=C×e^(kn)`, ce qui relie modèle discret et modèle continu.

    Pour chercher un seuil, on calcule les termes ou valeurs successives jusqu'à dépasser (ou atteindre) le seuil fixé — en distinguant bien une condition stricte d'une condition large.

## Exemple

!!! exemple ""

    Une population de bactéries est modélisée par `N(t)=500×e^(0,18t)`, `t` en heures.

    On a `N(0)=500`, et `N′(t)=0,18×N(t)` : la vitesse instantanée d'évolution est proportionnelle à la population présente.

## Repère historique — Une population peut-elle croître indéfiniment au même rythme ?

!!! historique ""

    Thomas Robert Malthus, *Essai sur le principe de population*, 1798
    {: .frise data-annee="1798" }

    Dans son essai sur la population publié en 1798, Thomas Robert Malthus oppose une croissance géométrique de la population, en l’absence de freins, à une progression arithmétique des ressources alimentaires. Ce raisonnement historique met en évidence l’effet d’une multiplication répétée. Ses hypothèses et ses conclusions ont été discutées ; il ne constitue pas une loi universelle d’évolution des populations.

    **Le lien avec le cours :** une suite `uₙ = C × qⁿ` représente une évolution à coefficient multiplicateur constant. Dans un modèle continu actuel, `N(t) = C × e^(kt)` vérifie `N′(t) = k × N(t)` : la vitesse de croissance est proportionnelle à la quantité présente.

    Pour `k > 0`, le quotient `N(t+1)/N(t) = e^k` reste constant. La croissance absolue devient pourtant de plus en plus grande. Le choix de ce modèle demande donc de préciser les hypothèses et la période sur laquelle elles sont plausibles, notamment lorsque les ressources sont limitées.

    *Source : [Jesus College, université de Cambridge — Thomas Robert Malthus](https://www.jesus.cam.ac.uk/college/about-us/history/people-note/thomas-robert-malthus) (en anglais).*

## Voir aussi

- PRÉREQUIS : [N20](N20-fonction-exponentielle.md) (Les propriétés de base sont indispensables.)
