---
title: "Suites : définition et premiers raisonnements"
description: Cours et exercices de Première spécialité pour définir une suite, calculer des termes et raisonner par récurrence simple.
---

# N11 — Suites : définition et premiers raisonnements

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N10-variations-extremums/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N10 — Variations et extremums</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N12-suites-arithmetiques-geometriiques/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N12 — Suites arithmétiques et géométriques</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N11_SUITES_DEFINITION.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N11-suites-definition/">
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

Les suites décrivent des phénomènes discrets, étape par étape. Cette notion introduit les définitions explicites ou récurrentes, le calcul de termes et les premiers raisonnements sur le sens de variation. Elle prépare les suites arithmétiques, géométriques et les modèles discrets.

## Objectifs

!!! objectifs ""

    - Calculer des termes d’une suite.
    - Passer entre définition explicite et récurrente simple.
    - Étudier les premières propriétés d’une suite.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N11 — Suites : définition et premiers raisonnements](../cours/COURS_N11_SUITES_DEFINITION.pdf)
- [TD N11 — Suites : définition et premiers raisonnements](../td/TD_N11_SUITES_DEFINITION.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N11 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N11-suites-definition.md)
<!-- AUTOMATISMES-WEB:END -->

<!-- PARCOURS-GUIDE:START -->
### Parcours guidé

Des fiches pour reprendre la notion en autonomie : à la maison, après une absence ou avant une évaluation. Chaque bloc commence par un **exemple résolu**. Les réponses sont imprimées **à l'envers** dans les cadres « Je vérifie » : répondre d'abord, retourner la feuille ensuite. En cas d'erreur, relire le cadre « Dans mon cours ».

**Pour réviser** : pour chaque bloc, tenter d'abord la dernière question sans aide. Si elle est réussie, passer au bloc suivant ; sinon, lire l'exemple résolu et faire tout le bloc. Terminer par les exercices du TD indiqués à côté des questions.

- 📝 [Fiche 1 — Rangs et formule explicite](../parcours-guide/PARCOURS_GUIDE_N11_FICHE_1.pdf) : Identifier le rang de départ, calculer directement les termes et compléter un tableau de valeurs.
- 📝 [Fiche 2 — Calculer par récurrence](../parcours-guide/PARCOURS_GUIDE_N11_FICHE_2.pdf) : Calculer les termes successifs, reconnaître les modes de définition et dérouler un algorithme.
- 📝 [Fiche 3 — Représenter une suite](../parcours-guide/PARCOURS_GUIDE_N11_FICHE_3.pdf) : Lire un terme sur un nuage de points et construire les points de coordonnées (n ; u_n).
- 📝 [Fiche 4 — Motifs et situations](../parcours-guide/PARCOURS_GUIDE_N11_FICHE_4.pdf) : Compter des éléments sur un motif et modéliser une évolution simple par une suite.
- 📝 [Fiche 5 — Sens de variation](../parcours-guide/PARCOURS_GUIDE_N11_FICHE_5.pdf) : Comparer un terme au suivant, puis étudier le signe de u(n+1) - u(n) pour une suite définie par récurrence ou par une formule explicite.
- 📝 [Fiche passerelle — Choisir une méthode](../parcours-guide/PARCOURS_GUIDE_N11_FICHE_6.pdf) : Choisir, justifier et modéliser une suite pour retourner au TD commun.

À la maison, ignorer les cases « STOP ». Faire le ticket de sortie seul, à la fin, puis l'apporter au cours suivant pour le faire vérifier.
<!-- PARCOURS-GUIDE:END -->

## Notions essentielles

!!! essentiel ""

    Une suite numérique associe à chaque rang `n` un nombre noté `uₙ` ; on note la suite `(uₙ)`. Dans l'écriture `uₙ`, `n` est le rang et `uₙ` le terme de rang `n` ; le premier terme peut être `u₀` ou `u₁` selon l'énoncé.

    Une suite est définie par une **formule explicite** lorsque `uₙ` est donné directement en fonction de `n` : on peut alors calculer un terme sans connaître les précédents.

    Une suite est définie **par récurrence** lorsqu'on donne un terme initial et une relation permettant de calculer chaque terme à partir du précédent, par exemple `u₀` et `uₙ₊₁=2uₙ+3`. Sans terme initial, la suite n'est pas entièrement déterminée.

    Une suite `(uₙ)` peut être représentée par les points de coordonnées `(n ; uₙ)` : les abscisses étant des entiers, on obtient un nuage de points, pas une courbe continue.

## Exemple

!!! exemple ""

    Soit la suite définie pour tout `n∈ℕ` par `uₙ=2n²-3n+1`.

    `u₂ = 2×4 - 3×2 + 1 = 3` et `u₁₀ = 2×100 - 3×10 + 1 = 171`

    Avec une formule explicite, on calcule directement `u₁₀` sans passer par tous les termes précédents.

## Repère historique — Pourquoi les lapins de Fibonacci donnent-ils une suite ?

!!! historique ""

    Léonard de Pise (Fibonacci), *Liber abaci*, 1202
    {: .frise data-annee="1202" }

    Dans le *Liber abaci*, dont une première version date de 1202, Léonard de Pise, dit Fibonacci, propose un problème de reproduction de lapins. Le modèle suppose notamment que les couples ne meurent pas et qu’après une période de maturation, chaque couple donne naissance régulièrement à un nouveau couple. Ces hypothèses idéalisées permettent de compter la population mois après mois ; elles ne constituent pas une description biologique réaliste.

    **Le lien avec le cours :** dans une écriture actuelle commençant par `u₁ = 1` et `u₂ = 1`, le comptage conduit à `uₙ₊₂ = uₙ₊₁ + uₙ`. On obtient successivement `1, 1, 2, 3, 5, 8…` : chaque nouveau terme dépend des deux précédents.

    Cet exemple élargit la définition récurrente vue avec un seul terme précédent. Les deux valeurs initiales et la relation de calcul déterminent ici toute la suite. Définir une suite par récurrence explique comment construire ses termes ; cela se distingue d’une démonstration par récurrence.

    *Source : [Université Stony Brook — Fibonacci, présentation et traduction du problème des lapins par Tony Phillips](https://www.math.stonybrook.edu/~tony/archive/118s13/fibonacci.html) (en anglais).*

## Voir aussi

- PROLONGEMENT : [N12](N12-suites-arithmetiques-geometriiques.md) (Les suites usuelles donnent des modèles rapides.)
