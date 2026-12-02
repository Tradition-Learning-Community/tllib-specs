# TL-RSRC-CPU-GPU-REG-001 — Régression sur CPU et GPU, sans TL

**Statut :** protocole de pré-implémentation, non normatif ; script expérimental autonome ; **première exécution CPU puis comparaison Kaggle CPU/T4 réalisées ; analyse publiée, portée limitée au prototype sans TL**.  
**Date :** 2 décembre 2026.  
**Dépôt :** `tllib-specs`, branche `docs/pre-implementation-design-additions`.

## 1. Question scientifique et frontières

**Question :** sur un même problème, une même architecture et les **mêmes données**, comment le choix CPU/GPU modifie-t-il le temps, les transferts, la mémoire mobilisée et les résultats numériques ? Quels coûts viennent de l'organisation informatique et non du modèle ou des informations disponibles ?

Cette étude mesure des mécanismes **informatiques sans Tradition Learning**. Elle ne constitue ni une septième famille opérationnelle (c'est une régression), ni une preuve de transformation d'un Disciple, ni un critère scientifique de développement d'une Tradition.

Elle prépare l'**Étude 5 — Conséquences architecturales pour tllib** sans imposer de GPU, d'API, de provider ni de changement aux contrats. Le `CapabilityId` d'un provider du runtime n'est pas automatiquement l'objet scientifique **Capacité**.

## 2. Hypothèses (non validées)

- **H1 : coûts fixes.** Sur un petit modèle, le lancement et le transfert GPU peuvent réduire ou annuler le bénéfice du parallélisme.
- **H2 : taille de charge.** À architecture constante, le rapport de temps CPU/GPU peut changer lorsque le nombre d'observations augmente ; aucune supériorité n'est présumée.
- **H3 : numérique.** Des données et poids initiaux identiques n'impliquent pas une égalité bit à bit des résultats CPU et GPU.
- **H4 : ressources différentes.** Durée, mémoire des tenseurs, mémoire du processus, transferts et énergie doivent être mesurés distinctement.

## 3. Problème, données et modèle

Le générateur est **inspiré**, mais **non identique octet par octet**, à la régression synthétique déjà étudiée le 15 novembre. Il estime le prix fictif d'une parcelle :

- `A` : niveau de superficie, entier dans `{1,2,3,4}` ;
- `R` : accès routier binaire ;
- `P` : indice parasite binaire, égal à `R` pour les 300 premières observations d'entraînement puis indépendant ;
- `y = 4 + 3 A + 5 R + 3 A R + bruit normal centré d'écart-type 0,8`, en milliers USD fictifs. Le générateur ne donne aucun effet causal propre à `P`.

Les trois entrées deviennent `((A-1)/3, R, P)`, et la cible d'entraînement `y/32`. Tous les tenseurs sont en `float32`. Les observations de test sont générées séparément, avec `P` indépendant. Le programme enregistre le SHA-256 des quatre tenseurs **CPU** (entrées et cibles, train et test). Dans chaque configuration, les deux appareils reçoivent ces mêmes tenseurs.

Le même modèle est construit sur CPU avant tout transfert, avec le même état initial pour chaque graine :

`Linear(3,64) → Tanh → Linear(64,64) → Tanh → Linear(64,1)` (**4 481 paramètres**), Adam `lr=0,01`, `weight_decay=0`, perte quadratique moyenne, entraînement **en lot complet**, sans arrêt adaptatif. Pas de précision mixte, pas de JIT et TF32 désactivé pour CUDA.

| Paramètre | Protocole de comparaison |
|---|---|
| Exemples d'entraînement | 1 600 et 32 768, deux conditions distinctes |
| Exemples test | 512 par condition |
| Nombre de mises à jour | 150 par répétition et appareil |
| Répétitions de référence à réaliser | 5 graines : 20261202 à 20261206 |
| Première exécution CPU documentée | 3 graines : 20261202 à 20261204 |
| CPU | 2 threads intra-op PyTorch, déclarés dans le résultat |
| Inférence | 50 passages sur les mêmes 512 exemples résidents sur l'appareil |
| Mode numérique | FP32, algorithmes PyTorch déterministes demandés, TF32 CUDA désactivé |

Les deux tailles `N` correspondent à deux réalisations du même générateur : la comparaison CPU/GPU est appariée **à l'intérieur de chaque taille**, pas entre les deux jeux. Cette expérience n'isole donc pas la quantité de données comme variable causale de qualité.

## 4. Règles de mesure et d'équité

1. **Comparer sur le même hôte** disposant de CPU et GPU, avec le même code, mêmes poids, données, graines, dtype et nombre de mises à jour. Comparer un CPU local à un GPU sur une autre machine ne suffit pas à attribuer un écart au dispositif.
2. **Échauffement :** effectuer cinq mises à jour hors mesure, **restaurer ensuite les poids initiaux** et recréer l'optimiseur avant le chronométrage des 150 mises à jour. Échauffer également l'inférence.
3. **CUDA asynchrone :** synchroniser CUDA avant et après les sections chronométrées, pour mesurer leur achèvement et non la seule soumission des calculs.
4. **Ordre :** alterner CPU et GPU selon les répétitions pour éviter de favoriser toujours le premier appareil ; signaler concurrence, gestion de puissance et conditions thermiques lorsque disponibles.
5. **Traçabilité :** conserver résultats par graine, machine, Python/PyTorch/NumPy, CPU, GPU, disponibilité CUDA, réglages, SHA-256 de données et poids initiaux. Ne pas confondre égalité des entrées et égalité bit à bit des sorties.
6. **Analyse :** conserver toutes les répétitions ; décrire médiane, minimum et maximum, puis écarts de qualité. Ne pas conclure sur un écart de temps isolé ni inventer un seuil scientifique TL.

### Instrumentation réalisée par `experiment.py`

| Mesure | Ce qu'elle signifie réellement |
|---|---|
| `train_s`, `step_ms` | Temps des 150 mises à jour, hors échauffement |
| `test_rmse_kusd`, `test_mae_kusd` | Qualité sur 512 exemples de test, en milliers USD fictifs |
| `inference_batch_ms` | Temps moyen par passage sur 512 entrées **déjà résidentes** sur l'appareil |
| `setup_s` et `host_to_device_transfer_s` | Construction du modèle et transfert initial des tenseurs, distingués |
| `process_rss_before_bytes` / `process_rss_after_bytes` | **Instantanés** de la RAM du processus entier ; **pas le pic** ni la mémoire propre au modèle |
| `gpu_peak_allocated_bytes` | Pic mémoire attribué aux tenseurs par l'allocateur PyTorch |
| `gpu_peak_reserved_bytes` | Pic réservé par l'allocateur PyTorch ; **pas la VRAM totale incluant le pilote** |
| Énergie, température, pic RSS CPU | **Non mesurés** : instrumentation externe nécessaire |

`end_to_end_partial_s` est une **somme partielle** des temps enregistrés ; elle **exclut** la génération des données, l'échauffement, la restauration et l'initialisation du contexte CUDA. Une mesure complète du démarrage à froid est un exercice séparé, non un résultat actuel.

## 5. Exécution reproductible

Dépendances pour **ce prototype uniquement** : Python, PyTorch, NumPy, `psutil` facultatif. Installer une distribution PyTorch avec prise en charge CUDA pour le test GPU. Ce ne sont **pas des dépendances de tllib**.

Depuis la racine de `tllib-specs`, sur **une seule machine CPU+GPU** :

```sh
python docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/experiment.py --devices cpu cuda --samples 1600 32768 --steps 150 --repeats 5 --threads 2 --inference-reps 50 --output cpu_gpu_resultats.json
```

Sans CUDA, vérifier seulement CPU :

```sh
python docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/experiment.py --devices cpu --samples 1600 32768 --steps 150 --repeats 3 --threads 2 --inference-reps 50 --output cpu_resultats.json
```

Le script **refuse** `--devices cuda` si CUDA est absent. En mode auto, il lance CPU et CUDA uniquement si disponibles et qualifie explicitement une exécution CPU seule de **partielle**. Les JSON de résultats restent des données expérimentales, **pas des contrats normatifs**.

**Contrôle d'appariement obligatoire :** pour le même couple `(n_train, seed)`, comparer `dataset_sha256` et `initial_weights_sha256` entre CPU et GPU ; vérifier aussi `steps`, `learning_rate`, `dtype` et les versions. Les écarts numériques des prédictions ne sont pas supposés nuls.

## 6. Ce qui a été exécuté et ce qui manque

- **Exécuté :** CPU, deux tailles, trois graines, 150 mises à jour, observations consignées dans [RESULTATS_INITIAUX.md](RESULTATS_INITIAUX.md).
- **Comparaison supplémentaire exécutée :** CPU et GPU Tesla T4 sur **le même hôte Kaggle**, deux tailles, cinq graines appariées, 150 mises à jour par répétition ; les vingt observations sont conservées dans [RUNS_KAGGLE_2026-12-02.csv](RUNS_KAGGLE_2026-12-02.csv) et analysées dans [ANALYSE_KAGGLE_2026-12-02.md](ANALYSE_KAGGLE_2026-12-02.md). Pour N=1 600, médianes CPU 0,300 s et GPU 0,312 s ; pour N=32 768, CPU 6,026 s et GPU 0,321 s (rapport des médianes 18,80). **Aucun essai TL ni tllib n'a été effectué.**
- **Toujours non mesuré :** énergie, vrai pic RAM CPU, consommation électrique, temps bout-en-bout à froid, essais sur du matériel modeste local en RDC.
- **Suite :** approfondir les tailles intermédiaires et les charges d'inférence dans une nouvelle étude versionnée, puis ajouter, séparément, instrumentation énergétique, pic RSS CPU et temps de démarrage à froid. Une étude de variabilité des threads CPU, de la précision ou des batchs doit être **distincte** pour ne pas modifier silencieusement le protocole.

## Étude complémentaire : qualité sous budget de temps identique

Le [protocole TL-RSRC-BUDGET-REG-002](budget_temps/README.md) est désormais préparé. Contrairement à la présente expérience (mêmes 150 mises à jour, temps comparés), il fixe des **budgets de 2 et 8 secondes** et compare le **nombre de mises à jour réalisées ainsi que l'erreur de prédiction**. Le notebook autonome Kaggle/Colab a été exécuté sur CPU et GPU Tesla T4 ; les **24 exécutions** de cette seconde expérience sont analysées dans [l'étude 002](budget_temps/ANALYSE_KAGGLE_2026-12-02.md) et les **12 paires** sont conservées dans [son CSV](budget_temps/PAIRES_KAGGLE_2026-12-02.csv). **Aucun apprentissage TL n'y est implémenté.**

## 7. Articulation conditionnelle avec l'architecture de tllib

| Observation à rechercher | Question de conception | Décision éventuelle **après preuve**, pas maintenant |
|---|---|---|
| Petits travaux efficacement réalisés sur CPU | Faut-il une dépendance GPU ? | Préserver l'exécution CPU lorsqu'elle couvre le contrat |
| Transferts dominants | Les frontières de buffers occasionnent-elles des copies ? | Profiler les adaptateurs avant tout élargissement d'`ArrayView` |
| Charge accélérable démontrée | Quel TLC-FC exige ou permet cette computation ? | Envisager un backend/provider explicite qualifié, sans mécanisme caché |
| Écarts de sortie CPU/GPU | Quelles tolérances et propriétés sont prescrites ? | Tester les oracles existants sans inventer une précision normative |
| Coût du contrôle de mémoire | Quels compteurs rendent compte du coût de tllib ? | Mesurer le coût des sondes et enrichir l'issue performance `tllib#12` |
| Matériel modeste / hors ligne | Quelles opérations doivent être réalisables localement ? | Tester l'installation, les dépendances et la portabilité ciblées |

Ce prototype **n'exécute aucun TLC-FC** et ne constitue aucune nouvelle Capacité scientifique de TL. Un succès PyTorch ne prouve pas un comportement scientifique du runtime C++20. Les statuts `structural_only` et `conditionally_executable` sont conservés ; aucune modification à `maths/`, `registry/`, `handoff/` ni `tllib`.

**Sources internes :** [expériences de régression sans TL](../sans_tl/01_regression/ETUDE_DETAILLEE.md), [apprentissage informé et conception](../../conception/APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md), [ADR-005](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/adr/ADR-005-arrays-memory-interop.md), [ADR-006](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/adr/ADR-006-runtime-registry-providers-dispatch.md), [issue performance #12](https://github.com/Tradition-Learning-Community/tllib/issues/12).  
**Méthodologie externe :** [PyTorch Benchmark](https://docs.pytorch.org/tutorials/recipes/recipes/benchmark), [CUDA synchronize](https://docs.pytorch.org/docs/stable/generated/torch.cuda.synchronize.html), [mémoire CUDA](https://docs.pytorch.org/docs/stable/notes/cuda.html), [reproductibilité](https://docs.pytorch.org/docs/stable/notes/randomness.html).
