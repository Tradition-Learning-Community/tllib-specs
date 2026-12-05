# Autonomisation — appartenance et réalisation

**Groupe 09, première passe critique — 4 décembre 2026.** [Parcours D0](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), design au commit `c9690bcab14bf5baed6f01086c0aaa1c4459ce24`; [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/34-transmission-lifecycle/empowerment-phase.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/transmission-lifecycle/catalog.json), contrats TLC-FC-34-TRANSMISSION-LIFECYCLE-099–109 (objectifs lus, statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json)). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Manuscrits non relus directement ici; références aux chapitres 14–22 issues du design. Les pistes de réalisation et contre-exemples ne modifient pas les directives en vigueur et ne sont pas des tests exécutés.

## Fonctionnement et réalisations

Retrait de la dépendance verticale, intériorisation des critères, autonomie technique/décisionnelle/stratégique/existentielle, créativité fidèle, préparation à transmettre. Les niveaux ne sont pas une quatrième entité ni des phases d'entraînement synchronisées. Un Disciple autonome peut continuer sans devenir Maître; il peut aussi recevoir un nouveau Guidage. Réutiliser Pratique, Capacités/Compétences, Finalité, Identité, ER, Tradition et Fidélité.

| Besoin | Réalisation candidate |
|---|---|
| Dépendance | Comparaison d'états compatibles sous protocole avec/sans intervention défini; références de contexte et ressources. |
| Autonomie | Observations de poursuite, initiatives, décisions, propriétés et critères; conditions par niveau uniquement si définies. |
| Créativité | Opération candidate, état produit et variation distingués, vérification de propriétés du noyau. |
| Analogie/recombinaison | Fonctions, composition de contenus ou ressources existantes, conditions de compatibilité; pas de dérivée symbolique universelle. |
| Préparation | Propriétés de transmission et décision habilitée; raccord 29/35 et rite, pas de promotion automatique. |
| Bifurcation | Modèle de potentiel fini si pertinent pour simulation; observer trajectoires et conditions séparément. |

099 requiert X_without, un contrefactuel. Dans un cas expérimental concret, deux continuations à partir d'un point cohérent, avec même état initial, données et budget, peuvent comparer une intervention définie et son absence. Maîtriser l'aléa et les effets partagés, expliciter l'estimand et les conditions, conserver références plutôt que copier systématiquement les ressources. Cela produit un comparateur expérimental particulier, pas le contrefactuel scientifique universel de la source; ne pas traiter une désactivation arbitraire de callback comme preuve. Un protocole d'épreuve autonome avec propriétés peut suffire à des examens locaux. Norme observée nulle: ratio non défini.

103 : le facteur (1-distance de projection) peut être négatif. Exemple distance 2, variation relative 0,5 donne I_crea=-0,5. Distinguer ampleur de variation et préservation du noyau; une innovation de grande amplitude qui conserve la propriété n'est pas forcément scientifiquement meilleure. Réutiliser le prédicat d'innovation fidèle 35-015 et les examens d'ER, préserver conditions et reconnaissance. Si K retourne l'état, delta=K(X,C)-X dans espace affine compatible; ne pas confondre les deux. Pour analogie sur objets symboliques, une transformation de structure et un test de propriété peuvent être plus utiles qu'une dérivée de Principe par rapport à l'état. La bifurcation en fourche/ Landau n'est pas une preuve de promotion irréversible; ne pas imposer un solveur de bifurcation à chaque Disciple.

## Couverture contractuelle

099 C (Delta_M), 100–102 S (contrefactuel, niveaux, état/innovation), 103 C (I_crea), 104–109 S (plage, projection et dépendance 04 non résolue, analogie/recombinaison, troisième seuil, handoff 29, bifurcation). 9 S/2 C. Réutiliser normes, propriétés, activités, preuves et modèles externes. Proposer révision des directives dont les opérandes ne sont pas définis ou le comportement ne sert pas l'objectif. Tests : comparateur indisponible, norme nulle, autonomie avec fidélité perdue, innovation fidèle non reconnue, relation Maître conservée, candidat relais non autorisé, continuation indépendante.
## Appartenance candidate et dépendances

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Conditions et propriétés d'autonomie, créativité et préparation à transmettre; réutiliser 35/29. |
| 02 Runtime & Providers | Activités et protocoles d'épreuve, interventions, reconnaissance et effets. |
| 03 Python API & Bindings | Composer fonctions et ressources classiques, scénarios de comparaison, consultation. |
| 04 Data & Interoperability | Etats de référence et comparateurs, ressources, contenus et preuves. |
| 05 Scientific Conformance | Oracles de ratios, fidélité, conditions cumulatives et limites expérimentales. |
| 06 Performance & Optimization | Réutilisation d'états, éviter copies et simulations obligatoires, coût mesuré. |
| 07 Build, CI & Distribution | Chaîne commune, frameworks externes/optionnels. |
| 08 DX & Documentation | Exemples d'autonomie sans rupture ni promotion automatique. |

La répartition reste une hypothèse à confronter aux mécanismes communs et au code. Pas de classe C++/Python imposée par phase, pas de deuxième moteur scientifique, pas de dépendance arrêtée.
