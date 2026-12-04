# Apprentissage informé et réemploi des méthodes existantes — appartenance et réalisation

**Groupe 11, première passe critique — 4 décembre 2026.** [Design LD-01–20](../../conception/FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md), [apprentissage informé](../../conception/APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md), [réemploi des recherches](../../conception/REEMPLOI_TRAVAUX_APPRENTISSAGE_EFFICACE_FAIBLES_RESSOURCES.md), branche au commit `2bbc8c36770802e8ab29e51c6da861909dc0eec5`. [Mathématiques du domaine 33](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/33-low-data-architecture/architectural-principles-for-low-data-environments.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/low-data-architecture/catalog.json), [index produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Objectifs, obligations et interdictions des 32 contrats consultés; opérations de 007/012/017/024/029/030 examinées plus précisément. Manuscrits et articles originaux non relus directement; les études de design sont la base de cette passe. Aucun test exécuté; propositions computationnelles non normatives.

## 1. Cinq axes de design, non cinq modules

| Axe | Fonction utile dans tllib | Réemploi et limite |
|---|---|---|
| A Efficacité des données et investigation | Accès à sources pertinentes, activités de comparaison, sollicitation, observations et diagnostic des besoins | Active learning, sélection, curriculum, méthodes de valuation; ne pas inventer un score universel de schème ou écarter définitivement des observations. |
| B Transmission computationnelle | Mobiliser contenus, Discours, Pratiques, fonctions et moyens de transmission; vérifier réception et effets | Distillation, transfert, démonstrations, régression symbolique, règles; copie du support ≠ acquisition. |
| C Apprentissage orienté | Mobiliser Principes, Valeurs et autres objets dans les activités et conditions réellement applicables | IML, PINN, contraintes fortes/souples, architecture, optimisation, guides externes; un Principe n'est pas une loss. |
| D Frugalité computationnelle | Eviter duplications, choisir moyens compatibles, réutiliser calculs valides, réduire coût complet | Backends numériques, calcul incrémental, sparse, LoRA, sélection; pas de framework universel. |
| E Capitalisation progressive | Acquis, provenance, limites, corrections, mémoire et continuité au fil des activités | Replay, continual learning, transfert, checkpoint; mémoire technique ≠ Tradition. |

Les trois entités, huit objets, trente relations, Cohortes, générations, branches, Cascades, phases et dimensions ont été examinés précédemment; le besoin Low Data traverse leurs opérations. Le Disciple n'est pas une couche ou un worker; plusieurs Disciples peuvent partager un modèle, plusieurs modèles peuvent soutenir un Disciple. L'attribution des modifications et la cohérence des états sont nécessaires sur ressources partagées. Une fonction de perte réduite ne prouve pas transformation scientifique. Le Maître peut ignorer la solution. Le développeur apporte ressources, capacités et conditions; tllib fournit les mécanismes scientifiques, non une obligation de coder lui-même toute transmission et régulation via callbacks.

## 2. Carte de réemploi orientée réalisation

Sources : sections 9.3–10 de l'étude IML, sections 9–13 de la revue des recherches. Les méthodes et dépôts ci-dessous sont des candidats déjà identifiés par ces sources; aucune revalidation des versions, licences ou résultats externes dans cette passe. Ne pas copier du code de recherche sans qualification.

| Besoin concret | Méthode/outil candidat | Modalité de réemploi |
|---|---|---|
| Contraindre un modèle ou résoudre un problème informé | PyTorch/JAX, DeepXDE, SciML/NeuralPDE, SciPy, SymPy, Z3 | Ressource de Pratique, fonction/solveur ou outil d'expérimentation. Core TL compose propriétés, conditions et activités; pas de PINN interne obligatoire. |
| Choisir observations ou étapes de travail | Curriculum, Machine Teaching, Active Learning, GRAD-MATCH/CORDS, RHO-LOSS | Algorithme externe ou composant de travail; teacher peut ignorer solution donc Machine Teaching non universel. Mesurer coût de sélection. |
| Réduire ou générer observations utiles | Dataset Distillation, méthodes de sélection | Ressource de données synthétiques, algorithme de condensation; pas noyau invariant automatique. |
| Transmettre des comportements | Knowledge Distillation, transfert, imitation | Pratique externe, résultat évalué; séparer transfert, compréhension, acquis et fidélité. |
| Conserver certains acquis informatiques | Avalanche, replay, GEM | Scénario et baselines externes, adapter si besoin; vérifier licences/maintenance du code historique. |
| Adapter un modèle avec peu de paramètres | PEFT/LoRA, MAML, Prototypical Networks | Ressource/applicatif, coût du préentraînement et du modèle de base déclaré. |
| Distribuer calcul/communication | Flower/FedAvg, DualPipe, méthodes spécialisées | Infrastructure applicative ou backend lorsque nécessaire, jamais équivalence Communauté/Cohorte. |
| Optimiser entraînement spécialisé | GRPO/TRL, techniques DeepSeek | Algorithmes du travail, pas nouveau moteur RL. |
| Examiner représentations | Sondes, CKA/SVCCA, ablations, activation patching, tests OOD | Moyens d'observation selon type de modèle, résultats référencés; décodabilité et similarité ne prouvent pas usage causal. |
| Réaliser primitives générales | C++ standard, NumPy, BLAS/LAPACK, DLPack, graphes et AD | Intégration technique seulement si inventaire, tests et coût justifient; respect ownership et compatibilité. |

La modalité « ressource externe » est différente d'une dépendance interne de tllib et d'un provider qualifié au sens du runtime existant. Ne pas forcer une classe provider par algorithme, ni supposer que les ports actuels permettent toute action sur une ressource. Examiner les interfaces d'accès aux modèles/données/fonctions et les opérations communes qui permettent les compositions. Réutilisation algorithmique et dépendance logicielle sont deux décisions distinctes. Pas de réimplémentation des optimiseurs ou des frameworks. Une méthode générale peut être composée dans une façade Python sans classe C++ homonyme si elle ne duplique pas l'autorité scientifique; respecter produit actuel et instruire toute révision.

## 3. Cas parcelles : ce qui change effectivement le travail

Le design reprend une source synthétique où R (route) et P (indice parasite) coïncident pour les 300 premières observations, le générateur contient A*R et pas d'effet propre de P. Avec les seules données R=P, dans un modèle linéaire avec coefficients c_R et c_P, les deux colonnes identiques ne permettent d'identifier que leur somme. Multiplier les algorithmes ou répéter les observations ne crée pas l'information discriminante. Des observations R≠P ou une connaissance valide supplémentaire peuvent lever l'ambiguïté. L'échec d'identification reste explicite en leur absence.

Candidat de fonctionnement à éprouver : les participants proposent des activités complémentaires, mobilisent des connaissances ou des observations accessibles, comparent les résultats, examinent contradictions et propriétés, puis interviennent selon les conditions scientifiques. Une Pratique peut employer une régression classique ou une contrainte; les observations et résultats sont référencés une seule fois même si plusieurs relations les examinent. Une propriété imposée à un modèle peut être satisfaite sans acquisition interne. Pour étudier les schèmes, choisir des instruments adaptés au support; un schème est un terme de travail, pas un neuvième objet ni une feature ou un poids. Ne pas construire un inventaire universel des schèmes. Les preuves de transformation et de transmission restent distinctes.

## 4. Appartenance candidate

| Composant | Contribution |
|---|---|
| Core/API C++ | Sémantique TL des objets, relations, conditions et compositions qui mobilisent connaissances et activités. |
| Runtime & Providers | Invocation, accès et interventions sur moyens externes selon capacités, effets et réconciliation. |
| Python API & Bindings | Interfaces de composition et intégration des outils usuels, sans deuxième moteur. |
| Data & Interoperability | Références de ressources, accès, ownership, représentations et données d'observation compatibles. |
| Scientific Conformance | Distinguer méthode externe, application d'une propriété, acquisition et transformation, tests d'attribution. |
| Performance | Mesure de sélection, adaptation, accès, copies, entraînement et coordination; coût net. |
| Build | Qualification version/licence/plateforme et tests; pas de pile ML obligatoire. |
| DX | Exemples de Pratiques utilisant méthodes existantes, Mission ouverte et partage de modèles, limites. |

Dépendances : tous groupes précédents, constitution/parcours et interactions à étudier spécifiquement. Aucun nouvel outil intégré, aucune revendication de gain ou d'originalité démontrée. L'intérêt propre de TL réside dans une articulation scientifique à éprouver, pas dans l'invention des algorithmes cités.

## Complément — déléguer des mécanismes d'apprentissage, pas seulement leurs calculs

La [revue existante](../../conception/REEMPLOI_TRAVAUX_APPRENTISSAGE_EFFICACE_FAIBLES_RESSOURCES.md#9-carte-de-réemploi--quels-travaux-pour-quels-besoins-) contient déjà les méthodes et dépôts candidats (CORDS, Avalanche, PEFT, Flower, TRL, etc.). Ne pas refaire cet inventaire. Au moment de préparer une Pratique ou une activité, réemployer de préférence le mécanisme entier lorsqu'il est adéquat : le sélecteur avec sa politique d'échantillonnage, l'adaptation du modèle avec son état d'optimiseur, la stratégie de rejeu avec ses règles d'accès, le protocole fédéré avec ses moyens de communication. Conserver les opérandes effectivement fournis, les résultats et effets observables, les conditions TL et les limites de l'inférence.

Pour PD08/12 : CORDS et active learning restent candidats à la sélection ; PyTorch distillation/PEFT pour transfert et adaptation compatibles ; Avalanche/GEM/replay pour apprentissage continu ; Flower pour calcul fédéré si nécessaire. Les méthodes ne sont pas choisies d'après le nom d'une phase ou d'un objet. Un programme de comparaison B–C doit réutiliser le même mécanisme externe dans les deux bras si l'on veut isoler le fonctionnement TL, avec mêmes moyens et budgets pertinents. Mesurer coût de préentraînement, choix, accès, communication, copies et reprise, pas seulement coût de fit. [Tutoriel PyTorch distillation](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html) illustre le transfert de comportements, non la qualification scientifique. La revue initiale a déjà recensé les licences indicatives ; la compatibilité des versions/artefacts réels et les essais restent à faire.
