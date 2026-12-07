---
title: "Automatismes Première spécialité – Probabilités conditionnelles : exercices corrigés et entraînement interactif"
description: "24 questions d'automatismes de Première spécialité (probabilités conditionnelles), sans calculatrice, en 4 séries chronométrées, avec corrigés détaillés et entraînement interactif."
---

# Automatismes N22 — Probabilités conditionnelles

24 questions **sans calculatrice**, réparties en 4 séries courtes à faire en quelques minutes. Chercher d'abord seul, puis ouvrir le corrigé.

<div class="auto-actions" markdown>
[⚡ Faire l'entraînement interactif](qcm-N22-probabilites-conditionnelles.md){ .md-button .md-button--primary }
[📄 Diaporama PDF à projeter](AUTOMATISMES_N22_PROBABILITES_CONDITIONNELLES.pdf){ .md-button }
[📖 Revoir la notion](../notions/N22-probabilites-conditionnelles.md){ .md-button }
</div>

## Série A — 

<div class="auto-consigne" markdown>
**Consigne.** Traduire les notations et calculer des probabilités conditionnelles simples.
</div>

<ol class="auto-questions">
<li value="1">Lire <span class="arithmatex">\(P_A(B)\)</span> en phrase.</li>
<li value="2">Formule de <span class="arithmatex">\(P_A(B)\)</span> avec <span class="arithmatex">\(P(A)\neq0\)</span>.</li>
<li value="3">Si <span class="arithmatex">\(P(A\cap B)=0{,}18\)</span> et <span class="arithmatex">\(P(A)=0{,}6\)</span>, calculer <span class="arithmatex">\(P_A(B)\)</span>.</li>
<li value="4">Si <span class="arithmatex">\(P_A(B)=0{,}4\)</span> et <span class="arithmatex">\(P(A)=0{,}5\)</span>, calculer <span class="arithmatex">\(P(A\cap B)\)</span>.</li>
<li value="5">Si <span class="arithmatex">\(A\)</span> et <span class="arithmatex">\(B\)</span> sont incompatibles, que vaut <span class="arithmatex">\(P(A\cap B)\)</span> ?</li>
<li value="6">Si <span class="arithmatex">\(P(A)=0{,}7\)</span>, calculer <span class="arithmatex">\(P(\overline A)\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Toujours vérifier l'événement de conditionnement.</li><li><span class="arithmatex">\(P_A(B)\)</span> signifie : parmi les <span class="arithmatex">\(A\)</span>.</li><li>Utiliser le complément quand c'est plus rapide.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Ne pas confondre <span class="arithmatex">\(P_A(B)\)</span> et <span class="arithmatex">\(P_B(A)\)</span>.</li><li>Une probabilité est entre <span class="arithmatex">\(0\)</span> et <span class="arithmatex">\(1\)</span>.</li></ul>

??? success "Corrigé de la série A"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{\text{probabilité de }B\text{ sachant }A}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(\boxed{P_A(B)=\dfrac{P(A\cap B)}{P(A)}}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(P_A(B)=\)</span><wbr><span class="arithmatex">\(0{,}18/0{,}6=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}3}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(P(A\cap B)=\)</span><wbr><span class="arithmatex">\(0{,}4\times0{,}5=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}2}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(\boxed{P(A\cap B)=0}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(P(\overline A)=\)</span><wbr><span class="arithmatex">\(1-0{,}7=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}3}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Formule clé : <span class="arithmatex">\(P(A\cap B)=\)</span><wbr><span class="arithmatex">\(P(A) imes P_A(B)\)</span>. Complément : <span class="arithmatex">\(P(\overline A)=1-P(A)\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> L'ordre dans <span class="arithmatex">\(P_A(B)\)</span> est essentiel.</div>

## Série B — 

<div class="auto-consigne" markdown>
**Consigne.** Compléter mentalement des branches et calculer des probabilités d'intersections.
</div>

<ol class="auto-questions">
<li value="1">Sur une branche, <span class="arithmatex">\(P(A)=0{,}35\)</span>. Que vaut <span class="arithmatex">\(P(\overline A)\)</span> ?</li>
<li value="2">Si <span class="arithmatex">\(P(A)=0{,}4\)</span> et <span class="arithmatex">\(P_A(B)=0{,}7\)</span>, calculer <span class="arithmatex">\(P(A\cap B)\)</span>.</li>
<li value="3">Si <span class="arithmatex">\(P(\overline A)=0{,}6\)</span> et <span class="arithmatex">\(P_{\overline A}(B)=\)</span><wbr><span class="arithmatex">\(0{,}25\)</span>, calculer <span class="arithmatex">\(P(\overline A\cap B)\)</span>.</li>
<li value="4">Deuxième branche après <span class="arithmatex">\(A\)</span> : <span class="arithmatex">\(P_A(B)=0{,}2\)</span>. Que vaut <span class="arithmatex">\(P_A(\overline B)\)</span> ?</li>
<li value="5">Si <span class="arithmatex">\(P(A\cap B)=0{,}12\)</span> et <span class="arithmatex">\(P(\overline A\cap B)=\)</span><wbr><span class="arithmatex">\(0{,}18\)</span>, calculer <span class="arithmatex">\(P(B)\)</span>.</li>
<li value="6">Nommer la formule utilisée à la question précédente.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Sur deux branches issues d'un même noeud, la somme vaut <span class="arithmatex">\(1\)</span>.</li><li>Pour une intersection : multiplier le long du chemin.</li><li>Pour un total : additionner les chemins qui mènent à l'événement.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Les probabilités conditionnelles dépendent du noeud de départ.</li><li>Ne pas additionner les branches d'un même chemin.</li></ul>

??? success "Corrigé de la série B"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(P(\overline A)=\)</span><wbr><span class="arithmatex">\(1-0{,}35=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}65}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(P(A\cap B)=\)</span><wbr><span class="arithmatex">\(0{,}4\times0{,}7=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}28}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(0{,}6\times0{,}25=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}15}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(P_A(\overline B)=\)</span><wbr><span class="arithmatex">\(1-0{,}2=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}8}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(P(B)=\)</span><wbr><span class="arithmatex">\(0{,}12+0{,}18=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}30}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(\boxed{formule des probabilités totales}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Multiplier le long d'un chemin. Additionner les chemins incompatibles qui réalisent le même événement.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> L'arbre impose l'ordre des conditions.</div>

## Série C — 

<div class="auto-consigne" markdown>
**Consigne.** Lire un tableau d'effectifs et passer aux probabilités.
</div>

<ol class="auto-questions">
<li value="1">Dans une classe de <span class="arithmatex">\(30\)</span> élèves, <span class="arithmatex">\(18\)</span> sont filles. Probabilité de choisir une fille ?</li>
<li value="2">Parmi les <span class="arithmatex">\(18\)</span> filles, <span class="arithmatex">\(6\)</span> font option théâtre. Calculer <span class="arithmatex">\(P_F(T)\)</span>.</li>
<li value="3">Dans la classe, <span class="arithmatex">\(10\)</span> élèves font théâtre. Combien de garçons font théâtre ?</li>
<li value="4">Calculer <span class="arithmatex">\(P(F\cap T)\)</span> avec les données précédentes.</li>
<li value="5">Calculer <span class="arithmatex">\(P(T)\)</span>.</li>
<li value="6">Calculer <span class="arithmatex">\(P_T(F)\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Transformer un effectif en probabilité : diviser par le total.</li><li>Condition : diviser par le total de la ligne ou de la colonne concernée.</li><li>Vérifier l'univers utilisé.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Changer de dénominateur quand on conditionne.</li><li><span class="arithmatex">\(P_F(T)\)</span> et <span class="arithmatex">\(P_T(F)\)</span> peuvent être différents.</li></ul>

??? success "Corrigé de la série C"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(P(F)=18/30=\boxed{0{,}6}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(P_F(T)=\)</span><wbr><span class="arithmatex">\(6/18=\)</span><wbr><span class="arithmatex">\(\boxed{\frac13}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(10-6=\boxed{4}\)</span> garçons font théâtre.</li>
    <li value="4"><span class="arithmatex">\(P(F\cap T)=\)</span><wbr><span class="arithmatex">\(6/30=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}2}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(P(T)=\)</span><wbr><span class="arithmatex">\(10/30=\)</span><wbr><span class="arithmatex">\(\boxed{\frac13}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(P_T(F)=\)</span><wbr><span class="arithmatex">\(6/10=\)</span><wbr><span class="arithmatex">\(\boxed{0{,}6}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Tableau : choisir le bon total de référence. Intersection : case du tableau sur total général.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Une même case peut servir à plusieurs quotients selon la condition.</div>

## Série D — Réponses courtes : type épreuve

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Écrire seulement le résultat demandé. Aucune justification attendue. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(P(A)&gt;0\)</span>. Exprimer <span class="arithmatex">\(P_A(B)\)</span> à l'aide de <span class="arithmatex">\(P(A\cap B)\)</span> et <span class="arithmatex">\(P(A)\)</span>.</li>
<li value="2"><span class="arithmatex">\(P(A)=0{,}4\)</span>, <span class="arithmatex">\(P_A(B)=0{,}5\)</span>. Calculer <span class="arithmatex">\(P(A\cap B)\)</span>.</li>
<li value="3">Sur les deux branches issues d'un même nœud, on lit <span class="arithmatex">\(B\)</span> et <span class="arithmatex">\(\overline B\)</span>. Que vaut la somme des deux probabilités ?</li>
<li value="4">Lire <span class="arithmatex">\(P(A\cap B)\)</span> avec les mots « probabilité », « et ».</li>
<li value="5"><span class="arithmatex">\(P(A\cap B)=0{,}08\)</span>, <span class="arithmatex">\(P(A)=0{,}2\)</span>. Calculer <span class="arithmatex">\(P_A(B)\)</span>.</li>
<li value="6"><span class="arithmatex">\(A\)</span> et <span class="arithmatex">\(\overline A\)</span> forment un système complet d'événements. Compléter : <span class="arithmatex">\(P(B)=P(A\cap B)+\ldots\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><p>Numéroter les réponses. Si une question bloque, poursuivre puis y revenir.</p>
    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes, unités et nature de la réponse.</p>

??? success "Corrigé de la série D"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{P_A(B)=\dfrac{P(A\cap B)}{P(A)}}\)</span></li>
    <li value="2"><span class="arithmatex">\(\boxed{0{,}2}\)</span></li>
    <li value="3"><span class="arithmatex">\(\boxed{1}\)</span></li>
    <li value="4">La probabilité que <span class="arithmatex">\(A\)</span> et <span class="arithmatex">\(B\)</span> se réalisent.</li>
    <li value="5"><span class="arithmatex">\(\boxed{0{,}4}\)</span></li>
    <li value="6"><span class="arithmatex">\(\boxed{P(\overline A\cap B)}\)</span></li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Cette reprise de rédaction est formative ; elle ne change pas la réussite aux automatismes.</div>

---

*Ces questions reprennent le diaporama d'automatismes N22 utilisé en classe. Licence CC BY-NC-SA 4.0 : réutilisation libre en classe, en citant la source.*
