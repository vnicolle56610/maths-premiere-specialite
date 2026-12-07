---
title: "Automatismes Première spécialité – Indépendance et arbres : entraînement interactif corrigé"
description: "Entraînement en ligne aux automatismes de Première spécialité (indépendance et arbres) : chronomètre, score immédiat et correction détaillée, sans calculatrice."
---

# Entraînement interactif — Indépendance et arbres

Entraînement **sans calculatrice**. Rien n'est enregistré ni envoyé : tout se passe dans le navigateur.

[← Énoncés et corrigés à lire](automatismes-N23-independance-arbres.md)

<div class="auto-qcm" data-banque="banque-automatismes"></div>

<script type="application/json" id="banque-automatismes">
{
 "notion": "N23",
 "cle": "N23",
 "titre": "Indépendance et arbres",
 "niveau": "Première spécialité",
 "series": [
  {
   "lettre": "A",
   "theme": "",
   "duree": "",
   "consigne": "Reconnaître et utiliser rapidement l\\'indépendance de deux événements.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "B",
   "theme": "",
   "duree": "",
   "consigne": "Exploiter un arbre pondéré avec deux niveaux.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "C",
   "theme": "",
   "duree": "",
   "consigne": "Travailler des épreuves répétées indépendantes.",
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
   "id": "N23-A1",
   "serie": "A",
   "theme": "",
   "type": "flash",
   "enonce": "Si <span class=\"arithmatex\">\\(P(A)=0{,}4\\)<\/span>, <span class=\"arithmatex\">\\(P(B)=0{,}5\\)<\/span> et <span class=\"arithmatex\">\\(A\\)<\/span> et <span class=\"arithmatex\">\\(B\\)<\/span> sont indépendants, calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(A\\cap B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}4\\times0{,}5=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}2}\\)<\/span>.",
   "methode": "Traduire l'indépendance par un produit. Utiliser le complément pour éviter de lister trop de cas."
  },
  {
   "id": "N23-A2",
   "serie": "A",
   "theme": "",
   "type": "flash",
   "enonce": "Si <span class=\"arithmatex\">\\(P(A)=0{,}6\\)<\/span>, <span class=\"arithmatex\">\\(P(A\\cap B)=0{,}18\\)<\/span> et <span class=\"arithmatex\">\\(A\\)<\/span> et <span class=\"arithmatex\">\\(B\\)<\/span> sont indépendants, calculer <span class=\"arithmatex\">\\(P(B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(0{,}18=0{,}6P(B)\\)<\/span>, donc <span class=\"arithmatex\">\\(P(B)=\\boxed{0{,}3}\\)<\/span>.",
   "methode": "Traduire l'indépendance par un produit. Utiliser le complément pour éviter de lister trop de cas."
  },
  {
   "id": "N23-A3",
   "serie": "A",
   "theme": "",
   "type": "flash",
   "enonce": "Si <span class=\"arithmatex\">\\(P(B)=0{,}7\\)<\/span> et <span class=\"arithmatex\">\\(A\\)<\/span> et <span class=\"arithmatex\">\\(B\\)<\/span> sont indépendants, donner <span class=\"arithmatex\">\\(P_A(B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Par indépendance, <span class=\"arithmatex\">\\(P_A(B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(P(B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}7}\\)<\/span>.",
   "methode": "Traduire l'indépendance par un produit. Utiliser le complément pour éviter de lister trop de cas."
  },
  {
   "id": "N23-A4",
   "serie": "A",
   "theme": "",
   "type": "flash",
   "enonce": "Si <span class=\"arithmatex\">\\(P_A(B)=0{,}25\\)<\/span> et <span class=\"arithmatex\">\\(P(B)=0{,}25\\)<\/span>, que peut-on conclure pour <span class=\"arithmatex\">\\(A\\)<\/span> et <span class=\"arithmatex\">\\(B\\)<\/span> ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Si <span class=\"arithmatex\">\\(P(A)&gt;0\\)<\/span>, alors <span class=\"arithmatex\">\\(P_A(B)=P(B)\\)<\/span> : <strong class=\"auto-resultat\"><span class=\"arithmatex\">\\(A\\)<\/span> et <span class=\"arithmatex\">\\(B\\)<\/span> sont indépendants<\/strong>.",
   "methode": "Traduire l'indépendance par un produit. Utiliser le complément pour éviter de lister trop de cas."
  },
  {
   "id": "N23-A5",
   "serie": "A",
   "theme": "",
   "type": "flash",
   "enonce": "Deux tirs indépendants réussissent chacun avec probabilité <span class=\"arithmatex\">\\(0{,}8\\)<\/span>. Calculer la probabilité de deux réussites.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(0{,}8\\times0{,}8=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}64}\\)<\/span>.",
   "methode": "Traduire l'indépendance par un produit. Utiliser le complément pour éviter de lister trop de cas."
  },
  {
   "id": "N23-A6",
   "serie": "A",
   "theme": "",
   "type": "flash",
   "enonce": "Deux lancers indépendants donnent pile avec probabilité <span class=\"arithmatex\">\\(0{,}5\\)<\/span>. Calculer la probabilité d'obtenir au moins un pile.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(1-P(\\text{aucun pile})=\\)<\/span><wbr><span class=\"arithmatex\">\\(1-0{,}5^2=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}75}\\)<\/span>.",
   "methode": "Traduire l'indépendance par un produit. Utiliser le complément pour éviter de lister trop de cas."
  },
  {
   "id": "N23-B1",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "On donne <span class=\"arithmatex\">\\(P(A)=0{,}3\\)<\/span>, <span class=\"arithmatex\">\\(P_A(B)=0{,}6\\)<\/span> et <span class=\"arithmatex\">\\(P_{\\overline A}(B)=0{,}2\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(A\\cap B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}3\\times0{,}6=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}18}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles. Conditionner en divisant par la probabilité de la condition."
  },
  {
   "id": "N23-B2",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P(\\overline A\\cap B)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> On donne <span class=\"arithmatex\">\\(P(A)=0{,}3\\)<\/span>, <span class=\"arithmatex\">\\(P_A(B)=0{,}6\\)<\/span> et <span class=\"arithmatex\">\\(P_{\\overline A}(B)=0{,}2\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(\\overline A\\cap B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}7\\times0{,}2=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}14}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles. Conditionner en divisant par la probabilité de la condition."
  },
  {
   "id": "N23-B3",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P(B)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> On donne <span class=\"arithmatex\">\\(P(A)=0{,}3\\)<\/span>, <span class=\"arithmatex\">\\(P_A(B)=0{,}6\\)<\/span> et <span class=\"arithmatex\">\\(P_{\\overline A}(B)=0{,}2\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
    "<strong>Q2.<\/strong> Calculer <span class=\"arithmatex\">\\(P(\\overline A\\cap B)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}18+0{,}14=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}32}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles. Conditionner en divisant par la probabilité de la condition."
  },
  {
   "id": "N23-B4",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P(A\\cap\\overline B)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> On donne <span class=\"arithmatex\">\\(P(A)=0{,}3\\)<\/span>, <span class=\"arithmatex\">\\(P_A(B)=0{,}6\\)<\/span> et <span class=\"arithmatex\">\\(P_{\\overline A}(B)=0{,}2\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
    "<strong>Q2.<\/strong> Calculer <span class=\"arithmatex\">\\(P(\\overline A\\cap B)\\)<\/span>.",
    "<strong>Q3.<\/strong> Calculer <span class=\"arithmatex\">\\(P(B)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(A\\cap\\overline B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}3\\times0{,}4=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}12}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles. Conditionner en divisant par la probabilité de la condition."
  },
  {
   "id": "N23-B5",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P(\\overline B)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> On donne <span class=\"arithmatex\">\\(P(A)=0{,}3\\)<\/span>, <span class=\"arithmatex\">\\(P_A(B)=0{,}6\\)<\/span> et <span class=\"arithmatex\">\\(P_{\\overline A}(B)=0{,}2\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
    "<strong>Q2.<\/strong> Calculer <span class=\"arithmatex\">\\(P(\\overline A\\cap B)\\)<\/span>.",
    "<strong>Q3.<\/strong> Calculer <span class=\"arithmatex\">\\(P(B)\\)<\/span>.",
    "<strong>Q4.<\/strong> Calculer <span class=\"arithmatex\">\\(P(A\\cap\\overline B)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(\\overline B)=\\)<\/span><wbr><span class=\"arithmatex\">\\(1-0{,}32=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}68}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles. Conditionner en divisant par la probabilité de la condition."
  },
  {
   "id": "N23-B6",
   "serie": "B",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(P_B(A)\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> On donne <span class=\"arithmatex\">\\(P(A)=0{,}3\\)<\/span>, <span class=\"arithmatex\">\\(P_A(B)=0{,}6\\)<\/span> et <span class=\"arithmatex\">\\(P_{\\overline A}(B)=0{,}2\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
    "<strong>Q2.<\/strong> Calculer <span class=\"arithmatex\">\\(P(\\overline A\\cap B)\\)<\/span>.",
    "<strong>Q3.<\/strong> Calculer <span class=\"arithmatex\">\\(P(B)\\)<\/span>.",
    "<strong>Q4.<\/strong> Calculer <span class=\"arithmatex\">\\(P(A\\cap\\overline B)\\)<\/span>.",
    "<strong>Q5.<\/strong> Calculer <span class=\"arithmatex\">\\(P(\\overline B)\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P_B(A)=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{0{,}18}{0{,}32}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{\\dfrac{9}{16}}\\)<\/span>.",
   "methode": "Multiplier le long d'un chemin. Additionner les chemins incompatibles. Conditionner en divisant par la probabilité de la condition."
  },
  {
   "id": "N23-C1",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Trois essais indépendants ont une probabilité de succès <span class=\"arithmatex\">\\(p=0{,}4\\)<\/span>. Calculer la probabilité de <span class=\"arithmatex\">\\(SSS\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(SSS)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}4^3=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}064}\\)<\/span>.",
   "methode": "Produit sur un chemin ; somme sur plusieurs chemins. Pour 3 essais, on peut lister rapidement les chemins."
  },
  {
   "id": "N23-C2",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer la probabilité de <span class=\"arithmatex\">\\(EEF\\)<\/span>, où <span class=\"arithmatex\">\\(E\\)<\/span> signifie échec et <span class=\"arithmatex\">\\(S\\)<\/span> succès.",
   "contexte": [
    "<strong>Q1.<\/strong> Trois essais indépendants ont une probabilité de succès <span class=\"arithmatex\">\\(p=0{,}4\\)<\/span>. Calculer la probabilité de <span class=\"arithmatex\">\\(SSS\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(EES)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}6\\times0{,}6\\times0{,}4=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}144}\\)<\/span>.",
   "methode": "Produit sur un chemin ; somme sur plusieurs chemins. Pour 3 essais, on peut lister rapidement les chemins."
  },
  {
   "id": "N23-C3",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer la probabilité d'obtenir exactement un succès.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Il y a 3 chemins : <span class=\"arithmatex\">\\(3\\times0{,}4\\times0{,}6^2=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}432}\\)<\/span>.",
   "methode": "Produit sur un chemin ; somme sur plusieurs chemins. Pour 3 essais, on peut lister rapidement les chemins."
  },
  {
   "id": "N23-C4",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer la probabilité d'obtenir aucun succès.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(P(EEE)=\\)<\/span><wbr><span class=\"arithmatex\">\\(0{,}6^3=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}216}\\)<\/span>.",
   "methode": "Produit sur un chemin ; somme sur plusieurs chemins. Pour 3 essais, on peut lister rapidement les chemins."
  },
  {
   "id": "N23-C5",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Calculer la probabilité d'obtenir au moins un succès.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(1-P(EEE)=\\)<\/span><wbr><span class=\"arithmatex\">\\(1-0{,}216=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{0{,}784}\\)<\/span>.",
   "methode": "Produit sur un chemin ; somme sur plusieurs chemins. Pour 3 essais, on peut lister rapidement les chemins."
  },
  {
   "id": "N23-C6",
   "serie": "C",
   "theme": "",
   "type": "flash",
   "enonce": "Combien de chemins donnent exactement deux succès en trois essais ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Les chemins <span class=\"arithmatex\">\\(SSE\\)<\/span>, <span class=\"arithmatex\">\\(SES\\)<\/span>, <span class=\"arithmatex\">\\(ESS\\)<\/span> : <span class=\"arithmatex\">\\(\\boxed{3 chemins}\\)<\/span>.",
   "methode": "Produit sur un chemin ; somme sur plusieurs chemins. Pour 3 essais, on peut lister rapidement les chemins."
  },
  {
   "id": "N23-D1",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(A,B\\)<\/span> sont indépendants, <span class=\"arithmatex\">\\(P(A)=0{,}2\\)<\/span>, <span class=\"arithmatex\">\\(P(B)=0{,}6\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P(A\\cap B)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{0{,}12}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N23-D2",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(P(A)&gt;0\\)<\/span> et <span class=\"arithmatex\">\\(P_A(B)=P(B)\\)<\/span>. Que conclure sur <span class=\"arithmatex\">\\(A,B\\)<\/span> ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Ils sont indépendants.",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N23-D3",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Sur un arbre pondéré, quelle opération donne la probabilité d'un chemin ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Le produit des probabilités des branches.",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N23-D4",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Deux événements incompatibles de probabilités non nulles peuvent-ils être indépendants ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Non.",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N23-D5",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Deux essais indépendants ont chacun une probabilité de succès de <span class=\"arithmatex\">\\(0{,}3\\)<\/span>. Calculer la probabilité de deux succès.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{0{,}09}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N23-D6",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(P(A\\cap B)=0{,}08\\)<\/span>, <span class=\"arithmatex\">\\(P(B)=0{,}4\\)<\/span>. Calculer <span class=\"arithmatex\">\\(P_B(A)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{0{,}2}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  }
 ]
}
</script>

<noscript>L'entraînement interactif nécessite JavaScript. Les énoncés et corrigés sont aussi disponibles <a href="../automatismes-N23-independance-arbres/">en lecture</a>.</noscript>
