---
title: "Automatismes Première spécialité – Variations et extremums : exercices corrigés et entraînement interactif"
description: "24 questions d'automatismes de Première spécialité (variations et extremums), sans calculatrice, en 4 séries chronométrées, avec corrigés détaillés et entraînement interactif."
---

# Automatismes N10 — Variations et extremums

24 questions **sans calculatrice**, réparties en 4 séries courtes à faire en quelques minutes. Chercher d'abord seul, puis ouvrir le corrigé.

<div class="auto-actions" markdown>
[⚡ Faire l'entraînement interactif](qcm-N10-variations-extremums.md){ .md-button .md-button--primary }
[📄 Diaporama PDF à projeter](AUTOMATISMES_N10_VARIATIONS_EXTREMUMS.pdf){ .md-button }
[📖 Revoir la notion](../notions/N10-variations-extremums.md){ .md-button }
</div>

## Série A — Réactivation : notions des chapitres précédents

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1">Soit <span class="arithmatex">\(f(x)=x^3-6x^2+1\)</span>. Donner <span class="arithmatex">\(f'(x)\)</span>.</li>
<li value="2">Sur quel intervalle <span class="arithmatex">\(x^2-4x+3\)</span> est-il strictement négatif ?</li>
<li value="3">Donner un contre-exemple à : « pour tout réel <span class="arithmatex">\(x\)</span>, <span class="arithmatex">\(x^2\geq x\)</span> ».</li>
<li value="4"><span class="arithmatex">\(\vec u\begin{pmatrix}3\\-2\end{pmatrix}\)</span> et <span class="arithmatex">\(\vec v\begin{pmatrix}-6\\4\end{pmatrix}\)</span>. Donner <span class="arithmatex">\(\det(\vec u,\vec v)\)</span>. Les vecteurs sont-ils colinéaires ?</li>
<li value="5">Un prix passe de <span class="arithmatex">\(80\)</span> € à <span class="arithmatex">\(92\)</span> €. Donner le taux d'évolution en pourcentage.</li>
<li value="6">Calculer <span class="arithmatex">\(\dfrac23-\dfrac56+\dfrac14\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes et nature de la réponse.</p>

??? success "Corrigé de la série A"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{f'(x)=3x^2-12x}\)</span> (N09 : dériver)</li>
    <li value="2"><span class="arithmatex">\(\boxed{]1;3[}\)</span> (N06 : signe d'un trinôme)</li>
    <li value="3">par exemple <span class="arithmatex">\(\boxed{x=\tfrac12}\)</span> : <span class="arithmatex">\(\tfrac14&lt;\tfrac12\)</span> (N01 : contre-exemple)</li>
    <li value="4"><span class="arithmatex">\(\boxed{0}\)</span> : oui, colinéaires (N04 : colinéarité)</li>
    <li value="5"><span class="arithmatex">\(\boxed{+15\,\%}\)</span> (évolutions)</li>
    <li value="6"><span class="arithmatex">\(\boxed{\dfrac1{12}}\)</span> (calcul fractionnaire)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q2 : racines <span class="arithmatex">\(1\)</span> et <span class="arithmatex">\(3\)</span> ; <span class="arithmatex">\(a&gt;0\)</span> : négatif entre les racines. Q4 : <span class="arithmatex">\(3\times4-(-2)\times(-6)\)</span>. Q6 : dénominateur commun <span class="arithmatex">\(12\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q3 : tout <span class="arithmatex">\(x\)</span> de <span class="arithmatex">\(]0;1[\)</span> convient ; un seul exemple suffit.</div>

## Série B — Signe de <span class="arithmatex">\(f'\)</span> et variations

<p class="auto-meta">⏱ 8 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Passer du signe de la dérivée au sens de variation de la fonction.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(f'(x)=2x-4\)</span>. Variations de <span class="arithmatex">\(f\)</span> sur <span class="arithmatex">\(\mathbb R\)</span>.</li>
<li value="2"><span class="arithmatex">\(g'(x)=-3x+6\)</span>. Variations de <span class="arithmatex">\(g\)</span> sur <span class="arithmatex">\(\mathbb R\)</span>.</li>
<li value="3"><span class="arithmatex">\(h'(x)=(x-1)(x+3)\)</span>. Signe de <span class="arithmatex">\(h'\)</span> sur <span class="arithmatex">\(\mathbb R\)</span>.</li>
<li value="4"><span class="arithmatex">\(u(x)=x^2-4x+1\)</span>. Donner l'extremum sur <span class="arithmatex">\(\mathbb R\)</span>.</li>
<li value="5"><span class="arithmatex">\(v(x)=-x^2+6x+2\)</span>. Donner l'extremum sur <span class="arithmatex">\(\mathbb R\)</span>.</li>
<li value="6">Si <span class="arithmatex">\(w'(x)=x^2+1\)</span>, que peut-on dire des variations de <span class="arithmatex">\(w\)</span> ?</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li><span class="arithmatex">\(f'&gt;0\)</span> : la fonction augmente.</li><li><span class="arithmatex">\(f'&lt;0\)</span> : la fonction diminue.</li><li>Chercher d'abord les zéros de <span class="arithmatex">\(f'\)</span>.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Le signe de <span class="arithmatex">\(f'\)</span>, pas celui de <span class="arithmatex">\(f\)</span>, donne les variations.</li><li>Un extremum local correspond souvent à un changement de signe de <span class="arithmatex">\(f'\)</span>.</li></ul>

??? success "Corrigé de la série B"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(2x-4=0\iff x=2\)</span>. <span class="arithmatex">\(f'&lt;0\)</span> si <span class="arithmatex">\(x&lt;2\)</span>, <span class="arithmatex">\(f'&gt;0\)</span> si <span class="arithmatex">\(x&gt;2\)</span>. Donc <span class="arithmatex">\(f\)</span> décroît puis croît.</li>
    <li value="2"><span class="arithmatex">\(-3x+6=0\iff x=2\)</span>. <span class="arithmatex">\(g'&gt;0\)</span> si <span class="arithmatex">\(x&lt;2\)</span>, <span class="arithmatex">\(g'&lt;0\)</span> si <span class="arithmatex">\(x&gt;2\)</span>. Donc <span class="arithmatex">\(g\)</span> croît puis décroît.</li>
    <li value="3">Les zéros sont <span class="arithmatex">\(-3\)</span> et <span class="arithmatex">\(1\)</span>. Signe : <span class="arithmatex">\(\boxed{+}\)</span> sur <span class="arithmatex">\(\left]-\infty;-3\right[\cup\left]1;+\infty\right[\)</span>, <span class="arithmatex">\(\boxed{-}\)</span> sur <span class="arithmatex">\(\left]-3;1\right[\)</span>.</li>
    <li value="4"><span class="arithmatex">\(u'(x)=2x-4\)</span>, donc minimum en <span class="arithmatex">\(2\)</span>. <span class="arithmatex">\(u(2)=4-8+1=\boxed{-3}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(v'(x)=-2x+6\)</span>, donc maximum en <span class="arithmatex">\(3\)</span>. <span class="arithmatex">\(v(3)=-9+18+2=\boxed{11}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(x^2+1&gt;0\)</span> pour tout réel <span class="arithmatex">\(x\)</span>. Donc <span class="arithmatex">\(w\)</span> est <span class="arithmatex">\(\boxed{\text{strictement croissante}}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Une ligne de signe de <span class="arithmatex">\(f'\)</span> se transforme en ligne de variations de <span class="arithmatex">\(f\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Le mot « extremum » demande une valeur de la fonction, pas seulement l'abscisse.</div>

## Série C — Extremums sur intervalle

<p class="auto-meta">⏱ 8 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Identifier les valeurs candidates puis conclure sur l'intervalle demandé.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(f(x)=x^2-4x+5\)</span> sur <span class="arithmatex">\([0;4]\)</span>. Donner le minimum.</li>
<li value="2">Pour la même fonction, donner le maximum sur <span class="arithmatex">\([0;4]\)</span>.</li>
<li value="3"><span class="arithmatex">\(g(x)=-x^2+2x+3\)</span> sur <span class="arithmatex">\([-1;4]\)</span>. Donner le maximum.</li>
<li value="4">Pour la même fonction, donner le minimum sur <span class="arithmatex">\([-1;4]\)</span>.</li>
<li value="5">Donner le minimum de <span class="arithmatex">\((x-2)^2+1\)</span> sur <span class="arithmatex">\(\mathbb R\)</span>.</li>
<li value="6">Optimisation : <span class="arithmatex">\(A(x)=x(10-2x)\)</span>, <span class="arithmatex">\(0\leq x\leq5\)</span>. Donner l'abscisse du maximum.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Sur un segment, tester aussi les bornes.</li><li>Une forme canonique donne vite l'extremum.</li><li>Pour optimiser, étudier les variations.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Un maximum sur un intervalle fermé peut être à une borne.</li><li>Ne pas conclure avec l'abscisse si la question demande la valeur.</li></ul>

??? success "Corrigé de la série C"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(f(x)=(x-2)^2+1\)</span>. Le minimum est atteint en <span class="arithmatex">\(2\)</span> et vaut <span class="arithmatex">\(\boxed{1}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(f(0)=5\)</span> et <span class="arithmatex">\(f(4)=5\)</span>. Le maximum sur <span class="arithmatex">\([0;4]\)</span> vaut <span class="arithmatex">\(\boxed{5}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(g(x)=-(x-1)^2+4\)</span>. Le maximum vaut <span class="arithmatex">\(\boxed{4}\)</span>, atteint en <span class="arithmatex">\(1\)</span>.</li>
    <li value="4"><span class="arithmatex">\(g(-1)=0\)</span> et <span class="arithmatex">\(g(4)=-5\)</span>. Le minimum sur <span class="arithmatex">\([-1;4]\)</span> vaut <span class="arithmatex">\(\boxed{-5}\)</span>.</li>
    <li value="5"><span class="arithmatex">\((x-2)^2\geq0\)</span>, donc <span class="arithmatex">\((x-2)^2+1\geq1\)</span>. Minimum : <span class="arithmatex">\(\boxed{1}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(A(x)=-2x^2+10x\)</span>. Le sommet a pour abscisse <span class="arithmatex">\(\dfrac{-10}{2\times(-2)}=\)</span><wbr><span class="arithmatex">\(\boxed{\dfrac52}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Sur un segment, comparer les valeurs aux points critiques et aux bornes.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> L'abscisse d'un extremum et la valeur de l'extremum sont deux nombres différents.</div>

## Série D — Réponses courtes : type épreuve

<p class="auto-meta">⏱ 5 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Écrire seulement le résultat demandé. Aucune justification attendue. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(f'\)</span> passe du signe <span class="arithmatex">\(+\)</span> au signe <span class="arithmatex">\(-\)</span> en <span class="arithmatex">\(a\)</span>. Quel extremum <span class="arithmatex">\(f\)</span> admet-elle en <span class="arithmatex">\(a\)</span> ?</li>
<li value="2"><span class="arithmatex">\(f'(x)=x-5\)</span>. Pour quelle valeur de <span class="arithmatex">\(x\)</span> a-t-on <span class="arithmatex">\(f'(x)=0\)</span> ?</li>
<li value="3"><span class="arithmatex">\(f(x)=x^2+2x\)</span>. Pour quelle valeur de <span class="arithmatex">\(x\)</span> son minimum est-il atteint ?</li>
<li value="4"><span class="arithmatex">\(f'(x)&lt;0\)</span> sur un intervalle <span class="arithmatex">\(I\)</span>. Donner le sens de variation de <span class="arithmatex">\(f\)</span> sur <span class="arithmatex">\(I\)</span>.</li>
<li value="5"><span class="arithmatex">\(f(x)=2(x-3)^2+5\)</span>. Donner le minimum de <span class="arithmatex">\(f\)</span> sur <span class="arithmatex">\(\mathbb R\)</span> et la valeur de <span class="arithmatex">\(x\)</span> où il est atteint.</li>
<li value="6"><span class="arithmatex">\(f(x)=x^2\)</span>. Donner le taux de variation de <span class="arithmatex">\(f\)</span> entre <span class="arithmatex">\(1\)</span> et <span class="arithmatex">\(4\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><p>Numéroter les réponses. Si une question bloque, poursuivre puis y revenir.</p>
    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes, unités et nature de la réponse.</p>

??? success "Corrigé de la série D"

    <ol class="auto-corrige">
    <li value="1">Un maximum local.</li>
    <li value="2"><span class="arithmatex">\(\boxed{x=5}\)</span></li>
    <li value="3"><span class="arithmatex">\(\boxed{x=-1}\)</span></li>
    <li value="4">Strictement décroissante sur <span class="arithmatex">\(I\)</span>.</li>
    <li value="5"><span class="arithmatex">\(\boxed{5}\)</span>, atteint en <span class="arithmatex">\(\boxed{x=3}\)</span> (retour N05 : forme canonique)</li>
    <li value="6"><span class="arithmatex">\(\boxed{\dfrac{16-1}{4-1}=5}\)</span> (retour N07)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Cette reprise de rédaction est formative ; elle ne change pas la réussite aux automatismes.</div>

---

*Ces questions reprennent le diaporama d'automatismes N10 utilisé en classe. Licence CC BY-NC-SA 4.0 : réutilisation libre en classe, en citant la source.*
