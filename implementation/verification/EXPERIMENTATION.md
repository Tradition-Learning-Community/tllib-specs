# Expérimentation, performance et frugalité
> Spécification de réalisation consolidée ; orientations de conception adoptées, interfaces et preuves produit à qualifier. Baselines : conception `f6a61247f18faafe2989f325b5c0ac1b42927754`, produit `ee41bfcb73621f297c805ae0249d5fd5dc535204`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`. Aucun test produit exécuté dans ce lot. Les contrats et acceptances du snapshot ont priorité ; les résultats historiques ne sont pas des preuves de réalisation.

## 1. Ce que les études établissent

Séparer microbenchmarks de composants, intégration du produit et expérience scientifique sur un système TL. Les essais P01–09 sont des oracles/fixtures indépendants du futur moteur ; les simulations S1–6 sont documentaires ; les expériences synthétiques de novembre/décembre sont sans TL. Aucun ne permet d'annoncer une économie due à TL, une robustesse établie, une qualification de Disciple ou une Tradition.

| Essai historique | Résultat et usage | Limite |
|---|---|---|
| P01 | OpenBLAS optimisé env. 3–4× la boucle sur n=12/128/512 ; LAPACK triangle, spectre 0,3,3 | BLAS de référence plus lent ; aucun seuil de bascule, ABI/licence à vérifier. |
| P02 | Chemin n=4096 : dense 134217728 octets vs CSR 163820 ; matvec 4,341036 vs 0,011087 ms | Stockage du support, pas RSS ni construction ; spectre/résidu sur modèle concret. |
| P03 | Odeint x'=-x, x0=1, t=2, erreur 2,12511e-11 en 43 pas | Fixture analytique, pas une preuve REGULATION. |
| P04 | Noyau stationnaire par morceaux, 5000 pas : somme 12,053686 ms, récurrence 1,016603 ms ; écart 8,326673e-16 ; signal 40000 octets vs accumulateur 8 | Ne pas substituer à MEMORY-004 adaptatif ni généraliser au stockage total. |
| P05 | n=32 : opérateur dense 8388608 octets vs 16384, action ~22× ; dense préconstruit plus rapide à n=8 | Modèle factorisé concret ; jointure fibrée de fixture, non preuve générale. |
| P06 | 8 MiB NumPy/Torch CPU : DLPack adresse partagée, clone distinct ; 0,001182 vs 0,408506 ms | Pas GPU, stream, ni bridge produit. Vérifier owner/lifetime. |
| P07 | SciPy linprog/HiGHS : x=1,y=0, objectif 1 ; x+y>=3 infaisable dans la fixture | Pas un opérateur FAIRNESS ni qualification native. |
| P08 | Fixture effets/réconciliation | Pas de véritable state/runtime produit. |
| P09 | Consommateur CMake indépendant, deux ressources, sans Python | Oracle de montage, ne pas copier une seconde bibliothèque. |

Les fichiers, scripts, sorties et sources d'origine sont conservés au corpus épinglé, pas reproduits ici.

## 2. Études sans TL à réutiliser

Six familles synthétiques : régression (1600, RLS/arbre/petit réseau), classification (3200, logistique/BernoulliNB/arbre/MLP), clustering (KMeans/MiniBatch/GMM/DBSCAN), génération (uni/bi/tri/4-gram et petit réseau), représentation (PCA/IncrementalPCA/NMF/autoencodeur/contrastif), décision (Q-learning/Expected SARSA/DynaQ/DQN), 3200 pour chacune des cinq dernières. Conserver les protocoles et unités propres, ne pas assimiler clusters à cohortes, features à schèmes, reward à Valeurs, argmax à décision communautaire, modèle génératif à Tradition. L'archive ETUDE_SIX_FAMILLES_SANS_TL.zip (91 fichiers, SHA256 fd2e9d48fc4f9935c7808454a93ac582f12faaac335c494af24db3eb1be04b38) n'est pas dans le dépôt : récupérer l'original et vérifier ses empreintes avant toute reproduction, plutôt que reconstruire des données de manière conjecturale.

CPU-only 2 décembre : 150 mises à jour, 3 graines, deux tailles, médianes 0,1676/4,3983 s ; CUDA absente. Kaggle REG001, 20 runs/5 graines, même données et initialisation par paire, FP32, MLP 3→64→64→1, Adam 0,01, 150 updates, CPU Xeon 2 threads vs T4 : N1600 0,300179/0,312056 s (médiane des ratios 0,960×) ; N32768 6,025861/0,320552 s (18,801×). Les petites inférences 512 étaient plus rapides CPU (0,160/0,165 ms vs GPU 0,494/0,465). Ne pas déclarer une bascule générale ou un gain énergétique. RSS relevée et mémoire GPU allouée ne sont pas le pic total.

REG002, 24 runs, 12 paires, 3 graines, budgets 2 et 8 s, dépassement jusqu'à 0,03623 s, CPU exact inconnu :

| N/budget | Updates CPU/GPU | RMSE CPU/GPU |
|---|---:|---:|
| 1600/2 s | 1073/959 | 0,811704/0,811689 |
| 1600/8 s | 4249/3794 | 0,825107/0,811407 |
| 32768/2 s | 53/931 | 2,076738/0,793921 |
| 32768/8 s | 213/3798 | 0,829499/0,794551 |

Des inversions de performance existent par graine ; dernière itération, pas sélection sur validation ; mesures excluant transfert, warm-up et évaluation, énergie non mesurée. Pas de conclusion de surapprentissage à partir de ces écarts seuls. Les CSV et scripts, leurs hashes et unités exactes restent la référence.

## 3. Protocole de mesure du produit (#12, PD16)

Avant optimisation, fixer charge, environnement, compilateur/options, backend/version, threads, dispositif, dtype, shapes/strides, graine, échauffement, synchronisation, nombre de répétitions. Vérifier l'oracle et les erreurs avant chronométrage. Rapporter distribution des mesures, temps total, allocations/copies, taille et durée de vie des supports, RSS/pics si mesurables, transferts, sérialisation et réconciliation. Comparer baseline, variante et résultats scientifiques ; pas de seuil numérique arbitraire. Les dépendances candidates (BLAS/LAPACK, Eigen, Odeint, solveurs, formats, interop) ne deviennent pas obligatoires par un benchmark. Tests de compatibilité, licence, maintenance, offline et gain pertinent avant décision.

## 4. Recherche comparative TL (PD12)

Comparer A : classique ; B : classique informé avec réemploi des mêmes connaissances/moyens autorisés ; C : système TL réellement constitué et opérant. La différence B–C est indispensable pour isoler un éventuel effet propre à TL ; A–C seul mélange avantages d'information et mécanisme. Fixer question, hypothèse et critères avant mesure ; appariement données, modèles, initialisation, split et graines, contrôles de fuite, ablations et limites. Mesurer à budget identique et à qualité cible identique ; inclure constitution, ressources, maître/provider/préentraînement, sélection, observations, évaluations, transmission, conservation/reprise et intervention. Mesurer les coûts transférés, pas seulement le calcul du Disciple. Choisir critères externes appropriés à la tâche, définir portée, incertitude et comparabilité ; ne pas transformer un gain de score en qualification scientifique. Le système vivant peut avoir des cohortes/branches non synchronisées. Les acquis et leur conservation ne sont attestés que par observations et conditions scientifiques. Résultats négatifs ou non concluants conservés.

## 5. Routage des 93 constats documentaires

Un rattachement principal par identifiant de constat dans son registre d'origine ; 13+12+14+16+18+20=93. Les 230 événements sont historiques/documentaires. Les E/V ci-dessous orientent les contre-épreuves et ne font pas de chaque constat un défaut ou un test réussi. Lire le registre exact avant de rédiger l'assertion. F01–F13 sont les IDs locaux du premier registre.

| Simulation | Constats source | Épreuves / parcours | Périmètre de contre-épreuve |
|---|---|---|---|
| 1 | F01, F06, F07, F08, F10 | E06–08/13/23/26 ; V01/04/07 | Qualifications et acquis |
| 1 | F02, F03, F04, F05, F09 | E05/15–17/23–25 ; V01/02/05 | Ports, alias, contexte, effets |
| 1 | F11, F12 | E21/34–35 ; V07 | Continuité |
| 1 | F13 | E22/29–31 ; V06 | Coûts |
| 2 | SIM2-F01, SIM2-F06, SIM2-F07, SIM2-F08, SIM2-F10 | E06–08/13/23/26 | Observabilité et science |
| 2 | SIM2-F04, SIM2-F05, SIM2-F09, SIM2-F11 | E03/08/15–19/25 | Ports, temps et effets |
| 2 | SIM2-F02, SIM2-F12 | E29–31 ; V06 | Causalité/mesures |
| 2 | SIM2-F03 | E21/31 | Archive |
| 3 | SIM3-F01, SIM3-F02, SIM3-F03, SIM3-F06, SIM3-F08, SIM3-F12, SIM3-F13 | E06–08/13/23/26 | Groupes, k, labels, mesures |
| 3 | SIM3-F04, SIM3-F11 | E08/15–17/25 | Ports et partage |
| 3 | SIM3-F05, SIM3-F07, SIM3-F14 | E14/29–31 | Audit/causalité |
| 3 | SIM3-F09, SIM3-F10 | E20–21/31 | Sondes DBSCAN, archive |
| 4 | SIM4-F01, SIM4-F12, SIM4-F13, SIM4-F14 | E06–08/13/23 | Modèle, acteur, patrimoine |
| 4 | SIM4-F02, SIM4-F03, SIM4-F09, SIM4-F10, SIM4-F11 | E03/15–18/21/25/34–35 | Base/tokenizer/adapter, concurrence, licence |
| 4 | SIM4-F04, SIM4-F05 | E08/10/14 | Logits et multi-token |
| 4 | SIM4-F06, SIM4-F07, SIM4-F08, SIM4-F15, SIM4-F16 | E14/22/29–31 | Causalité, oubli, coût |
| 5 | SIM5-F01, SIM5-F02, SIM5-F09, SIM5-F10, SIM5-F14, SIM5-F15 | E06–08/13/23/26 | Reward et Valeurs, autorité |
| 5 | SIM5-F03, SIM5-F04, SIM5-F05, SIM5-F06, SIM5-F07, SIM5-F08, SIM5-F18 | E14/18/22/29–31 | Exogène, simulation, budget |
| 5 | SIM5-F11, SIM5-F12, SIM5-F13 | E15–19/25/34 | RL, effets, alias |
| 5 | SIM5-F16, SIM5-F17 | E21/31 | Originaux et présentation |
| 6 | SIM6-F01, SIM6-F02, SIM6-F03, SIM6-F12, SIM6-F13, SIM6-F14, SIM6-F15 | E03/08/16–18/20–21/25/34 | Espaces, axes, versions, reprise |
| 6 | SIM6-F04, SIM6-F05, SIM6-F06, SIM6-F07, SIM6-F08, SIM6-F10, SIM6-F11, SIM6-F19 | E13/14/23/29–31 | Refit, augmentation, fuite, ratios |
| 6 | SIM6-F16, SIM6-F17, SIM6-F20 | E06–07/13/23 | Science, héritage, schèmes |
| 6 | SIM6-F09, SIM6-F18 | E21/31 | Sonde et archive |

Conserver en particulier les réserves DBSCAN (deux compteurs différents), les originaux d'expérience non accessibles, la formule probe_geometry_stability non disponible, le défaut de présentation t550, les comparaisons Qwen/LoRA non équivalentes, les changements de coordonnées après refit, et la confusion cause/observation. Aucun remplacement par une valeur inventée. Les rapports de mesure doivent citer la preuve, la commande, les entrées/hashes, le commit, le résultat et les exclusions.

## Réception séparée des niveaux de fonctionnement

Les mesures se préparent sur les moyens internes, les mécanismes intégrés et les parcours de l'utilisateur, sans confondre les niveaux. C06 peut éprouver un calcul local, une vue, une résolution ou un port avec un banc isolé dès que sa frontière est définie ; un double mesure uniquement le coût de ce banc. Mesurer ensuite l'intégration réelle (calcul, allocations, copies, dispatch, callbacks, synchronisation, préparation/capture et installation) puis, sur des tâches identiques, l'effet du système TL comparativement aux références sans TL. Conserver budgets, données, moyens hérités, graines, versions et échecs. Un parcours documentaire ou un mock Python ne fournit ni coût de l'opération native réelle ni preuve de gain TL. Ne pas transformer les six familles en six moteurs.

Les 93 constats et les 236 cas préparatoires demeurent distincts ; [EPREUVES.md](EPREUVES.md) facilite la sélection des contre-épreuves, CONFORMANCE rattache les acceptances exactes et le programme précise les prérequis d'intégration. Les résultats de performance peuvent justifier une adaptation de représentation ou de backend, jamais une modification silencieuse des conditions scientifiques.

## Sources préservées
- [INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md)
- [01_SIMULATION_INTEGRALE_IMMOBILIERE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/01_SIMULATION_INTEGRALE_IMMOBILIERE.md)
- [02_SIMULATION_INTEGRALE_CLASSIFICATION_IMAGES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/02_SIMULATION_INTEGRALE_CLASSIFICATION_IMAGES.md)
- [03_SIMULATION_INTEGRALE_CLUSTERING.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/03_SIMULATION_INTEGRALE_CLUSTERING.md)
- [04_SIMULATION_INTEGRALE_GENERATION_TRANSFERT_LEARNING.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/04_SIMULATION_INTEGRALE_GENERATION_TRANSFERT_LEARNING.md)
- [05_SIMULATION_INTEGRALE_DECISION_POLITIQUE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/05_SIMULATION_INTEGRALE_DECISION_POLITIQUE.md)
- [06_SIMULATION_INTEGRALE_APPRENTISSAGE_REPRESENTATIONS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/06_SIMULATION_INTEGRALE_APPRENTISSAGE_REPRESENTATIONS.md)
- [README.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/README.md)
- [INTERACTIONS_COMPOSITION_SIMULATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/etudes_transversales/INTERACTIONS_COMPOSITION_SIMULATION.md)
- [ANALYSE_KAGGLE_2026-12-02.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/ANALYSE_KAGGLE_2026-12-02.md)
- [README.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/README.md)
- [RESULTATS_INITIAUX.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/RESULTATS_INITIAUX.md)
- [RUNS_KAGGLE_2026-12-02.csv](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/RUNS_KAGGLE_2026-12-02.csv)
- [ANALYSE_KAGGLE_2026-12-02.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/budget_temps/ANALYSE_KAGGLE_2026-12-02.md)
- [PAIRES_KAGGLE_2026-12-02.csv](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/budget_temps/PAIRES_KAGGLE_2026-12-02.csv)
- [README.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/budget_temps/README.md)
- [experiment.py](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/experiment.py)
- [CHRONOLOGIE_COMPLETE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/01_regression/CHRONOLOGIE_COMPLETE.md)
- [ETUDE_DETAILLEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/01_regression/ETUDE_DETAILLEE.md)
- [FICHIERS_ORIGINAUX_SHA256.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/01_regression/FICHIERS_ORIGINAUX_SHA256.md)
- [CHRONOLOGIE_COMPLETE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/02_classification/CHRONOLOGIE_COMPLETE.md)
- [ETUDE_DETAILLEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/02_classification/ETUDE_DETAILLEE.md)
- [FICHIERS_ORIGINAUX_SHA256.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/02_classification/FICHIERS_ORIGINAUX_SHA256.md)
- [CHRONOLOGIE_COMPLETE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/03_clustering/CHRONOLOGIE_COMPLETE.md)
- [ETUDE_DETAILLEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/03_clustering/ETUDE_DETAILLEE.md)
- [FICHIERS_ORIGINAUX_SHA256.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/03_clustering/FICHIERS_ORIGINAUX_SHA256.md)
- [CHRONOLOGIE_COMPLETE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/04_generation/CHRONOLOGIE_COMPLETE.md)
- [ETUDE_DETAILLEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/04_generation/ETUDE_DETAILLEE.md)
- [FICHIERS_ORIGINAUX_SHA256.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/04_generation/FICHIERS_ORIGINAUX_SHA256.md)
- [CHRONOLOGIE_COMPLETE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/05_representation/CHRONOLOGIE_COMPLETE.md)
- [ETUDE_DETAILLEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/05_representation/ETUDE_DETAILLEE.md)
- [FICHIERS_ORIGINAUX_SHA256.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/05_representation/FICHIERS_ORIGINAUX_SHA256.md)
- [CHRONOLOGIE_COMPLETE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/06_politique_decision/CHRONOLOGIE_COMPLETE.md)
- [ETUDE_DETAILLEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/06_politique_decision/ETUDE_DETAILLEE.md)
- [FICHIERS_ORIGINAUX_SHA256.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/06_politique_decision/FICHIERS_ORIGINAUX_SHA256.md)
- [ETUDE_COMPLETE_SIX_FAMILLES_SANS_TL.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/ETUDE_COMPLETE_SIX_FAMILLES_SANS_TL.md)
- [PROVENANCE_SHA256.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/PROVENANCE_SHA256.md)
- [README.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/benchmarks/sans_tl/README.md)
- [experiments.py](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/03_qualification_reemploi/spikes/experiments.py)
- [factorized.json](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/03_qualification_reemploi/spikes/factorized.json)
- [factorized.py](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/03_qualification_reemploi/spikes/factorized.py)
- [native.cpp](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/03_qualification_reemploi/spikes/native.cpp)
- [native.txt](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/03_qualification_reemploi/spikes/native.txt)
- [openblas.txt](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/03_qualification_reemploi/spikes/openblas.txt)
- [results.json](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/03_qualification_reemploi/spikes/results.json)
- [effects.cpp](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/spikes/effects.cpp)
- [effects.txt](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/spikes/effects.txt)
- [p09.txt](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/spikes/p09.txt)
- [run_p09.sh](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/spikes/run_p09.sh)

### Raccord final : calibration et cinq axes de frugalité

Les axes A–E de l'étude sont transversaux au fonctionnement intégré : efficacité en données/investigation, transmission computationnelle, apprentissage orienté, frugalité computationnelle, capitalisation progressive. Ils ne sont ni des modes scientifiques autonomes ni cinq moteurs. Le domaine 33 porte 32 obligations à préparer dans les cartes selon le travail ; LD-T01–28 sont des cas de design, non des acceptances nouvelles.

Les huit paramètres structurants étudiés au chapitre 25 : intensité de Mission (engagement/rétention/attraction/cohésion), densité communautaire (relations/entraide), pression environnementale (changements et menaces/opportunités), taux d'adaptation (amplitude/fréquence/délai/innovations reconnues), résistance (rupture/récupération/survie), reproduction (transmetteurs reconnus et temps de génération), sensibilité aux seuils (zones de transition), temps de maturation (parcours et accès à maîtrise). Ces repères ne fixent aucune valeur, unité, identité avec R_eff, fonction de coût ni solveur. Les paramètres peuvent être fixés par contrat, fournis pour une portée, empiriquement estimables, non définis, ou purement techniques. Conserver provenance, référence/occurrence, contexte, version, méthode, observations, unité si définie et limites ; ne pas présumer l'identifiabilité. Calibration scientifique ≠ apprentissage de paramètres de modèle ≠ décision de régulation. Ne pas modifier une constante contractuelle, ni estimer une quantité non définie par une valeur commode. Reprendre les 28 cas LD-T dans leurs assertions exactes lors des cartes concernées.

Sources de ce raccord ciblé : [FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md).

### Raccord R1 — portée des sondes historiques

Les six expériences de référence sur des algorithmes de petite taille et de longues suites d'observations servent à étudier la constitution et l'évolution des contenus accessibles, non à établir une performance industrielle. Dans un protocole qui examine des schèmes, conserver aussi les relations stables accessibles aux instants choisis, pas seulement les deltas ; préciser la nature de la sonde, le modèle et ses limites selon REPRESENTATIONS. Le résultat d'une sonde, la décodabilité, la causalité et la maturation TL restent des conclusions différentes. La conservation des scripts et états disponibles ne prouve ni exhaustivité des observations internes ni reproductibilité tant que l'archive exacte et ses dépendances n'ont pas été vérifiées.
