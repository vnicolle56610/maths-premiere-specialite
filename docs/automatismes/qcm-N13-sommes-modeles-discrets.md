---
title: "Automatismes Première spécialité – Sommes et modèles discrets : entraînement interactif corrigé"
description: "Entraînement en ligne aux automatismes de Première spécialité (sommes et modèles discrets) : chronomètre, score immédiat et correction détaillée, sans calculatrice."
---

# Entraînement interactif — Sommes et modèles discrets

Entraînement **sans calculatrice**. Rien n'est enregistré ni envoyé : tout se passe dans le navigateur.

[← Énoncés et corrigés à lire](automatismes-N13-sommes-modeles-discrets.md)

<div class="auto-qcm" data-banque="banque-automatismes"></div>

<script type="application/json" id="banque-automatismes">
{
 "notion": "N13",
 "cle": "N13",
 "titre": "Sommes et modèles discrets",
 "niveau": "Première spécialité",
 "series": [
  {
   "lettre": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "duree": "6 min",
   "consigne": "Notions des chapitres précédents. Écrire seulement le résultat demandé. Calculatrice interdite. Tableau de variations de <span class=\"arithmatex\">\\(f\\)<\/span> 3pt",
   "qcm": false,
   "figure": "<div class=\"auto-figure\"><table class=\"auto-tableau\"><tr><th><span class=\"arithmatex\">\\(x\\)<\/span><\/th><th><span class=\"arithmatex\">\\(0\\)<\/span><\/th><th><\/th><th><span class=\"arithmatex\">\\(2\\)<\/span><\/th><th><\/th><th><span class=\"arithmatex\">\\(6\\)<\/span><\/th><\/tr><tr><th><span class=\"arithmatex\">\\(f(x)\\)<\/span><\/th><td><span class=\"arithmatex\">\\(1\\)<\/span><\/td><td><span class=\"arithmatex\">\\(\\nearrow\\)<\/span><\/td><td><span class=\"arithmatex\">\\(5\\)<\/span><\/td><td><span class=\"arithmatex\">\\(\\searrow\\)<\/span><\/td><td><span class=\"arithmatex\">\\(-1\\)<\/span><\/td><\/tr><tr><th><\/th><\/tr><\/table><\/div>"
  },
  {
   "lettre": "B",
   "theme": "Sommes arithmétiques",
   "duree": "8 min",
   "consigne": "Utiliser la structure d'une somme de termes consécutifs.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "C",
   "theme": "Sommes géométriques et seuils",
   "duree": "8 min",
   "consigne": "Calculer une somme géométrique ou repérer un seuil simple.",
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
  }
 ],
 "questions": [
  {
   "id": "N13-A1",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\((u_n)\\)<\/span> est arithmétique de raison <span class=\"arithmatex\">\\(3\\)<\/span> et <span class=\"arithmatex\">\\(u_0=5\\)<\/span>. Calculer <span class=\"arithmatex\">\\(u_{10}\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{35}\\)<\/span> (N12 : suite arithmétique)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(u_{10}=u_0+10r\\)<\/span>. Q3 : minimum <span class=\"arithmatex\">\\(-1\\)<\/span> en <span class=\"arithmatex\">\\(6\\)<\/span>, maximum <span class=\"arithmatex\">\\(5\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>. Q6 : <span class=\"arithmatex\">\\(5=2\\times1+p\\)<\/span>."
  },
  {
   "id": "N13-A2",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(u_n=n^2-2n\\)<\/span>. Calculer <span class=\"arithmatex\">\\(u_4\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{8}\\)<\/span> (N11 : terme explicite)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(u_{10}=u_0+10r\\)<\/span>. Q3 : minimum <span class=\"arithmatex\">\\(-1\\)<\/span> en <span class=\"arithmatex\">\\(6\\)<\/span>, maximum <span class=\"arithmatex\">\\(5\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>. Q6 : <span class=\"arithmatex\">\\(5=2\\times1+p\\)<\/span>."
  },
  {
   "id": "N13-A3",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Tableau : donner le meilleur encadrement de <span class=\"arithmatex\">\\(f(x)\\)<\/span> pour <span class=\"arithmatex\">\\(x\\in[0\\,;6]\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{-1\\leq f(x)\\leq5}\\)<\/span> (N03 : encadrement)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(u_{10}=u_0+10r\\)<\/span>. Q3 : minimum <span class=\"arithmatex\">\\(-1\\)<\/span> en <span class=\"arithmatex\">\\(6\\)<\/span>, maximum <span class=\"arithmatex\">\\(5\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>. Q6 : <span class=\"arithmatex\">\\(5=2\\times1+p\\)<\/span>."
  },
  {
   "id": "N13-A4",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(A(1\\,;5)\\)<\/span> et <span class=\"arithmatex\">\\(B(4\\,;-1)\\)<\/span>. Donner le coefficient directeur de <span class=\"arithmatex\">\\((AB)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{-2}\\)<\/span> (N07 : coefficient directeur)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(u_{10}=u_0+10r\\)<\/span>. Q3 : minimum <span class=\"arithmatex\">\\(-1\\)<\/span> en <span class=\"arithmatex\">\\(6\\)<\/span>, maximum <span class=\"arithmatex\">\\(5\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>. Q6 : <span class=\"arithmatex\">\\(5=2\\times1+p\\)<\/span>."
  },
  {
   "id": "N13-A5",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Écrire <span class=\"arithmatex\">\\(\\sqrt{50}\\)<\/span> sous la forme <span class=\"arithmatex\">\\(a\\sqrt b\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{5\\sqrt2}\\)<\/span> (racines)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(u_{10}=u_0+10r\\)<\/span>. Q3 : minimum <span class=\"arithmatex\">\\(-1\\)<\/span> en <span class=\"arithmatex\">\\(6\\)<\/span>, maximum <span class=\"arithmatex\">\\(5\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>. Q6 : <span class=\"arithmatex\">\\(5=2\\times1+p\\)<\/span>."
  },
  {
   "id": "N13-A6",
   "serie": "A",
   "theme": "Réactivation — notions des chapitres précédents",
   "type": "flash",
   "enonce": "Donner l'équation réduite de la droite de coefficient directeur <span class=\"arithmatex\">\\(2\\)<\/span> passant par <span class=\"arithmatex\">\\(A(1\\,;5)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{y=2x+3}\\)<\/span> (droites)",
   "methode": "Q1 : <span class=\"arithmatex\">\\(u_{10}=u_0+10r\\)<\/span>. Q3 : minimum <span class=\"arithmatex\">\\(-1\\)<\/span> en <span class=\"arithmatex\">\\(6\\)<\/span>, maximum <span class=\"arithmatex\">\\(5\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>. Q6 : <span class=\"arithmatex\">\\(5=2\\times1+p\\)<\/span>."
  },
  {
   "id": "N13-B1",
   "serie": "B",
   "theme": "Sommes arithmétiques",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(1+2+\\cdots+20\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(1+2+\\cdots+20=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{20\\times21}{2}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{210}\\)<\/span>.",
   "methode": "Pour une somme arithmétique : <span class=\"arithmatex\">\\(\\displaystyle S=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{\\text{nombre de termes}\\times(\\text{premier}+\\text{dernier})}{2}\\)<\/span>."
  },
  {
   "id": "N13-B2",
   "serie": "B",
   "theme": "Sommes arithmétiques",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(5+6+\\cdots+15\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Il y a <span class=\"arithmatex\">\\(11\\)<\/span> termes. Somme <span class=\"arithmatex\">\\(=\\)<\/span><wbr><span class=\"arithmatex\">\\(11\\times\\dfrac{5+15}{2}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{110}\\)<\/span>.",
   "methode": "Pour une somme arithmétique : <span class=\"arithmatex\">\\(\\displaystyle S=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{\\text{nombre de termes}\\times(\\text{premier}+\\text{dernier})}{2}\\)<\/span>."
  },
  {
   "id": "N13-B3",
   "serie": "B",
   "theme": "Sommes arithmétiques",
   "type": "flash",
   "enonce": "Suite arithmétique <span class=\"arithmatex\">\\(u_0=3\\)<\/span>, <span class=\"arithmatex\">\\(r=2\\)<\/span>. Calculer <span class=\"arithmatex\">\\(u_0+u_1+\\cdots+u_5\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Les termes sont <span class=\"arithmatex\">\\(3;5;7;9;11;13\\)<\/span>. Somme <span class=\"arithmatex\">\\(=\\)<\/span><wbr><span class=\"arithmatex\">\\(6\\times\\dfrac{3+13}{2}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{48}\\)<\/span>.",
   "methode": "Pour une somme arithmétique : <span class=\"arithmatex\">\\(\\displaystyle S=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{\\text{nombre de termes}\\times(\\text{premier}+\\text{dernier})}{2}\\)<\/span>."
  },
  {
   "id": "N13-B4",
   "serie": "B",
   "theme": "Sommes arithmétiques",
   "type": "flash",
   "enonce": "Somme <span class=\"arithmatex\">\\(12+15+\\cdots+30\\)<\/span>. Donner le nombre de termes.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "De <span class=\"arithmatex\">\\(12\\)<\/span> à <span class=\"arithmatex\">\\(30\\)<\/span> avec pas <span class=\"arithmatex\">\\(3\\)<\/span> : <span class=\"arithmatex\">\\(12;15;18;21;24;27;30\\)<\/span>. Donc <span class=\"arithmatex\">\\(\\boxed{7}\\)<\/span> termes.",
   "methode": "Pour une somme arithmétique : <span class=\"arithmatex\">\\(\\displaystyle S=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{\\text{nombre de termes}\\times(\\text{premier}+\\text{dernier})}{2}\\)<\/span>."
  },
  {
   "id": "N13-B5",
   "serie": "B",
   "theme": "Sommes arithmétiques",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(12+15+\\cdots+30\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Somme <span class=\"arithmatex\">\\(=\\)<\/span><wbr><span class=\"arithmatex\">\\(7\\times\\dfrac{12+30}{2}=\\)<\/span><wbr><span class=\"arithmatex\">\\(7\\times21=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{147}\\)<\/span>.",
   "methode": "Pour une somme arithmétique : <span class=\"arithmatex\">\\(\\displaystyle S=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{\\text{nombre de termes}\\times(\\text{premier}+\\text{dernier})}{2}\\)<\/span>."
  },
  {
   "id": "N13-B6",
   "serie": "B",
   "theme": "Sommes arithmétiques",
   "type": "flash",
   "enonce": "Exprimer <span class=\"arithmatex\">\\(7+10+13+\\cdots+34\\)<\/span> comme somme arithmétique.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(7+10+13+\\cdots+34=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{\\sum_{k=0}^{9}(7+3k)}\\)<\/span>.",
   "methode": "Pour une somme arithmétique : <span class=\"arithmatex\">\\(\\displaystyle S=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{\\text{nombre de termes}\\times(\\text{premier}+\\text{dernier})}{2}\\)<\/span>."
  },
  {
   "id": "N13-C1",
   "serie": "C",
   "theme": "Sommes géométriques et seuils",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(1+2+4+8+16\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(1+2+4+8+16=\\boxed{31}\\)<\/span>.",
   "methode": "Un modèle discret s'interprète terme par terme : valeur à un rang, cumul, puis seuil."
  },
  {
   "id": "N13-C2",
   "serie": "C",
   "theme": "Sommes géométriques et seuils",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(3+6+12+24\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(3+6+12+24=\\boxed{45}\\)<\/span>.",
   "methode": "Un modèle discret s'interprète terme par terme : valeur à un rang, cumul, puis seuil."
  },
  {
   "id": "N13-C3",
   "serie": "C",
   "theme": "Sommes géométriques et seuils",
   "type": "flash",
   "enonce": "Suite géométrique <span class=\"arithmatex\">\\(u_0=5\\)<\/span>, <span class=\"arithmatex\">\\(q=2\\)<\/span>. Calculer <span class=\"arithmatex\">\\(u_0+u_1+u_2+u_3\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(u_0=5\\)<\/span>, <span class=\"arithmatex\">\\(u_1=10\\)<\/span>, <span class=\"arithmatex\">\\(u_2=20\\)<\/span>, <span class=\"arithmatex\">\\(u_3=40\\)<\/span>. Somme <span class=\"arithmatex\">\\(=\\boxed{75}\\)<\/span>.",
   "methode": "Un modèle discret s'interprète terme par terme : valeur à un rang, cumul, puis seuil."
  },
  {
   "id": "N13-C4",
   "serie": "C",
   "theme": "Sommes géométriques et seuils",
   "type": "flash",
   "enonce": "Une somme vaut <span class=\"arithmatex\">\\(S_n=1+2+\\cdots+2^n\\)<\/span>. Calculer <span class=\"arithmatex\">\\(S_4\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(S_4=\\)<\/span><wbr><span class=\"arithmatex\">\\(1+2+4+8+16=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{31}\\)<\/span>.",
   "methode": "Un modèle discret s'interprète terme par terme : valeur à un rang, cumul, puis seuil."
  },
  {
   "id": "N13-C5",
   "serie": "C",
   "theme": "Sommes géométriques et seuils",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(v_0=100\\)<\/span>, <span class=\"arithmatex\">\\(v_{n+1}=1{,}1v_n\\)<\/span>. À partir de quel rang dépasse-t-on <span class=\"arithmatex\">\\(120\\)<\/span> ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(v_1=110\\)<\/span>, <span class=\"arithmatex\">\\(v_2=121\\)<\/span>. Le seuil <span class=\"arithmatex\">\\(120\\)<\/span> est dépassé au rang <span class=\"arithmatex\">\\(\\boxed{2}\\)<\/span>.",
   "methode": "Un modèle discret s'interprète terme par terme : valeur à un rang, cumul, puis seuil."
  },
  {
   "id": "N13-C6",
   "serie": "C",
   "theme": "Sommes géométriques et seuils",
   "type": "flash",
   "enonce": "Épargne : <span class=\"arithmatex\">\\(50\\)<\/span> euros chaque mois pendant <span class=\"arithmatex\">\\(6\\)<\/span> mois. Somme versée ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(6\\times50=\\boxed{300}\\)<\/span> euros.",
   "methode": "Un modèle discret s'interprète terme par terme : valeur à un rang, cumul, puis seuil."
  },
  {
   "id": "N13-D1",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(1+2+\\cdots+10\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{55}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N13-D2",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Combien de termes compte la somme arithmétique <span class=\"arithmatex\">\\(4+7+\\cdots+22\\)<\/span> ?",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{7}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N13-D3",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(2+4+8+16\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{30}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N13-D4",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Calculer <span class=\"arithmatex\">\\(\\displaystyle\\sum_{k=0}^{3}(2k+1)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{16}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N13-D5",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(f'(x)=-3x+6\\)<\/span>. Donner l'intervalle où <span class=\"arithmatex\">\\(f\\)<\/span> est croissante.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{]-\\infty;2]}\\)<\/span> (retour N10)",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N13-D6",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(g(x)=(2x+1)(x-3)\\)<\/span>. Donner <span class=\"arithmatex\">\\(g'(x)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{g'(x)=4x-5}\\)<\/span> (retour N09)",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  }
 ]
}
</script>

<noscript>L'entraînement interactif nécessite JavaScript. Les énoncés et corrigés sont aussi disponibles <a href="../automatismes-N13-sommes-modeles-discrets/">en lecture</a>.</noscript>
