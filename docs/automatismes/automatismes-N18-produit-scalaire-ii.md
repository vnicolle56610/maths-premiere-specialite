---
title: "Automatismes Première spécialité – Produit scalaire II : exercices corrigés et entraînement interactif"
description: "24 questions d'automatismes de Première spécialité (produit scalaire II), sans calculatrice, en 4 séries chronométrées, avec corrigés détaillés et entraînement interactif."
---

# Automatismes N18 — Produit scalaire II

24 questions **sans calculatrice**, réparties en 4 séries courtes à faire en quelques minutes. Chercher d'abord seul, puis ouvrir le corrigé.

<div class="auto-actions" markdown>
[⚡ Faire l'entraînement interactif](qcm-N18-produit-scalaire-ii.md){ .md-button .md-button--primary }
[📄 Diaporama PDF à projeter](AUTOMATISMES_N18_PRODUIT_SCALAIRE_II.pdf){ .md-button }
[📖 Revoir la notion](../notions/N18-produit-scalaire-ii.md){ .md-button }
</div>

## Série A — Réactivation : notions des chapitres précédents

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite.
</div>

<div class="auto-figure"><img src="../figures/N18-produit-scalaire-ii-c2e092957b.svg" alt="Figure de la série A" width="360"></div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(\vec u\begin{pmatrix}2\\3\end{pmatrix}\)</span> et <span class="arithmatex">\(\vec v\begin{pmatrix}-1\\4\end{pmatrix}\)</span>. Calculer <span class="arithmatex">\(\vec u\cdot\vec v\)</span>.</li>
<li value="2">Factoriser <span class="arithmatex">\(x^2-9\)</span>.</li>
<li value="3">Figure 1 : lire <span class="arithmatex">\(f(-2)\)</span> et l'antécédent de <span class="arithmatex">\(-2\)</span>.</li>
<li value="4">La tangente à <span class="arithmatex">\(\mathscr{C}_g\)</span> en <span class="arithmatex">\(x=2\)</span> passe par <span class="arithmatex">\((2\,;5)\)</span> et <span class="arithmatex">\((4\,;9)\)</span>. Donner <span class="arithmatex">\(g'(2)\)</span>.</li>
<li value="5">Résoudre <span class="arithmatex">\((2x-4)(x+5)=0\)</span>.</li>
<li value="6">Figure 1 : résoudre graphiquement <span class="arithmatex">\(f(x)&lt;0\)</span>.</li>
</ol>

??? success "Corrigé de la série A"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{10}\)</span> (N17 : produit scalaire)</li>
    <li value="2"><span class="arithmatex">\(\boxed{(x-3)(x+3)}\)</span> (N02 : identité remarquable)</li>
    <li value="3"><span class="arithmatex">\(\boxed{f(-2)=5}\)</span> ; antécédent de <span class="arithmatex">\(-2\)</span> : <span class="arithmatex">\(\boxed{3}\)</span> (N03 : image et antécédent)</li>
    <li value="4"><span class="arithmatex">\(\boxed{2}\)</span> (N08 : pente de la tangente)</li>
    <li value="5"><span class="arithmatex">\(\boxed{2}\)</span> et <span class="arithmatex">\(\boxed{-5}\)</span> (produit nul)</li>
    <li value="6"><span class="arithmatex">\(\boxed{S=]2;3]}\)</span> (lecture graphique)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q1 : <span class="arithmatex">\(2\times(-1)+3\times4\)</span>. Q4 : <span class="arithmatex">\(\frac{9-5}{4-2}\)</span>. Q6 : la courbe est sous l'axe des <span class="arithmatex">\(x\)</span> après son passage en <span class="arithmatex">\(2\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q3 : image = ordonnée ; antécédent = valeur de <span class="arithmatex">\(x\)</span>. Q6 : <span class="arithmatex">\(f(2)=0\)</span> donc <span class="arithmatex">\(2\)</span> est exclu.</div>

## Série B — Théorème d'Al-Kashi

<p class="auto-meta">⏱ 8 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Relier longueurs et angles dans un triangle quelconque.
</div>

<ol class="auto-questions">
<li value="1">Dans <span class="arithmatex">\(ABC\)</span>, <span class="arithmatex">\(AB=5\)</span>, <span class="arithmatex">\(AC=7\)</span> et <span class="arithmatex">\(\widehat{BAC}=60^\circ\)</span>. Calculer <span class="arithmatex">\(BC^2\)</span>.</li>
<li value="2">En déduire <span class="arithmatex">\(BC\)</span>.</li>
<li value="3">Dans <span class="arithmatex">\(ABC\)</span>, <span class="arithmatex">\(AB=5\)</span>, <span class="arithmatex">\(AC=6\)</span>, <span class="arithmatex">\(BC=7\)</span>. Calculer <span class="arithmatex">\(\cos(\widehat{BAC})\)</span>.</li>
<li value="4">Dans <span class="arithmatex">\(ABC\)</span>, <span class="arithmatex">\(AB=4\)</span>, <span class="arithmatex">\(AC=3\)</span>, <span class="arithmatex">\(BC=5\)</span>. Que vaut <span class="arithmatex">\(\widehat{BAC}\)</span> ?</li>
<li value="5">Si <span class="arithmatex">\(AB^2+AC^2-BC^2&lt;0\)</span>, l'angle <span class="arithmatex">\(\widehat{BAC}\)</span> est-il aigu ou obtus ?</li>
<li value="6">Écrire la formule d'Al-Kashi pour <span class="arithmatex">\(BC^2\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Côté opposé à l'angle : <span class="arithmatex">\(BC\)</span> est opposé à <span class="arithmatex">\(\widehat{BAC}\)</span>.</li><li><span class="arithmatex">\(\cos60^\circ=\dfrac12\)</span>.</li><li>Pour trouver un angle, isoler le cosinus.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Ne pas confondre le côté opposé et les côtés adjacents.</li><li>Al-Kashi généralise Pythagore.</li></ul>

??? success "Corrigé de la série B"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(BC^2=\)</span><wbr><span class="arithmatex">\(5^2+7^2-2\times5\times7\times\dfrac12=\)</span><wbr><span class="arithmatex">\(25+49-35=\)</span><wbr><span class="arithmatex">\(\boxed{39}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(BC=\boxed{\sqrt{39}}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(7^2=\)</span><wbr><span class="arithmatex">\(5^2+6^2-2\times5\times6\cos A\)</span>, donc <span class="arithmatex">\(\cos A=\)</span><wbr><span class="arithmatex">\(\dfrac{25+36-49}{60}=\)</span><wbr><span class="arithmatex">\(\boxed{\dfrac15}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(5^2=4^2+3^2\)</span>, donc le triangle est rectangle en <span class="arithmatex">\(A\)</span>, ainsi <span class="arithmatex">\(\boxed{\widehat{BAC}=90^\circ}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(\cos A=\)</span><wbr><span class="arithmatex">\(\dfrac{AB^2+AC^2-BC^2}{2AB\times AC}&lt;0\)</span>, donc l'angle est <span class="arithmatex">\(\boxed{\text{obtus}}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(\boxed{BC^2=AB^2+AC^2-2AB\times AC\cos(\widehat{BAC})}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Identifier le côté opposé à l'angle avant d'écrire la formule évite presque toutes les erreurs.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Le cosinus peut être négatif : cela indique un angle obtus.</div>

## Série C — Lieux géométriques

<p class="auto-meta">⏱ 8 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Reconnaître un lieu à partir d'une condition de produit scalaire.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(A(0;0)\)</span>, <span class="arithmatex">\(B(4;0)\)</span>, <span class="arithmatex">\(M(x;y)\)</span>. Donner <span class="arithmatex">\(\overrightarrow{MA}\)</span>.</li>
<li value="2">Donner <span class="arithmatex">\(\overrightarrow{MB}\)</span>.</li>
<li value="3">Écrire <span class="arithmatex">\(\overrightarrow{MA}\cdot\overrightarrow{MB}=\)</span><wbr><span class="arithmatex">\(0\)</span> en fonction de <span class="arithmatex">\(x\)</span> et <span class="arithmatex">\(y\)</span>.</li>
<li value="4">Transformer <span class="arithmatex">\(x^2+y^2-4x=0\)</span> sous forme canonique.</li>
<li value="5">Quel est le lieu des points <span class="arithmatex">\(M\)</span> tels que <span class="arithmatex">\(\overrightarrow{MA}\cdot\overrightarrow{MB}=\)</span><wbr><span class="arithmatex">\(0\)</span> ?</li>
<li value="6">Écrire l'équation du lieu <span class="arithmatex">\(\overrightarrow{AM}\cdot\overrightarrow{AB}=\)</span><wbr><span class="arithmatex">\(8\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li><span class="arithmatex">\(\overrightarrow{MA}=A-M\)</span> et <span class="arithmatex">\(\overrightarrow{MB}=B-M\)</span>.</li><li><span class="arithmatex">\(\overrightarrow{MA}\cdot\overrightarrow{MB}=\)</span><wbr><span class="arithmatex">\(0\)</span> traduit un angle droit.</li><li>Compléter le carré pour reconnaître un cercle.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Attention à l'ordre des vecteurs.</li><li>Une équation peut représenter une droite ou un cercle.</li></ul>

??? success "Corrigé de la série C"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\overrightarrow{MA}\left(\begin{smallmatrix}0-x\\0-y\end{smallmatrix}\right)=\)</span><wbr><span class="arithmatex">\(\boxed{\left(\begin{smallmatrix}-x\\-y\end{smallmatrix}\right)}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(\overrightarrow{MB}\left(\begin{smallmatrix}4-x\\-y\end{smallmatrix}\right)=\)</span><wbr><span class="arithmatex">\(\boxed{\left(\begin{smallmatrix}4-x\\-y\end{smallmatrix}\right)}\)</span>.</li>
    <li value="3"><span class="arithmatex">\((-x)(4-x)+(-y)(-y)=0\)</span>, donc <span class="arithmatex">\(\boxed{x^2+y^2-4x=0}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(x^2-4x+y^2=0\)</span>, donc <span class="arithmatex">\(\boxed{(x-2)^2+y^2=4}\)</span>.</li>
    <li value="5">C'est le <span class="arithmatex">\(\boxed{\text{cercle de diamètre $[AB]$}}\)</span>, de centre <span class="arithmatex">\((2;0)\)</span> et de rayon <span class="arithmatex">\(2\)</span>.</li>
    <li value="6"><span class="arithmatex">\(\overrightarrow{AM}\left(\begin{smallmatrix}x\\y\end{smallmatrix}\right)\)</span>, <span class="arithmatex">\(\overrightarrow{AB}\left(\begin{smallmatrix}4\\0\end{smallmatrix}\right)\)</span>, donc <span class="arithmatex">\(4x=8\)</span>, soit <span class="arithmatex">\(\boxed{x=2}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Un produit scalaire nul donne souvent un angle droit ; le lieu associé peut être un cercle.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> L'équation <span class="arithmatex">\((x-a)^2+(y-b)^2=r^2\)</span> se lit centre <span class="arithmatex">\((a;b)\)</span>, rayon <span class="arithmatex">\(r\)</span>.</div>

## Série D — Réponses courtes : type épreuve

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Écrire seulement le résultat demandé. Aucune justification attendue. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1">Développer <span class="arithmatex">\(\|\vec u-\vec v\|^2\)</span> avec le produit scalaire.</li>
<li value="2">Quel théorème retrouve-t-on dans Al-Kashi lorsque l'angle est droit ?</li>
<li value="3"><span class="arithmatex">\(A\ne B\)</span>. Donner le lieu des points <span class="arithmatex">\(M\)</span> tels que <span class="arithmatex">\(\overrightarrow{MA}\cdot\overrightarrow{MB}=\)</span><wbr><span class="arithmatex">\(0\)</span>.</li>
<li value="4">Un angle <span class="arithmatex">\(\alpha\in]0;\pi[\)</span> vérifie <span class="arithmatex">\(\cos\alpha&lt;0\)</span>. Qualifier cet angle.</li>
<li value="5"><span class="arithmatex">\((u_n)\)</span> est arithmétique de premier terme <span class="arithmatex">\(u_0=1\)</span> et de raison <span class="arithmatex">\(4\)</span>. Donner <span class="arithmatex">\(u_n\)</span> en fonction de <span class="arithmatex">\(n\)</span>.</li>
<li value="6">Donner l'équation réduite de la droite passant par <span class="arithmatex">\(A(0\,;3)\)</span> et <span class="arithmatex">\(B(2\,;7)\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><p>Numéroter les réponses. Si une question bloque, poursuivre puis y revenir.</p>
    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes, unités et nature de la réponse.</p>

??? success "Corrigé de la série D"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{\|\vec u\|^2-2\vec u\cdot\vec v+\|\vec v\|^2}\)</span></li>
    <li value="2">Le théorème de Pythagore.</li>
    <li value="3">Le cercle de diamètre <span class="arithmatex">\([AB]\)</span>, extrémités incluses.</li>
    <li value="4">Obtus.</li>
    <li value="5"><span class="arithmatex">\(\boxed{u_n=1+4n}\)</span> (retour N12)</li>
    <li value="6"><span class="arithmatex">\(\boxed{y=2x+3}\)</span> (retour N15)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Cette reprise de rédaction est formative ; elle ne change pas la réussite aux automatismes.</div>

---

*Ces questions reprennent le diaporama d'automatismes N18 utilisé en classe. Licence CC BY-NC-SA 4.0 : réutilisation libre en classe, en citant la source.*
