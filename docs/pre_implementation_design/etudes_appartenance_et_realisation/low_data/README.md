# Architecture Low Data — groupe 11

**Première passe critique — 4 décembre 2026.** [Méthode](../README.md), [design LD-01–20](../../conception/FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md), [apprentissage informé](../../conception/APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md), [réemploi des recherches](../../conception/REEMPLOI_TRAVAUX_APPRENTISSAGE_EFFICACE_FAIBLES_RESSOURCES.md). Quatre fiches : [Noyau et générativité](NOYAU_GENERATIVITE_COMPRESSION.md), [Transmission, redondance et bruit](TRANSMISSION_REDONDANCE_BRUIT.md), [Apprentissage informé et réemploi](APPRENTISSAGE_INFORME_ET_REEMPLOI.md), [Frugalité, calibration et expérimentation](FRUGALITE_CALIBRATION_EXPERIMENTATION.md).

| Périmètre | IDs | S | C | E | Total |
|---|---|---:|---:|---:|---:|---:|
| Noyau minimal | 001–008 | 4 | 4 | 0 | 8 |
| Formes mémorables | 009–013 | 2 | 3 | 0 | 5 |
| Maître support primaire | 014–017 | 0 | 4 | 0 | 4 |
| Répétition et rituel | 018–021 | 1 | 3 | 0 | 4 |
| Tolérance à la perte | 022–024 | 1 | 2 | 0 | 3 |
| Amplification | 025–027 | 1 | 2 | 0 | 3 |
| Résistance au bruit | 028–032 | 2 | 3 | 0 | 5 |
| Total | | 11 | 21 | 0 | 32 |

[Mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/33-low-data-architecture/architectural-principles-for-low-data-environments.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/low-data-architecture/catalog.json) et [index produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Les objectifs, obligations et interdictions des 32 contrats ont été consultés, opérations détaillées 007/012/017/024/029/030. Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Sections pertinentes des trois designs consultées; pas de relecture intégrale des manuscrits, articles, acceptances, manifestes ou artefacts de benchmark. Aucun test exécuté ni nouvelle dépendance. Les statuts C expriment des conditions, pas 21 fonctions numériques prêtes.

## 1. Le rôle transversal de Low Data

Réduire le travail d'apprentissage et son coût sont deux objectifs différents. Les cinq axes A–E (données/investigation, transmission, apprentissage orienté, calcul, capitalisation) traversent le système TL. Il ne s'agit ni d'un mode imposé ni d'une nouvelle famille d'IA. Les trois entités, huit objets, relations, phases, structures et dimensions conservent leurs fonctions. La bibliothèque doit permettre de mobiliser des moyens existants, examiner les résultats et transformations, transmettre et réutiliser l'héritage. La réduction de données peut nécessiter des informations externes ou héritées; aucune information absente ne se crée automatiquement. Les gains restent à mesurer.

| Mécanisme candidat | Réemploi |
|---|---|
| Noyau, propriétés, générateurs | Invariants/Fidélité, objets, fonctions et références; représentation et fermeture dans un domaine fini quand défendable. |
| Encodage et reconstruction | Message/Discours, transformations et ressources; encodeur/décodeur distincts, propriétés et coûts. |
| Répétition et rappel | Pratique, Cycle, Mémoire, Temporalité; occurrences, fenêtres, fonctions et récurrences. |
| Supports et couverture | Tradition/Continuité, Artefacts, références et index inverse; déduplication technique distincte. |
| Amplification et bruit | Cohortes/Cascade, Robustesse, Équité, ER; agrégations, statistiques, corrections et conditions. |
| Investigation et apprentissage orienté | Activités, propriétés, fonctions et ressources classiques; IML, sélection, transfert, etc. |
| Frugalité et capitalisation | Réutilisation d'états et résultats valides, accès et ownership, calcul à la demande, mesure du coût total. |
| Calibration | Observations, modèles, provenance et propriétés, pas de calibrateur universel. |

## 2. Pistes utiles à instruire

- Générativité finie par fermeture de règles données avec témoins de dérivation; ce n'est pas une procédure universelle pour les générateurs abstraits de 003.
- Compression scientifique et compression technique distinctes. Examiner encodeur/décodeur et propriétés de reconstruction au lieu de supposer une inverse. La compacité n'est pas une seule métrique.
- Couverture déterministe de supports par index inverse, et analyse probabiliste uniquement si modèle de pertes défini. Les proportions chevauchantes ne forment pas une distribution automatiquement.
- Incréments décroissants ne suffisent pas pour la limite de ritualisation; des activités répétées peuvent être utiles sans ce calcul.
- Redondance avec bruit corrélé ou biais commun : la variance n'est pas sigma²/r en général. Examiner covariance et conditions, pas de garantie de suppression du biais.
- Une correction contractante dans un modèle défini ne suffit pas à prouver résistance globale sous bruit persistant; réutiliser ER et propriétés de préservation.
- Le travail classique informé peut réduire l'espace des hypothèses; contrôler coût de l'information et comparer au bras sans TL qui dispose de la même information.

Ces propositions sont analytiques ou computationnelles, pas des résultats expérimentaux. Les contrats actuels sont révisables; conserver la traçabilité et examiner le regroupement des gardes, descripteurs et calculs communs. Aucun changement de directive ou théorie dans cette étude.

## 3. Appartenance aux huit composants

| Composant | Travail candidat |
|---|---|
| 01 Core C++20 & API C++ | Conditions et compositions scientifiques de génération, transmission, préservation, reconstruction et activités; réutiliser primitives, pas de nouveau moteur d'apprentissage. |
| 02 Runtime & Providers | Mobilisation de fonctions/ressources, activités, contexte, effets et reprise; gestion des budgets techniques à qualifier selon besoins. |
| 03 Python API & Bindings | Composition et interfaces avec méthodes d'apprentissage, contraintes, protocoles et consultation. |
| 04 Data & Interoperability | Références, supports et ressources partagées, vues et ownership, représentations, formats et échanges. |
| 05 Scientific Conformance | Oracles de génération/reconstruction, conditions de bruit et préservation, attribution, calibration, vérification des optimisations. |
| 06 Performance & Optimization | Index, calcul incrémental, réutilisation et coût total, benchmarks et choix de backend justifiés. |
| 07 Build, CI & Distribution | Versions, licences, intégrations et reproductibilité, chaîne existante, aucune dépendance imposée. |
| 08 Developer Experience & Documentation | Exemples de faibles ressources, Mission ouverte, réemploi, continuité et protocoles comparatifs. |

Code vérifié dans cette passe : ExecutionContext, ArrayView et contrat Arrays-Numerics; registre/shared contracts au groupe 10. Le socle n'offre pas encore une gestion vivante complète des activités, contenus, ressources et héritage. La vue numérique actuelle est limitée; pas de support GPU universel. La couverture documentaire n'est pas l'inventaire #250 ni une validation de backend #253. Les références de bibliothèques de la revue sont reprises, pas une nouvelle revue de leurs versions/licences. Pas de second moteur normatif Python.

## 4. État de la première passe

694/694 packages du snapshot ont désormais été examinés au niveau documentaire (662+32), dans les onze groupes, selon leurs périmètres. Ce total n'est ni un taux de réalisation, ni une garantie de lecture exhaustive des acceptances, ni un objectif de conserver tous les packages. Les études de conception non couvertes par des domaines dédiés restent à traiter avant la seconde passe. Prochain groupe : Artefacts/Livre sacré/corpus, Cadre pratique, Rites et rituels, voies de maturation, constitution et parcours du système TL, interactions/composition/simulation et autres raccords de design. Il faudra ensuite confronter tous les résultats, identifier les redondances et primitives communes, qualifier le réemploi et l'appartenance réelle, puis proposer la révision des directives, architecture et lots avec traçabilité. Aucun code, maths, handoff, issue ou milestone modifié.
