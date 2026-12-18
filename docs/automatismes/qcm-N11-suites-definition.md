---
title: "Automatismes Première spécialité – Suites : définition et premiers raisonnements : entraînement interactif corrigé"
description: "Entraînement en ligne aux automatismes de Première spécialité (suites : définition et premiers raisonnements) : chronomètre, score immédiat et correction détaillée, sans calculatrice."
---

# Entraînement interactif — Suites : définition et premiers raisonnements

Entraînement **sans calculatrice**. Rien n'est enregistré ni envoyé : tout se passe dans le navigateur.

[← Énoncés et corrigés à lire](automatismes-N11-suites-definition.md)

<div class="auto-qcm" data-banque="banque-automatismes"></div>

<script type="application/json" id="banque-automatismes">
{
 "notion": "N11",
 "cle": "N11",
 "titre": "Suites : définition et premiers raisonnements",
 "niveau": "Première spécialité",
 "series": [
  {
   "lettre": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "duree": "6 min",
   "consigne": "Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite.",
   "qcm": false,
   "figure": "<div class=\"auto-figure\"><img src=\"../figures/N11-suites-definition-bd4caf9f1e.svg\" alt=\"Figure de la série A\" width=\"373\"><\/div><div class=\"auto-figure\"><img src=\"../figures/N11-suites-definition-b4199e5023.svg\" alt=\"Figure de la série A\" width=\"378\"><\/div>"
  },
  {
   "lettre": "B",
   "theme": "Formule explicite ou récurrence",
   "duree": "8 min",
   "consigne": "Dire si la suite est définie explicitement ou par récurrence, puis calculer.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "C",
   "theme": "Représenter une suite",
   "duree": "8 min",
   "consigne": "Passer d'un tableau ou d'une description à des termes de suite.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "D",
   "theme": "Réponses courtes — type épreuve",
   "duree": "5 min",
   "consigne": "Écrire seulement le résultat demandé. Aucune justification attendue. Calculatrice interdite.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "R1",
   "theme": "Reprise : variations et extremums",
   "duree": "7 min",
   "consigne": "Notions des chapitres précédents : écrire seulement le résultat.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "R2",
   "theme": "Reprise : second degré, vecteurs, probabilités",
   "duree": "7 min",
   "consigne": "Notions des chapitres précédents : écrire seulement le résultat.",
   "qcm": false,
   "figure": ""
  }
 ],
 "questions": [
  {
   "id": "N11-A1",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Soit <span class=\"arithmatex\">\\(f(x)=2x^2-3x\\)<\/span>. Calculer <span class=\"arithmatex\">\\(f(-2)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{f(-2)=14}\\)<\/span> (N03 : image)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(2\\times(-2)^2=8\\)<\/span>, puis <span class=\"arithmatex\">\\(-3\\times(-2)=6\\)<\/span>. Q3 : produit <span class=\"arithmatex\">\\(-6\\)<\/span>, somme <span class=\"arithmatex\">\\(-1\\)<\/span>. Q4 : la tangente passe par <span class=\"arithmatex\">\\((0;0)\\)<\/span> et <span class=\"arithmatex\">\\((2;4)\\)<\/span>."
  },
  {
   "id": "N11-A2",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(3\\times2^4-5\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{43}\\)<\/span> (N02 : calcul numérique)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(2\\times(-2)^2=8\\)<\/span>, puis <span class=\"arithmatex\">\\(-3\\times(-2)=6\\)<\/span>. Q3 : produit <span class=\"arithmatex\">\\(-6\\)<\/span>, somme <span class=\"arithmatex\">\\(-1\\)<\/span>. Q4 : la tangente passe par <span class=\"arithmatex\">\\((0;0)\\)<\/span> et <span class=\"arithmatex\">\\((2;4)\\)<\/span>."
  },
  {
   "id": "N11-A3",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Donner les racines de <span class=\"arithmatex\">\\(x^2+x-6\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{-3}\\)<\/span> et <span class=\"arithmatex\">\\(\\boxed{2}\\)<\/span> (N06 : racines d'un trinôme)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(2\\times(-2)^2=8\\)<\/span>, puis <span class=\"arithmatex\">\\(-3\\times(-2)=6\\)<\/span>. Q3 : produit <span class=\"arithmatex\">\\(-6\\)<\/span>, somme <span class=\"arithmatex\">\\(-1\\)<\/span>. Q4 : la tangente passe par <span class=\"arithmatex\">\\((0;0)\\)<\/span> et <span class=\"arithmatex\">\\((2;4)\\)<\/span>."
  },
  {
   "id": "N11-A4",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Figure 1 : la droite rouge est la tangente à <span class=\"arithmatex\">\\(\\mathscr{C}_f\\)<\/span> en <span class=\"arithmatex\">\\(x=1\\)<\/span>. Lire <span class=\"arithmatex\">\\(f'(1)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{f'(1)=2}\\)<\/span> (N08 : nombre dérivé)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(2\\times(-2)^2=8\\)<\/span>, puis <span class=\"arithmatex\">\\(-3\\times(-2)=6\\)<\/span>. Q3 : produit <span class=\"arithmatex\">\\(-6\\)<\/span>, somme <span class=\"arithmatex\">\\(-1\\)<\/span>. Q4 : la tangente passe par <span class=\"arithmatex\">\\((0;0)\\)<\/span> et <span class=\"arithmatex\">\\((2;4)\\)<\/span>."
  },
  {
   "id": "N11-A5",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Figure 2 : donner l'équation réduite de la droite <span class=\"arithmatex\">\\(\\mathscr{D}\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{y=-\\tfrac12x+3}\\)<\/span> (droites)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(2\\times(-2)^2=8\\)<\/span>, puis <span class=\"arithmatex\">\\(-3\\times(-2)=6\\)<\/span>. Q3 : produit <span class=\"arithmatex\">\\(-6\\)<\/span>, somme <span class=\"arithmatex\">\\(-1\\)<\/span>. Q4 : la tangente passe par <span class=\"arithmatex\">\\((0;0)\\)<\/span> et <span class=\"arithmatex\">\\((2;4)\\)<\/span>."
  },
  {
   "id": "N11-A6",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Dans une classe de <span class=\"arithmatex\">\\(32\\)<\/span> élèves, <span class=\"arithmatex\">\\(12\\)<\/span> sont demi-pensionnaires. Donner leur fréquence en pourcentage.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{37{,}5\\,\\%}\\)<\/span> (statistiques)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(2\\times(-2)^2=8\\)<\/span>, puis <span class=\"arithmatex\">\\(-3\\times(-2)=6\\)<\/span>. Q3 : produit <span class=\"arithmatex\">\\(-6\\)<\/span>, somme <span class=\"arithmatex\">\\(-1\\)<\/span>. Q4 : la tangente passe par <span class=\"arithmatex\">\\((0;0)\\)<\/span> et <span class=\"arithmatex\">\\((2;4)\\)<\/span>."
  },
  {
   "id": "N11-B1",
   "serie": "B",
   "theme": "Formule explicite ou récurrence",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(u_n=5n-2\\)<\/span>. Type de définition ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(u_n=5n-2\\)<\/span> : <span class=\"arithmatex\">\\(\\boxed{\\text{formule explicite}}\\)<\/span>.",
   "methode": "Pour une récurrence, créer une petite chaîne : <span class=\"arithmatex\">\\(b_0\\rightarrow b_1\\rightarrow b_2\\)<\/span>."
  },
  {
   "id": "N11-B2",
   "serie": "B",
   "theme": "Formule explicite ou récurrence",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(v_0=1\\)<\/span>, <span class=\"arithmatex\">\\(v_{n+1}=3v_n\\)<\/span>. Type de définition ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(v_{n+1}=3v_n\\)<\/span> avec <span class=\"arithmatex\">\\(v_0=1\\)<\/span> : <span class=\"arithmatex\">\\(\\boxed{\\text{récurrence}}\\)<\/span>.",
   "methode": "Pour une récurrence, créer une petite chaîne : <span class=\"arithmatex\">\\(b_0\\rightarrow b_1\\rightarrow b_2\\)<\/span>."
  },
  {
   "id": "N11-B3",
   "serie": "B",
   "theme": "Formule explicite ou récurrence",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(a_n=10-4n\\)<\/span>. Calculer <span class=\"arithmatex\">\\(a_2\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(a_2=\\)<\/span><wbr><span class=\"arithmatex\">\\(10-4\\times2=\\)<\/span><wbr><span class=\"arithmatex\">\\(10-8=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{2}\\)<\/span>.",
   "methode": "Pour une récurrence, créer une petite chaîne : <span class=\"arithmatex\">\\(b_0\\rightarrow b_1\\rightarrow b_2\\)<\/span>."
  },
  {
   "id": "N11-B4",
   "serie": "B",
   "theme": "Formule explicite ou récurrence",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(b_0=2\\)<\/span>, <span class=\"arithmatex\">\\(b_{n+1}=b_n^2+1\\)<\/span>. Calculer <span class=\"arithmatex\">\\(b_1\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(b_1=\\)<\/span><wbr><span class=\"arithmatex\">\\(b_0^2+1=\\)<\/span><wbr><span class=\"arithmatex\">\\(2^2+1=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{5}\\)<\/span>.",
   "methode": "Pour une récurrence, créer une petite chaîne : <span class=\"arithmatex\">\\(b_0\\rightarrow b_1\\rightarrow b_2\\)<\/span>."
  },
  {
   "id": "N11-B5",
   "serie": "B",
   "theme": "Formule explicite ou récurrence",
   "type": "flash",
   "enonce": "Pour la même suite, calculer <span class=\"arithmatex\">\\(b_2\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> <span class=\"arithmatex\">\\(u_n=5n-2\\)<\/span>. Type de définition ?",
    "<strong>Q2.<\/strong> <span class=\"arithmatex\">\\(v_0=1\\)<\/span>, <span class=\"arithmatex\">\\(v_{n+1}=3v_n\\)<\/span>. Type de définition ?",
    "<strong>Q3.<\/strong> <span class=\"arithmatex\">\\(a_n=10-4n\\)<\/span>. Calculer <span class=\"arithmatex\">\\(a_2\\)<\/span>.",
    "<strong>Q4.<\/strong> <span class=\"arithmatex\">\\(b_0=2\\)<\/span>, <span class=\"arithmatex\">\\(b_{n+1}=b_n^2+1\\)<\/span>. Calculer <span class=\"arithmatex\">\\(b_1\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(b_2=\\)<\/span><wbr><span class=\"arithmatex\">\\(b_1^2+1=\\)<\/span><wbr><span class=\"arithmatex\">\\(5^2+1=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{26}\\)<\/span>.",
   "methode": "Pour une récurrence, créer une petite chaîne : <span class=\"arithmatex\">\\(b_0\\rightarrow b_1\\rightarrow b_2\\)<\/span>."
  },
  {
   "id": "N11-B6",
   "serie": "B",
   "theme": "Formule explicite ou récurrence",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(c_n=2^n+1\\)<\/span>. Calculer <span class=\"arithmatex\">\\(c_3\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(c_3=2^3+1=8+1=\\boxed{9}\\)<\/span>.",
   "methode": "Pour une récurrence, créer une petite chaîne : <span class=\"arithmatex\">\\(b_0\\rightarrow b_1\\rightarrow b_2\\)<\/span>."
  },
  {
   "id": "N11-C1",
   "serie": "C",
   "theme": "Représenter une suite",
   "type": "flash",
   "enonce": "Une suite commence par <span class=\"arithmatex\">\\(3;7;11;15\\)<\/span>. Donner <span class=\"arithmatex\">\\(u_0\\)<\/span> et <span class=\"arithmatex\">\\(u_1\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Si la suite commence au rang <span class=\"arithmatex\">\\(0\\)<\/span>, <span class=\"arithmatex\">\\(u_0=\\boxed{3}\\)<\/span> et <span class=\"arithmatex\">\\(u_1=\\boxed{7}\\)<\/span>.",
   "methode": "Une représentation peut être une liste, un tableau, un nuage de points ou une règle de calcul."
  },
  {
   "id": "N11-C2",
   "serie": "C",
   "theme": "Représenter une suite",
   "type": "flash",
   "enonce": "Dans la même suite, conjecturer <span class=\"arithmatex\">\\(u_4\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> Une suite commence par <span class=\"arithmatex\">\\(3;7;11;15\\)<\/span>. Donner <span class=\"arithmatex\">\\(u_0\\)<\/span> et <span class=\"arithmatex\">\\(u_1\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "On ajoute <span class=\"arithmatex\">\\(4\\)<\/span> à chaque rang, donc <span class=\"arithmatex\">\\(u_4=15+4=\\boxed{19}\\)<\/span>.",
   "methode": "Une représentation peut être une liste, un tableau, un nuage de points ou une règle de calcul."
  },
  {
   "id": "N11-C3",
   "serie": "C",
   "theme": "Représenter une suite",
   "type": "flash",
   "enonce": "Un motif a <span class=\"arithmatex\">\\(4\\)<\/span> carrés au rang <span class=\"arithmatex\">\\(0\\)<\/span>, puis on ajoute <span class=\"arithmatex\">\\(3\\)<\/span> carrés. Donner <span class=\"arithmatex\">\\(u_2\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(u_0=4\\)<\/span>, <span class=\"arithmatex\">\\(u_1=7\\)<\/span>, <span class=\"arithmatex\">\\(u_2=10\\)<\/span>. Donc <span class=\"arithmatex\">\\(\\boxed{u_2=10}\\)<\/span>.",
   "methode": "Une représentation peut être une liste, un tableau, un nuage de points ou une règle de calcul."
  },
  {
   "id": "N11-C4",
   "serie": "C",
   "theme": "Représenter une suite",
   "type": "flash",
   "enonce": "Une population vaut <span class=\"arithmatex\">\\(200\\)<\/span>, puis augmente de <span class=\"arithmatex\">\\(20\\)<\/span> chaque mois. Donner <span class=\"arithmatex\">\\(p_3\\)<\/span> si <span class=\"arithmatex\">\\(p_0=200\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(p_3=\\)<\/span><wbr><span class=\"arithmatex\">\\(200+3\\times20=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{260}\\)<\/span>.",
   "methode": "Une représentation peut être une liste, un tableau, un nuage de points ou une règle de calcul."
  },
  {
   "id": "N11-C5",
   "serie": "C",
   "theme": "Représenter une suite",
   "type": "flash",
   "enonce": "Une valeur est multipliée par <span class=\"arithmatex\">\\(2\\)<\/span> à chaque étape, avec <span class=\"arithmatex\">\\(q_0=5\\)<\/span>. Donner <span class=\"arithmatex\">\\(q_3\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(q_1=10\\)<\/span>, <span class=\"arithmatex\">\\(q_2=20\\)<\/span>, <span class=\"arithmatex\">\\(q_3=\\boxed{40}\\)<\/span>.",
   "methode": "Une représentation peut être une liste, un tableau, un nuage de points ou une règle de calcul."
  },
  {
   "id": "N11-C6",
   "serie": "C",
   "theme": "Représenter une suite",
   "type": "flash",
   "enonce": "Suite donnée par <span class=\"arithmatex\">\\(r_{n+1}=r_n-4\\)<\/span>, <span class=\"arithmatex\">\\(r_0=18\\)<\/span>. Donner <span class=\"arithmatex\">\\(r_3\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(r_1=14\\)<\/span>, <span class=\"arithmatex\">\\(r_2=10\\)<\/span>, <span class=\"arithmatex\">\\(r_3=\\boxed{6}\\)<\/span>.",
   "methode": "Une représentation peut être une liste, un tableau, un nuage de points ou une règle de calcul."
  },
  {
   "id": "N11-D1",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(u_n=3n+1\\)<\/span>. Calculer <span class=\"arithmatex\">\\(u_4\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{u_4=13}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N11-D2",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(u_0=2\\)<\/span> et <span class=\"arithmatex\">\\(u_{n+1}=u_n+3\\)<\/span>. Calculer <span class=\"arithmatex\">\\(u_2\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{u_2=8}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N11-D3",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(v_n=2^n\\)<\/span>. Calculer <span class=\"arithmatex\">\\(v_0\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{v_0=1}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N11-D4",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(w_0\\)<\/span> est donné et <span class=\"arithmatex\">\\(w_{n+1}=4w_n-1\\)<\/span>. Nommer ce type de définition.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Une définition par récurrence.",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N11-D5",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Soit <span class=\"arithmatex\">\\(f(x)=3\\sqrt x\\)<\/span>, <span class=\"arithmatex\">\\(x&gt;0\\)<\/span>. Donner <span class=\"arithmatex\">\\(f'(x)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{f'(x)=\\dfrac{3}{2\\sqrt x}}\\)<\/span> (retour N09)",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N11-D6",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(g(x)=x^2-x\\)<\/span>. Donner le taux de variation de <span class=\"arithmatex\">\\(g\\)<\/span> entre <span class=\"arithmatex\">\\(2\\)<\/span> et <span class=\"arithmatex\">\\(5\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{\\dfrac{20-2}{5-2}=6}\\)<\/span> (retour N07)",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N11-R11",
   "serie": "R1",
   "theme": "Reprise : variations et extremums",
   "type": "flash",
   "enonce": "Une population de <span class=\"arithmatex\">\\(2\\,000\\)<\/span> individus augmente de <span class=\"arithmatex\">\\(5\\,\\%\\)<\/span> par an. Donner l'effectif au bout de <span class=\"arithmatex\">\\(2\\)<\/span> ans.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(2\\,000\\times1{,}05^2=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{2\\,205}\\)<\/span> (évolutions)",
   "methode": "Q6 : <span class=\"arithmatex\">\\(h'(x)&lt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]0\\,;\\,2[\\)<\/span> et <span class=\"arithmatex\">\\(h'(x)&gt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]2\\,;\\,+\\infty[\\)<\/span>."
  },
  {
   "id": "N11-R12",
   "serie": "R1",
   "theme": "Reprise : variations et extremums",
   "type": "flash",
   "enonce": "Soit <span class=\"arithmatex\">\\(f(x)=x^2-6x+1\\)<\/span>. Donner les variations de <span class=\"arithmatex\">\\(f\\)<\/span> sur <span class=\"arithmatex\">\\(\\mathbb R\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(f'(x)=2x-6\\)<\/span> : <span class=\"arithmatex\">\\(f\\)<\/span> <strong class=\"auto-resultat\">décroissante sur <span class=\"arithmatex\">\\(]-\\infty\\,;\\,3]\\)<\/span>, croissante sur <span class=\"arithmatex\">\\([3\\,;\\,+\\infty[\\)<\/span><\/strong> (N10)",
   "methode": "Q6 : <span class=\"arithmatex\">\\(h'(x)&lt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]0\\,;\\,2[\\)<\/span> et <span class=\"arithmatex\">\\(h'(x)&gt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]2\\,;\\,+\\infty[\\)<\/span>."
  },
  {
   "id": "N11-R13",
   "serie": "R1",
   "theme": "Reprise : variations et extremums",
   "type": "flash",
   "enonce": "Donner le minimum de cette fonction <span class=\"arithmatex\">\\(f\\)<\/span>.",
   "contexte": [
    "<strong>Q2.<\/strong> Soit <span class=\"arithmatex\">\\(f(x)=x^2-6x+1\\)<\/span>. Donner les variations de <span class=\"arithmatex\">\\(f\\)<\/span> sur <span class=\"arithmatex\">\\(\\mathbb R\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(f(3)=\\boxed{-8}\\)<\/span> (N10)",
   "methode": "Q6 : <span class=\"arithmatex\">\\(h'(x)&lt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]0\\,;\\,2[\\)<\/span> et <span class=\"arithmatex\">\\(h'(x)&gt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]2\\,;\\,+\\infty[\\)<\/span>."
  },
  {
   "id": "N11-R14",
   "serie": "R1",
   "theme": "Reprise : variations et extremums",
   "type": "flash",
   "enonce": "Soit <span class=\"arithmatex\">\\(g(x)=x^3-12x\\)<\/span>. Pour quelles valeurs de <span class=\"arithmatex\">\\(x\\)<\/span> a-t-on <span class=\"arithmatex\">\\(g'(x)=0\\)<\/span> ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(3x^2-12=0\\)<\/span> : <span class=\"arithmatex\">\\(\\boxed{x=-2}\\)<\/span> ou <span class=\"arithmatex\">\\(\\boxed{x=2}\\)<\/span> (N09)",
   "methode": "Q6 : <span class=\"arithmatex\">\\(h'(x)&lt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]0\\,;\\,2[\\)<\/span> et <span class=\"arithmatex\">\\(h'(x)&gt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]2\\,;\\,+\\infty[\\)<\/span>."
  },
  {
   "id": "N11-R15",
   "serie": "R1",
   "theme": "Reprise : variations et extremums",
   "type": "flash",
   "enonce": "Donner le maximum local de <span class=\"arithmatex\">\\(g\\)<\/span> et la valeur de <span class=\"arithmatex\">\\(x\\)<\/span> où il est atteint.",
   "contexte": [
    "<strong>Q4.<\/strong> Soit <span class=\"arithmatex\">\\(g(x)=x^3-12x\\)<\/span>. Pour quelles valeurs de <span class=\"arithmatex\">\\(x\\)<\/span> a-t-on <span class=\"arithmatex\">\\(g'(x)=0\\)<\/span> ?"
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{g(-2)=16}\\)<\/span>, en <span class=\"arithmatex\">\\(\\boxed{x=-2}\\)<\/span> (N10)",
   "methode": "Q6 : <span class=\"arithmatex\">\\(h'(x)&lt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]0\\,;\\,2[\\)<\/span> et <span class=\"arithmatex\">\\(h'(x)&gt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]2\\,;\\,+\\infty[\\)<\/span>."
  },
  {
   "id": "N11-R16",
   "serie": "R1",
   "theme": "Reprise : variations et extremums",
   "type": "flash",
   "enonce": "Soit <span class=\"arithmatex\">\\(h(x)=x+\\dfrac4x\\)<\/span>, pour <span class=\"arithmatex\">\\(x&gt;0\\)<\/span>. Donner le minimum de <span class=\"arithmatex\">\\(h\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(h'(x)=\\)<\/span><wbr><span class=\"arithmatex\">\\(1-\\dfrac4{x^2}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{x^2-4}{x^2}\\)<\/span>, nulle en <span class=\"arithmatex\">\\(2\\)<\/span> : minimum <span class=\"arithmatex\">\\(\\boxed{h(2)=4}\\)<\/span> (N10)",
   "methode": "Q6 : <span class=\"arithmatex\">\\(h'(x)&lt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]0\\,;\\,2[\\)<\/span> et <span class=\"arithmatex\">\\(h'(x)&gt;0\\)<\/span> sur <span class=\"arithmatex\">\\(]2\\,;\\,+\\infty[\\)<\/span>."
  },
  {
   "id": "N11-R21",
   "serie": "R2",
   "theme": "Reprise : second degré, vecteurs, probabilités",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(A\\)<\/span> et <span class=\"arithmatex\">\\(B\\)<\/span> sont incompatibles, <span class=\"arithmatex\">\\(P(A)=0{,}3\\)<\/span> et <span class=\"arithmatex\">\\(P(B)=0{,}5\\)<\/span>. Donner <span class=\"arithmatex\">\\(P(A\\cup B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{0{,}8}\\)<\/span> (probabilités)",
   "methode": "Q6 : avec le produit des racines, l'autre racine s'obtient sans résoudre."
  },
  {
   "id": "N11-R22",
   "serie": "R2",
   "theme": "Reprise : second degré, vecteurs, probabilités",
   "type": "flash",
   "enonce": "Résoudre <span class=\"arithmatex\">\\(3x^2-12=0\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(x^2=4\\)<\/span> : <span class=\"arithmatex\">\\(\\boxed{x=-2}\\)<\/span> ou <span class=\"arithmatex\">\\(\\boxed{x=2}\\)<\/span> (N02)",
   "methode": "Q6 : avec le produit des racines, l'autre racine s'obtient sans résoudre."
  },
  {
   "id": "N11-R23",
   "serie": "R2",
   "theme": "Reprise : second degré, vecteurs, probabilités",
   "type": "flash",
   "enonce": "Résoudre <span class=\"arithmatex\">\\(x^2+x-6=0\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Discriminant : <span class=\"arithmatex\">\\(\\Delta=25\\)<\/span> ; <span class=\"arithmatex\">\\(\\boxed{x=-3}\\)<\/span> ou <span class=\"arithmatex\">\\(\\boxed{x=2}\\)<\/span> (N06)",
   "methode": "Q6 : avec le produit des racines, l'autre racine s'obtient sans résoudre."
  },
  {
   "id": "N11-R24",
   "serie": "R2",
   "theme": "Reprise : second degré, vecteurs, probabilités",
   "type": "flash",
   "enonce": "Sans calculer les racines, donner leur somme et leur produit pour <span class=\"arithmatex\">\\(2x^2-7x+3\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Somme <span class=\"arithmatex\">\\(\\boxed{\\frac72}\\)<\/span>, produit <span class=\"arithmatex\">\\(\\boxed{\\frac32}\\)<\/span> (N06)",
   "methode": "Q6 : avec le produit des racines, l'autre racine s'obtient sans résoudre."
  },
  {
   "id": "N11-R25",
   "serie": "R2",
   "theme": "Reprise : second degré, vecteurs, probabilités",
   "type": "flash",
   "enonce": "Avec <span class=\"arithmatex\">\\(A(2\\,;\\,-1)\\)<\/span> et <span class=\"arithmatex\">\\(B(-3\\,;\\,4)\\)<\/span>, donner les coordonnées de <span class=\"arithmatex\">\\(\\overrightarrow{AB}\\)<\/span> et le coefficient directeur de <span class=\"arithmatex\">\\((AB)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\overrightarrow{AB}\\left(\\begin{smallmatrix}-5\\\\5\\end{smallmatrix}\\right)\\)<\/span> ; coefficient directeur <span class=\"arithmatex\">\\(\\frac{5}{-5}=\\boxed{-1}\\)<\/span> (N04, N07)",
   "methode": "Q6 : avec le produit des racines, l'autre racine s'obtient sans résoudre."
  },
  {
   "id": "N11-R26",
   "serie": "R2",
   "theme": "Reprise : second degré, vecteurs, probabilités",
   "type": "flash",
   "enonce": "Déterminer <span class=\"arithmatex\">\\(c\\)<\/span> pour que <span class=\"arithmatex\">\\(1\\)<\/span> soit racine de <span class=\"arithmatex\">\\(2x^2-5x+c\\)<\/span>, puis donner l'autre racine.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(2-5+c=0\\)<\/span> : <span class=\"arithmatex\">\\(\\boxed{c=3}\\)<\/span> ; produit <span class=\"arithmatex\">\\(\\frac32\\)<\/span>, autre racine <span class=\"arithmatex\">\\(\\boxed{\\frac32}\\)<\/span> (N06)",
   "methode": "Q6 : avec le produit des racines, l'autre racine s'obtient sans résoudre."
  }
 ]
}
</script>

<noscript>L'entraînement interactif nécessite JavaScript. Les énoncés et corrigés sont aussi disponibles <a href="../automatismes-N11-suites-definition/">en lecture</a>.</noscript>
