# Maths Première spécialité

Site de ressources pour les élèves de Première spécialité mathématiques.

On y trouvera progressivement :

- les cours ;
- les TD ;
- les fiches méthodes ;
- les automatismes ;
- les corrigés publiés ;
- une progression visuelle des notions.


## Calendrier de l’accueil (15/12/2026)

Le bloc « En ce moment », la carte de préparation et les archives des évaluations
suivent la date de Paris dans le navigateur, à l’ouverture, au retour sur la page
et chaque minute si elle reste ouverte. Aucun ordinateur enseignant ni connexion
à PRONOTE n’est nécessaire pour ces changements de date.

`scripts/calendrier_public.py` prépare `docs/assets/calendrier.json` lors de la
publication habituelle des devoirs blancs. Seuls les états déjà publiés et les
annonces autorisées y figurent ; aucune échéance ne publie de PDF supplémentaire.
La version statique du site reste utilisable sans JavaScript.

### Cahier de textes — pilote groupe A

L’accueil propose un choix du groupe, mémorisé par le navigateur. Les informations
du groupe A viennent d’une lecture réelle du cahier de textes du 14 décembre,
consulté le 15 décembre 2026 ; celles du groupe B ne sont pas encore raccordées.
Le site montre la date de consultation, les ressources de la notion explicitement
codée dans le titre et les travaux collectifs dont l’échéance n’est pas passée.

Le JSON public `docs/assets/travail-classe.json` est préparé par
`../../pronote_notes/pilote_cahier_site.py` depuis les lectures privées du cahier.
Il ne contient ni descriptif complet du cours, ni commentaire privé, ni identité,
ni travail individuel. Un futur cours n’est jamais présenté comme réalisé.
Ce pilote fonctionne par lecture déclenchée depuis l’outil « Mise à jour PRONOTE »,
puis publication habituelle du site : ce n’est pas encore une récupération autonome.


### Accès aux fiches par classe (15/12/2026)

Les boutons de l’accueil ouvrent directement le PDF d’une seule séance pour chaque
classe. `fiches_seance.yaml` déclare les recueils élèves publiables. Le script
`scripts/publier_fiches_seance.py` extrait leurs pages et construit les liens datés ;
il est appelé par `scripts/lancer_publication.sh`. Les recueils A4, documents
professeurs et fichiers non déclarés ne sont pas publiés par ce circuit.

La mention « fiche prévue » distingue le planning d’une séance réellement relevée.
Pour les cinq classes (S06, S19, P14, 1S_A, 1S_B), PRONOTE prime : le PDF est recalé avant l’export,
et la fiche principale reste celle de la dernière séance réellement renseignée.
La date seule ne fait jamais avancer le cours. L’outil PRONOTE enchaîne lecture,
recalage, compilation et préparation du site ; la publication passe ensuite par
le circuit habituel. Dans « Cahier de textes à copier », le bouton « Adapter les fiches depuis PRONOTE » retrouve la classe et la date sélectionnées, ouvre la connexion au besoin, puis recale les fiches (anciens livrets compris). Enregistrez d’abord les retouches dans PRONOTE ; les retouches locales seules ne remplacent pas cette source.
