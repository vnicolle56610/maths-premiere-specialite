---
title: "Automatismes Première spécialité – Second degré I : fonction carré et forme canonique : exercices corrigés et entraînement interactif"
description: "24 questions d'automatismes de Première spécialité (second degré I : fonction carré et forme canonique), sans calculatrice, en 4 séries chronométrées, avec corrigés détaillés et entraînement interactif."
---

# Automatismes N05 — Second degré I : fonction carré et forme canonique

24 questions **sans calculatrice**, réparties en 4 séries courtes à faire en quelques minutes. Chercher d'abord seul, puis ouvrir le corrigé.

<div class="auto-actions" markdown>
[⚡ Faire l'entraînement interactif](qcm-N05-second-degre-forme-canonique.md){ .md-button .md-button--primary }
[📄 Diaporama PDF à projeter](AUTOMATISMES_N05_SECOND_DEGRE_I.pdf){ .md-button }
[📖 Revoir la notion](../notions/N05-second-degre-i.md){ .md-button }
</div>

## Série A — Réactivation : notions des chapitres précédents

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1">Développer <span class="arithmatex">\((x-4)^2\)</span>.</li>
<li value="2"><span class="arithmatex">\(f\)</span> croît sur <span class="arithmatex">\([-2\,;\,3]\)</span> puis décroît sur <span class="arithmatex">\([3\,;\,7]\)</span>. Que représente <span class="arithmatex">\(f(3)\)</span> ?</li>
<li value="3"><span class="arithmatex">\(f\)</span> décroît de <span class="arithmatex">\(8\)</span> à <span class="arithmatex">\(2\)</span> sur <span class="arithmatex">\([0\,;\,4]\)</span>. Encadrer <span class="arithmatex">\(f(x)\)</span>.</li>
<li value="4">Donner la réciproque de « si <span class="arithmatex">\(x&gt;0\)</span> alors <span class="arithmatex">\(x^2&gt;0\)</span> » et dire si elle est vraie.</li>
<li value="5">Donner la médiane et les quartiles de <span class="arithmatex">\(2\)</span> ; <span class="arithmatex">\(4\)</span> ; <span class="arithmatex">\(5\)</span> ; <span class="arithmatex">\(7\)</span> ; <span class="arithmatex">\(9\)</span> ; <span class="arithmatex">\(10\)</span> ; <span class="arithmatex">\(12\)</span> ; <span class="arithmatex">\(14\)</span>.</li>
<li value="6">Une urne : <span class="arithmatex">\(3\)</span> boules rouges et <span class="arithmatex">\(5\)</span> vertes. Probabilité de tirer une rouge ?</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes et nature de la réponse.</p>

??? success "Corrigé de la série A"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{x^2-8x+16}\)</span> (N02 : identité remarquable)</li>
    <li value="2">le maximum de <span class="arithmatex">\(f\)</span> (N03 : variations)</li>
    <li value="3"><span class="arithmatex">\(\boxed{2\leqslant f(x)\leqslant8}\)</span> (N03 : encadrer avec un tableau)</li>
    <li value="4">réciproque fausse : <span class="arithmatex">\(x=-1\)</span> (N01 : réciproque)</li>
    <li value="5"><span class="arithmatex">\(\mathrm{Me}=\boxed{8}\)</span>, <span class="arithmatex">\(Q_1=\boxed{4}\)</span>, <span class="arithmatex">\(Q_3=\boxed{10}\)</span> (médiane et quartiles)</li>
    <li value="6"><span class="arithmatex">\(\boxed{\dfrac38}\)</span> (probabilité simple)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q1 : <span class="arithmatex">\(a^2-2ab+b^2\)</span>. Q3 : <span class="arithmatex">\(f\)</span> décroît : <span class="arithmatex">\(f(4)\leqslant f(x)\leqslant f(0)\)</span>. Q5 : <span class="arithmatex">\(Q_1\)</span> : <span class="arithmatex">\(2^{\text e}\)</span> valeur, <span class="arithmatex">\(Q_3\)</span> : <span class="arithmatex">\(6^{\text e}\)</span> valeur.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q1 : le double produit vaut <span class="arithmatex">\(-8x\)</span>. Q3 : l'ordre des bornes s'inverse pour une fonction décroissante.</div>

## Série B — Lire une forme canonique

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Pour chaque expression, lire l'information demandée sans développer.
</div>

<ol class="auto-questions">
<li value="1">Sommet de <span class="arithmatex">\(x\mapsto (x-3)^2-5\)</span>.</li>
<li value="2">Axe de <span class="arithmatex">\(x\mapsto -2(x+4)^2+1\)</span>.</li>
<li value="3">Extremum de <span class="arithmatex">\(x\mapsto 3(x-1)^2+7\)</span>.</li>
<li value="4">Orientation de <span class="arithmatex">\(x\mapsto -\dfrac12(x-5)^2-2\)</span>.</li>
<li value="5">Valeur de <span class="arithmatex">\(f(2)\)</span> si <span class="arithmatex">\(f(x)=4(x-2)^2-3\)</span>.</li>
<li value="6">Deux réels ayant la même image par <span class="arithmatex">\(x\mapsto(x-1)^2\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Comparer avec <span class="arithmatex">\(a(x-\alpha)^2+\beta\)</span>.</li><li>Le sommet est <span class="arithmatex">\(S(\alpha;\beta)\)</span>.</li><li>Le signe de <span class="arithmatex">\(a\)</span> donne l'orientation.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Dans <span class="arithmatex">\(x+4=x-(-4)\)</span>, on lit <span class="arithmatex">\(\alpha=-4\)</span>.</li><li>Ne pas confondre <span class="arithmatex">\(a\)</span> et la valeur de l'extremum.</li></ul>

??? success "Corrigé de la série B"

    <ol class="auto-corrige">
    <li value="1">Le sommet est <span class="arithmatex">\(\boxed{S(3;-5)}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(x+4=x-(-4)\)</span>, donc l'axe est <span class="arithmatex">\(\boxed{x=-4}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(a=3&gt;0\)</span> : minimum <span class="arithmatex">\(\boxed{7}\)</span>, atteint pour <span class="arithmatex">\(\boxed{x=1}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(a&lt;0\)</span> : parabole <strong class="auto-resultat">tournée vers le bas</strong>.</li>
    <li value="5"><span class="arithmatex">\(f(2)=\)</span><wbr><span class="arithmatex">\(4\times0^2-3=\)</span><wbr><span class="arithmatex">\(\boxed{-3}\)</span>.</li>
    <li value="6">Par exemple <span class="arithmatex">\(0\)</span> et <span class="arithmatex">\(2\)</span>, symétriques par rapport à <span class="arithmatex">\(1\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Lire <span class="arithmatex">\(a\)</span>, <span class="arithmatex">\(\alpha\)</span>, <span class="arithmatex">\(\beta\)</span>, puis répondre à la question précise sans calcul inutile.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Deux abscisses symétriques par rapport à l'axe ont la même image.</div>

## Série C — Transformer et choisir une forme

<p class="auto-meta">⏱ 7 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Compléter ou choisir la forme la plus adaptée.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(x^2+6x+5=\)</span><wbr><span class="arithmatex">\((x+\ldots)^2+\ldots\)</span></li>
<li value="2"><span class="arithmatex">\(x^2-10x+4=\)</span><wbr><span class="arithmatex">\((x-\ldots)^2+\ldots\)</span></li>
<li value="3"><span class="arithmatex">\(2x^2-8x+1=\)</span><wbr><span class="arithmatex">\(2(x-\ldots)^2+\ldots\)</span></li>
<li value="4">Forme adaptée pour lire le sommet ?</li>
<li value="5">Forme adaptée pour calculer rapidement <span class="arithmatex">\(f(0)\)</span> ?</li>
<li value="6">Vrai ou faux : <span class="arithmatex">\((x+2)^2-1\geq-1\)</span> pour tout réel <span class="arithmatex">\(x\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Faire apparaître le carré qui donne le bon terme en <span class="arithmatex">\(x\)</span>.</li><li>Ajuster ensuite la constante.</li><li>Choisir une forme selon la question.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li><span class="arithmatex">\((x-p)^2=x^2-2px+p^2\)</span>.</li><li>Tout carré est positif ou nul.</li></ul>

??? success "Corrigé de la série C"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(x^2+6x+5=(x+3)^2-4\)</span>. Réponses : <span class="arithmatex">\(\boxed{3}\)</span>, <span class="arithmatex">\(\boxed{-4}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(x^2-10x+4=(x-5)^2-21\)</span>. Réponses : <span class="arithmatex">\(\boxed{5}\)</span>, <span class="arithmatex">\(\boxed{-21}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(2x^2-8x+1=2(x-2)^2-7\)</span>. Réponses : <span class="arithmatex">\(\boxed{2}\)</span>, <span class="arithmatex">\(\boxed{-7}\)</span>.</li>
    <li value="4">La <strong class="auto-resultat">forme canonique</strong>.</li>
    <li value="5">La <strong class="auto-resultat">forme développée</strong>.</li>
    <li value="6">Un carré est positif ou nul : <strong class="auto-resultat">vrai</strong>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Pour compléter le carré, retrouver le demi-coefficient du terme en <span class="arithmatex">\(x\)</span>, puis compenser le carré ajouté.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> La forme canonique sert à lire sommet et extremum ; la forme développée facilite certaines images.</div>

## Série D — Réponses courtes : type épreuve

<p class="auto-meta">⏱ 7 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Donner le résultat, sans justification.
</div>

<ol class="auto-questions">
<li value="1">Donner le sommet de la parabole <span class="arithmatex">\(y=-2(x-3)^2+4\)</span>.</li>
<li value="2">Donner la nature et la valeur de l'extremum de <span class="arithmatex">\(x\mapsto3(x+1)^2-5\)</span> sur <span class="arithmatex">\(\mathbb R\)</span>.</li>
<li value="3">Écrire <span class="arithmatex">\(x^2+4x+1\)</span> sous forme canonique.</li>
<li value="4">Traduire <span class="arithmatex">\(x\in]-2;6]\)</span> par deux inégalités.</li>
<li value="5">Factoriser <span class="arithmatex">\(x^2-49\)</span>.</li>
<li value="6">Donner l'axe de symétrie de <span class="arithmatex">\(y=(x+5)^2-7\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><p>Numéroter les réponses. Si une question bloque, poursuivre puis y revenir.</p>
    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes, unités et nature de la réponse.</p>

??? success "Corrigé de la série D"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{S(3;4)}\)</span></li>
    <li value="2">Un minimum égal à <span class="arithmatex">\(-5\)</span>.</li>
    <li value="3"><span class="arithmatex">\(\boxed{(x+2)^2-3}\)</span></li>
    <li value="4"><span class="arithmatex">\(\boxed{-2&lt;x\leq6}\)</span></li>
    <li value="5"><span class="arithmatex">\(\boxed{(x-7)(x+7)}\)</span> (retour N02)</li>
    <li value="6"><span class="arithmatex">\(\boxed{x=-5}\)</span></li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Cette reprise de rédaction est formative ; elle ne change pas la réussite aux automatismes.</div>

---

*Ces questions reprennent le diaporama d'automatismes N05 utilisé en classe. Licence CC BY-NC-SA 4.0 : réutilisation libre en classe, en citant la source.*
