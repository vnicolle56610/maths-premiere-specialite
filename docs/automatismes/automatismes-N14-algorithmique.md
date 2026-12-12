---
title: "Automatismes Première spécialité – Algorithmique : exercices corrigés et entraînement interactif"
description: "24 questions d'automatismes de Première spécialité (algorithmique), sans calculatrice, en 4 séries chronométrées, avec corrigés détaillés et entraînement interactif."
---

# Automatismes N14 — Algorithmique

24 questions **sans calculatrice**, réparties en 4 séries courtes à faire en quelques minutes. Chercher d'abord seul, puis ouvrir le corrigé.

<div class="auto-actions" markdown>
[⚡ Faire l'entraînement interactif](qcm-N14-algorithmique.md){ .md-button .md-button--primary }
[📄 Diaporama PDF à projeter](AUTOMATISMES_N14_ALGORITHMIQUE.pdf){ .md-button }
[📖 Revoir la notion](../notions/N14-algorithmique.md){ .md-button }
</div>

## Série A — Réactivation : notions des chapitres précédents

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(u_0=3\)</span> et <span class="arithmatex">\(u_{n+1}=3u_n-4\)</span>. Calculer <span class="arithmatex">\(u_2\)</span>.</li>
<li value="2">Calculer <span class="arithmatex">\(1+2+3+\dots+10\)</span>.</li>
<li value="3">Développer <span class="arithmatex">\((3x-2)^2\)</span>.</li>
<li value="4"><span class="arithmatex">\(f(x)=x^2+1\)</span>. Donner le taux de variation de <span class="arithmatex">\(f\)</span> entre <span class="arithmatex">\(1\)</span> et <span class="arithmatex">\(3\)</span>.</li>
<li value="5">Calculer la moyenne de la série <span class="arithmatex">\(8\,;12\,;15\,;9\,;11\)</span>.</li>
<li value="6">On lance un dé équilibré à six faces. Donner la probabilité d'obtenir un multiple de <span class="arithmatex">\(3\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes et nature de la réponse.</p>

??? success "Corrigé de la série A"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{11}\)</span> (N11 : récurrence)</li>
    <li value="2"><span class="arithmatex">\(\boxed{55}\)</span> (N13 : sommes)</li>
    <li value="3"><span class="arithmatex">\(\boxed{9x^2-12x+4}\)</span> (N02 : identité remarquable)</li>
    <li value="4"><span class="arithmatex">\(\boxed{4}\)</span> (N07 : taux de variation)</li>
    <li value="5"><span class="arithmatex">\(\boxed{11}\)</span> (statistiques)</li>
    <li value="6"><span class="arithmatex">\(\boxed{\tfrac13}\)</span> (probabilités)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q1 : <span class="arithmatex">\(u_1=5\)</span>, <span class="arithmatex">\(u_2=11\)</span>. Q2 : <span class="arithmatex">\(\frac{10\times11}{2}\)</span>. Q4 : <span class="arithmatex">\(\frac{10-2}{3-1}\)</span>. Q6 : <span class="arithmatex">\(3\)</span> et <span class="arithmatex">\(6\)</span> sur <span class="arithmatex">\(6\)</span> issues.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q3 : <span class="arithmatex">\((a-b)^2=a^2-2ab+b^2\)</span> : ne pas oublier le double produit <span class="arithmatex">\(-12x\)</span>.</div>

## Série B — Boucles et répétitions

<p class="auto-meta">⏱ 8 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Déterminer le résultat obtenu après une boucle courte.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(u=5\)</span>. On répète trois fois : <span class="arithmatex">\(u\leftarrow u+4\)</span>. Valeur finale ?</li>
<li value="2"><span class="arithmatex">\(v=80\)</span>. On répète deux fois : <span class="arithmatex">\(v\leftarrow 0{,}75v\)</span>. Valeur finale ?</li>
<li value="3"><span class="arithmatex">\(s=0\)</span>. Pour <span class="arithmatex">\(k=1;2;3;4\)</span>, on fait <span class="arithmatex">\(s\leftarrow s+k\)</span>. Valeur finale ?</li>
<li value="4"><span class="arithmatex">\(u=3\)</span>. On répète <span class="arithmatex">\(u\leftarrow 2u\)</span> jusqu'à obtenir <span class="arithmatex">\(u\geq 20\)</span>. Combien d'itérations ?</li>
<li value="5">Après la question 4, quelle est la valeur finale de <span class="arithmatex">\(u\)</span> ?</li>
<li value="6">Dans une boucle de seuil, que représente le compteur <span class="arithmatex">\(n\)</span> ?</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Repérer ce qui est répété.</li><li>Mettre à jour le compteur après chaque tour.</li><li>Pour un seuil, s'arrêter dès que la condition est vérifiée.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Ne pas faire un tour de trop.</li><li>Le test du seuil se fait sur la valeur courante.</li></ul>

??? success "Corrigé de la série B"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(5\rightarrow 9\rightarrow 13\rightarrow 17\)</span>, donc <span class="arithmatex">\(\boxed{17}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(80\rightarrow 60\rightarrow 45\)</span>, donc <span class="arithmatex">\(\boxed{45}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(s=1+2+3+4=\boxed{10}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(3\rightarrow 6\rightarrow 12\rightarrow 24\)</span>. Il faut <span class="arithmatex">\(\boxed{3}\)</span> itérations.</li>
    <li value="5">La valeur finale de <span class="arithmatex">\(u\)</span> est <span class="arithmatex">\(\boxed{24}\)</span>.</li>
    <li value="6">Le compteur indique le <span class="arithmatex">\(\boxed{\text{nombre de tours effectués}}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Un tableau de trace évite les erreurs : ligne initiale, puis une ligne par tour.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Dans une boucle « tant que », la condition d'arrêt n'est pas toujours atteinte exactement.</div>

## Série C — Lire et contrôler un algorithme

<p class="auto-meta">⏱ 8 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Associer un petit algorithme à une suite ou à une somme.
</div>

<ol class="auto-questions">
<li value="1">L'instruction <span class="arithmatex">\(u\leftarrow u+6\)</span> modélise-t-elle une évolution additive ou multiplicative ?</li>
<li value="2">L'instruction <span class="arithmatex">\(u\leftarrow 1{,}08u\)</span> modélise-t-elle une hausse de <span class="arithmatex">\(8\%\)</span> ?</li>
<li value="3">Pour <span class="arithmatex">\(u_0=2\)</span> et <span class="arithmatex">\(u_{n+1}=u_n+5\)</span>, quelle instruction met à jour <span class="arithmatex">\(u\)</span> ?</li>
<li value="4">Pour <span class="arithmatex">\(u_0=100\)</span> et <span class="arithmatex">\(u_{n+1}=0{,}9u_n\)</span>, quelle instruction met à jour <span class="arithmatex">\(u\)</span> ?</li>
<li value="5">Un algorithme additionne <span class="arithmatex">\(u_0+u_1+\cdots+u_5\)</span>. Combien de termes sont ajoutés ?</li>
<li value="6">Que faut-il initialiser pour calculer une somme dans une boucle ?</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Addition répétée : modèle arithmétique.</li><li>Multiplication répétée : modèle géométrique.</li><li>Une somme a besoin d'un accumulateur.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>De <span class="arithmatex">\(0\)</span> à <span class="arithmatex">\(5\)</span>, il y a six rangs.</li><li>Ne pas oublier la valeur initiale de l'accumulateur.</li></ul>

??? success "Corrigé de la série C"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(u\leftarrow u+6\)</span> : évolution <span class="arithmatex">\(\boxed{\text{additive}}\)</span>.</li>
    <li value="2">Oui, multiplier par <span class="arithmatex">\(1{,}08\)</span> correspond à une <span class="arithmatex">\(\boxed{\text{hausse de $8\%$}}\)</span>.</li>
    <li value="3">L'instruction est <span class="arithmatex">\(\boxed{u\leftarrow u+5}\)</span>.</li>
    <li value="4">L'instruction est <span class="arithmatex">\(\boxed{u\leftarrow 0{,}9u}\)</span>.</li>
    <li value="5">Les rangs <span class="arithmatex">\(0;1;2;3;4;5\)</span> donnent <span class="arithmatex">\(\boxed{6}\)</span> termes.</li>
    <li value="6">Il faut initialiser une variable, par exemple <span class="arithmatex">\(\boxed{s\leftarrow 0}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Un algorithme est une traduction opérationnelle : initialiser, répéter, mettre à jour, renvoyer.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Un accumulateur non initialisé rend le calcul impossible à contrôler.</div>

## Série D — Réponses courtes : type épreuve

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Écrire seulement le résultat demandé. Aucune justification attendue. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1">Après <code>x = 10</code> puis <code>x = x - 4</code>, donner la valeur de <code>x</code>.</li>
<li value="2">Donner les entiers parcourus par <code>range(3)</code>.</li>
<li value="3">Partant de <span class="arithmatex">\(u=2\)</span>, on effectue trois fois <span class="arithmatex">\(u\leftarrow3u\)</span>. Donner la valeur finale.</li>
<li value="4"><span class="arithmatex">\(u_0=10\)</span> et <span class="arithmatex">\(u_{n+1}=2u_n\)</span>. Donner le premier rang <span class="arithmatex">\(n\)</span> tel que <span class="arithmatex">\(u_n\geq50\)</span>.</li>
<li value="5"><span class="arithmatex">\(u_0=2\)</span> et <span class="arithmatex">\(u_{n+1}=u_n^2-1\)</span>. Calculer <span class="arithmatex">\(u_2\)</span>.</li>
<li value="6">Donner <span class="arithmatex">\(\cos\dfrac\pi3\)</span> et <span class="arithmatex">\(\sin\dfrac\pi3\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><p>Numéroter les réponses. Si une question bloque, poursuivre puis y revenir.</p>
    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes, unités et nature de la réponse.</p>

??? success "Corrigé de la série D"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{6}\)</span></li>
    <li value="2"><span class="arithmatex">\(\boxed{0;1;2}\)</span></li>
    <li value="3"><span class="arithmatex">\(\boxed{54}\)</span></li>
    <li value="4"><span class="arithmatex">\(\boxed{n=3}\)</span></li>
    <li value="5"><span class="arithmatex">\(\boxed{u_2=8}\)</span> (retour N11 : <span class="arithmatex">\(u_1=3\)</span>)</li>
    <li value="6"><span class="arithmatex">\(\boxed{\tfrac12}\)</span> et <span class="arithmatex">\(\boxed{\tfrac{\sqrt3}2}\)</span> (retour N16)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Cette reprise de rédaction est formative ; elle ne change pas la réussite aux automatismes.</div>

---

*Ces questions reprennent le diaporama d'automatismes N14 utilisé en classe. Licence CC BY-NC-SA 4.0 : réutilisation libre en classe, en citant la source.*
