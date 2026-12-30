---
title: Variations et extremums
description: Cours et exercices de Première spécialité pour étudier les variations d’une fonction avec la dérivée.
---

# N10 — Variations et extremums

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N09-derivees-usuelles/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N09 — Dérivées usuelles</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N11-suites-definition/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N11 — Suites : définition et premiers raisonnements</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N10_VARIATIONS_EXTREMUMS.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N10-variations-extremums/">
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

L’étude des variations met la dérivée au service de la résolution de problèmes. On cherche le signe de la dérivée, on construit un tableau de variations et on identifie des extremums. Cette méthode relie calcul formel, lecture graphique et optimisation.

## Objectifs

!!! objectifs ""

    - Étudier le signe d’une dérivée.
    - Construire et exploiter un tableau de variations.
    - Déterminer un maximum ou un minimum.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N10 — Variations et extremums](../cours/COURS_N10_VARIATIONS_EXTREMUMS.pdf)
- [TD N10 — Variations et extremums](../td/TD_N10_VARIATIONS_EXTREMUMS.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N10 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N10-variations-extremums.md)
<!-- AUTOMATISMES-WEB:END -->

<!-- PARCOURS-GUIDE:START -->
### Parcours guidé

Des fiches pour reprendre la notion en autonomie : à la maison, après une absence ou avant une évaluation. Chaque bloc commence par un **exemple résolu**. Les réponses sont imprimées **à l'envers** dans les cadres « Je vérifie » : répondre d'abord, retourner la feuille ensuite. En cas d'erreur, relire le cadre « Dans mon cours ».

**Pour réviser** : pour chaque bloc, tenter d'abord la dernière question sans aide. Si elle est réussie, passer au bloc suivant ; sinon, lire l'exemple résolu et faire tout le bloc. Terminer par les exercices du TD indiqués à côté des questions.

- 📝 [Fiche 1 — Du signe de la dérivée aux variations](../parcours-guide/PARCOURS_GUIDE_N10_FICHE_1.pdf) : Traduire le signe de la dérivée en variations, compléter un tableau de variations et étudier une fonction du second degré.
- 📝 [Fiche 2 — Étudier une fonction, trouver ses extremums](../parcours-guide/PARCOURS_GUIDE_N10_FICHE_2.pdf) : Étudier une fonction du troisième degré, reconnaître un extremum local, trouver le maximum et le minimum sur un intervalle ; pour aller plus loin : étudier un quotient.
- 📝 [Fiche 3 — Utiliser les variations](../parcours-guide/PARCOURS_GUIDE_N10_FICHE_3.pdf) : Trouver une valeur optimale dans un contexte, prouver une inégalité avec un minimum et étudier la position relative de deux courbes.
- 📝 [Fiche passerelle — Traduire, puis optimiser](../parcours-guide/PARCOURS_GUIDE_N10_FICHE_4.pdf) : Choisir la variable, écrire soi-même la fonction à optimiser, puis conclure dans le contexte, avec de moins en moins d'aide.

À la maison, ignorer les cases « STOP ». Faire le ticket de sortie seul, à la fin, puis l'apporter au cours suivant pour le faire vérifier.
<!-- PARCOURS-GUIDE:END -->

## Notions essentielles

!!! essentiel ""

    Soit `f` une fonction dérivable sur un intervalle `I`. Si `f′(x)>0` sur `I`, alors `f` est strictement croissante sur `I`. Si `f′(x)<0` sur `I`, alors `f` est strictement décroissante sur `I`. Si `f′(x)=0` sur `I`, alors `f` est constante sur `I`.

    Pour étudier les variations de `f`, on calcule `f′(x)`, on résout `f′(x)=0` et on étudie le signe de `f′`, puis on traduit ce signe dans un tableau de variations.

    `f` admet un maximum `M` sur `I` lorsque `f(x)⩽M` pour tout `x` de `I` ; elle admet un minimum `m` lorsque `f(x)⩾m` pour tout `x` de `I`. Si `f` est dérivable et admet un extremum local en un point intérieur `a`, alors `f′(a)=0` — mais cette condition seule ne suffit pas à garantir un extremum : il faut regarder le signe de `f′` de part et d'autre de `a`. Si `f′` change de signe en `a`, `f` admet un extremum local en `a`.

## Exemple

!!! exemple ""

    Étudions `f(x)=x³-3x+1` sur `[-3 ; 3]`. On a `f′(x)=3x²-3=3(x-1)(x+1)`, donc `f′(x)=0` pour `x=-1` ou `x=1`.

    Avec `f(-3)=-17`, `f(-1)=3`, `f(1)=-1` et `f(3)=19`, le tableau de variations montre que `f` admet un maximum local égal à `3` en `x=-1`, puis un minimum local égal à `-1` en `x=1`.

## Repère historique — Comment partager une longueur pour obtenir le plus grand produit ?

!!! historique ""

    Pierre de Fermat, Toulouse, XVIIe siècle
    {: .frise data-annee="1636" data-etiquette="v. 1636" }

    Au XVIIe siècle, Pierre de Fermat étudie des problèmes de maxima et de minima. Parmi eux figure le partage d’un segment en deux parties dont le produit doit être le plus grand possible. La question peut aussi s’interpréter comme une recherche d’aire : parmi les rectangles de périmètre fixé, lequel a la plus grande aire ?

    **Le lien avec le cours :** reprenons ce problème avec nos outils actuels. Si la longueur totale des deux parties est 10, on note leurs longueurs `x` et `10 − x`, avec `0 ≤ x ≤ 10`. Leur produit est `A(x) = x(10 − x)`. La dérivée `A′(x) = 10 − 2x` est positive avant 5, nulle en 5 et négative après 5.

    Le produit atteint donc son maximum pour deux parties égales, de longueur 5. Ce raisonnement illustre l’intérêt du tableau de variations : annuler la dérivée fournit un candidat, puis son changement de signe justifie le maximum. Cette présentation utilise le langage moderne de la dérivation, distinct de celui de Fermat.

    *Source : [Dictionary of Scientific Biography — Pierre de Fermat, texte hébergé par l’université de St Andrews](https://mathshistory.st-andrews.ac.uk/DSB/Fermat.pdf) (PDF en anglais).*

## Voir aussi

- PRÉREQUIS : [N09](N09-derivees-usuelles.md) (Les dérivées usuelles alimentent l’étude.)
- PROLONGEMENT : [N20](N20-fonction-exponentielle.md) (L’exponentielle sera étudiée avec les mêmes outils.)
