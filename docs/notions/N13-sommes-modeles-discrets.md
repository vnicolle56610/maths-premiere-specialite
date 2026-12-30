---
title: Sommes et modèles discrets
description: Cours et exercices de Première spécialité pour calculer des sommes et exploiter des modèles discrets.
---

# N13 — Sommes et modèles discrets

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N12-suites-arithmetiques-geometriiques/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N12 — Suites arithmétiques et géométriques</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N14-algorithmique/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N14 — Algorithmique</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N13_SOMMES_MODELES_DISCRETS.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N13-sommes-modeles-discrets/">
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

Les sommes permettent d’additionner les termes d’une suite et de modéliser des accumulations. Cette notion travaille les formules utiles, les interprétations et les choix de modèle. Elle prépare aussi le dialogue avec l’algorithmique.

## Objectifs

!!! objectifs ""

    - Calculer une somme de termes consécutifs.
    - Choisir une formule adaptée au type de suite.
    - Interpréter une accumulation dans un modèle discret.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N13 — Sommes et modèles discrets](../cours/COURS_N13_SOMMES_MODELES_DISCRETS.pdf)
- [TD N13 — Sommes et modèles discrets](../td/TD_N13_SOMMES_MODELES_DISCRETS.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N13 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N13-sommes-modeles-discrets.md)
<!-- AUTOMATISMES-WEB:END -->

<!-- PARCOURS-GUIDE:START -->
### Parcours guidé

Des fiches pour reprendre la notion en autonomie : à la maison, après une absence ou avant une évaluation. Chaque bloc commence par un **exemple résolu**. Les réponses sont imprimées **à l'envers** dans les cadres « Je vérifie » : répondre d'abord, retourner la feuille ensuite. En cas d'erreur, relire le cadre « Dans mon cours ».

**Pour réviser** : pour chaque bloc, tenter d'abord la dernière question sans aide. Si elle est réussie, passer au bloc suivant ; sinon, lire l'exemple résolu et faire tout le bloc. Terminer par les exercices du TD indiqués à côté des questions.

- 📝 [Fiche 1 — Comprendre une somme](../parcours-guide/PARCOURS_GUIDE_N13_FICHE_1.pdf) : Distinguer un terme et un cumul, lire une notation sigma et compter les termes.
- 📝 [Fiche 2 — Calculer une somme](../parcours-guide/PARCOURS_GUIDE_N13_FICHE_2.pdf) : Choisir la formule de somme arithmétique ou géométrique et contrôler le nombre de termes.
- 📝 [Fiche 3 — Trouver le premier seuil](../parcours-guide/PARCOURS_GUIDE_N13_FICHE_3.pdf) : Chercher un premier rang sur un terme ou un cumul et interpréter ce rang dans le contexte.
- 📝 [Fiche passerelle — Choisir et justifier](../parcours-guide/PARCOURS_GUIDE_N13_FICHE_4.pdf) : Choisir terme ou cumul, lire une boucle de cumul et décider seul dans une situation nouvelle.

À la maison, ignorer les cases « STOP ». Faire le ticket de sortie seul, à la fin, puis l'apporter au cours suivant pour le faire vérifier.
<!-- PARCOURS-GUIDE:END -->

## Notions essentielles

!!! essentiel ""

    Une somme cumulée additionne plusieurs termes consécutifs d'une suite. La notation `Σ` (sigma) `Σₖ₌₀ⁿ uₖ` se lit « somme des `uₖ`, pour `k` allant de `0` à `n` » et signifie `u₀+u₁+⋯+uₙ`.

    Pour une suite **arithmétique**, la somme de termes consécutifs vaut : nombre de termes × (premier terme + dernier terme) / 2. En particulier, `u₀+u₁+⋯+uₙ = (n+1) × (u₀+uₙ)/2`.

    Pour une suite **géométrique** de premier terme `u₀` et de raison `q≠1` : `u₀+u₁+⋯+uₙ = u₀ × (1-qⁿ⁺¹)/(1-q)`.

    Un terme isolé `uₙ` est une valeur ; une somme `u₀+⋯+uₙ` est un total : il ne faut pas confondre les deux.

## Exemple

!!! exemple ""

    Calculons `3+6+12+24+48`, une somme géométrique de premier terme `3`, de raison `2`, avec `5` termes :

    `3+6+12+24+48 = 3 × (1-2⁵)/(1-2) = 3×31 = 93`

## Repère historique — Comment additionner une progression sans tout calculer ?

!!! historique ""

    Euclide, *Éléments*, Alexandrie, vers −300
    {: .frise data-annee="-300" data-etiquette="v. −300" }

    Dans le livre IX des *Éléments*, Euclide établit une relation entre des nombres « en proportion continue » et leur somme. La proposition 35 correspond, dans notre langage, à un résultat sur les sommes géométriques. Sa présentation repose sur des rapports de nombres, sans notre notation des suites ni le symbole de sommation.

    **Le lien avec le cours :** reprenons une somme avec des outils actuels. Si `S = 3 + 6 + 12 + 24 + 48`, alors `2S = 6 + 12 + 24 + 48 + 96`. En soustrayant les deux égalités, les termes intermédiaires disparaissent : `2S − S = 96 − 3`, donc `S = 93`.

    Cette comparaison entre une somme et son multiple explique la formule du cours. Elle permet aussi de contrôler les indices : la somme initiale comporte cinq termes et le terme supplémentaire obtenu après multiplication est `3 × 2⁵`. Le rang du dernier terme et le nombre de termes doivent être distingués.

    *Source : [Euclide, Éléments, livre IX, proposition 35 — édition commentée par David E. Joyce, université Clark](https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX35.html) (en anglais).*

## Voir aussi

- PRÉREQUIS : [N12](N12-suites-arithmetiques-geometriiques.md) (Les suites usuelles donnent les formules de base.)
- PROLONGEMENT : [N14](N14-algorithmique.md) (Les algorithmes permettent de simuler ces modèles.)
