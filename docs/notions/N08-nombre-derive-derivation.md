---
title: Nombre dérivé et dérivation
description: Cours et exercices de Première spécialité pour introduire nombre dérivé, tangente et dérivation.
---

# N08 — Nombre dérivé et dérivation

<!-- NOTION-NAV:START -->
<nav class="notion-nav" aria-label="Navigation entre notions">
<a class="notion-nav__btn notion-nav__btn--prev" href="../N07-taux-de-variation/"><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M16 6v12L6 12z" fill="currentColor"/></svg></span><span class="notion-nav__text"><small>Notion précédente</small><span class="notion-nav__title">N07 — Taux de variation</span></span></a>
<a class="notion-nav__btn notion-nav__btn--next" href="../N09-derivees-usuelles/"><span class="notion-nav__text"><small>Notion suivante</small><span class="notion-nav__title">N09 — Dérivées usuelles</span></span><span class="notion-nav__icon"><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span></a>
</nav>
<!-- NOTION-NAV:END -->

<!-- CHOIX-RESSOURCES:START -->
<nav class="notion-work" aria-labelledby="choisir-mon-travail">
  <h2 id="choisir-mon-travail">Par où commencer ?</h2>
  <div class="notion-work-grid">
    <a class="notion-work-card" href="../../cours/COURS_N08_NOMBRE_DERIVE_DERIVATION.pdf">
      <strong>Je découvre</strong>
      <span class="notion-work-advice">Lire le cours et ses exemples.</span>
      <span class="notion-work-action">Ouvrir le cours <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../automatismes/qcm-N08-nombre-derive-derivation/">
      <strong>Je m’entraîne</strong>
      <span class="notion-work-advice">Essayer une série courte, puis vérifier ma réponse.</span>
      <span class="notion-work-action">Lancer un entraînement <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="#parcours-guide">
      <strong>Je reprends les bases</strong>
      <span class="notion-work-advice">Choisir une fiche avec un exemple résolu.</span>
      <span class="notion-work-action">Voir les fiches guidées <span aria-hidden="true">→</span></span>
    </a>
    <a class="notion-work-card" href="../../preparer-evaluation/#mt3-2026-2027">
      <strong>Je prépare un contrôle</strong>
      <span class="notion-work-advice">Retrouver les savoir-faire et les devoirs blancs.</span>
      <span class="notion-work-action">Préparer une évaluation <span aria-hidden="true">→</span></span>
    </a>
  </div>
</nav>
<!-- CHOIX-RESSOURCES:END -->

La dérivation permet de décrire une variation instantanée. Cette notion introduit le nombre dérivé, la tangente et les premières règles de calcul. Elle donne les outils qui serviront à étudier les variations, les extremums et les modèles fonctionnels.

## Objectifs

!!! objectifs ""

    - Calculer ou lire un nombre dérivé.
    - Relier nombre dérivé et tangente à une courbe.
    - Utiliser les premières règles de dérivation.

## Documents

<!-- AUTO-DOCS:START -->
- [Cours N08 — Nombre dérivé et dérivation](../cours/COURS_N08_NOMBRE_DERIVE_DERIVATION.pdf)
- [TD N08 — Nombre dérivé et dérivation](../td/TD_N08_NOMBRE_DERIVE_DERIVATION.pdf)
- [Corrigé TD N08](../corriges/CORRIGE_TD_N08_NOMBRE_DERIVE_DERIVATION.pdf)
<!-- AUTO-DOCS:END -->

<!-- AUTO-EVAL:START -->
- 🎯 Pour réviser : [devoir blanc du mini-test 3 du lundi 14 décembre 2026](../preparer-evaluation/index.md#mt3-2026-2027)
<!-- AUTO-EVAL:END -->

<!-- AUTOMATISMES-WEB:START -->
- ⚡ [Automatismes N08 en ligne : énoncés, corrigés et entraînement interactif](../automatismes/automatismes-N08-nombre-derive-derivation.md)
<!-- AUTOMATISMES-WEB:END -->

<!-- PARCOURS-GUIDE:START -->
### Parcours guidé

Des fiches pour reprendre la notion en autonomie : à la maison, après une absence ou avant une évaluation. Chaque bloc commence par un **exemple résolu**. Les réponses sont imprimées **à l'envers** dans les cadres « Je vérifie » : répondre d'abord, retourner la feuille ensuite. En cas d'erreur, relire le cadre « Dans mon cours ».

**Pour réviser** : pour chaque bloc, tenter d'abord la dernière question sans aide. Si elle est réussie, passer au bloc suivant ; sinon, lire l'exemple résolu et faire tout le bloc. Terminer par les exercices du TD indiqués à côté des questions.

- 📝 [Fiche 1 — Du quotient au nombre dérivé](../parcours-guide/PARCOURS_GUIDE_N08_FICHE_1.pdf) : Calculer f(a) et développer f(a+h) ; simplifier le quotient (f(a+h) - f(a))/h en gardant h non nul ; en déduire le nombre dérivé f'(a).
- 📝 [Fiche 2 — Lire une tangente](../parcours-guide/PARCOURS_GUIDE_N08_FICHE_2.pdf) : Lire f(a) et calculer f'(a) sur une tangente tracée ; relier le signe de f'(a) à la tangente et au sens de variation de f près de a.
- 📝 [Fiche 3 — Équation et approximation](../parcours-guide/PARCOURS_GUIDE_N08_FICHE_3.pdf) : Écrire et contrôler l'équation d'une tangente ; approcher f(a+h) avec la tangente. Pour aller plus loin : estimer un nombre dérivé avec un taux (préparer le DS2) ; reconnaître un point où le nombre dérivé n'existe pas.
- 📝 [Fiche passerelle — Choisir la bonne pente](../parcours-guide/PARCOURS_GUIDE_N08_FICHE_4.pdf) : Distinguer sécante et tangente ; distinguer une information moyenne d'une information locale ; choisir seul l'information utile et réfuter une confusion.

À la maison, ignorer les cases « STOP ». Faire le ticket de sortie seul, à la fin, puis l'apporter au cours suivant pour le faire vérifier.
<!-- PARCOURS-GUIDE:END -->

## Notions essentielles

!!! essentiel ""

    Pour `h≠0`, le taux de variation de `f` entre `a` et `a+h` est `(f(a+h)-f(a)) / h`. Si ce quotient se rapproche d'un même nombre réel lorsque `h` se rapproche de `0`, on dit que `f` est dérivable en `a`, et ce nombre est le nombre dérivé de `f` en `a`, noté `f′(a)`.

    Graphiquement, `f′(a)` est le coefficient directeur de la tangente à la courbe au point d'abscisse `a`. Cette tangente a pour équation `y = f′(a)(x-a) + f(a)`.

    Le nombre dérivé peut ne pas exister : si les taux ne se stabilisent pas autour d'une même valeur lorsque `h` se rapproche de `0` (angle, pointe, pente verticale), la fonction n'est pas dérivable en ce point.

## Exemple

!!! exemple ""

    Pour `f(x)=x²`, calculons le nombre dérivé en `2`. On a `f(2)=4` et `f(2+h)=4+4h+h²`, donc pour `h≠0` :

    `(f(2+h)-f(2)) / h = (4h+h²) / h = 4+h`

    Lorsque `h` se rapproche de `0`, `4+h` se rapproche de `4`. Donc `f′(2)=4`, et la tangente au point d'abscisse `2` a pour équation `y = 4(x-2)+4`, soit `y = 4x-4`.

## Repère historique — Comment trouver la direction d’une courbe en un point ?

!!! historique ""

    Pierre de Fermat, Toulouse, XVIIe siècle
    {: .frise data-annee="1636" data-etiquette="v. 1636" }

    Avant que le calcul différentiel soit organisé en une méthode générale, les mathématiciens cherchent déjà à construire des tangentes. Au XVIIe siècle, Pierre de Fermat développe des méthodes pour les tangentes ainsi que pour les maxima et minima. Ses travaux font partie des étapes qui préparent la dérivation ; leur présentation diffère de la définition moderne par une limite.

    **Le lien avec le cours :** avec nos notations actuelles, deux points distincts d’une courbe déterminent une sécante. Pour `f(x) = x²`, les points d’abscisses 2 et `2 + h`, avec `h ≠ 0`, donnent une pente égale à `4 + h`. Lorsque `h` se rapproche de zéro, cette pente se rapproche de 4 : on obtient le coefficient directeur de la tangente au point d’abscisse 2.

    Le nombre dérivé relie ainsi une question géométrique à un calcul. Il faut toutefois vérifier que les pentes se rapprochent bien d’un même nombre réel : toutes les courbes ne possèdent pas une telle tangente en chaque point.

    *Source : [MacTutor, université de St Andrews — Pierre de Fermat](https://mathshistory.st-andrews.ac.uk/Biographies/Fermat/) (en anglais).*

## Voir aussi

- PRÉREQUIS : [N07](N07-taux-de-variation.md) (Le taux de variation prépare la dérivée.)
- PROLONGEMENT : [N09](N09-derivees-usuelles.md) (Les dérivées usuelles accélèrent les calculs.)
