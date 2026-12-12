---
title: "Automatismes Première spécialité – Variables aléatoires et espérance : entraînement interactif corrigé"
description: "Entraînement en ligne aux automatismes de Première spécialité (variables aléatoires et espérance) : chronomètre, score immédiat et correction détaillée, sans calculatrice."
---

# Entraînement interactif — Variables aléatoires et espérance

Entraînement **sans calculatrice**. Rien n'est enregistré ni envoyé : tout se passe dans le navigateur.

[← Énoncés et corrigés à lire](automatismes-N24-variables-aleatoires-esperance.md)

<div class="auto-qcm" data-banque="banque-automatismes"></div>

<script type="application/json" id="banque-automatismes">
{
 "notion": "N24",
 "cle": "N24",
 "titre": "Variables aléatoires et espérance",
 "niveau": "Première spécialité",
 "series": [
  {
   "lettre": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "duree": "6 min",
   "consigne": "Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "B",
   "theme": "",
   "duree": "",
   "consigne": "Compléter une loi puis calculer espérance et variance.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "C",
   "theme": "",
   "duree": "",
   "consigne": "Modéliser rapidement un gain algébrique par une variable aléatoire.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "D",
   "theme": "Réponses courtes — type épreuve",
   "duree": "6 min",
   "consigne": "Écrire seulement le résultat demandé. Aucune justification attendue. Calculatrice interdite.",
   "qcm": false,
   "figure": ""
  }
 ],
 "questions": [
  {
   "id": "N24-A1",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(P(A)=0{,}3\\)<\/span>, <span class=\"arithmatex\">\\(P_A(B)=0{,}2\\)<\/span> et <span class=\"arithmatex\">\\(P_{\\overline A}(B)=0{,}5\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P(B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{0{,}41}\\)<\/span> (N23 : arbre)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(0{,}3\\times0{,}2+0{,}7\\times0{,}5=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}06+0{,}35\\)<\/span>. Q2 : <span class=\"arithmatex\">\\(\\frac{2\\times10+3\\times16}{5}\\)<\/span>. Q3 : <span class=\"arithmatex\">\\(\\frac{14-2}{3-(-1)}\\)<\/span>."
  },
  {
   "id": "N24-A2",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Notes : <span class=\"arithmatex\">\\(10\\)<\/span> de coefficient <span class=\"arithmatex\">\\(2\\)<\/span> et <span class=\"arithmatex\">\\(16\\)<\/span> de coefficient <span class=\"arithmatex\">\\(3\\)<\/span>. Calculer la moyenne pondérée.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{13{,}6}\\)<\/span> (moyenne pondérée)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(0{,}3\\times0{,}2+0{,}7\\times0{,}5=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}06+0{,}35\\)<\/span>. Q2 : <span class=\"arithmatex\">\\(\\frac{2\\times10+3\\times16}{5}\\)<\/span>. Q3 : <span class=\"arithmatex\">\\(\\frac{14-2}{3-(-1)}\\)<\/span>."
  },
  {
   "id": "N24-A3",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(A(-1\\,;2)\\)<\/span> et <span class=\"arithmatex\">\\(B(3\\,;14)\\)<\/span>. Donner le coefficient directeur de <span class=\"arithmatex\">\\((AB)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{3}\\)<\/span> (N07 : coefficient directeur)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(0{,}3\\times0{,}2+0{,}7\\times0{,}5=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}06+0{,}35\\)<\/span>. Q2 : <span class=\"arithmatex\">\\(\\frac{2\\times10+3\\times16}{5}\\)<\/span>. Q3 : <span class=\"arithmatex\">\\(\\frac{14-2}{3-(-1)}\\)<\/span>."
  },
  {
   "id": "N24-A4",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Le point <span class=\"arithmatex\">\\(C(3\\,;4)\\)<\/span> appartient-il à la droite d'équation <span class=\"arithmatex\">\\(y=2x-1\\)<\/span> ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{\\text{non}}\\)<\/span> : <span class=\"arithmatex\">\\(2\\times3-1=5\\neq4\\)<\/span> (N15 : point sur une droite)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(0{,}3\\times0{,}2+0{,}7\\times0{,}5=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}06+0{,}35\\)<\/span>. Q2 : <span class=\"arithmatex\">\\(\\frac{2\\times10+3\\times16}{5}\\)<\/span>. Q3 : <span class=\"arithmatex\">\\(\\frac{14-2}{3-(-1)}\\)<\/span>."
  },
  {
   "id": "N24-A5",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Sur <span class=\"arithmatex\">\\(250\\)<\/span> élèves, <span class=\"arithmatex\">\\(60\\)<\/span> viennent à vélo. Donner la fréquence en pourcentage.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{24\\,\\%}\\)<\/span> (fréquence)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(0{,}3\\times0{,}2+0{,}7\\times0{,}5=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}06+0{,}35\\)<\/span>. Q2 : <span class=\"arithmatex\">\\(\\frac{2\\times10+3\\times16}{5}\\)<\/span>. Q3 : <span class=\"arithmatex\">\\(\\frac{14-2}{3-(-1)}\\)<\/span>."
  },
  {
   "id": "N24-A6",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Une urne contient <span class=\"arithmatex\">\\(3\\)<\/span> boules rouges et <span class=\"arithmatex\">\\(5\\)<\/span> bleues. Donner la probabilité de tirer une rouge.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{\\tfrac38}\\)<\/span> (probabilité simple)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(0{,}3\\times0{,}2+0{,}7\\times0{,}5=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}06+0{,}35\\)<\/span>. Q2 : <span class=\"arithmatex\">\\(\\frac{2\\times10+3\\times16}{5}\\)<\/span>. Q3 : <span class=\"arithmatex\">\\(\\frac{14-2}{3-(-1)}\\)<\/span>."
  },
  {
   "id": "N24-B1",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(X\\)<\/span> prend les valeurs <span class=\"arithmatex\">\\(-1;0;3\\)<\/span> avec probabilités <span class=\"arithmatex\">\\(0{,}25\\)<\/span> ; <span class=\"arithmatex\">\\(p\\)<\/span> ; <span class=\"arithmatex\">\\(0{,}35\\)<\/span>. Calculer <span class=\"arithmatex\">\\(p\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(p=\\)<\/span><wbr><span class=\"arithmatex\">\\(1-0{,}25-0{,}35=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}40}\\)<\/span>.",
   "methode": "Compléter la loi avant tout calcul. Appliquer <span class=\"arithmatex\">\\(V(X)=E(X^2)-E(X)^2\\)<\/span>."
  },
  {
   "id": "N24-B2",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P(X&gt;0)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> <span class=\"arithmatex\">\\(X\\)<\/span> prend les valeurs <span class=\"arithmatex\">\\(-1;0;3\\)<\/span> avec probabilités <span class=\"arithmatex\">\\(0{,}25\\)<\/span> ; <span class=\"arithmatex\">\\(p\\)<\/span> ; <span class=\"arithmatex\">\\(0{,}35\\)<\/span>. Calculer <span class=\"arithmatex\">\\(p\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(X&gt;0)=\\)<\/span><wbr><span class=\"arithmatex\">\\(P(X=\\)<\/span><wbr><span class=\"arithmatex\">\\(3)=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}35}\\)<\/span>.",
   "methode": "Compléter la loi avant tout calcul. Appliquer <span class=\"arithmatex\">\\(V(X)=E(X^2)-E(X)^2\\)<\/span>."
  },
  {
   "id": "N24-B3",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(E(X)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> <span class=\"arithmatex\">\\(X\\)<\/span> prend les valeurs <span class=\"arithmatex\">\\(-1;0;3\\)<\/span> avec probabilités <span class=\"arithmatex\">\\(0{,}25\\)<\/span> ; <span class=\"arithmatex\">\\(p\\)<\/span> ; <span class=\"arithmatex\">\\(0{,}35\\)<\/span>. Calculer <span class=\"arithmatex\">\\(p\\)<\/span>.",
    "<strong>Q2.<\/strong> Calculer <span class=\"arithmatex\">\\(P(X&gt;0)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(E(X)=\\)<\/span><wbr><span class=\"arithmatex\">\\(-1\\times0{,}25+3\\times0{,}35=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}80}\\)<\/span>.",
   "methode": "Compléter la loi avant tout calcul. Appliquer <span class=\"arithmatex\">\\(V(X)=E(X^2)-E(X)^2\\)<\/span>."
  },
  {
   "id": "N24-B4",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(E(X^2)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> <span class=\"arithmatex\">\\(X\\)<\/span> prend les valeurs <span class=\"arithmatex\">\\(-1;0;3\\)<\/span> avec probabilités <span class=\"arithmatex\">\\(0{,}25\\)<\/span> ; <span class=\"arithmatex\">\\(p\\)<\/span> ; <span class=\"arithmatex\">\\(0{,}35\\)<\/span>. Calculer <span class=\"arithmatex\">\\(p\\)<\/span>.",
    "<strong>Q2.<\/strong> Calculer <span class=\"arithmatex\">\\(P(X&gt;0)\\)<\/span>.",
    "<strong>Q3.<\/strong> Calculer <span class=\"arithmatex\">\\(E(X)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(E(X^2)=\\)<\/span><wbr><span class=\"arithmatex\">\\(1\\times0{,}25+9\\times0{,}35=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{3{,}40}\\)<\/span>.",
   "methode": "Compléter la loi avant tout calcul. Appliquer <span class=\"arithmatex\">\\(V(X)=E(X^2)-E(X)^2\\)<\/span>."
  },
  {
   "id": "N24-B5",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(V(X)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> <span class=\"arithmatex\">\\(X\\)<\/span> prend les valeurs <span class=\"arithmatex\">\\(-1;0;3\\)<\/span> avec probabilités <span class=\"arithmatex\">\\(0{,}25\\)<\/span> ; <span class=\"arithmatex\">\\(p\\)<\/span> ; <span class=\"arithmatex\">\\(0{,}35\\)<\/span>. Calculer <span class=\"arithmatex\">\\(p\\)<\/span>.",
    "<strong>Q2.<\/strong> Calculer <span class=\"arithmatex\">\\(P(X&gt;0)\\)<\/span>.",
    "<strong>Q3.<\/strong> Calculer <span class=\"arithmatex\">\\(E(X)\\)<\/span>.",
    "<strong>Q4.<\/strong> Calculer <span class=\"arithmatex\">\\(E(X^2)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(V(X)=\\)<\/span><wbr><span class=\"arithmatex\">\\(3{,}40-0{,}80^2=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{2{,}76}\\)<\/span>.",
   "methode": "Compléter la loi avant tout calcul. Appliquer <span class=\"arithmatex\">\\(V(X)=E(X^2)-E(X)^2\\)<\/span>."
  },
  {
   "id": "N24-B6",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Donner une valeur approchée de l'écart type au centième.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\sigma(X)=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\sqrt{2{,}76}\\approx\\boxed{1{,}66}\\)<\/span>.",
   "methode": "Compléter la loi avant tout calcul. Appliquer <span class=\"arithmatex\">\\(V(X)=E(X^2)-E(X)^2\\)<\/span>."
  },
  {
   "id": "N24-C1",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Un jeu coûte <span class=\"arithmatex\">\\(2\\)<\/span> euros. Avec probabilité <span class=\"arithmatex\">\\(0{,}2\\)<\/span>, on gagne <span class=\"arithmatex\">\\(10\\)<\/span> euros, sinon on ne gagne rien. Donner les valeurs du gain algébrique <span class=\"arithmatex\">\\(G\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(G=8\\)<\/span> en cas de gain brut <span class=\"arithmatex\">\\(10\\)<\/span>, et <span class=\"arithmatex\">\\(G=-2\\)<\/span> sinon : <strong class=\"auto-resultat\"><span class=\"arithmatex\">\\(8\\)<\/span> et <span class=\"arithmatex\">\\(-2\\)<\/span><\/strong>.",
   "methode": "Identifier d'abord les valeurs possibles du gain algébrique. Calculer l'espérance pour juger le jeu."
  },
  {
   "id": "N24-C2",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Donner la loi de <span class=\"arithmatex\">\\(G\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> Un jeu coûte <span class=\"arithmatex\">\\(2\\)<\/span> euros. Avec probabilité <span class=\"arithmatex\">\\(0{,}2\\)<\/span>, on gagne <span class=\"arithmatex\">\\(10\\)<\/span> euros, sinon on ne gagne rien. Donner les valeurs du gain algébrique <span class=\"arithmatex\">\\(G\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(G=8)=0{,}2\\)<\/span> et <span class=\"arithmatex\">\\(P(G=-2)=0{,}8\\)<\/span>.",
   "methode": "Identifier d'abord les valeurs possibles du gain algébrique. Calculer l'espérance pour juger le jeu."
  },
  {
   "id": "N24-C3",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(E(G)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> Un jeu coûte <span class=\"arithmatex\">\\(2\\)<\/span> euros. Avec probabilité <span class=\"arithmatex\">\\(0{,}2\\)<\/span>, on gagne <span class=\"arithmatex\">\\(10\\)<\/span> euros, sinon on ne gagne rien. Donner les valeurs du gain algébrique <span class=\"arithmatex\">\\(G\\)<\/span>.",
    "<strong>Q2.<\/strong> Donner la loi de <span class=\"arithmatex\">\\(G\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(E(G)=\\)<\/span><wbr><span class=\"arithmatex\">\\(8\\times0{,}2+(-2)\\times0{,}8=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0}\\)<\/span>.",
   "methode": "Identifier d'abord les valeurs possibles du gain algébrique. Calculer l'espérance pour juger le jeu."
  },
  {
   "id": "N24-C4",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Le jeu est-il favorable au joueur ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "L'espérance est nulle : <span class=\"arithmatex\">\\(\\boxed{jeu équilibré}\\)<\/span>.",
   "methode": "Identifier d'abord les valeurs possibles du gain algébrique. Calculer l'espérance pour juger le jeu."
  },
  {
   "id": "N24-C5",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P(G&gt;0)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> Un jeu coûte <span class=\"arithmatex\">\\(2\\)<\/span> euros. Avec probabilité <span class=\"arithmatex\">\\(0{,}2\\)<\/span>, on gagne <span class=\"arithmatex\">\\(10\\)<\/span> euros, sinon on ne gagne rien. Donner les valeurs du gain algébrique <span class=\"arithmatex\">\\(G\\)<\/span>.",
    "<strong>Q2.<\/strong> Donner la loi de <span class=\"arithmatex\">\\(G\\)<\/span>.",
    "<strong>Q3.<\/strong> Calculer <span class=\"arithmatex\">\\(E(G)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(G&gt;0)=\\)<\/span><wbr><span class=\"arithmatex\">\\(P(G=\\)<\/span><wbr><span class=\"arithmatex\">\\(8)=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}2}\\)<\/span>.",
   "methode": "Identifier d'abord les valeurs possibles du gain algébrique. Calculer l'espérance pour juger le jeu."
  },
  {
   "id": "N24-C6",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "On double la mise gagnante : le gain brut devient <span class=\"arithmatex\">\\(20\\)<\/span> euros. Donner la nouvelle espérance.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Nouvelle espérance : <span class=\"arithmatex\">\\(18\\times0{,}2+(-2)\\times0{,}8=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{2}\\)<\/span>.",
   "methode": "Identifier d'abord les valeurs possibles du gain algébrique. Calculer l'espérance pour juger le jeu."
  },
  {
   "id": "N24-D1",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Quelle doit être la somme des probabilités d'une loi de probabilité finie ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{1}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N24-D2",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(X\\)<\/span> vaut <span class=\"arithmatex\">\\(2\\)<\/span> avec probabilité <span class=\"arithmatex\">\\(0{,}3\\)<\/span> et <span class=\"arithmatex\">\\(5\\)<\/span> avec probabilité <span class=\"arithmatex\">\\(0{,}7\\)<\/span>. Calculer <span class=\"arithmatex\">\\(E(X)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{E(X)=4{,}1}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N24-D3",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Exprimer <span class=\"arithmatex\">\\(V(X)\\)<\/span> à l'aide de <span class=\"arithmatex\">\\(E(X^2)\\)<\/span> et de <span class=\"arithmatex\">\\(E(X)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{V(X)=E(X^2)-[E(X)]^2}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N24-D4",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Quelle condition sur <span class=\"arithmatex\">\\(E(G)\\)<\/span> rend un jeu favorable au joueur, <span class=\"arithmatex\">\\(G\\)<\/span> étant son gain net ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{E(G)&gt;0}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N24-D5",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Une grandeur subit deux hausses successives de <span class=\"arithmatex\">\\(10\\,\\%\\)<\/span>. Donner la hausse globale.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{+21\\,\\%}\\)<\/span> (retour N13)",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N24-D6",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(k\\leftarrow0\\)<\/span>. Tant que <span class=\"arithmatex\">\\(k&lt;5\\)<\/span> : <span class=\"arithmatex\">\\(k\\leftarrow k+2\\)<\/span>. Valeur finale de <span class=\"arithmatex\">\\(k\\)<\/span> ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{6}\\)<\/span> (retour N14 : <span class=\"arithmatex\">\\(2\\)<\/span>, <span class=\"arithmatex\">\\(4\\)<\/span>, <span class=\"arithmatex\">\\(6\\)<\/span>)",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  }
 ]
}
</script>

<noscript>L'entraînement interactif nécessite JavaScript. Les énoncés et corrigés sont aussi disponibles <a href="../automatismes-N24-variables-aleatoires-esperance/">en lecture</a>.</noscript>
