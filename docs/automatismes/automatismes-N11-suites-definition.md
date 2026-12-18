---
title: "Automatismes Première spécialité – Suites : définition et premiers raisonnements : exercices corrigés et entraînement interactif"
description: "36 questions d'automatismes de Première spécialité (suites : définition et premiers raisonnements), sans calculatrice, en 6 séries chronométrées, avec corrigés détaillés et entraînement interactif."
---

# Automatismes N11 — Suites : définition et premiers raisonnements

36 questions **sans calculatrice**, réparties en 6 séries courtes à faire en quelques minutes. Chercher d'abord seul, puis ouvrir le corrigé.

<div class="auto-actions" markdown>
[⚡ Faire l'entraînement interactif](qcm-N11-suites-definition.md){ .md-button .md-button--primary }
[📄 Diaporama PDF à projeter](AUTOMATISMES_N11_SUITES_DEFINITION.pdf){ .md-button }
[📖 Revoir la notion](../notions/N11-suites-definition.md){ .md-button }
</div>

## Série A — Réactivation : notions des chapitres précédents

<p class="auto-meta">⏱ 6 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite.
</div>

<div class="auto-figure"><img src="../figures/N11-suites-definition-bd4caf9f1e.svg" alt="Figure de la série A" width="373"></div>

<div class="auto-figure"><img src="../figures/N11-suites-definition-b4199e5023.svg" alt="Figure de la série A" width="378"></div>

<ol class="auto-questions">
<li value="1">Soit <span class="arithmatex">\(f(x)=2x^2-3x\)</span>. Calculer <span class="arithmatex">\(f(-2)\)</span>.</li>
<li value="2">Calculer <span class="arithmatex">\(3\times2^4-5\)</span>.</li>
<li value="3">Donner les racines de <span class="arithmatex">\(x^2+x-6\)</span>.</li>
<li value="4">Figure 1 : la droite rouge est la tangente à <span class="arithmatex">\(\mathscr{C}_f\)</span> en <span class="arithmatex">\(x=1\)</span>. Lire <span class="arithmatex">\(f'(1)\)</span>.</li>
<li value="5">Figure 2 : donner l'équation réduite de la droite <span class="arithmatex">\(\mathscr{D}\)</span>.</li>
<li value="6">Dans une classe de <span class="arithmatex">\(32\)</span> élèves, <span class="arithmatex">\(12\)</span> sont demi-pensionnaires. Donner leur fréquence en pourcentage.</li>
</ol>

??? success "Corrigé de la série A"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{f(-2)=14}\)</span> (N03 : image)</li>
    <li value="2"><span class="arithmatex">\(\boxed{43}\)</span> (N02 : calcul numérique)</li>
    <li value="3"><span class="arithmatex">\(\boxed{-3}\)</span> et <span class="arithmatex">\(\boxed{2}\)</span> (N06 : racines d'un trinôme)</li>
    <li value="4"><span class="arithmatex">\(\boxed{f'(1)=2}\)</span> (N08 : nombre dérivé)</li>
    <li value="5"><span class="arithmatex">\(\boxed{y=-\tfrac12x+3}\)</span> (droites)</li>
    <li value="6"><span class="arithmatex">\(\boxed{37{,}5\,\%}\)</span> (statistiques)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q1 : <span class="arithmatex">\(2\times(-2)^2=8\)</span>, puis <span class="arithmatex">\(-3\times(-2)=6\)</span>. Q3 : produit <span class="arithmatex">\(-6\)</span>, somme <span class="arithmatex">\(-1\)</span>. Q4 : la tangente passe par <span class="arithmatex">\((0;0)\)</span> et <span class="arithmatex">\((2;4)\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q5 : ordonnée à l'origine <span class="arithmatex">\(3\)</span> ; on descend de <span class="arithmatex">\(1\)</span> quand <span class="arithmatex">\(x\)</span> augmente de <span class="arithmatex">\(2\)</span>.</div>

## Série B — Formule explicite ou récurrence

<p class="auto-meta">⏱ 8 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Dire si la suite est définie explicitement ou par récurrence, puis calculer.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(u_n=5n-2\)</span>. Type de définition ?</li>
<li value="2"><span class="arithmatex">\(v_0=1\)</span>, <span class="arithmatex">\(v_{n+1}=3v_n\)</span>. Type de définition ?</li>
<li value="3"><span class="arithmatex">\(a_n=10-4n\)</span>. Calculer <span class="arithmatex">\(a_2\)</span>.</li>
<li value="4"><span class="arithmatex">\(b_0=2\)</span>, <span class="arithmatex">\(b_{n+1}=b_n^2+1\)</span>. Calculer <span class="arithmatex">\(b_1\)</span>.</li>
<li value="5">Pour la même suite, calculer <span class="arithmatex">\(b_2\)</span>.</li>
<li value="6"><span class="arithmatex">\(c_n=2^n+1\)</span>. Calculer <span class="arithmatex">\(c_3\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Explicite : <span class="arithmatex">\(u_n\)</span> dépend directement de <span class="arithmatex">\(n\)</span>.</li><li>Récurrence : <span class="arithmatex">\(u_{n+1}\)</span> dépend d'un terme précédent.</li><li>Écrire les termes dans l'ordre.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Une formule comme <span class="arithmatex">\(u_{n+1}\)</span> n'est pas une formule de <span class="arithmatex">\(u_n\)</span>.</li><li>Ne pas sauter un terme dans une définition par récurrence.</li></ul>

??? success "Corrigé de la série B"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(u_n=5n-2\)</span> : <span class="arithmatex">\(\boxed{\text{formule explicite}}\)</span>.</li>
    <li value="2"><span class="arithmatex">\(v_{n+1}=3v_n\)</span> avec <span class="arithmatex">\(v_0=1\)</span> : <span class="arithmatex">\(\boxed{\text{récurrence}}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(a_2=\)</span><wbr><span class="arithmatex">\(10-4\times2=\)</span><wbr><span class="arithmatex">\(10-8=\)</span><wbr><span class="arithmatex">\(\boxed{2}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(b_1=\)</span><wbr><span class="arithmatex">\(b_0^2+1=\)</span><wbr><span class="arithmatex">\(2^2+1=\)</span><wbr><span class="arithmatex">\(\boxed{5}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(b_2=\)</span><wbr><span class="arithmatex">\(b_1^2+1=\)</span><wbr><span class="arithmatex">\(5^2+1=\)</span><wbr><span class="arithmatex">\(\boxed{26}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(c_3=2^3+1=8+1=\boxed{9}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Pour une récurrence, créer une petite chaîne : <span class="arithmatex">\(b_0\rightarrow b_1\rightarrow b_2\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Le terme initial est indispensable pour démarrer une suite récurrente.</div>

## Série C — Représenter une suite

<p class="auto-meta">⏱ 8 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Passer d'un tableau ou d'une description à des termes de suite.
</div>

<ol class="auto-questions">
<li value="1">Une suite commence par <span class="arithmatex">\(3;7;11;15\)</span>. Donner <span class="arithmatex">\(u_0\)</span> et <span class="arithmatex">\(u_1\)</span>.</li>
<li value="2">Dans la même suite, conjecturer <span class="arithmatex">\(u_4\)</span>.</li>
<li value="3">Un motif a <span class="arithmatex">\(4\)</span> carrés au rang <span class="arithmatex">\(0\)</span>, puis on ajoute <span class="arithmatex">\(3\)</span> carrés. Donner <span class="arithmatex">\(u_2\)</span>.</li>
<li value="4">Une population vaut <span class="arithmatex">\(200\)</span>, puis augmente de <span class="arithmatex">\(20\)</span> chaque mois. Donner <span class="arithmatex">\(p_3\)</span> si <span class="arithmatex">\(p_0=200\)</span>.</li>
<li value="5">Une valeur est multipliée par <span class="arithmatex">\(2\)</span> à chaque étape, avec <span class="arithmatex">\(q_0=5\)</span>. Donner <span class="arithmatex">\(q_3\)</span>.</li>
<li value="6">Suite donnée par <span class="arithmatex">\(r_{n+1}=r_n-4\)</span>, <span class="arithmatex">\(r_0=18\)</span>. Donner <span class="arithmatex">\(r_3\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Associer rang et position dans la liste.</li><li>Traduire « ajouter » ou « multiplier ».</li><li>Une conjecture se vérifie ensuite.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Ne pas oublier que <span class="arithmatex">\(u_0\)</span> est le premier terme si le rang initial est <span class="arithmatex">\(0\)</span>.</li><li>Un modèle n'est fiable que dans son contexte.</li></ul>

??? success "Corrigé de la série C"

    <ol class="auto-corrige">
    <li value="1">Si la suite commence au rang <span class="arithmatex">\(0\)</span>, <span class="arithmatex">\(u_0=\boxed{3}\)</span> et <span class="arithmatex">\(u_1=\boxed{7}\)</span>.</li>
    <li value="2">On ajoute <span class="arithmatex">\(4\)</span> à chaque rang, donc <span class="arithmatex">\(u_4=15+4=\boxed{19}\)</span>.</li>
    <li value="3"><span class="arithmatex">\(u_0=4\)</span>, <span class="arithmatex">\(u_1=7\)</span>, <span class="arithmatex">\(u_2=10\)</span>. Donc <span class="arithmatex">\(\boxed{u_2=10}\)</span>.</li>
    <li value="4"><span class="arithmatex">\(p_3=\)</span><wbr><span class="arithmatex">\(200+3\times20=\)</span><wbr><span class="arithmatex">\(\boxed{260}\)</span>.</li>
    <li value="5"><span class="arithmatex">\(q_1=10\)</span>, <span class="arithmatex">\(q_2=20\)</span>, <span class="arithmatex">\(q_3=\boxed{40}\)</span>.</li>
    <li value="6"><span class="arithmatex">\(r_1=14\)</span>, <span class="arithmatex">\(r_2=10\)</span>, <span class="arithmatex">\(r_3=\boxed{6}\)</span>.</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Une représentation peut être une liste, un tableau, un nuage de points ou une règle de calcul.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Le rang <span class="arithmatex">\(3\)</span> demande trois évolutions à partir du rang <span class="arithmatex">\(0\)</span>.</div>

## Série D — Réponses courtes : type épreuve

<p class="auto-meta">⏱ 5 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Écrire seulement le résultat demandé. Aucune justification attendue. Calculatrice interdite.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(u_n=3n+1\)</span>. Calculer <span class="arithmatex">\(u_4\)</span>.</li>
<li value="2"><span class="arithmatex">\(u_0=2\)</span> et <span class="arithmatex">\(u_{n+1}=u_n+3\)</span>. Calculer <span class="arithmatex">\(u_2\)</span>.</li>
<li value="3"><span class="arithmatex">\(v_n=2^n\)</span>. Calculer <span class="arithmatex">\(v_0\)</span>.</li>
<li value="4"><span class="arithmatex">\(w_0\)</span> est donné et <span class="arithmatex">\(w_{n+1}=4w_n-1\)</span>. Nommer ce type de définition.</li>
<li value="5">Soit <span class="arithmatex">\(f(x)=3\sqrt x\)</span>, <span class="arithmatex">\(x&gt;0\)</span>. Donner <span class="arithmatex">\(f'(x)\)</span>.</li>
<li value="6"><span class="arithmatex">\(g(x)=x^2-x\)</span>. Donner le taux de variation de <span class="arithmatex">\(g\)</span> entre <span class="arithmatex">\(2\)</span> et <span class="arithmatex">\(5\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><p>Numéroter les réponses. Si une question bloque, poursuivre puis y revenir.</p>
    <p><strong>Vigilance</strong></p><p>Seul le résultat est retenu. Relire signes, unités et nature de la réponse.</p>

??? success "Corrigé de la série D"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{u_4=13}\)</span></li>
    <li value="2"><span class="arithmatex">\(\boxed{u_2=8}\)</span></li>
    <li value="3"><span class="arithmatex">\(\boxed{v_0=1}\)</span></li>
    <li value="4">Une définition par récurrence.</li>
    <li value="5"><span class="arithmatex">\(\boxed{f'(x)=\dfrac{3}{2\sqrt x}}\)</span> (retour N09)</li>
    <li value="6"><span class="arithmatex">\(\boxed{\dfrac{20-2}{5-2}=6}\)</span> (retour N07)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Cette reprise de rédaction est formative ; elle ne change pas la réussite aux automatismes.</div>

## Série R1 — Reprise : variations et extremums

<p class="auto-meta">⏱ 7 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents : écrire seulement le résultat.
</div>

<ol class="auto-questions">
<li value="1">Une population de <span class="arithmatex">\(2\,000\)</span> individus augmente de <span class="arithmatex">\(5\,\%\)</span> par an. Donner l'effectif au bout de <span class="arithmatex">\(2\)</span> ans.</li>
<li value="2">Soit <span class="arithmatex">\(f(x)=x^2-6x+1\)</span>. Donner les variations de <span class="arithmatex">\(f\)</span> sur <span class="arithmatex">\(\mathbb R\)</span>.</li>
<li value="3">Donner le minimum de cette fonction <span class="arithmatex">\(f\)</span>.</li>
<li value="4">Soit <span class="arithmatex">\(g(x)=x^3-12x\)</span>. Pour quelles valeurs de <span class="arithmatex">\(x\)</span> a-t-on <span class="arithmatex">\(g'(x)=0\)</span> ?</li>
<li value="5">Donner le maximum local de <span class="arithmatex">\(g\)</span> et la valeur de <span class="arithmatex">\(x\)</span> où il est atteint.</li>
<li value="6">Soit <span class="arithmatex">\(h(x)=x+\dfrac4x\)</span>, pour <span class="arithmatex">\(x&gt;0\)</span>. Donner le minimum de <span class="arithmatex">\(h\)</span>.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li><span class="arithmatex">\(f'&gt;0\)</span> : <span class="arithmatex">\(f\)</span> croissante ; <span class="arithmatex">\(f'&lt;0\)</span> : <span class="arithmatex">\(f\)</span> décroissante.</li><li>Extremum local : <span class="arithmatex">\(f'\)</span> s'annule en changeant de signe.</li><li>Augmenter de <span class="arithmatex">\(5\,\%\)</span> : multiplier par <span class="arithmatex">\(1{,}05\)</span>.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Q1 : pas <span class="arithmatex">\(2\,000+2\times100\)</span>.</li><li>Q5 : <span class="arithmatex">\(g(-2)=-8+24\)</span>.</li></ul>

??? success "Corrigé de la série R1"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(2\,000\times1{,}05^2=\)</span><wbr><span class="arithmatex">\(\boxed{2\,205}\)</span> (évolutions)</li>
    <li value="2"><span class="arithmatex">\(f'(x)=2x-6\)</span> : <span class="arithmatex">\(f\)</span> <strong class="auto-resultat">décroissante sur <span class="arithmatex">\(]-\infty\,;\,3]\)</span>, croissante sur <span class="arithmatex">\([3\,;\,+\infty[\)</span></strong> (N10)</li>
    <li value="3"><span class="arithmatex">\(f(3)=\boxed{-8}\)</span> (N10)</li>
    <li value="4"><span class="arithmatex">\(3x^2-12=0\)</span> : <span class="arithmatex">\(\boxed{x=-2}\)</span> ou <span class="arithmatex">\(\boxed{x=2}\)</span> (N09)</li>
    <li value="5"><span class="arithmatex">\(\boxed{g(-2)=16}\)</span>, en <span class="arithmatex">\(\boxed{x=-2}\)</span> (N10)</li>
    <li value="6"><span class="arithmatex">\(h'(x)=\)</span><wbr><span class="arithmatex">\(1-\dfrac4{x^2}=\)</span><wbr><span class="arithmatex">\(\dfrac{x^2-4}{x^2}\)</span>, nulle en <span class="arithmatex">\(2\)</span> : minimum <span class="arithmatex">\(\boxed{h(2)=4}\)</span> (N10)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q6 : <span class="arithmatex">\(h'(x)&lt;0\)</span> sur <span class="arithmatex">\(]0\,;\,2[\)</span> et <span class="arithmatex">\(h'(x)&gt;0\)</span> sur <span class="arithmatex">\(]2\,;\,+\infty[\)</span>.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q1 : deux hausses successives de <span class="arithmatex">\(5\,\%\)</span> ne font pas <span class="arithmatex">\(10\,\%\)</span>.</div>

## Série R2 — Reprise : second degré, vecteurs, probabilités

<p class="auto-meta">⏱ 7 min · Calculatrice interdite</p>

<div class="auto-consigne" markdown>
**Consigne.** Notions des chapitres précédents : écrire seulement le résultat.
</div>

<ol class="auto-questions">
<li value="1"><span class="arithmatex">\(A\)</span> et <span class="arithmatex">\(B\)</span> sont incompatibles, <span class="arithmatex">\(P(A)=0{,}3\)</span> et <span class="arithmatex">\(P(B)=0{,}5\)</span>. Donner <span class="arithmatex">\(P(A\cup B)\)</span>.</li>
<li value="2">Résoudre <span class="arithmatex">\(3x^2-12=0\)</span>.</li>
<li value="3">Résoudre <span class="arithmatex">\(x^2+x-6=0\)</span>.</li>
<li value="4">Sans calculer les racines, donner leur somme et leur produit pour <span class="arithmatex">\(2x^2-7x+3\)</span>.</li>
<li value="5">Avec <span class="arithmatex">\(A(2\,;\,-1)\)</span> et <span class="arithmatex">\(B(-3\,;\,4)\)</span>, donner les coordonnées de <span class="arithmatex">\(\overrightarrow{AB}\)</span> et le coefficient directeur de <span class="arithmatex">\((AB)\)</span>.</li>
<li value="6">Déterminer <span class="arithmatex">\(c\)</span> pour que <span class="arithmatex">\(1\)</span> soit racine de <span class="arithmatex">\(2x^2-5x+c\)</span>, puis donner l'autre racine.</li>
</ol>

??? tip "Coup de pouce"

    <p><strong>Conseils</strong></p><ul><li>Incompatibles : <span class="arithmatex">\(P(A\cup B)=P(A)+P(B)\)</span>.</li><li>Racines de <span class="arithmatex">\(ax^2+bx+c\)</span> : somme <span class="arithmatex">\(-\frac ba\)</span>, produit <span class="arithmatex">\(\frac ca\)</span>.</li><li>Une racine connue : remplacer <span class="arithmatex">\(x\)</span> par sa valeur.</li></ul>
    <p><strong>Vigilance</strong></p><ul><li>Q4 : signe « <span class="arithmatex">\(-\)</span> » dans la somme.</li><li>Q5 : coordonnées de <span class="arithmatex">\(B\)</span> moins celles de <span class="arithmatex">\(A\)</span>.</li></ul>

??? success "Corrigé de la série R2"

    <ol class="auto-corrige">
    <li value="1"><span class="arithmatex">\(\boxed{0{,}8}\)</span> (probabilités)</li>
    <li value="2"><span class="arithmatex">\(x^2=4\)</span> : <span class="arithmatex">\(\boxed{x=-2}\)</span> ou <span class="arithmatex">\(\boxed{x=2}\)</span> (N02)</li>
    <li value="3">Discriminant : <span class="arithmatex">\(\Delta=25\)</span> ; <span class="arithmatex">\(\boxed{x=-3}\)</span> ou <span class="arithmatex">\(\boxed{x=2}\)</span> (N06)</li>
    <li value="4">Somme <span class="arithmatex">\(\boxed{\frac72}\)</span>, produit <span class="arithmatex">\(\boxed{\frac32}\)</span> (N06)</li>
    <li value="5"><span class="arithmatex">\(\overrightarrow{AB}\left(\begin{smallmatrix}-5\\5\end{smallmatrix}\right)\)</span> ; coefficient directeur <span class="arithmatex">\(\frac{5}{-5}=\boxed{-1}\)</span> (N04, N07)</li>
    <li value="6"><span class="arithmatex">\(2-5+c=0\)</span> : <span class="arithmatex">\(\boxed{c=3}\)</span> ; produit <span class="arithmatex">\(\frac32\)</span>, autre racine <span class="arithmatex">\(\boxed{\frac32}\)</span> (N06)</li>
    </ol>
    <div class="auto-methode"><strong>Méthode.</strong> Q6 : avec le produit des racines, l'autre racine s'obtient sans résoudre.</div>
    <div class="auto-vigilance"><strong>Vigilance.</strong> Q2 : deux solutions, opposées.</div>

---

*Ces questions reprennent le diaporama d'automatismes N11 utilisé en classe. Licence CC BY-NC-SA 4.0 : réutilisation libre en classe, en citant la source.*
