# implementation — guide de réalisation de tllib

**Public :** développeurs et mainteneurs de tllib. Ce dossier explique les choix communs, les comportements à construire et les points de raccordement. Ce n'est ni une seconde bibliothèque, ni une nouvelle spécification scientifique, ni un manuel exhaustif de programmation. Lire les sections utiles au travail choisi, pas nécessairement tout le dossier.

## Autorités

- [Contrats normatifs](../README.md) : maths/, registry/, handoff/ ; snapshot consommé par tllib : `07439babd59c657354e3200ed24c55e2e3eeb72c`.
- [Études préparatoires](https://github.com/Tradition-Learning-Community/tllib-specs/tree/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design) : justifications, variantes, simulations et résultats historiques. Elles restent consultables sans être recopiées ici.
- [tllib](https://github.com/Tradition-Learning-Community/tllib) : code, ADR, API définitives, dépendances techniques, tests, documentation et livraison. Baseline examinée pendant la conception : `ee41bfcb73621f297c805ae0249d5fd5dc535204`.

Le contrat applicable prime sur les exemples. Une question scientifique non résolue reste explicite ; une décision d'implémentation appartient aux mainteneurs du produit.

## Trouver le nécessaire

| Besoin | Documents |
|---|---|
| Identités, objets, représentations, calculs et ressources | [MODEL](foundations/MODEL.md), [REPRESENTATIONS](foundations/REPRESENTATIONS.md), [NUMERICS](foundations/NUMERICS.md), [RESOURCES](foundations/RESOURCES.md) |
| Mécanismes communs | [ACTIVITIES](mechanisms/ACTIVITIES.md), [EXAMINATION](mechanisms/EXAMINATION.md), [HISTORY](mechanisms/HISTORY.md), [SEARCH](mechanisms/SEARCH.md) |
| Fonctionnement d'un système TL | [CONSTITUTION](system/CONSTITUTION.md), [TRANSMISSION](system/TRANSMISSION.md), [COLLECTIVES](system/COLLECTIVES.md), [TRADITION](system/TRADITION.md), [OPERATIONS](system/OPERATIONS.md) |
| Architecture et interfaces | [ENGINE](architecture/ENGINE.md), [CONTRACTS](interfaces/CONTRACTS.md), [API](interfaces/API.md) |
| Conformité et expérimentation | [CONFORMANCE](verification/CONFORMANCE.md), [EXPERIMENTATION](verification/EXPERIMENTATION.md) |
| Développement, livraison et usage | [PROGRAM](delivery/PROGRAM.md), [BUILD](delivery/BUILD.md), [USAGE](delivery/USAGE.md) |

Les 21 spécifications, 41 primitives communes, sept compositions, 13 zones/31 arcs, 13 frontières, huit composants, 22 responsabilités, 18 périmètres/25 arcs, sept cartes initiales et quatre incréments sont conservés. [ORGANISATION](ORGANISATION.md) fournit les repères détaillés ; ils ne prescrivent pas un module ou une classe par identifiant.

## Contribuer

Partir de [PROGRAM](delivery/PROGRAM.md), puis de la section et du contrat utiles. Le mainteneur/C05 fournit les obligations exactes et critères d'acceptation nécessaires, en réutilisant l'export du handoff. Les données détaillées sont des références de travail : [OBLIGATIONS.tsv](verification/OBLIGATIONS.tsv) (694 obligations, 178 lots), [EPREUVES.md](verification/EPREUVES.md) (236 cas, 35 familles) et [PREMIERES-OBLIGATIONS.json](verification/PREMIERES-OBLIGATIONS.json).

Une interface commune convenue permet de préparer un travail indépendant ; son intégration et sa conformité exigent le code et les preuves réels. Les orientations AI01–09 sont retenues pour la conception, leurs signatures et choix techniques définitifs restent à qualifier dans tllib. Un seul moteur scientifique natif, deux API C++/Python.

## Réception

- **R1 — reçue au niveau du guide :** 202 sources conservées, 7 vérifiées en détail, 195 conservées comme références (dont 128 précédemment partielles, examinées de façon ciblée). [Matrice de couverture](SOURCE-COVERAGE.tsv) : destinations, empreintes et limites. Ce n'est pas une certification exhaustive des études ; les détails nécessaires sont consultés à la préparation du travail concerné.
- **R2 — reçue au niveau du guide :** les 15 RV ont une disposition dans [CONFORMANCE](verification/CONFORMANCE.md). Les contradictions, restrictions et variantes non adoptées restent explicites. EXPANSION-014 nécessite une décision normative avant son calcul conforme ; COMMUNITY-006 conserve son refus d'exécution scientifique. Aucune révision normative n'est effectuée ici.
- **R3 — reçue au niveau fonctionnel :** les cinq responsabilités d'utilisation, six de constitution, MR01–07 et V01–07 sont raccordées aux comportements de [OPERATIONS](system/OPERATIONS.md), avec continuité des identités, activités autonomes sous conditions, contrôle des travaux et limites scientifiques. Les parcours sont des critères de réalisation, pas des tests exécutés.
- **R4 — reçue au niveau architectural :** [ENGINE](architecture/ENGINE.md), [CONTRACTS](interfaces/CONTRACTS.md) et [API](interfaces/API.md) conservent AI01–09, 13 zones/31 arcs, les 41 placements PC et les 13 frontières F. Graphe et responsabilités contrôlés contre les sources et le HEAD produit inchangé ; signatures, ownership final, build/export, raccord CPython/nanobind et preuves restent des travaux de tllib. Aucun nouvel opérateur, dépendance ou ABI imposé.
- **R5 — reçue pour la préparation des contributions :** les sept cartes et la méthode de préparation des suivantes sont raccordées dans [PROGRAM](delivery/PROGRAM.md) ; les 80 fichiers initiaux et 40 cas d'acceptance des huit obligations ont été contrôlés (lecture, pas exécution). Les prérequis de démarrage propres à chaque carte restent explicites ; aucune issue déclarée ready ni PR validée.
- **R6 — reçue au niveau global du guide :** les 21 spécifications et leurs renvois relatifs vers les fichiers existants, les 202 empreintes/destinations sources, les 694 lignes de rapprochement et leur affectation aux 178 lots, les 18 PD/25 arcs, les 236 cas AF/35 familles et les décisions de conformité au HEAD produit ont été rapprochés sans écart sur ces contrôles. R1–R5 et les réserves restent applicables ; pas de relecture exhaustive de chaque contrat ni preuve d'intégration. Les décisions produit et la qualification des travaux restent à réaliser dans tllib.
- **R7 — clôturée le 5 décembre 2026 :** le présent guide est adopté comme référence de réalisation de V1, dans le commit de clôture R7 qui prolonge la réception R1–R6 (`8717baf8bb0a097e62569e0d41cc44b0af4af4f1`). Les quinze réserves sont affectées par composant et périmètre dans [CONFORMANCE §4](verification/CONFORMANCE.md#4-réserves-scientifiques-et-contractuelles-r2). Les travaux de pré-implémentation sont clos ; la réalisation, les ADR définitifs, la qualification des contributions et les preuves relèvent désormais de tllib selon [PROGRAM §5](delivery/PROGRAM.md#5-passage-effectif-au-produit). Le snapshot normatif reste inchangé. Le dossier ne certifie aucune réalisation de V1, aucun résultat d'apprentissage ni aucun test produit.

Les décisions et contrôles des lots 1–5 et de la consolidation antérieure restent accessibles dans [l'historique de préparation](https://github.com/Tradition-Learning-Community/tllib-specs/blob/6b9d0a11f54a21be160f4bd8a05b33f9d795df5d/implementation/README.md). Ne pas recommencer les études ni dupliquer leur contenu pour fermer un compteur.
