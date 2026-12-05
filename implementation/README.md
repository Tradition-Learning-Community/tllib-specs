# implementation — guide de réalisation de tllib

**Public :** développeurs et mainteneurs de tllib. Ce dossier explique les choix communs, les comportements à construire et les points de raccordement. Ce n'est ni une seconde bibliothèque, ni une nouvelle spécification scientifique, ni un manuel exhaustif de programmation. Lire les sections utiles au travail choisi, pas nécessairement tout le dossier.

<p align="center"><img src="../docs/assets/repository-flow.svg" alt="Articulation des sources scientifiques, du handoff normatif, des études préparatoires et du référentiel de réalisation vers tllib" width="100%" /></p>

Ce référentiel est la sortie opérationnelle de tllib-specs pour le développement du produit. Il complète les contrats normatifs sans les remplacer. La cible V1 est complète ; les versions v0.x livrent progressivement les capacités réalisées et vérifiées.

## Autorités

- [Contrats normatifs](../README.md) : maths/, registry/, handoff/ ; snapshot consommé par tllib : `07439babd59c657354e3200ed24c55e2e3eeb72c`.
- [Études préparatoires](https://github.com/Tradition-Learning-Community/tllib-specs/tree/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design) : justifications, variantes, simulations et résultats historiques. Elles restent consultables sans être recopiées ici.
- [tllib](https://github.com/Tradition-Learning-Community/tllib) : code, ADR, API définitives, dépendances techniques, tests, documentation et livraison. Baseline examinée pendant la conception : `ee41bfcb73621f297c805ae0249d5fd5dc535204`.

Le contrat applicable prime sur les exemples. Une question scientifique non résolue reste explicite ; une décision d'implémentation appartient aux mainteneurs du produit.

## Règles communes de réalisation

- Le mainteneur et le responsable de conformité scientifique préparent, pour chaque contribution, les obligations exactes du snapshot, leurs entrées, sorties, erreurs, cas d'acceptation et dépendances. Le contributeur utilise la carte ainsi préparée.
- Les noms d'opérations et de types proposés dans le guide décrivent les besoins ; ils ne constituent pas des signatures publiques disponibles. Les interfaces, la propriété des ressources et l'ABI sont à qualifier dans tllib selon CONTRACTS et API. Les fondations et décisions produit existantes restent applicables ; les ADR et le contrat produit doivent être harmonisés avant l'intégration des extensions concernées.
- Les primitives communes n'imposent ni classe ni wrapper dédié. Les exemples et choix de réalisation ne modifient pas la science ; les tests candidats et les résultats historiques ne constituent pas des preuves de conformité du produit. Les preuves doivent être établies dans tllib.

## Trouver le nécessaire

| Besoin | Documents |
|---|---|
| Identités, objets, représentations, calculs et ressources | [MODEL](foundations/MODEL.md), [REPRESENTATIONS](foundations/REPRESENTATIONS.md), [NUMERICS](foundations/NUMERICS.md), [RESOURCES](foundations/RESOURCES.md) |
| Mécanismes communs | [ACTIVITIES](mechanisms/ACTIVITIES.md), [EXAMINATION](mechanisms/EXAMINATION.md), [HISTORY](mechanisms/HISTORY.md), [SEARCH](mechanisms/SEARCH.md) |
| Fonctionnement d'un système TL | [CONSTITUTION](system/CONSTITUTION.md), [TRANSMISSION](system/TRANSMISSION.md), [COLLECTIVES](system/COLLECTIVES.md), [TRADITION](system/TRADITION.md), [OPERATIONS](system/OPERATIONS.md) |
| Architecture et interfaces | [ENGINE](architecture/ENGINE.md), [CONTRACTS](interfaces/CONTRACTS.md), [API](interfaces/API.md) |
| Conformité et expérimentation | [CONFORMANCE](verification/CONFORMANCE.md), [EXPERIMENTATION](verification/EXPERIMENTATION.md) |
| Développement, livraison et usage | [PROGRAM](delivery/PROGRAM.md), [BUILD](delivery/BUILD.md), [USAGE](delivery/USAGE.md) |

[ORGANISATION](ORGANISATION.md) définit les responsabilités des documents et les correspondances de réalisation. Ses [repères de lecture](ORGANISATION.md#repères-de-lecture) distinguent les six familles opérationnelles (PC, PD, C, F, RV, E) des références historiques et critères nommés. Les correspondances exactes restent accessibles. Ces identifiants servent à retrouver un besoin, une interface ou une épreuve ; ils n'imposent ni module ni classe.

## Contribuer

Partir de [PROGRAM](delivery/PROGRAM.md), puis de la section et du contrat utiles. Le mainteneur et le responsable de conformité scientifique (C05) fournissent les obligations exactes et critères d'acceptation nécessaires, en réutilisant l'export du handoff. Les données détaillées sont des références de travail : [OBLIGATIONS.tsv](verification/OBLIGATIONS.tsv) (694 obligations, 178 lots), [EPREUVES.md](verification/EPREUVES.md) (236 cas, 35 familles) et [PREMIERES-OBLIGATIONS.json](verification/PREMIERES-OBLIGATIONS.json).

Une interface commune convenue permet de préparer un travail indépendant ; son intégration et sa conformité exigent le code et les preuves réels. Les orientations architecturales sont adoptées ; les signatures et choix techniques définitifs sont à qualifier dans tllib. Un seul moteur scientifique natif, deux API C++/Python.

## Référence de réalisation V1

Adopté le 5 décembre 2026, ce guide clôt la préparation documentaire (réception R1–R7). La réalisation du produit suit [PROGRAM](delivery/PROGRAM.md#5-passage-effectif-au-produit) : harmonisation des documents directeurs, qualification des contributions, implémentation et preuves.

Les [réserves scientifiques](verification/CONFORMANCE.md#4-réserves-scientifiques-et-contractuelles) sont locales aux opérations concernées. EXPANSION-014 a été corrigé dans le handoff v1.0.1 ([PR #236](https://github.com/Tradition-Learning-Community/tllib-specs/pull/236), [issue #231 clôturée](https://github.com/Tradition-Learning-Community/tllib-specs/issues/231)) ; son utilisation conforme dans tllib exige l'adoption du nouveau snapshot et la migration du lock produit. COMMUNITY-006 conserve son refus d'exécution scientifique sans bloquer les autres travaux. Les copies et données du snapshot historique `07439babd59c657354e3200ed24c55e2e3eeb72c` restent inchangées.

<p align="center"><img src="../docs/assets/realization-roadmap.svg" alt="Livraisons progressives v0.x, contributions parallèles, cible V1 complète" width="100%" /></p>

La [matrice des sources](SOURCE-COVERAGE.tsv) conserve les 202 références et leurs empreintes ; 7 sources sont vérifiées en détail et 195 conservées comme références. Les contrôles de réception ne constituent ni une certification exhaustive des études et contrats ni une preuve de fonctionnement de tllib. Les 21 spécifications, 694 obligations, 178 lots de développement, 236 cas d'épreuve et 80 fichiers de données initiales restent accessibles.

La [version initiale du référentiel](https://github.com/Tradition-Learning-Community/tllib-specs/tree/57e062fe4b50ba4ab6ce9a4d09912942665da9ba/implementation) est conservée dans Git. Les [décisions et contrôles de réception R1–R7](https://github.com/Tradition-Learning-Community/tllib-specs/blob/57e062fe4b50ba4ab6ce9a4d09912942665da9ba/implementation/README.md#réception) et l'[historique détaillé de préparation](https://github.com/Tradition-Learning-Community/tllib-specs/blob/57e062fe4b50ba4ab6ce9a4d09912942665da9ba/implementation/ORGANISATION.md) sont conservés au commit d'intégration initial. Consulter ces archives pour retracer la conception, non pour recommencer les études.
