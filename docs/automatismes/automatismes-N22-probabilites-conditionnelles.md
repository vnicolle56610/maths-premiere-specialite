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

## Série A — Réactivation : notions des chapitres précédents

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite. Tableau 3pt
</div>

<div class="auto-figure"><table class="auto-tableau"><tr><th></th><th>Sportif</th><th>Non sportif</th></tr><tr><th>Hommes</th><td><span class="arithmatex">\(28\)</span></td><td><span class="arithmatex">\(12\)</span></td></tr><tr><th>Femmes</th><td><span class="arithmatex">\(24\)</span></td><td><span class="arithmatex">\(36\)</span></td></tr><tr><th></th></tr></table></div>

<ol class="auto-questions">
<li value="1">On lance un dé équilibré. Donner la probabilité d'obtenir un nombre pair.</li>
<li value="2">Tableau : on choisit une personne au hasard. Donner la probabilité que ce soit une femme sportive.</li>
<li value="3">Écrire sous forme d'intervalle : <span class="arithmatex">\(-3&lt;x\leq2\)</span>.</li>
<li value="4">Sur quel intervalle <span class="arithmatex">\(-2(x-1)(x-4)\)</span> est-il positif ou nul ?</li>
<li value="5">Tableau : parmi les hommes, quelle est la proportion de sportifs ?</li>
<li value="6">Un prix passe de <span class="arithmatex">\(50\)</span> € à <span class="arithmatex">\(58\)</span> €. Donner le taux d'évolution.</li>
</ol>

??? success "Corrigé de la série A"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{\tfrac12}\)</span> (Seconde : probabilités)</li>
    <li value="2"><span class="arithmatex">\(\boxed{0{,}24}\)</span> (tableau croisé)</li>
    <li value="3"><span class="arithmatex">\(\boxed{]-3;2]}\)</span> (N01 : intervalles)</li>
    <li value="4"><span class="arithmatex">\(\boxed{[1;4]}\)</span> (N06 : signe d'un trinôme)</li>
    <li value="5"><span class="arithmatex">\(\boxed{\tfrac{28}{40}=0{,}7}\)</span> (fréquence conditionnelle)</li>
    <li value="6"><span class="arithmatex">\(\boxed{+16\,\%}\)</span> (taux d'évolution)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q2 : <span class="arithmatex">\(\frac{24}{100}\)</span>. Q4 : <span class="arithmatex">\(a=-2&lt;0\)</span> : positif entre les racines. Q5 : on se restreint à la ligne « Hommes ». Q6 : <span class="arithmatex">\(\frac{58-50}{50}\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q2 et Q5 : « parmi tous » (total <span class="arithmatex">\(100\)</span>) ou « parmi les hommes » (total <span class="arithmatex">\(40\)</span>). Q3 : crochet fermé sur <span class="arithmatex">\(2\)</span>, ouvert sur <span class="arithmatex">\(-3\)</span>.</div>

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
<li value="5"><span class="arithmatex">\(f(x)=\sqrt x\)</span>. Calculer <span class="arithmatex">\(f'(4)\)</span>.</li>
<li value="6">Donner l'équation réduite de la droite passant par <span class="arithmatex">\(A(0\,;3)\)</span> et <span class="arithmatex">\(B(2\,;7)\)</span>.</li>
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
    <li value="5"><span class="arithmatex">\(\boxed{\tfrac14}\)</span> (retour N09 : <span class="arithmatex">\(f'(x)=\tfrac1{2\sqrt x}\)</span>)</li>
    <li value="6"><span class="arithmatex">\(\boxed{y=2x+3}\)</span> (retour N15)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Cette reprise de rédaction est formative ; elle ne change pas la réussite aux automatismes.</div>

---

*Ces questions reprennent le diaporama d'automatismes N22 utilisé en classe. Licence CC BY-NC-SA 4.0 : réutilisation libre en classe, en citant la source.*
