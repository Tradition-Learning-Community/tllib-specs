# Lot 1.3 — Matrice de rapprochement, arbitrages et épreuves

[Étude principale](03_RESSOURCES_DONNEES_MODELES_ALGORITHMES_INTEROPERABILITE.md). Les cas AF13-T sont des épreuves à préparer, pas des tests exécutés ni de nouveaux TLC-FC.

## 1. Traçabilité des entrées

Les fiches de [première passe](../../etudes_appartenance_et_realisation/README.md) ont été rouvertes au commit `bb6b9eb8528e5c623c26fcd7ced3d5fe9d835de0` ; extraction ciblée des passages pertinents. 42 fiches, 12 groupes. Les autres fiches restent couvertes indirectement par les synthèses et lots antérieurs, sans prétendre les avoir toutes relues pour ce lot.

| Groupe | Fiches rouvertes (relatives à etudes_appartenance_et_realisation, extension .md) | Besoin rapproché |
|---|---|---|
| 01 | entities/MAITRE, DISCIPLE, COMMUNAUTE | Distinction acteurs/ressources, accès et moyens partagés |
| 02 | objects/MESSAGE, PRINCIPE, CAPACITE, COMPETENCE, PRATIQUE, EXPERIENCE_VECUE | Sources, expressions, moyens classiques, états, productions, preuves |
| 03 | relations/RELATIONS_30 | Associations et effets contextualisés, ressources externes |
| 04 | structures/COHORTE, GENERATION, CASCADE | Collectifs, vues, opérateurs et contextes, partage |
| 05 | evaluation_regulation/EVALUATION, REGULATION | Evaluateurs, observations, corrections, effets |
| 06 | robustesse_equite/ROBUSTESSE, EQUITE | Perturbations isolées, populations, outils externes |
| 07 | dimensions_complementaires/MEMOIRE, CONTEXTE, REFLEXIVITE, FINALITE | Histoires, portée, invocation et adaptation |
| 08 | tradition/CONTINUITE, DEVELOPPEMENT_TRANSFORMATIONS, EXPANSION, FIDELITE | Réutilisation et portabilité, ressources héritées, corpus et projection |
| 09 | cycle_transmission/INITIATION, IMPREGNATION, GUIDAGE, INCORPORATION, AUTONOMISATION | Moyens, expositions, fonctions, contrôle d'assistance, comparaison |
| 10 | fondements_transversaux/DYNAMIQUES, THEOREMES | Modèles et simulation, pas de moteurs par énoncé |
| 11 | low_data/APPRENTISSAGE_INFORME_ET_REEMPLOI, FRUGALITE_CALIBRATION_EXPERIMENTATION, TRANSMISSION_REDONDANCE_BRUIT, NOYAU_GENERATIVITE_COMPRESSION | Réemploi, coût complet, supports, accès ciblé et reconstruction |
| 12 | etudes_transversales/ARTEFACTS_ET_LIVRE_SACRE, CADRE_PRATIQUE, MISSION_ET_CONSTITUTION, PARCOURS_SYSTEME_TL, INTERACTIONS_COMPOSITION_SIMULATION, VOIES_MATURATION | Sélections, cadres, constitution, ressources, simulation, restriction d'assistance |

Design directement rouvert : [Constitution](../../conception/parcours_systeme_tl/01_CONSTITUTION.md), [Frontières](../../conception/CONSTITUTION_ET_FRONTIERES.md), [Pratique/Expérience vécue](../../conception/objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md). Réutilisation explicite des résultats AF11-01–06 et AF12-01–07 dans le §1 du document principal. Aucun PDF relu.

## 2. Contrats et registre : vérifications directes

Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`. 12 contract.json directement relus, par finalité, conditions, exigences, interdictions, entrées et sorties. Préfixe TLC-FC ; [racine handoff/features](https://github.com/Tradition-Learning-Community/tllib-specs/tree/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/features).

| ID | Exigence constatée | Consolidation candidate |
|---|---|---|
| 00-MASTER-003 | Bundle exact, évaluation conditionnelle opaque, provenance, pas de mutation | Port explicite et résolution du symbole read-only ; pas de provider par objet |
| 00-MASTER-010 | Invariants via évaluation opaque, réservations et références conservées | Mutualiser validation/invocation ; définir des opérations concrètes lorsqu'elles deviennent disponibles |
| 02-COMMUNITY-006 | Describe/validate, 29 réservations, blocage scientifique explicite | Isoler le blocage ; aucune promotion par callback |
| 12-COMPETENCIES-012 | Function descriptif, non callable ; aucune signature inventée | Distinguer descripteur et capacité d'une ressource réellement invocable |
| 13-PRACTICE-003 | Quatre candidats déclaratifs, pas de solveur ni boucle | Mutualiser conservation ; créer les moyens de Pratique utiles par compositions explicites et révision |
| 33-LOW-DATA-ARCHITECTURE-007 | Projection, norme, cardinalité, compression non construites | Réemploi encodeurs, projections, calculs définis ; distinguer hypothèse et science |
| 33-LOW-DATA-ARCHITECTURE-012 | Inverse/reconstruction et norme non définis | Adapter sur modèle de reconstruction concret avec erreur ; réviser directive, pas d'inverse supposé |
| 20-ROBUSTNESS-023 | Quantités finales fournies, pas de calcul de graphe ni eigen | Réutiliser AF12-05 et réviser frontière lorsque possible |
| 18-EVALUATION-013 | Quatre valeurs et poids valides exigés | Partager sources/évaluateurs, pas de source inventée |
| 34-TRANSMISSION-LIFECYCLE-099 | Contrefactuel fourni et norme observée non nulle | Protocole isolé et comparateur explicitement produit ; pas d'estimateur universel |
| 35-FIDELITY-TO-INVARIANT-CORE-006 | Distances de candidats validés fournies, minimum non vide | Mobiliser corpus/projection/norme communs si définis ; aucune reconnaissance par accès |
| 16-COHORT-007 | Adjacence carrée, distances fournies, degrés/L/spectre | Utiliser mêmes représentations/calculs, sans inventer distance ou poids |

Tous ces contrats ont une frontière de résultat immuable, retention not_required et zero_copy not_required dans les opérations consultées. Ces indications concernent leurs enveloppes et opérations actuelles, pas l'ownership de tous les modèles ou données vivants. Les règles de partage doivent être instruites selon l'usage.

Sept fichiers registry directement contrôlés :
- [math-contract MASTER-003](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-00-MASTER-003/contract.yaml) : execution_ready, ready_for_implementation_planning et ready_for_code_generation false, communauté disponible comme symbole ; [algorithme MASTER-003](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/master/TLC-FC-00-MASTER-003/algorithm.yaml) : accès read-only, provider exigé en mode évalué, préservation payload et absence de mutation. La préparation scientifique limitée n'interdit pas la réalisation du port/validation ni les opérations indépendantes. Elle ne prouve pas que la sémantique de maîtrise est calculable.
- [math-contract COMPETENCIES-012](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-12-COMPETENCIES-012/contract.yaml) : Function de source, descriptive, catégorie scientific_operator ; ne pas déduire une signature exécutable.
- [math-contract LOW-DATA-012](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-33-LOW-DATA-ARCHITECTURE-012/contract.yaml) : TLC-UB-LDA-021/037/038, cardinalité, inverse, norme ; [algorithme LOW-DATA-007](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/low-data-architecture/TLC-FC-33-LOW-DATA-ARCHITECTURE-007/algorithm.yaml) : stratégie ouverte, exigences de structure et compression, dépendance runtime de domaines vide.
- [math-contract FIDELITY-006](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-35-FIDELITY-TO-INVARIANT-CORE-006/contract.yaml) et [algorithme](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/fidelity-to-invariant-core/TLC-FC-35-FIDELITY-TO-INVARIANT-CORE-006/algorithm.yaml) : candidats, projection/norme externes, minimum et garde ; différence de granularité avec handoff (distances déjà calculées). Réviser explicitement le périmètre de calcul interne si utile.

## 3. Produit vérifié et possibilités de réemploi

Version `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Racine produit](https://github.com/Tradition-Learning-Community/tllib/tree/ee41bfcb73621f297c805ae0249d5fd5dc535204). 17 fichiers ciblés récupérés ; lecture des interfaces, décisions et tests sources, pas d'exécution.

| Chemins consultés | Constat / limite |
|---|---|
| docs/v1/PRODUCT-CONTRACT.md, FOUNDATION-BEFORE-DOMAINS.md | Moteur unique et deux API, réemploi ; fondations partagées avant lots |
| docs/adr/ADR-005-arrays-memory-interop.md, ADR-006-runtime-registry-providers-dispatch.md | CPU 1/2, int32/float64, non-owning ; DLPack différé ; injection explicite, cancellation, concurrence par contrat |
| docs/v1/SCIENTIFIC-DATA-NUMERICS-DECISIONS.md | Revue antérieure des besoins numériques du snapshot, pas preuve que design élargi ne demandera jamais d'autres supports |
| docs/v1/PROVIDER-BOUNDARY-INVENTORY.md | 222 external_provider_required, 237 conditionnels, intersection 158 ; statuts non équivalents, pas inventaire de providers implémentés |
| docs/v1/PYTHON-BUFFER-INTEROP.md, PYTHON-PROVIDER-BRIDGE.md, CONCURRENCY-PYTHON-API.md | Inspection buffer limitée à l'appel, aucune dépendance NumPy obligatoire ; port bytes, refs fortes callables, GIL ; nanobind retenu pour nouvelles surfaces |
| include/tllib/providers/provider.hpp, runtime/execution_context.hpp | Port std::string, validation et concurrence, cancellation/deadline explicites ; pas de gestion de ressources vivantes universelle |
| include/tllib/core/array_view.hpp | Vue CPU empruntée, allocation/shape/stride/mutabilité validés, propriétaire à la charge de l'appelant |
| bindings/python/tllib/__init__.py, bindings/python/native/provider_bridge.cpp | Façade et pont natif CPython : bytes, appels Python, acquisition GIL ; pas de pointeurs exposés via BufferInfo |
| tests/python/test_provider_bridge.py, tests/python/test_buffers.py, tests/runtime_provider_test.cpp | Doubles de providers, erreurs, annulation, vrais callbacks Python et inspection de buffers ; ne démontrent pas de Pratique TL ni d'interop GPU |

## 4. Alternatives à qualifier, et dépendances

| Alternative | Jugement candidat |
|---|---|
| Un registre de ressources par domaine ou par participant | Ecarter comme règle ; réemploi de la résolution 1.1 et associations contextualisées |
| Détourner FeatureRegistry/ProviderRegistry gelés en inventaire vivant | Ecarter confusion ; garder dispatch/capabilities, examiner raccord à références évolutives |
| Tout convertir en bytes, JSON ou tenseur dense | Ecarter comme frontière universelle ; conserver port bytes pour usages adaptés, examiner handles/vues |
| Tout passer par provider, même norme/minimum | Ecarter ; calcul local selon AF12, externe quand utile |
| Développer un framework fit/predict universel | Ecarter ; opérations offertes, interfaces hétérogènes |
| Un adaptateur par feature et par framework | Ecarter principe ; partager capacités et conversions compatibles, garder sémantique TL |
| DLPack ou GPU obligatoire | Non justifié à ce stade ; accès in situ d'abord, qualifier cas d'échange démontrés |
| Zero-copy partout | Ecarter ; durée de vie, aliasing, device, sûreté et coût doivent le permettre |
| Cloner systématiquement les modèles | Ecarter ; partager si compatible, isoler si nécessaire |
| Une serrure par CapabilityId suffit à protéger le modèle | Ecarter ; alias de ressource entre capacités distinctes |
| Capturer tous les modèles/datasets à chaque activité | Ecarter ; sélectionner selon usage, versions et continuité |
| Sérialiser tous les callables et charger automatiquement du code | Ecarter ; formats natifs, restauration autorisée, sécurité et disponibilité explicites |
| Toutes les ressources externes deviennent dépendances de tllib | Ecarter ; distinguer ressource, dépendance, adaptateur, outil et comparateur |

Dépendances candidates : références/portée (1.1) → résolution de ressource → accès compatible et durée de vie → mobilisation de capacité ; représentation/opérateur (1.2) → calcul local ou appel externe ; activité/conditions (1.4) → effets et réconciliation ; observations (1.5) → évaluation contextualisée ; révision/continuité (1.6) → restitution et réemploi valide. Ces relations sont fonctionnelles, pas un ordre de compilation. Le lot 1.4 s'appuie sur AF11–13 ; les lots 1.5–1.6 consomment les résultats précédents et peuvent les corriger.

## 5. Épreuves discriminantes à préparer

| Cas | Situation | Résultat attendu |
|---|---|---|
| AF13-T01 | D0 et D1 partagent dataset immuable B | Une référence/support réutilisable, deux usages contextualisés |
| AF13-T02 | Deux systèmes référencent le même modèle | Identité du moyen distincte des rôles et des autorisations |
| AF13-T03 | Remplacement de B par B2 dans une Pratique | Association révisée, autres usages et identité Disciple préservés |
| AF13-T04 | Retrait temporaire d'assistance de D0 | D1 conserve son accès ; pas de suppression physique de B |
| AF13-T05 | Ressource référencée devenue indisponible | Absence d'accès explicite, aucune suppression d'acquis |
| AF13-T06 | Ressource disponible mais incapable d'une opération | Pas d'invocation ni capacité scientifique attribuée |
| AF13-T07 | A1 sélection de lignes et cibles alignées | Alignement et provenance conservés |
| AF13-T08 | A1 et A2 ont même forme mais espaces incompatibles | Pas de concaténation sémantique automatique |
| AF13-T09 | Flux non rejouable consulté | Pas de consommation silencieuse pour obtenir des métadonnées |
| AF13-T10 | Groupe absent des observations d'Équité | Inconnu distinct d'effectif nul établi, aucun score inventé |
| AF13-T11 | Sélection active de données et validation | Séparation du protocole de sélection et des observations de validation ; coût compté |
| AF13-T12 | Estimateur fit et solveur direct sans optimizer | Les deux mobilisables si capacités adaptées, aucun optimizer factice |
| AF13-T13 | Environnement interactif sans dataset statique | Constitution et activité possibles si conditions disponibles |
| AF13-T14 | Modèle sans accès aux poids/activations | Opérations offertes utilisables ; pas de schèmes extraits fictivement |
| AF13-T15 | Function du contrat COMPETENCIES-012 seule | Descripteur non callable ; pas de signature inventée |
| AF13-T16 | MASTER-003 sans symbole Communauté ou provider | Erreur spécifique en mode évalué, préservation en mode structurel selon contrat |
| AF13-T17 | COMMUNITY-006 avec callback disponible | Blocage normatif inchangé ; autres opérations indépendantes possibles |
| AF13-T18 | Deux features consomment même capacité compatible | Réemploi explicite si conditions et contrat compatibles |
| AF13-T19 | Min ou norme définis sur données natives | Calcul local candidat, pas de provider externe artificiel |
| AF13-T20 | FIDELITY-006 sans candidat validé | Pas de valeur par défaut ni reconnaissance inventée |
| AF13-T21 | 18-013 avec source d'évaluation manquante | Pas de renormalisation cachée ni score fabriqué |
| AF13-T22 | Compression non injective avec reconstructeur défini | Ecart testé sur modèle, pas d'inverse général revendiqué |
| AF13-T23 | Contrefactuel fourni par expérience isolée | Portée et hypothèses conservées ; aucune modification du système réel |
| AF13-T24 | ArrayView C++ stridée lecture, allocation prouvée | Respect des garanties natives, pas d'ownership implicite |
| AF13-T25 | Slice Python non contigu non attesté | Refus selon frontière actuelle, copie explicite si choisie |
| AF13-T26 | Buffer propriétaire détruit après inspection | Métadonnées seulement, aucune vue persistante déréférencée |
| AF13-T27 | Tenseur GPU/rang supérieur | Opération dans backend si possible ; échange explicite ou capacité indisponible, pas de transfert caché |
| AF13-T28 | Callback Python retenu jusqu'à invocation | Référence forte et GIL corrects ; pas de passage de pointeur brut |
| AF13-T29 | Deux capabilities différentes modifient même modèle | Coordination/isolation au niveau de la ressource, pas de confiance dans le seul verrou de capability |
| AF13-T30 | Lecture et écriture concurrentes non garanties sûres | Refus, isolation ou coordination ; pas de data race acceptée |
| AF13-T31 | Entraînement externe modifie puis lève exception | Issue indéterminée, réconciliation avant nouvelle tentative |
| AF13-T32 | Annulation pendant callback bloquant | Pas de fausse préemption ni promesse de rollback |
| AF13-T33 | Réutilisation d'une valeur calculée avant modification de B | Révision et conditions vérifiées avant réemploi |
| AF13-T34 | Consultation d'une histoire sans fichier modèle disponible | Consultation possible avec traces suffisantes, reprise calcul non annoncée |
| AF13-T35 | Reprise d'un entraînement sans état optimiseur/aléa requis | Reprise exacte non revendiquée |
| AF13-T36 | Export contient handle local non portable | Dépendance externe explicite, pas de restitution fictive |
| AF13-T37 | Partage dataset vs clones indépendants nécessaires du modèle | Gains comptés séparément, isolation scientifique/technique préservée |
| AF13-T38 | Calcul local vs aller-retour device répété | Mesurer coût complet et équivalence du résultat, pas de gain déclaré sans essai |

Les épreuves 16–25 se rattachent aux contrats et interfaces actuels lorsque précisé ; les autres sont des tests de conception pour choix à venir. Pas de seuil scientifique nouveau.

## 6. Arbitrages à reprendre

AF13-01–08 : voir étude principale. Réemploi des références et opérations AF11/12 ; adapter accès et capacités ; composer les ressources et moyens de Pratique ; ne programmer des adaptateurs que pour les besoins prouvés ; qualifier extension de port/vues ; réviser les directives qui imposent des résultats finaux externes ou un descripteur peu utile ; déplacer les validations purement documentaires si justifié. Aucun retrait normatif ni choix de bibliothèque arrêté. Reprendre au chantier 2–4, puis 5–7. Le lot 1.4 doit repartir de ces conclusions, pas refaire un inventaire autonome des ressources.
