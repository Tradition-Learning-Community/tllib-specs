# Organisation du référentiel de réalisation

## 1. Choix d'organisation

Les cinq plans distingués dans [Méthode et orientations](../docs/pre_implementation_design/consolidation_architecturale/METHODE_ET_ORIENTATIONS.md) restent distincts : science, système vivant, consommation du produit, architecture interne et contributions. Les analyses fonctionnelles organisent les besoins, les primitives les moyens communs, les compositions le fonctionnement, les zones les dépendances du code et les responsabilités techniques les contributions. Aucun de ces ensembles ne prescrit un découpage mécanique en dossiers. Les identifiants de correspondance sont expliqués dans les repères de lecture.

Les 21 spécifications définissent les responsabilités documentaires. Elles ne prescrivent pas l'arborescence du code. Maintenir une seule définition principale pour chaque besoin commun ; si le découpage documentaire évolue, actualiser la matrice de couverture.

| Spécification | Responsabilité | Repères |
|---|---|---|
| `foundations/MODEL.md` | Instances vivantes, identités, associations, révisions, trois entités, huit objets et leur représentation sans fusion. Cohortes et autres structures composites comme vues/références, non comme nouvelles entités. | PC01–05, PC07, PC21, PC30 ; RT01/02/06 ; PD02/05 |
| `foundations/REPRESENTATIONS.md` | Valeurs, espaces, domaines, expressions, propriétés, signatures, résultats et erreurs ; représentations structurelles et preuves conservées, sans oracle fictif. Encodage structurel dans sa portée. | PC05–12, PC29, PC40 ; RT02/07/15 ; PD05/06/07 |
| `foundations/NUMERICS.md` | Calculs réutilisables : algèbre, agrégats, distances, statistiques, graphes, spectres, dérivées, intégration ; conditions exactes et limites des approximations. | PC13–20, PC22 ; RT03–05 ; PD06/09/10 |
| `foundations/RESOURCES.md` | Ressources, accès, capacités opératoires, représentations numériques, propriétaires, alias, vues, échanges et invocations. Le sens scientifique de Capacité reste dans MODEL/TRANSMISSION. | PC08/11/23–27 ; RT10/14 ; PD03 |
| `mechanisms/ACTIVITIES.md` | Occurrence, sollicitation, composition, observations attribuées, décisions et effets internes/externes ; coordination locale, isolation, réconciliation. Règles d'examen renvoyées à EXAMINATION. | PC28/30/31/33–35/37/38 ; RT06/08/11–13 ; PD04 |
| `mechanisms/EXAMINATION.md` | Conditions, propriétés, témoins, évaluations, règles d'autorité, qualifications, diagnostic, intervention et réexamen. Robustesse/équité/fidélité dans leurs portées distinctes. | PC09/10/13–18/29/30/32/34/36/38 ; RT03/06–09 ; PD07/10 |
| `mechanisms/HISTORY.md` | Histoires et temporalité, opérateurs mnésiques définis, contexte et dynamiques ; accès proportionné, influence et réemploi de résultats valides. Persistance et Tradition traitées séparément. | PC07/19–22/30/38 ; RT05/06 ; PD10 |
| `mechanisms/SEARCH.md` | Recherche et optimisation contraintes, sélection, reconstruction, générativité, bruit, redondance, réemploi des mécanismes d'apprentissage et frugalité selon modèle fourni. | PC13–16/19/20/23/29/36–38 ; RT03/05/09/10/20 ; PD12 |
| `system/CONSTITUTION.md` | Mission, Problème, portée, inventaire, rôles initiaux, associations de Capacités, conditions et mise à disposition ; modes de fondation/réemploi/continuation, complément de situation. | MR01 ; PD02/03/07 ; V01 |
| `system/TRANSMISSION.md` | Relations, travail, Message/Discours, Pratique, Expérience vécue, guidage, phases, rites, maturation, transformations et qualification ; préserver conditions de chaque relation. | MR02/03 ; PD04/07/08 ; V02/03/05 |
| `system/COLLECTIVES.md` | Communauté, Cohortes, générations, lignées, branches, cascades, expansion et Maîtres-relais ; contributions, admissions, coexistence et graphes dérivés. | MR02/04 ; PD09 ; V04/06 |
| `system/TRADITION.md` | Acquis, développement, transformations, fidélité, institutionnalisation, corpus/artefacts, dérive et réforme, héritage ; capture, restitution, réemploi et continuation distincts. | MR04/05 ; PD10/11 ; V06/07 |
| `system/OPERATIONS.md` | Parcours développeur, consultation, complément, exécution, autonomie conditionnée et continuité ; intégration MR01–07, simulation et interactions. Renvois aux mécanismes, pas duplication. | MR01–07 ; PD02–04/08–12 ; V01–07 |
| `architecture/ENGINE.md` | Moteur C++20 unique, cible compilée, 13 zones et graphe de dépendances, ownership, compilation et exécution ; architecture cible avec choix AI à qualifier. | AI01–09 ; PD01/02/03/04/14 |
| `interfaces/CONTRACTS.md` | Frontières F01–13, garanties, signature, données, erreurs, contexte, effets et dépendances. Réemploi du runtime et des ports ; contrat technique commun aux contributions. | F01–13 ; RT01–22 ; PD01–18 |
| `interfaces/API.md` | Surfaces C++ et Python, même autorité native ; façade de système, types publics, erreurs, lifetime, callbacks, nanobind et bridge, accès explicite aux ressources. | F04/F05/F09/F10 ; RT17 ; PD14 |
| `verification/CONFORMANCE.md` | Traçabilité des obligations, modes et acceptances exactes ; épreuves E01–35, parcours V01–07, gates G6, dossiers RV et migration normative. Aucune exécution déduite d'un descripteur. | RT18/19 ; PD13/15 ; 694 obligations |
| `verification/EXPERIMENTATION.md` | Performance, oracles et essais de réemploi, six familles, baselines sans TL, protocoles comparatifs, budgets CPU/GPU/temps/mémoire et limites de reproduction. | RT20 ; PD12/16 ; P01–09 |
| `delivery/BUILD.md` | Build C++20, CMake, CI, dépendances, installation native et wheel, plateformes, sécurité, distribution et release ; compatibilité du snapshot et artefacts. | RT21 ; PD01/17 ; G6-1/2/7 |
| `delivery/PROGRAM.md` | 18 PD, prérequis, responsabilités C01–08/RT01–22, 178 lots et migration, incréments et réception, organisation des issues sans duplications. | PD01–18 ; RT01–22 ; T-A–G ; I1–4 |
| `delivery/USAGE.md` | Expérience développeur, exemples testables sur six familles et parcours, documentation des limites et accès par composant/issue. | RT22 ; PD18 ; V01–07 |

### Frontières et ordre logique

- MODEL, REPRESENTATIONS, NUMERICS et RESOURCES spécifient les supports ; les quatre mécanismes ACTIVITIES, EXAMINATION, HISTORY et SEARCH les composent. Le réemploi se décide au niveau du besoin réel, depuis les primitives jusqu'aux architectures hôte. On ne crée ni trainer, ni mémoire universelle, ni orchestrateur d'application.
- Les cinq spécifications system décrivent le fonctionnement TL à partir de ces moyens. Elles maintiennent les distinctions Maître/Disciple/Communauté, huit objets, relations, collectifs, phases et dimensions, héritage vivant, modes de continuation. Les cinq responsabilités développeur ne sont pas un ordre scientifique imposé. Constitution, exécutabilité, apprentissage constaté et développement de Tradition sont distincts.
- ENGINE fixe le placement et les dépendances selon AI01–09, pas un module par besoin. CONTRACTS fixe les frontières F01–13 ; API fixe l'exposition C++ et Python du moteur unique. Une dépendance d'appel, une référence de données et une dépendance d'includes ne sont pas équivalentes. Les graphes source sont à conserver jusqu'à décision explicite.
- CONFORMANCE et EXPERIMENTATION portent les preuves transversales, BUILD, PROGRAM et USAGE la livraison, la contribution et l'utilisation. Les tests propres à un mécanisme restent décrits avec lui ; la vérification transversale les rattache aux obligations et intégrations sans recopier les acceptances.

## Repères de lecture

Six familles servent au travail courant. Les identifiants sont des clés de correspondance, pas des modules ni des types logiciels.

| Repère | Signification | Référence |
|---|---|---|
| PC01–41 | Primitives communes : supports, calculs et services réutilisables | Tables ci-dessous, spécifications des fondations et mécanismes |
| F01–13 | Frontières techniques et garanties d'intégration | [CONTRACTS](interfaces/CONTRACTS.md) |
| C01–08 | Composants de contribution | Tables ci-dessous |
| PD01–18 | Périmètres de développement | [PROGRAM](delivery/PROGRAM.md) |
| RV01–15 | Réserves scientifiques et contractuelles | [CONFORMANCE](verification/CONFORMANCE.md) |
| E01–35 | Familles d'épreuves | [CONFORMANCE](verification/CONFORMANCE.md) |

### Correspondances historiques et critères nommés

Les autres repères restent utilisables pour retrouver une responsabilité, une décision, un parcours, une contribution ou une preuve précise. Employer de préférence leur intitulé dans le texte fonctionnel ; conserver les codes dans les tables et les renvois où ils identifient exactement une exigence.

| Repère | Signification | Référence |
|---|---|---|
| MR01–07 | Compositions de fonctionnement | [OPERATIONS](system/OPERATIONS.md) |
| AI01–09 | Orientations architecturales | [ENGINE](architecture/ENGINE.md) |
| RT01–22 | Responsabilités techniques | Tables ci-dessous |
| T-A à T-G / I1–I4 | Contributions initiales / incréments de livraison | [PROGRAM](delivery/PROGRAM.md) |
| AF11–AF16 | Cas détaillés issus des analyses fonctionnelles | [EPREUVES](verification/EPREUVES.md) |
| V01–07 | Parcours intégrés à vérifier | [OPERATIONS](system/OPERATIONS.md) |
| G6-1 à G6-7 | Conditions de réception intégrée et de livraison | [CONFORMANCE](verification/CONFORMANCE.md) |
| P01–09 / SIM-001 à SIM-006 et constats SIMn-Fxx | Essais techniques indépendants / simulations documentaires et constats associés | [EXPERIMENTATION](verification/EXPERIMENTATION.md) |

Dans les intitulés des primitives, S désigne une structure ou représentation, O une opération, R une responsabilité ou un service fonctionnel et C un contrat de frontière. Dans les modes de réalisation, R signifie réutiliser, AD adapter, C composer, M mutualiser, ENC encapsuler, P programmer, REP représenter et Apx approximer sous conditions. Ces codes distincts ne constituent pas des catégories scientifiques.

## 2. Sources et couverture

Base de lecture : `f6a61247f18faafe2989f325b5c0ac1b42927754` (arbre `0259b8a6a5982bd0695ebc8af0e1f0e50b1f7fc3`). Les 202 fichiers inventoriés sont présents dans la matrice [SOURCE-COVERAGE.tsv](SOURCE-COVERAGE.tsv), chaque fichier une fois avec son blob Git. L'orientation repose sur les index et les documents consolidés, notamment les douze synthèses de première passe, les six analyses AF, PC, réemploi, MR, RT/F, architecture et programme ; les affectations de fichiers individuels non relus intégralement sont des destinations initiales issues des index et sujets, pas des extractions effectuées.

| Ensemble source | Fichiers | Rôle |
|---|---:|---|
| README du corpus | 1 | Navigation et périmètre |
| fondements | 3 | Distinctions de travail et invariants |
| conception | 48 | Comportements, propositions, parcours et six simulations |
| etudes_appartenance_et_realisation | 68 | Besoins, déclinaisons, candidats de réemploi et limites |
| consolidation_architecturale | 53 | Mutualisations, décisions, matrices, preuves techniques et programme |
| benchmarks | 29 | Baselines sans TL, scripts, résultats et provenance |
| Total | 202 | Aucun déplacement ni suppression |

Modes de traitement : `extract` (extraire le résultat et ses conditions), `synthesis` (raccorder la synthèse aux résultats détaillés), `navigation` (index, sans copie), `scenario` (simulations documentaires, exigences et contre-épreuves), `evidence` (preuve dans sa portée, conserver artefacts à la source), `structured_reference` (tables/graphes exploitables à réutiliser, pas de ressaisie). Les statuts historiques `pending` et `partial` désignaient une source à traiter ou partiellement exploitée. La matrice reçue distingue `verified` (examen détaillé) et `retained_reference` (conservation avec destination explicite). La destination d'un fichier peut être multiple ; inversement chaque spécification assemble plusieurs études. Le champ `basis` indique le niveau de qualification de l'affectation, pas la preuve que le contenu a été lu intégralement. Les 202 blobs comprennent les artefacts et données, pas seulement des Markdown. Les sources intégrales restent dans docs.

Lorsqu'une contribution requiert un détail d'étude, consulter la source affectée et la section correspondante. Une référence avec destination explicite suffit si les orientations utiles sont déjà résumées et que les détails relèvent du contrat ou du travail concerné. Une ligne ne passe à `verified` qu'après examen de tous ses apports : décision retenue, mutualisation justifiée, question ouverte/RV explicite ou preuve/alternative conservée à la source. Une décision non adoptée ne devient pas automatiquement applicable. Si un apport transversal est découvert, compléter les destinations plutôt que limiter l'extraction à la première affectation. Le contrôle final du guide exige une disposition et une destination justifiées pour chaque source ; il ne requiert pas une réécriture ni une certification scientifique exhaustive de chaque étude.

### Registres de réalisation déjà disponibles (ne pas les ressaisir)

Les artefacts source ci-dessous sont épinglés par le commit et les blobs de la matrice. Réutiliser leurs données et qualifier les détails nécessaires à la contribution :

- [Catalogue des primitives](../docs/pre_implementation_design/consolidation_architecturale/02_primitives_communes/CATALOGUE_PRIMITIVES_COMMUNES.md), [épreuves](../docs/pre_implementation_design/consolidation_architecturale/02_primitives_communes/TRACABILITE_ET_EPREUVES.md) : 41 PC, 35 familles E, 236 cas sources.
- [Arbitrages des réserves](../docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/ARBITRAGES_CONTRACTUELS.md) et [compositions de fonctionnement](../docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/COMPOSITIONS_ET_DECISIONS.md) : 15 réserves et 7 compositions.
- [Responsabilités](../docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/RESPONSABILITES_ET_TRAVAUX.md), [frontières](../docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/FRONTIERES_INTERFACES_ET_TESTS.md) : huit composants, 22 responsabilités techniques et 13 frontières.
- [Graphe de zones](../docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/DEPENDANCES.json), [parcours](../docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/PARCOURS_ET_VALIDATION.md) : 13 zones candidates, 7 parcours et 7 conditions de réception.
- [Programme JSON](../docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/PROGRAMME.json), [rapprochement TSV](../docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/RAPPROCHEMENT_CONTRATS.tsv), [lots TSV](../docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/MIGRATION_LOTS.tsv) : 18 PD, 25 arcs, 694 obligations, 178 lots. Les populations (432 structurelles, 237 conditionnelles, 25 exécutables) ne sont pas des nombres de fonctions publiques. Aucune présomption d'exécution ou de disponibilité à partir de ces tables.


## Correspondances de réalisation

### Repères d'origine par spécification

Correspondances entre les spécifications, les responsabilités, les compositions et les critères de réception.

| Spécification | Repères d'origine |
|---|---|
| [foundations/MODEL.md](foundations/MODEL.md) | RT01, RT02, RT06 ; PD02/05 ; F01/F08 |
| [foundations/REPRESENTATIONS.md](foundations/REPRESENTATIONS.md) | RT02/07/15, PD05/06/07, F02/F03/F08/F10 |
| [foundations/NUMERICS.md](foundations/NUMERICS.md) | RT03–05, PD06/09/10 ; F02/F03 |
| [foundations/RESOURCES.md](foundations/RESOURCES.md) | RT10/14, PD03, F02/F04/F07 |
| [mechanisms/ACTIVITIES.md](mechanisms/ACTIVITIES.md) | RT06/08/11–13, PD04 ; F05–07/F08/F09 |
| [mechanisms/EXAMINATION.md](mechanisms/EXAMINATION.md) | RT03/06–09, PD07/10 ; F03/F06/F08 |
| [mechanisms/HISTORY.md](mechanisms/HISTORY.md) | RT05/06, PD10 ; F01/F03/F08/F09 |
| [mechanisms/SEARCH.md](mechanisms/SEARCH.md) | RT09/20, PD12 ; F03/F04/F08/F12 |
| [system/CONSTITUTION.md](system/CONSTITUTION.md) | MR01 ; PD02/03/05/07 ; V01/V03 ; RT01/02/07/08/10 |
| [system/TRANSMISSION.md](system/TRANSMISSION.md) | MR02/03/04 ; PD04/05/07/08 ; V02/03/04/05 |
| [system/COLLECTIVES.md](system/COLLECTIVES.md) | MR02/04 ; PD09/10/11 ; V04/06 ; RT01/03/04/06/07/08/11 |
| [system/TRADITION.md](system/TRADITION.md) | MR04/05/06/07 ; PD10/11 ; V04/07 ; RT01/06/07/12/13/15/16 |
| [system/OPERATIONS.md](system/OPERATIONS.md) | MR01–07 ; PD02–12 ; V01–07 |
| [architecture/ENGINE.md](architecture/ENGINE.md) | AI01–09 ; PD01/02/03/04/14/17 |
| [interfaces/API.md](interfaces/API.md) | AI01/03/04/05 ; F01–10/F13 selon surface, RT17, PD01/02/03/04/14 |
| [interfaces/CONTRACTS.md](interfaces/CONTRACTS.md) | AI02/05/06/07/08/09, F01–13, RT01–22 |


Les correspondances indiquent la spécification principale et le placement retenu dans l'architecture cible. Les références secondaires et les contributions traversent les fichiers ; une primitive a une définition opérationnelle principale, les compositions l'utilisent sans la redéfinir. Les zones architecturales d'origine restent la référence du placement candidat du code.

### Primitives communes (PC01–41)

| Primitive commune | Spécification principale | Zone d'architecture |
|---|---|---|
| PC01 — Identité et portée (S) | `foundations/MODEL.md` | `state` |
| PC02 — Référence et résolution (S/R) | `foundations/MODEL.md` | `state` |
| PC03 — Révision et référence d'état (S) | `foundations/MODEL.md` | `state` |
| PC04 — Association contextualisée (S/R) | `foundations/MODEL.md` | `state` |
| PC05 — Composition structurée, collection et vue (S/O) | `foundations/MODEL.md` | `core` |
| PC06 — Résultat, disponibilité et erreur (S) | `foundations/REPRESENTATIONS.md` | `core` |
| PC07 — Repérage et ordre temporels (S/O) | `foundations/MODEL.md` | `core` |
| PC08 — Représentation de valeur et support numérique (S) | `foundations/RESOURCES.md` | `core` |
| PC09 — Compatibilité, domaine et passage (O/C) | `foundations/REPRESENTATIONS.md` | `domains` |
| PC10 — Expression et descripteur de propriété (S) | `foundations/REPRESENTATIONS.md` | `domains` |
| PC11 — Contrat d'opération invocable (S/R) | `foundations/REPRESENTATIONS.md` | `core` |
| PC12 — Composition de fonctions et opérateurs purs (O) | `foundations/REPRESENTATIONS.md` | `numeric` |
| PC13 — Algèbre et transformations de représentations (O) | `foundations/NUMERICS.md` | `numeric` |
| PC14 — Réduction et agrégation (O) | `foundations/NUMERICS.md` | `numeric` |
| PC15 — Norme, distance et similarité (O) | `foundations/NUMERICS.md` | `numeric` |
| PC16 — Statistique, distributions et information (O) | `foundations/NUMERICS.md` | `numeric` |
| PC17 — Vue et calculs de graphe (S/O) | `foundations/NUMERICS.md` | `numeric` |
| PC18 — Calcul spectral (O) | `foundations/NUMERICS.md` | `numeric` |
| PC19 — Dérivée, gradient et Jacobien (O) | `foundations/NUMERICS.md` | `numeric` |
| PC20 — Intégration et évolution de modèle (O/R) | `foundations/NUMERICS.md` | `numeric` |
| PC21 — Accès à l'histoire et trajectoires (S/R) | `mechanisms/HISTORY.md` | `state` |
| PC22 — Opérations sur histoires et noyaux (O) | `mechanisms/HISTORY.md` | `numeric` |
| PC23 — Accès aux ressources et sélection de données (R) | `foundations/RESOURCES.md` | `resources` |
| PC24 — Capacités opératoires et disponibilité (S/R) | `foundations/RESOURCES.md` | `registry` |
| PC25 — Durée de vie, droits d'accès et alias (C/R) | `foundations/RESOURCES.md` | `resources` |
| PC26 — Echange et adaptation de représentation (O/R) | `foundations/RESOURCES.md` | `resources` |
| PC27 — Invocation de capacité externe (R) | `foundations/RESOURCES.md` | `providers` |
| PC28 — Occurrence d'activité et contexte (S/R) | `mechanisms/ACTIVITIES.md` | `state` |
| PC29 — Examen de condition, propriété et preuve (O/R) | `mechanisms/EXAMINATION.md` | `domains` |
| PC30 — Observation et contribution attribuées (S/R) | `mechanisms/ACTIVITIES.md` | `state` |
| PC31 — Sollicitation et orientation d'activité (R) | `mechanisms/ACTIVITIES.md` | `system` |
| PC32 — Décision et qualification contextualisées (R) | `mechanisms/EXAMINATION.md` | `domains` |
| PC33 — Composition et conduite d'activités (R) | `mechanisms/ACTIVITIES.md` | `system` |
| PC34 — Publication cohérente de modifications (R) | `mechanisms/ACTIVITIES.md` | `domains` |
| PC35 — Réconciliation des effets externes (R) | `mechanisms/ACTIVITIES.md` | `system` |
| PC36 — Recherche et optimisation contraintes (O/R) | `mechanisms/SEARCH.md` | `domains` |
| PC37 — Isolation de situations et scénarios (R) | `mechanisms/ACTIVITIES.md` | `system` |
| PC38 — Validité et réemploi de résultats (O/R) | `mechanisms/HISTORY.md` | `state` |
| PC39 — Capture et restitution d'état utile (R) | `system/TRADITION.md` | `system` |
| PC40 — Encodage, intégrité et compatibilité de versions (O/R) | `system/TRADITION.md` | `codec` |
| PC41 — Sélection et vérification des dépendances portables (R) | `system/TRADITION.md` | `system` |

### Responsabilités techniques (RT01–22)

| RT | Principal source | Travail source | Référence principale |
|---|---|---|---|
| RT01 | C01 | Identités, révisions et relations vivantes | `foundations/MODEL.md` |
| RT02 | C01 | Types, représentations scientifiques et composition pure | `foundations/REPRESENTATIONS.md` |
| RT03 | C01 | Calculs élémentaires, mesures et agrégats | `foundations/NUMERICS.md` |
| RT04 | C01 | Vues de graphe et calcul spectral | `foundations/NUMERICS.md` |
| RT05 | C01 | Dérivation, intégration et calculs historiques | `mechanisms/HISTORY.md` |
| RT06 | C01 | Histoires, occurrences, observations et réemploi | `mechanisms/ACTIVITIES.md` |
| RT07 | C01 | Examens, règles de décision et qualifications | `mechanisms/EXAMINATION.md` |
| RT08 | C01 | Publication scientifique cohérente des effets | `mechanisms/ACTIVITIES.md` |
| RT09 | C01 | Recherche et optimisation définies | `mechanisms/SEARCH.md` |
| RT10 | C02 | Ressources, capacités et invocation | `foundations/RESOURCES.md` |
| RT11 | C02 | Sollicitation et conduite d'activités | `mechanisms/ACTIVITIES.md` |
| RT12 | C02 | Effets externes et réconciliation | `mechanisms/ACTIVITIES.md` |
| RT13 | C02 | Isolation, capture et restitution | `system/TRADITION.md` |
| RT14 | C04 | Représentations, ownership et échanges | `foundations/RESOURCES.md` |
| RT15 | C04 | Encodage, versions et intégrité | `system/TRADITION.md` |
| RT16 | C01 | Dépendances portables et périmètre scientifique | `system/TRADITION.md` |
| RT17 | C03 | Façade Python, bindings et parité | `interfaces/API.md` |
| RT18 | C05 | Conformité et acceptances reproductibles | `verification/CONFORMANCE.md` |
| RT19 | C05 | Instruction des révisions RV01–15 | `verification/CONFORMANCE.md` |
| RT20 | C06 | Mesures, optimisation et qualification des backends | `verification/EXPERIMENTATION.md` |
| RT21 | C07 | Build, CI, dépendances, artefacts et release | `delivery/BUILD.md` |
| RT22 | C08 | Parcours développeur, exemples et documentation | `delivery/USAGE.md` |

### Périmètres de développement (PD01–18)

| PD | Intitulé source | Responsable(s) source | Référence principale prévue | Prérequis d'intégration source |
|---|---|---|---|---|
| PD01 | Cible native et socle d'intégration | C07 + C01 | `architecture/ENGINE.md` | — |
| PD02 | Instances vivantes, constitution et complément | C01 | `system/CONSTITUTION.md` | PD01 |
| PD03 | Ressources, capacités et frontière d'appel | C02 | `foundations/RESOURCES.md` | PD01 |
| PD04 | Conduite, observations, effets et isolation | C02 | `mechanisms/ACTIVITIES.md` | PD02, PD03 |
| PD05 | Représentations scientifiques, contraintes de source et preuves structurelles | C01 | `foundations/REPRESENTATIONS.md` | — |
| PD06 | Calculs, réductions, métriques et transformations définies | C01 | `foundations/NUMERICS.md` | PD01 |
| PD07 | Examens, conditions, évaluations et qualifications | C01 | `mechanisms/EXAMINATION.md` | PD05, PD06 |
| PD08 | Transmission, Pratique, maturation et transformations | C02 + C01 | `system/TRANSMISSION.md` | PD02, PD04, PD07 |
| PD09 | Collectifs, graphes, filiation, cascades et expansion | C01 | `system/COLLECTIVES.md` | PD02, PD06, PD07 |
| PD10 | Dynamiques, temporalité, mémoire, contexte et régulation | C01 | `mechanisms/HISTORY.md` | PD02, PD06, PD07 |
| PD11 | Tradition, acquis et continuité | C02 + C01 | `system/TRADITION.md` | PD02, PD04, PD05, PD07 |
| PD12 | Low Data, recherche et expérimentation comparative | C01 + C06 | `mechanisms/SEARCH.md` | PD04, PD06, PD07 |
| PD13 | Révisions normatives ciblées | C05 | `verification/CONFORMANCE.md` | — |
| PD14 | API Python et parité incrémentales | C03 | `interfaces/API.md` | PD01 |
| PD15 | Conformité continue au snapshot | C05 | `verification/CONFORMANCE.md` | — |
| PD16 | Performance et frugalité vérifiées (#12) | C06 | `verification/EXPERIMENTATION.md` | — |
| PD17 | Build, compatibilité, sécurité et release (#11) | C07 | `delivery/BUILD.md` | PD01 |
| PD18 | Expérience développeur, exemples et documentation (#10) | C08 | `delivery/USAGE.md` | — |

Les 18 PD sont transversaux : la destination principale n'est pas l'unique document applicable ; la table PC/RT et les frontières F doivent être suivies. Les prérequis concernent des interfaces/tranches testées, non l'achèvement de tout un PD. Les huit composants et leurs labels sont les mêmes que dans le produit.

## 3. Responsabilités de contribution

| Composant (source produit) | Spécifications de référence | RT principaux |
|---|---|---|
| C01 Core C++20 & API C++ | foundations, mechanisms, system, ENGINE/API | RT01–09, RT16 |
| C02 Runtime & Providers | RESOURCES, ACTIVITIES, TRADITION, CONTRACTS | RT10–13 |
| C03 Python API & Bindings | API, CONTRACTS, spécification du mécanisme exposé | RT17 |
| C04 Data & Interoperability | REPRESENTATIONS, RESOURCES, HISTORY, TRADITION, CONTRACTS | RT14–15 |
| C05 Scientific Conformance | CONFORMANCE et règles des mécanismes/obligations applicables | RT18–19 |
| C06 Performance & Optimization | EXPERIMENTATION et mécanismes à mesurer | RT20 |
| C07 Build, CI & Distribution | BUILD et ENGINE, dépendances/interfaces concernées | RT21 |
| C08 Developer Experience & Documentation | USAGE, OPERATIONS, API et limites des mécanismes | RT22 |

Les références sont les mêmes pour tous. L'issue de réalisation porte l'identifiant du travail, ancre de spécification, principal et contributeurs, chemins du code vérifiés, interfaces prérequises, acceptances, tests et réception. Elle ne contient pas une deuxième version de la spécification. Préserver les issues existantes ; toute migration administrative suit les règles du produit.

## 4. Préparer une contribution

Pour chaque mécanisme ou comportement, consigner : résultat et portée ; structures/entrées/sorties/conditions/erreurs ; réalisation (réemploi, adaptation, composition, programmation, représentation fidèle, approximation autorisée ou réserve) ; dépendances/interfaces et effets ; preuves positives et négatives ; références source. Les détails impossibles à établir restent explicitement non résolus, avec autorité et condition de résolution. Aucun langage/format public, algorithme interne ou seuil scientifique n'est choisi à partir d'un titre. Les études peuvent avoir plusieurs destinations ; ne pas recopier les démonstrations ou les mesures brutes. Les sections propriétaires sont la référence unique ; les compositions utilisent des liens ciblés. Le choix d'un backend exige ses garanties et preuves, pas seulement sa disponibilité.

Les obligations, interfaces, dépendances et preuves sont préparées selon [PROGRAM](delivery/PROGRAM.md) et [CONFORMANCE](verification/CONFORMANCE.md). Le référentiel est adopté ; le produit doit encore établir les signatures, décisions d'ingénierie et preuves de réalisation. L'harmonisation des guides et ADR de tllib relève de PROGRAM.

## 5. Contrôles du référentiel et provenance

Les 21 spécifications sont présentes. Les contrôles de réception ont rapproché les 202 chemins, blobs et tailles des sources ; les 41 primitives, 22 responsabilités, 18 périmètres et 25 dépendances du programme ; les 13 zones, 31 arcs et 13 frontières ; les 694 obligations et leurs empreintes, statuts et chemins au catalogue verrouillé, affectées une fois aux 178 lots de développement ; les 35 familles et 236 cas d'épreuve et les 93 constats documentaires. Les résultats ne constituent pas une revue normative exhaustive, une validation des variantes ni une preuve logicielle.

La [version de réception initiale](https://github.com/Tradition-Learning-Community/tllib-specs/blob/57e062fe4b50ba4ab6ce9a4d09912942665da9ba/implementation/ORGANISATION.md) conserve intégralement les comptes intermédiaires, les méthodes et les dispositions détaillées de la préparation (dont les 47 sources réorientées lors du contrôle final). Les références et empreintes demeurent dans SOURCE-COVERAGE ; les études originales restent intactes.

## 6. Articulation des responsabilités et dépendances

Les cinq plans déjà distingués restent la grille d'organisation. Pour les rendre directement utilisables, les spécifications séparent la construction du logiciel (supports, fonctions et dépendances), le fonctionnement informatique de la bibliothèque (runtime et mécanismes), le fonctionnement scientifique des participants et l'utilisation de tllib ; la contribution et l'intégration/conformité traversent ces plans. Ce ne sont pas de nouvelles couches ni des entités TL. Les rôles scientifiques des participants ne sont pas les droits du développeur de contribution ou de l'application hôte.

La mutualisation est matérialisée par PC01–41 et les compositions MR01–07 : construire les moyens communs au niveau de leur responsabilité réelle (notamment porteur individuel, références et rôles contextualisés de MODEL), puis les utiliser dans les comportements propres aux entités, objets et relations. Une Communauté conserve son identité et référence des participants ; un Message réemploie les moyens de référence/représentation compatibles sans devenir un individu. La même structure ne doit pas être redéfinie dans chaque domaine. Une primitive ne devient pas automatiquement un symbole public ; les opérations indépendantes ne doivent pas attendre un System complet.

Les 13 zones, 31 arcs, 13 F, 8 C, 22 RT, 18 PD/25 arcs, 7 cartes et 4 incréments sont maintenus. ENGINE porte l'adoption des orientations AI01–09 ; CONTRACTS/PROGRAM distinguent définition, réalisation, intégration et preuve par tranche. Les fournisseurs et consommateurs définissent les interfaces communes avant développement indépendant ; seuls les ports réels et les preuves permettent la réception intégrée. Les propositions AI qualifiées ultérieurement ne sont pas déclarées implémentées.

L'autonomie du référentiel signifie que le mainteneur/C05 prépare les spécifications et obligations exactes, leurs données de test et dépendances, et que le contributeur consomme ces éléments sans reconstruire les contrats scientifiques. OBLIGATIONS est une projection de la matrice des 694 obligations ; EPREUVES reproduit les situations/attendus des 236 cas et leur famille ; PREMIERES-OBLIGATIONS conserve les données initiales exactes. Les sources et les empreintes sont préservées et les données d'archive non indispensables peuvent rester par référence. Les copies ne constituent pas une deuxième autorité. Les 202 lignes de SOURCE-COVERAGE restent présentes, sans transformer un raccord ciblé en certification sémantique intégrale.

### Conditions de réalisation et d'intégration

Vérifier la conservation des populations, le raccord sémantique utile, la cohérence des interfaces et la traçabilité des réserves. Une carte autonome peut être préparée alors qu'une question indépendante reste ouverte, mais l'achèvement global ne se déduit pas d'un export de données. Les signatures techniques nouvelles, la qualification des interfaces et le travail sémantique restant doivent être constatés à leur portée exacte. Ne pas répéter les études générales ni modifier la théorie pour combler une lacune logicielle. L'harmonisation des documents directeurs, la migration du backlog et les preuves relèvent du développement de tllib.

### Couverture des sources et réserves

Les 202 sources et leurs empreintes ont été rapprochées du corpus épinglé ; toutes les destinations existent. Sept sources sont `verified` ; 195 sont `retained_reference`, dont les 128 anciennes lignes `partial` orientées vers les sections de réalisation après examen ciblé de leurs thèmes, conclusions ou limites. Les dispositions antérieures sont conservées dans la matrice. Ce statut ne signifie ni lecture intégrale de ces 128 sources, ni validation de leurs propositions. Les détails utiles restent disponibles dans les études et sont à ouvrir au besoin, sans reprendre l'extraction générale.

CONFORMANCE définit les dispositions applicables aux réserves ; les contrats et acceptances du snapshot restent normatifs. Les interfaces, cartes et preuves réelles relèvent du développement de tllib.
