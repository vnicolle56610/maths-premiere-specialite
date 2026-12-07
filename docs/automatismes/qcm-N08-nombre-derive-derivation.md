---
title: "Automatismes Première spécialité – Nombre dérivé et dérivation : entraînement interactif corrigé"
description: "Entraînement en ligne aux automatismes de Première spécialité (nombre dérivé et dérivation) : chronomètre, score immédiat et correction détaillée, sans calculatrice."
---

# Entraînement interactif — Nombre dérivé et dérivation

Entraînement **sans calculatrice**. Rien n'est enregistré ni envoyé : tout se passe dans le navigateur.

[← Énoncés et corrigés à lire](automatismes-N08-nombre-derive-derivation.md)

<div class="auto-qcm" data-banque="banque-automatismes"></div>

<script type="application/json" id="banque-automatismes">
{
 "notion": "N08",
 "cle": "N08",
 "titre": "Nombre dérivé et dérivation",
 "niveau": "Première spécialité",
 "series": [
  {
   "lettre": "A",
   "theme": "Réactiver pentes et calculs",
   "duree": "6 min",
   "consigne": "Répondre rapidement. Écrire seulement les étapes utiles.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "B",
   "theme": "Nombre dérivé par calcul",
   "duree": "7 min",
   "consigne": "Utiliser le quotient <span class=\"arithmatex\">\\(\\dfrac{f(a+h)-f(a)}{h}\\)<\/span>, avec <span class=\"arithmatex\">\\(h\\neq0\\)<\/span>.",
   "qcm": false,
   "figure": ""
  },
  {
   "lettre": "C",
   "theme": "Tangente et approximation locale",
   "duree": "7 min",
   "consigne": "Passer de <span class=\"arithmatex\">\\(f(a)\\)<\/span> et <span class=\"arithmatex\">\\(f'(a)\\)<\/span> à une tangente ou à une approximation.",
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
   "id": "N08-A1",
   "serie": "A",
   "theme": "Réactiver pentes et calculs",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>. Taux de variation entre <span class=\"arithmatex\">\\(1\\)<\/span> et <span class=\"arithmatex\">\\(3\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\dfrac{f(3)-f(1)}{3-1}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{9-1}{2}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{4}\\)<\/span>.",
   "methode": "La pente entre deux points est une variation verticale divisée par une variation horizontale."
  },
  {
   "id": "N08-A2",
   "serie": "A",
   "theme": "Réactiver pentes et calculs",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(g(x)=2x+5\\)<\/span>. Taux de variation entre <span class=\"arithmatex\">\\(-2\\)<\/span> et <span class=\"arithmatex\">\\(4\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\dfrac{g(4)-g(-2)}{4-(-2)}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{13-1}{6}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{2}\\)<\/span>.",
   "methode": "La pente entre deux points est une variation verticale divisée par une variation horizontale."
  },
  {
   "id": "N08-A3",
   "serie": "A",
   "theme": "Réactiver pentes et calculs",
   "type": "flash",
   "enonce": "Droite de pente <span class=\"arithmatex\">\\(4\\)<\/span> passant par <span class=\"arithmatex\">\\(A(1;3)\\)<\/span> : donner une équation.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(y=4x+b\\)<\/span>. Or <span class=\"arithmatex\">\\(3=4\\times1+b\\)<\/span>, donc <span class=\"arithmatex\">\\(b=-1\\)<\/span>. <span class=\"arithmatex\">\\(\\boxed{y=4x-1}\\)<\/span>.",
   "methode": "La pente entre deux points est une variation verticale divisée par une variation horizontale."
  },
  {
   "id": "N08-A4",
   "serie": "A",
   "theme": "Réactiver pentes et calculs",
   "type": "flash",
   "enonce": "Développer puis réduire <span class=\"arithmatex\">\\((x+1)^2-x^2\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\((x+1)^2-x^2=\\)<\/span><wbr><span class=\"arithmatex\">\\(x^2+2x+1-x^2=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{2x+1}\\)<\/span>.",
   "methode": "La pente entre deux points est une variation verticale divisée par une variation horizontale."
  },
  {
   "id": "N08-A5",
   "serie": "A",
   "theme": "Réactiver pentes et calculs",
   "type": "flash",
   "enonce": "Résoudre <span class=\"arithmatex\">\\(3x-6=0\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(3x-6=0 \\iff\\)<\/span><wbr><span class=\"arithmatex\">\\( 3x=6 \\iff\\)<\/span><wbr><span class=\"arithmatex\">\\( \\boxed{x=2}\\)<\/span>.",
   "methode": "La pente entre deux points est une variation verticale divisée par une variation horizontale."
  },
  {
   "id": "N08-A6",
   "serie": "A",
   "theme": "Réactiver pentes et calculs",
   "type": "flash",
   "enonce": "Factoriser <span class=\"arithmatex\">\\(x^2-4\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(x^2-4=\\)<\/span><wbr><span class=\"arithmatex\">\\(x^2-2^2=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{(x-2)(x+2)}\\)<\/span>.",
   "methode": "La pente entre deux points est une variation verticale divisée par une variation horizontale."
  },
  {
   "id": "N08-B1",
   "serie": "B",
   "theme": "Nombre dérivé par calcul",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>. Simplifier <span class=\"arithmatex\">\\(\\dfrac{f(2+h)-f(2)}{h}\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\dfrac{(2+h)^2-4}{h}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{4+4h+h^2-4}{h}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{4+h}\\)<\/span>.",
   "methode": "Le quotient mesure une pente moyenne. Le nombre dérivé est la pente limite de la tangente."
  },
  {
   "id": "N08-B2",
   "serie": "B",
   "theme": "Nombre dérivé par calcul",
   "type": "flash",
   "enonce": "En déduire le nombre dérivé de <span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> <span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>. Simplifier <span class=\"arithmatex\">\\(\\dfrac{f(2+h)-f(2)}{h}\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "Quand <span class=\"arithmatex\">\\(h\\)<\/span> tend vers <span class=\"arithmatex\">\\(0\\)<\/span>, <span class=\"arithmatex\">\\(4+h\\)<\/span> tend vers <span class=\"arithmatex\">\\(\\boxed{4}\\)<\/span>.",
   "methode": "Le quotient mesure une pente moyenne. Le nombre dérivé est la pente limite de la tangente."
  },
  {
   "id": "N08-B3",
   "serie": "B",
   "theme": "Nombre dérivé par calcul",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(g(x)=x^2+3x\\)<\/span>. Simplifier <span class=\"arithmatex\">\\(\\dfrac{g(1+h)-g(1)}{h}\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(g(1+h)=\\)<\/span><wbr><span class=\"arithmatex\">\\(1+2h+h^2+3+3h=\\)<\/span><wbr><span class=\"arithmatex\">\\(4+5h+h^2\\)<\/span>, donc le quotient vaut <span class=\"arithmatex\">\\(\\boxed{5+h}\\)<\/span>.",
   "methode": "Le quotient mesure une pente moyenne. Le nombre dérivé est la pente limite de la tangente."
  },
  {
   "id": "N08-B4",
   "serie": "B",
   "theme": "Nombre dérivé par calcul",
   "type": "flash",
   "enonce": "En déduire le nombre dérivé de <span class=\"arithmatex\">\\(g\\)<\/span> en <span class=\"arithmatex\">\\(1\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> <span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>. Simplifier <span class=\"arithmatex\">\\(\\dfrac{f(2+h)-f(2)}{h}\\)<\/span>.",
    "<strong>Q2.<\/strong> En déduire le nombre dérivé de <span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>.",
    "<strong>Q3.<\/strong> <span class=\"arithmatex\">\\(g(x)=x^2+3x\\)<\/span>. Simplifier <span class=\"arithmatex\">\\(\\dfrac{g(1+h)-g(1)}{h}\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "Quand <span class=\"arithmatex\">\\(h\\)<\/span> tend vers <span class=\"arithmatex\">\\(0\\)<\/span>, <span class=\"arithmatex\">\\(5+h\\)<\/span> tend vers <span class=\"arithmatex\">\\(\\boxed{5}\\)<\/span>.",
   "methode": "Le quotient mesure une pente moyenne. Le nombre dérivé est la pente limite de la tangente."
  },
  {
   "id": "N08-B5",
   "serie": "B",
   "theme": "Nombre dérivé par calcul",
   "type": "flash",
   "enonce": "Pour <span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>, donner le coefficient directeur de la tangente en <span class=\"arithmatex\">\\(2\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "Le coefficient directeur de la tangente est le nombre dérivé : <span class=\"arithmatex\">\\(\\boxed{4}\\)<\/span>.",
   "methode": "Le quotient mesure une pente moyenne. Le nombre dérivé est la pente limite de la tangente."
  },
  {
   "id": "N08-B6",
   "serie": "B",
   "theme": "Nombre dérivé par calcul",
   "type": "flash",
   "enonce": "Pour <span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>, donner l'équation réduite de la tangente en <span class=\"arithmatex\">\\(2\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(y=f(2)+4(x-2)=4+4(x-2)\\)<\/span>, donc <span class=\"arithmatex\">\\(\\boxed{y=4x-4}\\)<\/span>.",
   "methode": "Le quotient mesure une pente moyenne. Le nombre dérivé est la pente limite de la tangente."
  },
  {
   "id": "N08-C1",
   "serie": "C",
   "theme": "Tangente et approximation locale",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>. Équation de la tangente en <span class=\"arithmatex\">\\(a=3\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(f(3)=9\\)<\/span> et <span class=\"arithmatex\">\\(f'(3)=6\\)<\/span>. <span class=\"arithmatex\">\\(y=9+6(x-3)\\)<\/span>, donc <span class=\"arithmatex\">\\(\\boxed{y=6x-9}\\)<\/span>.",
   "methode": "À proximité de <span class=\"arithmatex\">\\(a\\)<\/span>, la courbe est approchée par sa tangente : <span class=\"arithmatex\">\\(f(a+h)\\approx f(a)+h f'(a)\\)<\/span>."
  },
  {
   "id": "N08-C2",
   "serie": "C",
   "theme": "Tangente et approximation locale",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(f(x)=x^2-4x\\)<\/span>. Calculer <span class=\"arithmatex\">\\(f(2)\\)<\/span> et interpréter <span class=\"arithmatex\">\\(f'(2)=0\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(f(2)=4-8=-4\\)<\/span>. Comme <span class=\"arithmatex\">\\(f'(2)=0\\)<\/span>, la tangente est horizontale : <span class=\"arithmatex\">\\(\\boxed{y=-4}\\)<\/span>.",
   "methode": "À proximité de <span class=\"arithmatex\">\\(a\\)<\/span>, la courbe est approchée par sa tangente : <span class=\"arithmatex\">\\(f(a+h)\\approx f(a)+h f'(a)\\)<\/span>."
  },
  {
   "id": "N08-C3",
   "serie": "C",
   "theme": "Tangente et approximation locale",
   "type": "flash",
   "enonce": "Approximer <span class=\"arithmatex\">\\(2{,}1^2\\)<\/span> à l'aide de la tangente à <span class=\"arithmatex\">\\(x^2\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(2{,}1^2=\\)<\/span><wbr><span class=\"arithmatex\">\\(f(2+0{,}1)\\approx4+0{,}1\\times4=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{4{,}4}\\)<\/span>.",
   "methode": "À proximité de <span class=\"arithmatex\">\\(a\\)<\/span>, la courbe est approchée par sa tangente : <span class=\"arithmatex\">\\(f(a+h)\\approx f(a)+h f'(a)\\)<\/span>."
  },
  {
   "id": "N08-C4",
   "serie": "C",
   "theme": "Tangente et approximation locale",
   "type": "flash",
   "enonce": "On sait que <span class=\"arithmatex\">\\(f(1)=3\\)<\/span> et <span class=\"arithmatex\">\\(f'(1)=-2\\)<\/span>. Donner l'équation de la tangente en <span class=\"arithmatex\">\\(1\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> <span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>. Équation de la tangente en <span class=\"arithmatex\">\\(a=3\\)<\/span>.",
    "<strong>Q2.<\/strong> <span class=\"arithmatex\">\\(f(x)=x^2-4x\\)<\/span>. Calculer <span class=\"arithmatex\">\\(f(2)\\)<\/span> et interpréter <span class=\"arithmatex\">\\(f'(2)=0\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(y=3-2(x-1)\\)<\/span>, donc <span class=\"arithmatex\">\\(\\boxed{y=-2x+5}\\)<\/span>.",
   "methode": "À proximité de <span class=\"arithmatex\">\\(a\\)<\/span>, la courbe est approchée par sa tangente : <span class=\"arithmatex\">\\(f(a+h)\\approx f(a)+h f'(a)\\)<\/span>."
  },
  {
   "id": "N08-C5",
   "serie": "C",
   "theme": "Tangente et approximation locale",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(u(x)=\\dfrac{1}{x}\\)<\/span>. Simplifier <span class=\"arithmatex\">\\(\\dfrac{u(1+h)-u(1)}{h}\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\dfrac{\\frac1{1+h}-1}{h}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\dfrac{\\frac{-h}{1+h}}{h}=\\)<\/span><wbr><span class=\"arithmatex\">\\(\\boxed{-\\dfrac1{1+h}}\\)<\/span>.",
   "methode": "À proximité de <span class=\"arithmatex\">\\(a\\)<\/span>, la courbe est approchée par sa tangente : <span class=\"arithmatex\">\\(f(a+h)\\approx f(a)+h f'(a)\\)<\/span>."
  },
  {
   "id": "N08-C6",
   "serie": "C",
   "theme": "Tangente et approximation locale",
   "type": "flash",
   "enonce": "En déduire le nombre dérivé de <span class=\"arithmatex\">\\(u(x)=\\dfrac1x\\)<\/span> en <span class=\"arithmatex\">\\(1\\)<\/span>.",
   "contexte": [
    "<strong>Q1.<\/strong> <span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>. Équation de la tangente en <span class=\"arithmatex\">\\(a=3\\)<\/span>.",
    "<strong>Q2.<\/strong> <span class=\"arithmatex\">\\(f(x)=x^2-4x\\)<\/span>. Calculer <span class=\"arithmatex\">\\(f(2)\\)<\/span> et interpréter <span class=\"arithmatex\">\\(f'(2)=0\\)<\/span>.",
    "<strong>Q3.<\/strong> Approximer <span class=\"arithmatex\">\\(2{,}1^2\\)<\/span> à l'aide de la tangente à <span class=\"arithmatex\">\\(x^2\\)<\/span> en <span class=\"arithmatex\">\\(2\\)<\/span>.",
    "<strong>Q4.<\/strong> On sait que <span class=\"arithmatex\">\\(f(1)=3\\)<\/span> et <span class=\"arithmatex\">\\(f'(1)=-2\\)<\/span>. Donner l'équation de la tangente en <span class=\"arithmatex\">\\(1\\)<\/span>.",
    "<strong>Q5.<\/strong> <span class=\"arithmatex\">\\(u(x)=\\dfrac{1}{x}\\)<\/span>. Simplifier <span class=\"arithmatex\">\\(\\dfrac{u(1+h)-u(1)}{h}\\)<\/span>."
   ],
   "choix": [],
   "bonne": null,
   "corrige": "Quand <span class=\"arithmatex\">\\(h\\)<\/span> tend vers <span class=\"arithmatex\">\\(0\\)<\/span>, <span class=\"arithmatex\">\\(-\\dfrac1{1+h}\\)<\/span> tend vers <span class=\"arithmatex\">\\(\\boxed{-1}\\)<\/span>.",
   "methode": "À proximité de <span class=\"arithmatex\">\\(a\\)<\/span>, la courbe est approchée par sa tangente : <span class=\"arithmatex\">\\(f(a+h)\\approx f(a)+h f'(a)\\)<\/span>."
  },
  {
   "id": "N08-D1",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "La tangente en <span class=\"arithmatex\">\\(a\\)<\/span> a pour pente <span class=\"arithmatex\">\\(5\\)<\/span>. Donner <span class=\"arithmatex\">\\(f'(a)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{f'(a)=5}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N08-D2",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "<span class=\"arithmatex\">\\(f(1)=4\\)<\/span> et <span class=\"arithmatex\">\\(f'(1)=-3\\)<\/span>. Donner l'équation réduite de la tangente en <span class=\"arithmatex\">\\(1\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{y=-3x+7}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N08-D3",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Écrire le quotient dont la limite, lorsque <span class=\"arithmatex\">\\(h\\)<\/span> tend vers <span class=\"arithmatex\">\\(0\\)<\/span>, donne <span class=\"arithmatex\">\\(f'(a)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{\\dfrac{f(a+h)-f(a)}{h}\\quad(h\\ne0)}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N08-D4",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Compléter l'approximation affine : <span class=\"arithmatex\">\\(f(a+h)\\approx\\ldots\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{f(a)+h f'(a)}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N08-D5",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "La tangente en <span class=\"arithmatex\">\\(a\\)<\/span> est horizontale. Donner <span class=\"arithmatex\">\\(f'(a)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{f'(a)=0}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  },
  {
   "id": "N08-D6",
   "serie": "D",
   "theme": "Réponses courtes — type épreuve",
   "type": "flash",
   "enonce": "Pour <span class=\"arithmatex\">\\(f(x)=x^2\\)<\/span>, donner <span class=\"arithmatex\">\\(f'(3)\\)<\/span>.",
   "contexte": [],
   "choix": [],
   "bonne": null,
   "corrige": "<span class=\"arithmatex\">\\(\\boxed{f'(3)=6}\\)<\/span>",
   "methode": "Après la série : expliquer une réponse en une phrase, avec un vocabulaire précis."
  }
 ]
}
</script>

<noscript>L'entraînement interactif nécessite JavaScript. Les énoncés et corrigés sont aussi disponibles <a href="../automatismes-N08-nombre-derive-derivation/">en lecture</a>.</noscript>
