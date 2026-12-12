---
title: "Automatismes Première spécialité – Probabilités conditionnelles : entraînement interactif corrigé"
description: "Entraînement en ligne aux automatismes de Première spécialité (probabilités conditionnelles) : chronomètre, score immédiat et correction détaillée, sans calculatrice."
---

# Entraînement interactif — Probabilités conditionnelles

Entraînement **sans calculatrice**. Rien n'est enregistré ni envoyé : tout se passe dans le navigateur.

[← Énoncés et corrigés à lire](automatismes-N22-probabilites-conditionnelles.md)

<div class="auto-qcm" data-banque="banque-automatismes"></div>

<script type="application/json" id="banque-automatismes">
{
 "notion": "N22",
 "cle": "N22",
 "titre": "Probabilités conditionnelles",
 "niveau": "Première spécialité",
 "series": [
  {
   "lettre": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "duree": "6 min",
   "consigne": "Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite. Tableau 3pt",
   "qcm": false,
   "figure": "<div class=\"auto-figure\"><table class=\"auto-tableau\"><tr><th><\/th><th>Sportif<\/th><th>Non sportif<\/th><\/tr><tr><th>Hommes<\/th><td><span class=\"arithmatex\">\\(28\\)<\/span><\/td><td><span class=\"arithmatex\">\\(12\\)<\/span><\/td><\/tr><tr><th>Femmes<\/th><td><span class=\"arithmatex\">\\(24\\)<\/span><\/td><td><span class=\"arithmatex\">\\(36\\)<\/span><\/td><\/tr><tr><th><\/th><\/tr><\/table><\/div>"
  },
  {
   "lettre": "B",
   "theme": "",
   "duree": "",
   "consigne": "Compléter mentalement des branches et calculer des probabilités d'intersections.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "C",
   "theme": "",
   "duree": "",
   "consigne": "Lire un tableau d'effectifs et passer aux probabilités.",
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
   "id": "N22-A1",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "On lance un dé équilibré. Donner la probabilité d'obtenir un nombre pair.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{\\tfrac12}\\)<\/span> (Seconde : probabilités)",
   "methode": "Q2 : <span class=\"arithmatex\">\\(\\frac{24}{100}\\)<\/span>. Q4 : <span class=\"arithmatex\">\\(a=-2&lt;0\\)<\/span> : positif entre les racines. Q5 : on se restreint à la ligne « Hommes ». Q6 : <span class=\"arithmatex\">\\(\\frac{58-50}{50}\\)<\/span>."
  },
  {
   "id": "N22-A2",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Tableau : on choisit une personne au hasard. Donner la probabilité que ce soit une femme sportive.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{0{,}24}\\)<\/span> (tableau croisé)",
   "methode": "Q2 : <span class=\"arithmatex\">\\(\\frac{24}{100}\\)<\/span>. Q4 : <span class=\"arithmatex\">\\(a=-2&lt;0\\)<\/span> : positif entre les racines. Q5 : on se restreint à la ligne « Hommes ». Q6 : <span class=\"arithmatex\">\\(\\frac{58-50}{50}\\)<\/span>."
  },
  {
   "id": "N22-A3",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Écrire sous forme d'intervalle : <span class=\"arithmatex\">\\(-3&lt;x\\leq2\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{]-3;2]}\\)<\/span> (N01 : intervalles)",
   "methode": "Q2 : <span class=\"arithmatex\">\\(\\frac{24}{100}\\)<\/span>. Q4 : <span class=\"arithmatex\">\\(a=-2&lt;0\\)<\/span> : positif entre les racines. Q5 : on se restreint à la ligne « Hommes ». Q6 : <span class=\"arithmatex\">\\(\\frac{58-50}{50}\\)<\/span>."
  },
  {
   "id": "N22-A4",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Sur quel intervalle <span class=\"arithmatex\">\\(-2(x-1)(x-4)\\)<\/span> est-il positif ou nul ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{[1;4]}\\)<\/span> (N06 : signe d'un trinôme)",
   "methode": "Q2 : <span class=\"arithmatex\">\\(\\frac{24}{100}\\)<\/span>. Q4 : <span class=\"arithmatex\">\\(a=-2&lt;0\\)<\/span> : positif entre les racines. Q5 : on se restreint à la ligne « Hommes ». Q6 : <span class=\"arithmatex\">\\(\\frac{58-50}{50}\\)<\/span>."
  },
  {
   "id": "N22-A5",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Tableau : parmi les hommes, quelle est la proportion de sportifs ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{\\tfrac{28}{40}=0{,}7}\\)<\/span> (fréquence conditionnelle)",
   "methode": "Q2 : <span class=\"arithmatex\">\\(\\frac{24}{100}\\)<\/span>. Q4 : <span class=\"arithmatex\">\\(a=-2&lt;0\\)<\/span> : positif entre les racines. Q5 : on se restreint à la ligne « Hommes ». Q6 : <span class=\"arithmatex\">\\(\\frac{58-50}{50}\\)<\/span>."
  },
  {
   "id": "N22-A6",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Un prix passe de <span class=\"arithmatex\">\\(50\\)<\/span> € à <span class=\"arithmatex\">\\(58\\)<\/span> €. Donner le taux d'évolution.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{+16\\,\\%}\\)<\/span> (taux d'évolution)",
   "methode": "Q2 : <span class=\"arithmatex\">\\(\\frac{24}{100}\\)<\/span>. Q4 : <span class=\"arithmatex\">\\(a=-2&lt;0\\)<\/span> : positif entre les racines. Q5 : on se restreint à la ligne « Hommes ». Q6 : <span class=\"arithmatex\">\\(\\frac{58-50}{50}\\)<\/span>."
  },
  {
   "id": "N22-B1",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Sur une branche, <span class=\"arithmatex\">\\(P(A)=0{,}35\\)<\/span>. Que vaut <span class=\"arithmatex\">\\(P(\\overline A)\\)<\/span> ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(\\overline A)=\\)<\/span><wbr><span class=\"arithmatex\">\\(1-0{,}35=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}65}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles qui réalisent le même événement."
  },
  {
   "id": "N22-B2",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Si <span class=\"arithmatex\">\\(P(A)=0{,}4\\)<\/span> et <span class=\"arithmatex\">\\(P_A(B)=0{,}7\\)<\/span>, calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(A\\cap B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}4\\times0{,}7=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}28}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles qui réalisent le même événement."
  },
  {
   "id": "N22-B3",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Si <span class=\"arithmatex\">\\(P(\\overline A)=0{,}6\\)<\/span> et <span class=\"arithmatex\">\\(P_{\\overline A}(B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}25\\)<\/span>, calculer <span class=\"arithmatex\">\\(P(\\overline A\\cap B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(0{,}6\\times0{,}25=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}15}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles qui réalisent le même événement."
  },
  {
   "id": "N22-B4",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Deuxième branche après <span class=\"arithmatex\">\\(A\\)<\/span> : <span class=\"arithmatex\">\\(P_A(B)=0{,}2\\)<\/span>. Que vaut <span class=\"arithmatex\">\\(P_A(\\overline B)\\)<\/span> ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P_A(\\overline B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(1-0{,}2=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}8}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles qui réalisent le même événement."
  },
  {
   "id": "N22-B5",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Si <span class=\"arithmatex\">\\(P(A\\cap B)=0{,}12\\)<\/span> et <span class=\"arithmatex\">\\(P(\\overline A\\cap B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}18\\)<\/span>, calculer <span class=\"arithmatex\">\\(P(B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}12+0{,}18=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}30}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles qui réalisent le même événement."
  },
  {
   "id": "N22-B6",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Nommer la formule utilisée à la question précédente.",
   "contexte": [
    "<strong>Q1.<\/strong> Sur une branche, <span class=\"arithmatex\">\\(P(A)=0{,}35\\)<\/span>. Que vaut <span class=\"arithmatex\">\\(P(\\overline A)\\)<\/span> ?",
    "<strong>Q2.<\/strong> Si <span class=\"arithmatex\">\\(P(A)=0{,}4\\)<\/span> et <span class=\"arithmatex\">\\(P_A(B)=0{,}7\\)<\/span>, calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
    "<strong>Q3.<\/strong> Si <span class=\"arithmatex\">\\(P(\\overline A)=0{,}6\\)<\/span> et <span class=\"arithmatex\">\\(P_{\\overline A}(B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}25\\)<\/span>, calculer <span class=\"arithmatex\">\\(P(\\overline A\\cap B)\\)<\/span>.",
    "<strong>Q4.<\/strong> Deuxième branche après <span class=\"arithmatex\">\\(A\\)<\/span> : <span class=\"arithmatex\">\\(P_A(B)=0{,}2\\)<\/span>. Que vaut <span class=\"arithmatex\">\\(P_A(\\overline B)\\)<\/span> ?",
    "<strong>Q5.<\/strong> Si <span class=\"arithmatex\">\\(P(A\\cap B)=0{,}12\\)<\/span> et <span class=\"arithmatex\">\\(P(\\overline A\\cap B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}18\\)<\/span>, calculer <span class=\"arithmatex\">\\(P(B)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{formule des probabilités totales}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles qui réalisent le même événement."
  },
  {
   "id": "N22-C1",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Dans une classe de <span class=\"arithmatex\">\\(30\\)<\/span> élèves, <span class=\"arithmatex\">\\(18\\)<\/span> sont filles. Probabilité de choisir une fille ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(F)=18/30=\\boxed{0{,}6}\\)<\/span>.",
   "methode": "Tableau : choisir le bon total de référence. Intersection : case du tableau sur total général."
  },
  {
   "id": "N22-C2",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Parmi les <span class=\"arithmatex\">\\(18\\)<\/span> filles, <span class=\"arithmatex\">\\(6\\)<\/span> font option théâtre. Calculer <span class=\"arithmatex\">\\(P_F(T)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P_F(T)=\\)<\/span><wbr><span class=\"arithmatex\">\\(6/18=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{\\frac13}\\)<\/span>.",
   "methode": "Tableau : choisir le bon total de référence. Intersection : case du tableau sur total général."
  },
  {
   "id": "N22-C3",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Dans la classe, <span class=\"arithmatex\">\\(10\\)<\/span> élèves font théâtre. Combien de garçons font théâtre ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(10-6=\\boxed{4}\\)<\/span> garçons font théâtre.",
   "methode": "Tableau : choisir le bon total de référence. Intersection : case du tableau sur total général."
  },
  {
   "id": "N22-C4",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P(F\\cap T)\\)<\/span> avec les données précédentes.",
   "contexte": [
    "<strong>Q1.<\/strong> Dans une classe de <span class=\"arithmatex\">\\(30\\)<\/span> élèves, <span class=\"arithmatex\">\\(18\\)<\/span> sont filles. Probabilité de choisir une fille ?",
    "<strong>Q2.<\/strong> Parmi les <span class=\"arithmatex\">\\(18\\)<\/span> filles, <span class=\"arithmatex\">\\(6\\)<\/span> font option théâtre. Calculer <span class=\"arithmatex\">\\(P_F(T)\\)<\/span>.",
    "<strong>Q3.<\/strong> Dans la classe, <span class=\"arithmatex\">\\(10\\)<\/span> élèves font théâtre. Combien de garçons font théâtre ?"
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(F\\cap T)=\\)<\/span><wbr><span class=\"arithmatex\">\\(6/30=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}2}\\)<\/span>.",
   "methode": "Tableau : choisir le bon total de référence. Intersection : case du tableau sur total général."
  },
  {
   "id": "N22-C5",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P(T)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> Dans une classe de <span class=\"arithmatex\">\\(30\\)<\/span> élèves, <span class=\"arithmatex\">\\(18\\)<\/span> sont filles. Probabilité de choisir une fille ?",
    "<strong>Q2.<\/strong> Parmi les <span class=\"arithmatex\">\\(18\\)<\/span> filles, <span class=\"arithmatex\">\\(6\\)<\/span> font option théâtre. Calculer <span class=\"arithmatex\">\\(P_F(T)\\)<\/span>.",
    "<strong>Q3.<\/strong> Dans la classe, <span class=\"arithmatex\">\\(10\\)<\/span> élèves font théâtre. Combien de garçons font théâtre ?",
    "<strong>Q4.<\/strong> Calculer <span class=\"arithmatex\">\\(P(F\\cap T)\\)<\/span> avec les données précédentes."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(T)=\\)<\/span><wbr><span class=\"arithmatex\">\\(10/30=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{\\frac13}\\)<\/span>.",
   "methode": "Tableau : choisir le bon total de référence. Intersection : case du tableau sur total général."
  },
  {
   "id": "N22-C6",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P_T(F)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> Dans une classe de <span class=\"arithmatex\">\\(30\\)<\/span> élèves, <span class=\"arithmatex\">\\(18\\)<\/span> sont filles. Probabilité de choisir une fille ?",
    "<strong>Q2.<\/strong> Parmi les <span class=\"arithmatex\">\\(18\\)<\/span> filles, <span class=\"arithmatex\">\\(6\\)<\/span> font option théâtre. Calculer <span class=\"arithmatex\">\\(P_F(T)\\)<\/span>.",
    "<strong>Q3.<\/strong> Dans la classe, <span class=\"arithmatex\">\\(10\\)<\/span> élèves font théâtre. Combien de garçons font théâtre ?",
    "<strong>Q4.<\/strong> Calculer <span class=\"arithmatex\">\\(P(F\\cap T)\\)<\/span> avec les données précédentes.",
    "<strong>Q5.<\/strong> Calculer <span class=\"arithmatex\">\\(P(T)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P_T(F)=\\)<\/span><wbr><span class=\"arithmatex\">\\(6/10=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}6}\\)<\/span>.",
   "methode": "Tableau : choisir le bon total de référence. Intersection : case du tableau sur total général."
  },
  {
   "id": "N22-D1",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(P(A)&gt;0\\)<\/span>. Exprimer <span class=\"arithmatex\">\\(P_A(B)\\)<\/span> à l'aide de <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span> et <span class=\"arithmatex\">\\(P(A)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N22-D2",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(P(A)=0{,}4\\)<\/span>, <span class=\"arithmatex\">\\(P_A(B)=0{,}5\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{0{,}2}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N22-D3",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Sur les deux branches issues d'un même nœud, on lit <span class=\"arithmatex\">\\(B\\)<\/span> et <span class=\"arithmatex\">\\(\\overline B\\)<\/span>. Que vaut la somme des deux probabilités ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{1}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N22-D4",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Lire <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span> avec les mots « probabilité », « et ».",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "La probabilité que <span class=\"arithmatex\">\\(A\\)<\/span> et <span class=\"arithmatex\">\\(B\\)<\/span> se réalisent.",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N22-D5",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(f(x)=\\sqrt x\\)<\/span>. Calculer <span class=\"arithmatex\">\\(f'(4)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{\\tfrac14}\\)<\/span> (retour N09 : <span class=\"arithmatex\">\\(f'(x)=\\tfrac1{2\\sqrt x}\\)<\/span>)",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N22-D6",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Donner l'équation réduite de la droite passant par <span class=\"arithmatex\">\\(A(0\\,;3)\\)<\/span> et <span class=\"arithmatex\">\\(B(2\\,;7)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{y=2x+3}\\)<\/span> (retour N15)",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  }
 ]
}
</script>

<noscript>L'entraînement interactif nécessite JavaScript. Les énoncés et corrigés sont aussi disponibles <a href="../automatismes-N22-probabilites-conditionnelles/">en lecture</a>.</noscript>
