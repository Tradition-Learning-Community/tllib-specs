# Cycle de transmission — groupe 09

**Première passe critique — 4 décembre 2026.** [Méthode](../README.md), [design du parcours D0](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [domaine 34](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/34-transmission-lifecycle/README.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/transmission-lifecycle/catalog.json). Les objectifs des 109 contract.json et les huit documents mathématiques spécialisés ont été consultés, statuts contrôlés dans l'[index produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Pas de revue exhaustive des entrées/sorties, acceptances ou manifestes individuels, ni de relecture directe des manuscrits. Le produit main est au commit `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Aucun test exécuté, aucun changement normatif.

| Périmètre | IDs | S | C | E | Total |
|---|---|---:|---:|---:|---:|
| Fondations communes | 001–009 | 9 | 0 | 0 | 9 |
| Pipeline | 010–024 | 11 | 4 | 0 | 15 |
| [Initiation](INITIATION.md) | 025–036 | 8 | 4 | 0 | 12 |
| [Imprégnation](IMPREGNATION.md) | 037–052 | 11 | 5 | 0 | 16 |
| [Guidage](GUIDAGE.md) | 053–067 | 15 | 0 | 0 | 15 |
| [Incorporation](INCORPORATION.md) | 068–080 | 11 | 2 | 0 | 13 |
| [Intégration](INTEGRATION.md) | 081–089 | 9 | 0 | 0 | 9 |
| [Validation](VALIDATION.md) | 090–098 | 6 | 3 | 0 | 9 |
| [Autonomisation](AUTONOMISATION.md) | 099–109 | 9 | 2 | 0 | 11 |
| Total | | 89 | 20 | 0 | 109 |

[Pipeline et transmission secondaire](PIPELINE_ET_TRANSMISSION_SECONDAIRE.md). Cette dernière est une continuation après Autonomisation, avec raccord 17/29/35 déjà comptés. Aucun nouveau domaine ajouté.

## 1. Mécanismes communs à confronter lors de la seconde passe

| Mécanisme | Réemploi |
|---|---|
| Acteurs, rôles, relations et appartenance | Identité continue, candidat et admission, filiation et relais; groupes 01/03/04 |
| Propriétés, critères, conditions, fonctions et représentations | Tous objets; reconnaissance, seuils et fidélité; groupes 02/05/06/07/08 |
| Activités et interventions | Pratique, exposition, guidage, correction, épreuve, rite et transmission; un runtime commun |
| Observations, évaluations et preuves | Réception, résonance, acquis, cohérence, autonomie, reconnaissance; ER |
| Etats, histoires, temporalité et contexte | Fenêtres, récurrences, transitions, reprises et activités simultanées |
| Opérations générales | Normes, produits, exponentielles, agrégats, gradient, filtrage, solveurs; ne pas réimplémenter les frameworks |
| Ressources externes | Algorithmes, données, fonctions, environnement, métriques et modèles; préserver les rôles scientifiques |
| Continuité et Tradition | Acquis, contributions, relations, provenance, capture et reprise, sans copie par génération |

## 2. Orientations critiques

- Initiation : résoudre la motivation vectorielle et les domaines de confiance; distinguer l'inscription du Disciple et le graphe de transmetteurs reconnus.
- Imprégnation : récurrences exactes possibles dans un modèle exponentiel particulier, attraction vers le cadre à reformuler, sélectivité et sortie toutes bandes à clarifier.
- Guidage : fonctions et activités composées plutôt qu'un moteur d'optimisation universel; convexité et typage à vérifier, Mission ouverte et feedback.
- Incorporation : indice de distance au Maître n'est pas en soi autonomie, combinaison de contributions seulement si appropriée; conditions scientifiques de maîtrise à préciser.
- Intégration : signes des gradients et inverse-distance singulier; instruire correction avec objectif orienté et propriétés définies, pas de convertisseur X4→X5 arbitraire.
- Validation : la moyenne pondérée divisée de nouveau par n peut pénaliser artificiellement un jury plus grand; clarifier intention, garder la distinction M/L et conditions.
- Autonomisation : protocole de comparaison avec/sans intervention lorsque possible, préserver fidélité et preuves, ne pas prétendre disposer d'un contrefactuel universel.

Les solutions proposées sont conditionnelles, appuyées par des cas analytiques. Les bibliothèques et moyens classiques sont candidats à réemploi (algèbre, SciPy, AD, outils ML, graphes, collections); pas de nouveau choix de dépendance ou de documentation externe vérifiée ici. Les directives de conservation de symboles, gardes et descripteurs ne sont pas des objectifs produit indépendants. Examiner leur utilité et les révisions nécessaires, garder conformité au snapshot jusqu'à révision explicite. Les 89 S ne constituent pas des opérations scientifiques exécutées, mais ne justifient pas l'abandon des mécanismes utiles de transmission.

## 3. Appartenance candidate

| Composant | Contribution |
|---|---|
| 01 Core/API C++ | Conditions, compositions et effets scientifiques des phases et du relais, primitives communes; pas de classe par contrat |
| 02 Runtime & Providers | Activités/sollicitations, invocation, feedback, concurrence et effets, reprise; aucun ordonnanceur de phases obligatoire |
| 03 Python API & Bindings | Composer primitives, fonctions et outils classiques, interfaces de parcours/consultation, pas de science dupliquée |
| 04 Data & Interoperability | Références d'instances, états et ressources, observations, histoires, contextes et représentations compatibles |
| 05 Scientific Conformance | Oracles, gardes, propriétés scientifiques, parcours non linéaires, conditions et attribution des effets |
| 06 Performance & Optimization | Filtrage/récurrences, agrégats, accès aux états, éviter copies et calculs inutiles, mesurer coûts |
| 07 Build, CI & Distribution | Chaîne unique existante, intégrations optionnelles justifiées et testées |
| 08 DX & Documentation | Exemples de formation et relais, échecs et reprises, distinguer résultat ML et développement TL |

## 4. Progression

625/694 packages étudiés en première passe (516+109), reste 69 des domaines 03,04,05,06,33. Le nombre est une couverture documentaire, pas une exigence de conserver 694 contrats ni un taux d'implémentation. Prochains groupes : fondements transversaux (huit dimensions, invariants, dynamiques, théorèmes) puis Low Data, et les études de design non directement couvertes (Artefacts, Cadre pratique, Rites, maturation, parcours, composition/simulation et autres). Aucune modification du code, des maths, des handoffs, issues ou milestones.
