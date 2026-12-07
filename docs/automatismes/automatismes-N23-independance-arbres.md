---
title: "Automatismes Première spécialité – Indépendance et arbres : exercices corrigés et entraînement interactif"
description: "24 questions d'automatismes de Première spécialité (indépendance et arbres), sans calculatrice, en 4 séries chronométrées, avec corrigés détaillés et entraînement interactif."
---

# Automatismes N23 — Indépendance et arbres

24 questions **sans calculatrice**, réparties en 4 séries courtes à faire en quelques minutes. Chercher d'abord seul, puis ouvrir le corrigé.

<div class="auto-actions" markdown>
[⚡ Faire l'entraînement interactif](qcm-N23-independance-arbres.md){ .md-button .md-button--primary }
[📄 Diaporama PDF à projeter](AUTOMATISMES_N23_INDEPENDANCE_ARBRES.pdf){ .md-button }
[📖 Revoir la notion](../notions/N23-independance-arbres.md){ .md-button }
</div>

## Série A — Réactivation : notions des chapitres précédents

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite.
</div>

<div class="auto-figure"><img src="../figures/N23-independance-arbres-f4ffd3de63.svg" alt="Figure de la série A" width="369"></div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(P(A)=0{,}4\)</span> et <span class="arithmatex">\(P_A(B)=0{,}5\)</span>. Calculer <span class="arithmatex">\(P(A\cap B)\)</span>.</li>
<li value="2"><span class="arithmatex">\(P(A)=0{,}6\)</span>, <span class="arithmatex">\(P(B)=0{,}5\)</span> et <span class="arithmatex">\(P(A\cap B)=0{,}3\)</span>. <span class="arithmatex">\(A\)</span> et <span class="arithmatex">\(B\)</span> sont-ils indépendants ?</li>
<li value="3">Factoriser <span class="arithmatex">\(4x^2-25\)</span>.</li>
<li value="4"><span class="arithmatex">\(f(2)=3\)</span> et <span class="arithmatex">\(f'(2)=-1\)</span>. Donner l'équation de la tangente en <span class="arithmatex">\(2\)</span>.</li>
<li value="5">Factoriser <span class="arithmatex">\(6x^2-9x\)</span>.</li>
<li value="6">Figure 1 : résoudre graphiquement <span class="arithmatex">\(f(x)&gt;0\)</span>.</li>
</ol>

??? success "Corrigé de la série A"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{0{,}2}\)</span> (N22 : arbres pondérés)</li>
    <li value="2"><span class="arithmatex">\(\boxed{\text{oui}}\)</span> : <span class="arithmatex">\(0{,}6\times0{,}5=0{,}3\)</span> (N22 : indépendance)</li>
    <li value="3"><span class="arithmatex">\(\boxed{(2x-5)(2x+5)}\)</span> (N02 : différence de carrés)</li>
    <li value="4"><span class="arithmatex">\(\boxed{y=-x+5}\)</span> (N08 : tangente)</li>
    <li value="5"><span class="arithmatex">\(\boxed{3x(2x-3)}\)</span> (factorisation)</li>
    <li value="6"><span class="arithmatex">\(\boxed{]1;3[}\)</span> (signe lu sur la courbe)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q1 : <span class="arithmatex">\(P(A)\times P_A(B)\)</span>. Q3 : <span class="arithmatex">\(a^2-b^2=(a-b)(a+b)\)</span> avec <span class="arithmatex">\(a=2x\)</span>, <span class="arithmatex">\(b=5\)</span>. Q4 : <span class="arithmatex">\(y=f(2)+f'(2)(x-2)\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q3 : <span class="arithmatex">\(4x^2=(2x)^2\)</span>. Q6 : les bornes <span class="arithmatex">\(1\)</span> et <span class="arithmatex">\(3\)</span> sont exclues.</div>

## Série B — 

<div class="auto-consigne" markdown>
**Consigne.** Exploiter un arbre pondéré avec deux niveaux.
</div>

<ol class="auto-questions">
<li value="1">On donne <span class="arithmatex">\(P(A)=0{,}3\)</span>, <span class="arithmatex">\(P_A(B)=0{,}6\)</span> et <span class="arithmatex">\(P_{\overline A}(B)=0{,}2\)</span>. Calculer <span class="arithmatex">\(P(A\cap B)\)</span>.</li>
<li value="2">Calculer <span class="arithmatex">\(P(\overline A\cap B)\)</span>.</li>
<li value="3">Calculer <span class="arithmatex">\(P(B)\)</span>.</li>
<li value="4">Calculer <span class="arithmatex">\(P(A\cap\overline B)\)</span>.</li>
<li value="5">Calculer <span class="arithmatex">\(P(\overline B)\)</span>.</li>
<li value="6">Calculer <span class="arithmatex">\(P_B(A)\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Sur une branche, multiplier les probabilités.</li><li>Pour <span class="arithmatex">\(P(B)\)</span>, additionner les chemins qui finissent par <span class="arithmatex">\(B\)</span>.</li><li>Une probabilité conditionnelle inverse nécessite une division.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Ne pas confondre <span class="arithmatex">\(P_A(B)\)</span> et <span class="arithmatex">\(P_B(A)\)</span>.</li><li>Un arbre pondéré doit avoir des branches complémentaires.</li></ul>

??? success "Corrigé de la série B"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(P(A\cap B)=\)</span><wbr><span class="arithmatex">\(0{,}3\times0{,}6=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}18}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(P(\overline A\cap B)=\)</span><wbr><span class="arithmatex">\(0{,}7\times0{,}2=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}14}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(P(B)=\)</span><wbr><span class="arithmatex">\(0{,}18+0{,}14=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}32}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(P(A\cap\overline B)=\)</span><wbr><span class="arithmatex">\(0{,}3\times0{,}4=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}12}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(P(\overline B)=\)</span><wbr><span class="arithmatex">\(1-0{,}32=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}68}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(P_B(A)=\)</span><wbr><span class="arithmatex">\(\dfrac{0{,}18}{0{,}32}=\)</span><wbr><span class="arithmatex">\(\boxed{\dfrac{9}{16}}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Multiplier le long d'un chemin. Additionner les chemins incompatibles. Conditionner en divisant par la probabilité de la condition.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> La formule de Bayes est ici seulement la formule conditionnelle réorganisée.</div>

## Série C — 

<div class="auto-consigne" markdown>
**Consigne.** Travailler des épreuves répétées indépendantes.
</div>

<ol class="auto-questions">
<li value="1">Trois essais indépendants ont une probabilité de succès <span class="arithmatex">\(p=0{,}4\)</span>. Calculer la probabilité de <span class="arithmatex">\(SSS\)</span>.</li>
<li value="2">Calculer la probabilité de <span class="arithmatex">\(EEF\)</span>, où <span class="arithmatex">\(E\)</span> signifie échec et <span class="arithmatex">\(S\)</span> succès.</li>
<li value="3">Calculer la probabilité d'obtenir exactement un succès.</li>
<li value="4">Calculer la probabilité d'obtenir aucun succès.</li>
<li value="5">Calculer la probabilité d'obtenir au moins un succès.</li>
<li value="6">Combien de chemins donnent exactement deux succès en trois essais ?</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Chaque chemin a une probabilité obtenue par produit.</li><li>Compter les chemins ayant le même nombre de succès.</li><li>« Au moins un » se traite souvent par le complément.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Les chemins <span class="arithmatex">\(SSE\)</span>, <span class="arithmatex">\(SES\)</span>, <span class="arithmatex">\(ESS\)</span> sont différents.</li><li>L'indépendance autorise le produit des probabilités.</li></ul>

??? success "Corrigé de la série C"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(P(SSS)=\)</span><wbr><span class="arithmatex">\(0{,}4^3=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}064}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(P(EES)=\)</span><wbr><span class="arithmatex">\(0{,}6\times0{,}6\times0{,}4=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}144}\)</span>.</li>
    <li value="3">Il y a 3 chemins : <span class="arithmatex">\(3\times0{,}4\times0{,}6^2=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}432}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(P(EEE)=\)</span><wbr><span class="arithmatex">\(0{,}6^3=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}216}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(1-P(EEE)=\)</span><wbr><span class="arithmatex">\(1-0{,}216=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}784}\)</span>.</li>
    <li value="6">Les chemins <span class="arithmatex">\(SSE\)</span>, <span class="arithmatex">\(SES\)</span>, <span class="arithmatex">\(ESS\)</span> : <span class="arithmatex">\(\boxed{3 chemins}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Produit sur un chemin ; somme sur plusieurs chemins. Pour 3 essais, on peut lister rapidement les chemins.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Ne pas oublier le coefficient de comptage.</div>

## Série D — Réponses courtes : type épreuve

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Écrire seulement le résultat demandé. Aucune justification attendue. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(A,B\)</span> sont indépendants, <span class="arithmatex">\(P(A)=0{,}2\)</span>, <span class="arithmatex">\(P(B)=0{,}6\)</span>. Calculer <span class="arithmatex">\(P(A\cap B)\)</span>.</li>
<li value="2"><span class="arithmatex">\(P(A)&gt;0\)</span> et <span class="arithmatex">\(P_A(B)=P(B)\)</span>. Que conclure sur <span class="arithmatex">\(A,B\)</span> ?</li>
<li value="3">Sur un arbre pondéré, quelle opération donne la probabilité d'un chemin ?</li>
<li value="4">Deux événements incompatibles de probabilités non nulles peuvent-ils être indépendants ?</li>
<li value="5">Calculer <span class="arithmatex">\(1+2+3+\dots+20\)</span>.</li>
<li value="6"><span class="arithmatex">\(\vec u(2\,;-3)\)</span> et <span class="arithmatex">\(\vec v(3\,;2)\)</span> sont-ils orthogonaux ?</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><p>Numéroter les réponses. Si une question bloque, poursuivre puis y revenir.</p>
    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes, unités et nature de la réponse.</p>

??? success "Corrigé de la série D"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{0{,}12}\)</span></li>
    <li value="2">Ils sont indépendants.</li>
    <li value="3">Le produit des probabilités des branches.</li>
    <li value="4">Non.</li>
    <li value="5"><span class="arithmatex">\(\boxed{210}\)</span> (retour N13)</li>
    <li value="6"><span class="arithmatex">\(\boxed{\text{oui}}\)</span> (retour N17 : <span class="arithmatex">\(6-6=0\)</span>)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Cette reprise de rédaction est formative ; elle ne change pas la réussite aux automatismes.</div>

---

*Ces questions reprennent le diaporama d'automatismes N23 utilisé en classe. Licence CC BY-NC-SA 4.0 : réutilisation libre en classe, en citant la source.*
