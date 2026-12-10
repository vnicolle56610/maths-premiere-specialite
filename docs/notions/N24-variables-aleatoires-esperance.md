---
title: Variables aléatoires et espérance
description: Cours et exercices de Première spécialité pour définir une variable aléatoire, sa loi et son espérance.
---

# N24 — Variables aléatoires et espérance

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N23-independance-arbres/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N23 — Indépendance et arbres</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N25-syntheses-automatismes/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N25 — Synthèses et automatismes</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N24_VARIABLES_ALEATOIRES_ESPERANCE.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N24-variables-aleatoires-esperance/">
      <strong>Je m’entraîne</strong>
      <span class="notion-work-advice">Essayer une série courte, puis vérifier ma réponse.</span>
      <span class="notion-work-action">Lancer un entraînement <span aria-hidden="true">→</span></span>
    </a>
  </div>
</nav>
<!-- CHOIX-RESSOURCES:END -->

Les variables aléatoires transforment une expérience en valeurs numériques. Cette notion installe la loi de probabilité, l’espérance et l’interprétation d’un gain moyen. Elle sert à modéliser des jeux, décisions et situations aléatoires simples.

## Objectifs

!!! objectifs ""

    - Définir une variable aléatoire et sa loi.
    - Calculer et interpréter une espérance.
    - Résoudre un problème de décision avec un modèle probabiliste.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N24 — Variables aléatoires et espérance](../cours/COURS_N24_VARIABLES_ALEATOIRES_ESPERANCE.pdf)
- [TD N24 — Variables aléatoires et espérance](../td/TD_N24_VARIABLES_ALEATOIRES_ESPERANCE.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N24 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N24-variables-aleatoires-esperance.md)
<!-- AUTOMATISMES-WEB:END -->

## Notions essentielles

!!! essentiel ""

    Une **variable aléatoire réelle** `X` est une fonction qui associe un nombre réel à chaque issue d'une expérience aléatoire. Si `X` prend les valeurs `x₁,...,xₙ` avec les probabilités `p₁,...,pₙ`, sa **loi de probabilité** vérifie `p₁+p₂+...+pₙ=1`.

    L'**espérance** de `X` est `E(X) = x₁p₁+x₂p₂+...+xₙpₙ`. Ce n'est pas forcément une valeur prise par `X` : elle s'interprète comme une moyenne à long terme, jamais comme un résultat garanti pour une seule expérience. Pour tous réels `a` et `b` : `E(aX+b) = a×E(X)+b`.

    La **variance** de `X` est `V(X) = Σ pᵢ(xᵢ-E(X))²`, et son **écart-type** est `σ(X)=√V(X)`. La formule de König-Huygens donne `V(X) = E(X²) - (E(X))²`, plus pratique en calcul. Une variance n'est jamais négative.

    Lorsqu'on répète l'expérience un grand nombre de fois, la moyenne observée sur l'échantillon se rapproche de `E(X)`, sans jamais lui être exactement égale sur un échantillon fini.

## Exemple

!!! exemple ""

    Une variable aléatoire `X` prend les valeurs `-1`, `1` et `4` avec les probabilités `0,5`, `0,3` et `0,2`.

    `E(X) = (-1)×0,5 + 1×0,3 + 4×0,2 = -0,5+0,3+0,8 = 0,6`

    En moyenne, sur un grand nombre de répétitions, `X` vaut `0,6`.

## Repère historique — Comment donner une valeur à un gain incertain ?

!!! historique ""

    Christiaan Huygens, traité sur les jeux de hasard, 1657
    {: .frise data-annee="1657" }

    En 1657, Christiaan Huygens publie un traité sur les jeux de hasard dans lequel il formule le concept d’espérance. Une question centrale est de donner une valeur à une situation où plusieurs gains sont possibles. Cette démarche prépare le calcul actuel d’une moyenne pondérée par les probabilités.

    **Le lien avec le cours :** dans un jeu moderne, une pièce équilibrée donne un gain brut de 4 unités pour pile et de 0 pour face. Si `X` désigne ce gain, alors `E(X) = 4 × 0,5 + 0 × 0,5 = 2`. Avec une mise de 2 unités, le gain net `G = X − 2` a pour espérance zéro : le jeu est équitable au sens de l’espérance.

    Cela ne signifie pas que chaque partie se termine sans gain ni perte : `G` vaut 2 ou −2. L’espérance décrit le gain moyen du modèle, tandis que la dispersion renseigne sur les écarts possibles autour de cette moyenne.

    *Source : [Bibliothèque de l’ETH Zurich — From games of chance to probability theory](https://library.ethz.ch/en/collections-and-archives/platforms/virtual-exhibitions/Its-all-math-and-games/game-types/from-games-of-chance-to-probability-theory.html) (en anglais).*

## Voir aussi

- PRÉREQUIS : [N22](N22-probabilites-conditionnelles.md) (Les probabilités de base alimentent la loi.)
