---
title: "Automatismes Première spécialité – Variables aléatoires et espérance : exercices corrigés et entraînement interactif"
description: "24 questions d'automatismes de Première spécialité (variables aléatoires et espérance), sans calculatrice, en 4 séries chronométrées, avec corrigés détaillés et entraînement interactif."
---

# Automatismes N24 — Variables aléatoires et espérance

24 questions **sans calculatrice**, réparties en 4 séries courtes à faire en quelques minutes. Chercher d'abord seul, puis ouvrir le corrigé.

<div class="auto-actions" markdown>
[⚡ Faire l'entraînement interactif](qcm-N24-variables-aleatoires-esperance.md){ .md-button .md-button--primary }
[📄 Diaporama PDF à projeter](AUTOMATISMES_N24_VARIABLES_ALEATOIRES_ESPERANCE.pdf){ .md-button }
[📖 Revoir la notion](../notions/N24-variables-aleatoires-esperance.md){ .md-button }
</div>

## Série A — Réactivation : notions des chapitres précédents

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(P(A)=0{,}3\)</span>, <span class="arithmatex">\(P_A(B)=0{,}2\)</span> et <span class="arithmatex">\(P_{\overline A}(B)=0{,}5\)</span>. Calculer <span class="arithmatex">\(P(B)\)</span>.</li>
<li value="2">Notes : <span class="arithmatex">\(10\)</span> de coefficient <span class="arithmatex">\(2\)</span> et <span class="arithmatex">\(16\)</span> de coefficient <span class="arithmatex">\(3\)</span>. Calculer la moyenne pondérée.</li>
<li value="3"><span class="arithmatex">\(A(-1\,;2)\)</span> et <span class="arithmatex">\(B(3\,;14)\)</span>. Donner le coefficient directeur de <span class="arithmatex">\((AB)\)</span>.</li>
<li value="4">Le point <span class="arithmatex">\(C(3\,;4)\)</span> appartient-il à la droite d'équation <span class="arithmatex">\(y=2x-1\)</span> ?</li>
<li value="5">Sur <span class="arithmatex">\(250\)</span> élèves, <span class="arithmatex">\(60\)</span> viennent à vélo. Donner la fréquence en pourcentage.</li>
<li value="6">Une urne contient <span class="arithmatex">\(3\)</span> boules rouges et <span class="arithmatex">\(5\)</span> bleues. Donner la probabilité de tirer une rouge.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes et nature de la réponse.</p>

??? success "Corrigé de la série A"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{0{,}41}\)</span> (N23 : arbre)</li>
    <li value="2"><span class="arithmatex">\(\boxed{13{,}6}\)</span> (moyenne pondérée)</li>
    <li value="3"><span class="arithmatex">\(\boxed{3}\)</span> (N07 : coefficient directeur)</li>
    <li value="4"><span class="arithmatex">\(\boxed{\text{non}}\)</span> : <span class="arithmatex">\(2\times3-1=5\neq4\)</span> (N15 : point sur une droite)</li>
    <li value="5"><span class="arithmatex">\(\boxed{24\,\%}\)</span> (fréquence)</li>
    <li value="6"><span class="arithmatex">\(\boxed{\tfrac38}\)</span> (probabilité simple)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q1 : <span class="arithmatex">\(0{,}3\times0{,}2+0{,}7\times0{,}5=\)</span><wbr><span class="arithmatex">\(0{,}06+0{,}35\)</span>. Q2 : <span class="arithmatex">\(\frac{2\times10+3\times16}{5}\)</span>. Q3 : <span class="arithmatex">\(\frac{14-2}{3-(-1)}\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q3 : <span class="arithmatex">\(\frac{y_B-y_A}{x_B-x_A}\)</span>, dans le même ordre. Q4 : on remplace <span class="arithmatex">\(x\)</span> par <span class="arithmatex">\(3\)</span> et on compare à <span class="arithmatex">\(4\)</span>.</div>

## Série B — 

<div class="auto-consigne" markdown>
**Consigne.** Compléter une loi puis calculer espérance et variance.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(X\)</span> prend les valeurs <span class="arithmatex">\(-1;0;3\)</span> avec probabilités <span class="arithmatex">\(0{,}25\)</span> ; <span class="arithmatex">\(p\)</span> ; <span class="arithmatex">\(0{,}35\)</span>. Calculer <span class="arithmatex">\(p\)</span>.</li>
<li value="2">Calculer <span class="arithmatex">\(P(X&gt;0)\)</span>.</li>
<li value="3">Calculer <span class="arithmatex">\(E(X)\)</span>.</li>
<li value="4">Calculer <span class="arithmatex">\(E(X^2)\)</span>.</li>
<li value="5">Calculer <span class="arithmatex">\(V(X)\)</span>.</li>
<li value="6">Donner une valeur approchée de l'écart type au centième.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>La somme des probabilités vaut <span class="arithmatex">\(1\)</span>.</li><li>Les valeurs négatives comptent dans l'espérance.</li><li>Les carrés sont toujours positifs dans <span class="arithmatex">\(E(X^2)\)</span>.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Ne pas supprimer le signe moins de la valeur <span class="arithmatex">\(-1\)</span>.</li><li>Ne pas arrondir trop tôt.</li></ul>

??? success "Corrigé de la série B"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(p=\)</span><wbr><span class="arithmatex">\(1-0{,}25-0{,}35=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}40}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(P(X&gt;0)=\)</span><wbr><span class="arithmatex">\(P(X=\)</span><wbr><span class="arithmatex">\(3)=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}35}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(E(X)=\)</span><wbr><span class="arithmatex">\(-1\times0{,}25+3\times0{,}35=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}80}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(E(X^2)=\)</span><wbr><span class="arithmatex">\(1\times0{,}25+9\times0{,}35=\)</span><wbr><span class="arithmatex">\(\boxed{3{,}40}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(V(X)=\)</span><wbr><span class="arithmatex">\(3{,}40-0{,}80^2=\)</span><wbr><span class="arithmatex">\(\boxed{2{,}76}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(\sigma(X)=\)</span><wbr><span class="arithmatex">\(\sqrt{2{,}76}\approx\boxed{1{,}66}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Compléter la loi avant tout calcul. Appliquer <span class="arithmatex">\(V(X)=E(X^2)-E(X)^2\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Une espérance peut être positive même si une valeur est négative.</div>

## Série C — 

<div class="auto-consigne" markdown>
**Consigne.** Modéliser rapidement un gain algébrique par une variable aléatoire.
</div>

<ol class="auto-questions">
<li value="1">Un jeu coûte <span class="arithmatex">\(2\)</span> euros. Avec probabilité <span class="arithmatex">\(0{,}2\)</span>, on gagne <span class="arithmatex">\(10\)</span> euros, sinon on ne gagne rien. Donner les valeurs du gain algébrique <span class="arithmatex">\(G\)</span>.</li>
<li value="2">Donner la loi de <span class="arithmatex">\(G\)</span>.</li>
<li value="3">Calculer <span class="arithmatex">\(E(G)\)</span>.</li>
<li value="4">Le jeu est-il favorable au joueur ?</li>
<li value="5">Calculer <span class="arithmatex">\(P(G&gt;0)\)</span>.</li>
<li value="6">On double la mise gagnante : le gain brut devient <span class="arithmatex">\(20\)</span> euros. Donner la nouvelle espérance.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Gain algébrique = gain reçu moins coût payé.</li><li>Un jeu favorable a une espérance positive.</li><li>Garder le signe du gain négatif.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Ne pas confondre gain brut et gain algébrique.</li><li>Une probabilité faible peut être compensée par un gain élevé.</li></ul>

??? success "Corrigé de la série C"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(G=8\)</span> en cas de gain brut <span class="arithmatex">\(10\)</span>, et <span class="arithmatex">\(G=-2\)</span> sinon : <strong class="auto-resultat"><span class="arithmatex">\(8\)</span> et <span class="arithmatex">\(-2\)</span></strong>.</li>
    <li value="2"><span class="arithmatex">\(P(G=8)=0{,}2\)</span> et <span class="arithmatex">\(P(G=-2)=0{,}8\)</span>.</li>
    <li value="3"><span class="arithmatex">\(E(G)=\)</span><wbr><span class="arithmatex">\(8\times0{,}2+(-2)\times0{,}8=\)</span><wbr><span class="arithmatex">\(\boxed{0}\)</span>.</li>
    <li value="4">L'espérance est nulle : <span class="arithmatex">\(\boxed{jeu équilibré}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(P(G&gt;0)=\)</span><wbr><span class="arithmatex">\(P(G=\)</span><wbr><span class="arithmatex">\(8)=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}2}\)</span>.</li>
    <li value="6">Nouvelle espérance : <span class="arithmatex">\(18\times0{,}2+(-2)\times0{,}8=\)</span><wbr><span class="arithmatex">\(\boxed{2}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Identifier d'abord les valeurs possibles du gain algébrique. Calculer l'espérance pour juger le jeu.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Un jeu peut être souvent perdant mais favorable en moyenne.</div>

## Série D — Réponses courtes : type épreuve

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Écrire seulement le résultat demandé. Aucune justification attendue. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1">Quelle doit être la somme des probabilités d'une loi de probabilité finie ?</li>
<li value="2"><span class="arithmatex">\(X\)</span> vaut <span class="arithmatex">\(2\)</span> avec probabilité <span class="arithmatex">\(0{,}3\)</span> et <span class="arithmatex">\(5\)</span> avec probabilité <span class="arithmatex">\(0{,}7\)</span>. Calculer <span class="arithmatex">\(E(X)\)</span>.</li>
<li value="3">Exprimer <span class="arithmatex">\(V(X)\)</span> à l'aide de <span class="arithmatex">\(E(X^2)\)</span> et de <span class="arithmatex">\(E(X)\)</span>.</li>
<li value="4">Quelle condition sur <span class="arithmatex">\(E(G)\)</span> rend un jeu favorable au joueur, <span class="arithmatex">\(G\)</span> étant son gain net ?</li>
<li value="5">Une grandeur subit deux hausses successives de <span class="arithmatex">\(10\,\%\)</span>. Donner la hausse globale.</li>
<li value="6"><span class="arithmatex">\(k\leftarrow0\)</span>. Tant que <span class="arithmatex">\(k&lt;5\)</span> : <span class="arithmatex">\(k\leftarrow k+2\)</span>. Valeur finale de <span class="arithmatex">\(k\)</span> ?</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><p>Numéroter les réponses. Si une question bloque, poursuivre puis y revenir.</p>
    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes, unités et nature de la réponse.</p>

??? success "Corrigé de la série D"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{1}\)</span></li>
    <li value="2"><span class="arithmatex">\(\boxed{E(X)=4{,}1}\)</span></li>
    <li value="3"><span class="arithmatex">\(\boxed{V(X)=E(X^2)-[E(X)]^2}\)</span></li>
    <li value="4"><span class="arithmatex">\(\boxed{E(G)&gt;0}\)</span></li>
    <li value="5"><span class="arithmatex">\(\boxed{+21\,\%}\)</span> (retour N13)</li>
    <li value="6"><span class="arithmatex">\(\boxed{6}\)</span> (retour N14 : <span class="arithmatex">\(2\)</span>, <span class="arithmatex">\(4\)</span>, <span class="arithmatex">\(6\)</span>)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Cette reprise de rédaction est formative ; elle ne change pas la réussite aux automatismes.</div>

---

*Ces questions reprennent le diaporama d'automatismes N24 utilisé en classe. Licence CC BY-NC-SA 4.0 : réutilisation libre en classe, en citant la source.*
