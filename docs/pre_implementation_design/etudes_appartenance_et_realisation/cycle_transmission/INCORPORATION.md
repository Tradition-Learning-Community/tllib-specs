# Incorporation — appartenance et réalisation

**Groupe 09, première passe critique — 4 décembre 2026.** [Parcours D0](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), design au commit `c9690bcab14bf5baed6f01086c0aaa1c4459ce24`; [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/34-transmission-lifecycle/incorporation-phase.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/transmission-lifecycle/catalog.json), contrats TLC-FC-34-TRANSMISSION-LIFECYCLE-068–080 (objectifs lus, statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json)). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Manuscrits non relus directement ici; références aux chapitres 14–22 issues du design. Les pistes de réalisation et contre-exemples ne modifient pas les directives en vigueur et ne sont pas des tests exécutés.

## Fonctionnement et réalisations

Le Disciple exerce progressivement ses Pratiques, sous influence décroissante du Maître, développe des acquis, incorpore Principes et Vertus et réfléchit sur ses activités. Réutiliser Pratique, Compétence, Capacité, Vertu, Principe, ER et Réflexivité. Le retrait du Maître ne signifie pas absence de relation. La pratique sous influence et autonome sont deux contributions à l'objet Pratique; ne pas additionner la phase Guidage et l'objet Pratique.

| Besoin | Réalisation candidate |
|---|---|
| Combinaison de contributions | Pour grandeurs compatibles, combinaison affine; pour procédures ou activités, composition/choix de contributions explicitement justifié. |
| Retrait | Observation de dépendance et intervention, coefficient si défini; pas de calendrier imposé. |
| Autonomie | Distances et ratios sur représentations définies, initiatives et Pratiques originales documentées. |
| Incorporation | Propriétés de mobilisation de Principes/Vertus, observations et opérateurs de transformation pertinents, dynamiques finies lorsque définies. |
| Pratiques | Quatre formes technique, contextuelle, résolution de problèmes et réflexive; réutiliser Pratiques et fonctions plutôt que quatre algorithmes. |
| Fluidité et métacompétence | Fonctions d'observation, appréciation et preuves, cycles ER, pas de score inventé. |
| Passage | Conditions de compétence, autonomie et incorporation, examen contextualisé, pas d'epoch. |

068 : lambda n'est pas learning rate. Un mélange numérique de deux résultats ne produit pas une Pratique scientifique sans modèle défini; étudier une alternance d'activités ou des contributions à un objectif lorsque le besoin le justifie, sans prétendre calculer la somme source. Le nombre de formes est quatre dans les équations, trois dans le texte; ne pas supprimer arbitrairement une forme.

070 : à autres facteurs unitaires et compétence Maître=1, Disciple=1 donne autonomie 0, Disciple=0 et Disciple=2 donnent tous deux 1. L'écart ne mesure donc pas à lui seul une autonomie souhaitable, ni compétence. Une évaluation de capacité à poursuivre une tâche sous conditions de retrait explicites, observations indépendantes et propriétés de fidélité peut être plus utile; ne pas inventer score ou seuil. Comparer avec le contrefactuel de l'Autonomisation. Le max_i C_i peut satisfaire un seuil avec une seule compétence; si le besoin est une maîtrise sur plusieurs propriétés, examiner une conjonction contextualisée ou une agrégation justifiée, proposer révision de la directive plutôt que remplacer max par min arbitrairement. Pour 073, un modèle fini de Vertus et Compétences doit justifier unités et produit avec gradient; les outils classiques d'optimisation ou solveurs sont réutilisables, mais une perte ne constitue pas une Vertu. Un signe de correction doit être relié à un objectif orienté, comme dans [Réflexivité](../dimensions_complementaires/REFLEXIVITE.md). La Pratique classique peut continuer sans attendre une mesure complète d'Incorporation.

## Couverture contractuelle

068 C (combinaison); 069 S (lambda terminal); 070 C (autonomie); 071–080 S (gardes, surveillance, dynamique Vertus et couplages, état X4, quatre Pratiques, fluidité/métacompétence, maïeutique et seuils). 11 S/2 C. Mutualiser calculs de combinaison, normes, ratios, conditions, activités et ER, étudier un fonctionnement réellement utile au-delà de la représentation. Tests futurs : lambda 0/1 dans cas compatible, Pratiques non additionnables, dénominateur nul, autonomie paradoxale, retour au Guidage, un seul C_i élevé, répétition sans acquis, outil ML changé sans changement d'identité.
## Appartenance candidate et dépendances

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Propriétés scientifiques d'incorporation et conditions, composition des contributions et acquis. |
| 02 Runtime & Providers | Activités de pratique, surveillance et correction, effets et observation. |
| 03 Python API & Bindings | Configurer/mobiliser algorithmes et Pratiques classiques, composition et consultation. |
| 04 Data & Interoperability | Représentations de Pratiques, ressources, états et observations, références. |
| 05 Scientific Conformance | Oracles 068/070, contre-exemples et preuves d'incorporation distinctes de ML. |
| 06 Performance & Optimization | Réutiliser calculs, réduire copies et interventions inutiles, mesurer coûts. |
| 07 Build, CI & Distribution | Chaîne existante, frameworks externes non imposés. |
| 08 DX & Documentation | Exemples de Pratique autonome avec retour possible au Guidage. |

La répartition reste une hypothèse à confronter aux mécanismes communs et au code. Pas de classe C++/Python imposée par phase, pas de deuxième moteur scientifique, pas de dépendance arrêtée.
