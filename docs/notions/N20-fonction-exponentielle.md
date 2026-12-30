---
title: Fonction exponentielle I
description: Cours et exercices de Première spécialité pour découvrir la fonction exponentielle et ses premières propriétés.
---

# N20 — Fonction exponentielle I

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N19-geometrie-reperee/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N19 — Géométrie repérée</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N21-exponentielle-ii/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N21 — Exponentielle II : modèles</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N20_FONCTION_EXPONENTIELLE.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N20-fonction-exponentielle/">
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

La fonction exponentielle modélise des évolutions où le taux de variation garde une structure particulière. Cette première approche installe la définition, les propriétés algébriques et les premières lectures graphiques. Elle sera prolongée par des modèles plus complets.

## Objectifs

!!! objectifs ""

    - Connaître les premières propriétés de l’exponentielle.
    - Calculer avec les règles algébriques de l’exponentielle.
    - Lire et interpréter sa courbe.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N20 — Fonction exponentielle I](../cours/COURS_N20_FONCTION_EXPONENTIELLE.pdf)
- [TD N20 — Fonction exponentielle I](../td/TD_N20_FONCTION_EXPONENTIELLE.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N20 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N20-fonction-exponentielle.md)
<!-- AUTOMATISMES-WEB:END -->

<!-- PARCOURS-GUIDE:START -->
### Parcours guidé

Des fiches pour reprendre la notion en autonomie : à la maison, après une absence ou avant une évaluation. Chaque bloc commence par un **exemple résolu**. Les réponses sont imprimées **à l'envers** dans les cadres « Je vérifie » : répondre d'abord, retourner la feuille ensuite. En cas d'erreur, relire le cadre « Dans mon cours ».

**Pour réviser** : pour chaque bloc, tenter d'abord la dernière question sans aide. Si elle est réussie, passer au bloc suivant ; sinon, lire l'exemple résolu et faire tout le bloc. Terminer par les exercices du TD indiqués à côté des questions.

- 📝 [Fiche 1 — Calculer avec l'exponentielle](../parcours-guide/PARCOURS_GUIDE_N20_FICHE_1.pdf) : Simplifier des produits, des inverses et des quotients d'exponentielles, d'abord avec des nombres, puis avec la variable x.
- 📝 [Fiche 2 — Signe, comparaisons, équations](../parcours-guide/PARCOURS_GUIDE_N20_FICHE_2.pdf) : Trouver le signe d'une expression qui contient une exponentielle, comparer deux exponentielles, puis résoudre des équations et des inéquations simples.
- 📝 [Fiche 3 — Dériver et étudier les variations](../parcours-guide/PARCOURS_GUIDE_N20_FICHE_3.pdf) : Dériver une somme qui contient une exponentielle, dériver une fonction du type t donne k fois e puissance at, puis trouver son sens de variation.
- 📝 [Fiche passerelle — Étudier et justifier](../parcours-guide/PARCOURS_GUIDE_N20_FICHE_4.pdf) : Étudier un produit par une exponentielle, repérer une erreur de raisonnement, puis choisir seul la méthode, avec de moins en moins d'aide.

À la maison, ignorer les cases « STOP ». Faire le ticket de sortie seul, à la fin, puis l'apporter au cours suivant pour le faire vérifier.
<!-- PARCOURS-GUIDE:END -->

## Notions essentielles

!!! essentiel ""

    Il existe une unique fonction `f` dérivable sur `ℝ` telle que `f′=f` et `f(0)=1` : c'est la fonction **exponentielle**, notée `exp`. On note `e=exp(1)≈2,718`, et pour tout réel `x`, `exp(x)=e^x`.

    Pour tous réels `x` et `y` : `e^(x+y) = e^x × e^y`, et `e^x × e^(-x) = 1`.

    Pour tout réel `x`, `e^x>0`. Comme `exp′=exp`, la fonction exponentielle est **strictement croissante** sur `ℝ`.

    Pour tout réel `a`, la fonction `t↦e^(at)` est dérivable sur `ℝ` et `(e^(at))′ = a×e^(at)`.

## Exemple

!!! exemple ""

    Simplifions `e^(2x+1) / e^(x-3)` pour tout réel `x` :

    `e^(2x+1) / e^(x-3) = e^((2x+1)-(x-3)) = e^(x+4)`

## Repère historique — D’où vient la notation e ?

!!! historique ""

    Leonhard Euler, *Introductio in analysin infinitorum*, 1748
    {: .frise data-annee="1748" }

    Au XVIIIe siècle, Leonhard Euler joue un rôle majeur dans l’étude de l’exponentielle et dans la diffusion de la notation `e`. Dans son *Introductio in analysin infinitorum* de 1748, il développe les propriétés de ce nombre et en donne une approximation précise. Ce travail prolonge des recherches antérieures sur les logarithmes et les calculs exponentiels : l’histoire de la notion ne se réduit pas au choix d’une lettre.

    **Le lien avec le cours :** `e` désigne un nombre particulier, environ égal à 2,718, tandis que `exp` désigne une fonction. L’écriture `e^x` permet d’exprimer ses propriétés sous une forme proche des règles sur les puissances : `e^(x+y) = e^x × e^y`.

    Dans le cadre du cours, l’exponentielle est caractérisée par `exp′ = exp` et `exp(0) = 1`. On peut ainsi relier ses propriétés algébriques à la dérivation, en distinguant le nombre `e = exp(1)` de la fonction entière.

    *Source : [MacTutor, université de St Andrews — The number e](https://mathshistory.st-andrews.ac.uk/HistTopics/e/) (en anglais).*

## Voir aussi

- PRÉREQUIS : [N10](N10-variations-extremums.md) (Les variations donnent le cadre d’étude.)
- PROLONGEMENT : [N21](N21-exponentielle-ii.md) (La suite exploite les modèles exponentiels.)
