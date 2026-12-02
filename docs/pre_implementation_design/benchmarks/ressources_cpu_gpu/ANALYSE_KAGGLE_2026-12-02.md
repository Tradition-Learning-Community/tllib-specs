# TL-RSRC-CPU-GPU-REG-001 — Analyse appariée Kaggle CPU / NVIDIA Tesla T4

**Statut : analyse de mesures effectivement exécutées le 2 décembre 2026 ; étude informatique **sans TL**, non normative.**  
**Protocole de référence :** [README.md](README.md) · **Mesures individuelles :** [RUNS_KAGGLE_2026-12-02.csv](RUNS_KAGGLE_2026-12-02.csv) · **Programme :** [experiment.py](experiment.py).  
**Source :** archive `TL_RSRC_CPU_GPU_COLAB_RESULTATS.zip` fournie par l'expérimentateur après exécution sous **Kaggle**. La copie binaire complète et son JSON brut demeurent hors du dépôt ; le CSV exact des 20 observations est publié ici.

## 1. Provenance, environnement, contrôles

- **Horodatage de début déclaré :** `2026-12-02T11:08:38.565214+00:00`.
- **Matériel déclaré :** Intel(R) Xeon(R) CPU @ 2.00GHz (4 processeurs logiques visibles), NVIDIA **Tesla T4**, RAM système déclarée 33 658 155 008 octets (environ 31,35 Gio). Le benchmark CPU utilise **2 threads** PyTorch, pas les quatre processeurs logiques.
- **Système et dépendances :** Linux `6.18.55+-x86_64`, Python `3.13.16`, PyTorch `2.11.0+cu130`, NumPy `2.1.3`, psutil `5.9.5`, CUDA runtime `13.0`.
- **Essai :** MLP `3→64→64→1` (Tanh, 4 481 paramètres), FP32, Adam `lr=0,01`, lot complet ; 150 mises à jour par répétition ; 512 exemples test ; `N=1 600` et `N=32 768` ; **cinq graines** `20261202..20261206` ; 20 exécutions en tout.
- **Appariement :** pour chaque paire `(N, graine)`, le CPU et le GPU ont les **mêmes SHA-256** d'entrées/cibles train-test, les **mêmes SHA-256** de poids initiaux, le même nombre de mises à jour et le même taux d'apprentissage. Les 20 clés `(N, graine, device)` sont uniques.
- **Données N=1 600 :** SHA-256 des tenseurs d'entraînement et de test concaténés `4541129e1235230118b3a53ffe78aad0588a8e8fde55dbe9f871ab22b6a1c5ea`.
- **Données N=32 768 :** `6b4d0b1354b8025957b5daf3d741fa29e4bf1025767ae86145bd3c97973a0b12`.
- **Identité du programme exécuté :** SHA-256 `46b2b1a6cae354a11210712c3599cbdef6e49f0b7da0ff9c50fb224e23e8271b` ; Git blob `45619bc7208690bf6cc446b52572ff92d22e34d5`. Correspondance contrôlée avec le script de l'archive et le script déjà publié.
- **Archive source complète :** SHA-256 `64fe0b3209fa3242a3a86529fc350ddee450c4f15402ba909f2b97edbe6318e6` ; **50 738 octets**, sept entrées ZIP ; intégrité ZIP vérifiée.
- **JSON brut dans l'archive :** SHA-256 `9cfbab0490df43f23aee0f10f0db0acc55f83fff25a81c631de46ad7a8b38a12`, **24 044 octets**.
- **CSV publié :** **copie byte-identique** de `tl_cpu_gpu_runs.csv` dans l'archive, blob Git `ca63c49ec7cff043cfc29aa29a5fd0e7898c2521`, 20 lignes de mesures.

Le protocole chronomètre **150 mises à jour après échauffement** (5 mises à jour hors mesure, puis poids et optimiseur réinitialisés). CUDA est synchronisé aux frontières chronométrées. Les entrées restent sur le device pendant l'entraînement et l'inférence. L'ordre CPU/GPU alterne suivant les répétitions. Les mesures restent influencées par l'environnement partagé Kaggle, la fréquence et l'ordonnancement effectifs, non contrôlés.

## 2. Résultats de performance

### 2.1. Médians, sur 5 graines

| Nombre d'observations | Médiane CPU (150 mises à jour) | Médiane GPU (150 mises à jour) | CPU/GPU : rapport des médianes |
|---:|---:|---:|---:|
| 1 600 | **0,300179 s** | **0,312056 s** | **0,96194×** |
| 32 768 | **6,025861 s** | **0,320552 s** | **18,79840×** |

Une valeur supérieure à 1 du rapport `temps CPU / temps GPU` signifie que le GPU est plus rapide. Le rapport des médianes n'est pas la médiane exacte des rapports **appariés** ; les conclusions concordent ici.

### 2.2. Rapports appariés par graine

| Graine | CPU/GPU, N=1 600 | CPU/GPU, N=32 768 |
|---:|---:|---:|
| 20261202 | 0,905× | 18,511× |
| 20261203 | 0,960× | 18,801× |
| 20261204 | 0,943× | 18,436× |
| 20261205 | 1,088× | 19,112× |
| 20261206 | 1,089× | 19,928× |
| **Médiane appariée** | **0,960×** | **18,801×** |

**Observation O1 :** sous cette petite charge, le CPU gagne 3 répétitions sur 5 et le GPU 2 sur 5. La différence médiane d'environ 4 % est **modeste et non robuste** aux fluctuations observées. Ne pas déclarer le GPU systématiquement inférieur.

**Observation O2 :** sous cette plus grande charge, le GPU gagne les cinq répétitions ; son avantage apparié varie entre **18,44× et 19,93×**. C'est une accélération observée du **calcul d'entraînement PyTorch**, sur ce matériel, et non une accélération constatée de tllib.

**Interprétation limitée :** ce contraste est compatible avec des frais de lancement/ordonnancement GPU relativement importants sur de petits travaux et un parallélisme plus utile sur le grand lot. Le protocole **ne mesure pas isolément** le lancement de chaque kernel, la bande passante, l'occupation GPU ni la contribution des différentes opérations ; l'attribution précise reste une hypothèse instrumentale.

**Aucune taille de bascule CPU/GPU n'est démontrée** : deux valeurs de N ne suffisent pas à localiser le point de croisement ou établir une loi de performance.

### 2.3. Qualité numérique

| Nombre d'observations | RMSE médiane CPU | RMSE médiane GPU | Écart maximum absolu, CPU/GPU appariés |
|---:|---:|---:|---:|
| 1 600 | 0,877013743 kUSD | 0,877013922 kUSD | 0,000000298 kUSD |
| 32 768 | 0,875169337 kUSD | 0,875169814 kUSD | 0,000000477 kUSD |

Les RMSE sont presque identiques pour les mêmes graines (écarts d'au plus environ **0,00048 USD fictif**, compte tenu des unités). **Observation O3 :** aucune différence substantielle de qualité n'a été observée dans **cet essai**. Cela ne prouve pas une identité bit à bit ni une équivalence générale de toute computation CPU/GPU. Les différences de qualité entre les tailles ne doivent pas être attribuées simplement au matériel : le générateur et la condition expérimentale changent avec N.

### 2.4. Inférence, transferts, mémoire

| Mesure médiane | 1 600 | 32 768 |
|---|---:|---:|
| Inférence CPU : un passage sur 512 entrées résidentes | **0,160 ms** | **0,165 ms** |
| Inférence GPU : même opération | **0,494 ms** | **0,465 ms** |
| Inférence : ratio GPU/CPU en temps | 3,10× | 2,81× |
| Transfert initial vers GPU des tenseurs train/test | 0,181 ms | 0,353 ms |
| Mémoire GPU allouée au pic selon l'allocateur PyTorch | **66,66 Mio** | **97,69 Mio** |

**Observation O4 :** l'inférence en petit lot de ce MLP est ici plus rapide sur CPU, **même lorsque les entrées sont déjà résidentes sur GPU**. Ce test ne mesure donc pas une chaîne de traitement de données depuis l'hôte jusqu'au résultat final.

**Observation O5 :** l'empreinte allouée mesurée augmente avec la charge. Elle **ne comprend pas** toute la VRAM effectivement occupée (contexte CUDA, pilote et autres usages). Les instantanés RSS du processus Python ne constituent **ni la consommation CPU propre au calcul ni un pic RAM** ; ils ne sont pas interprétés comme un bilan CPU/GPU comparable.

**Non mesurés :** consommation d'énergie, température, fréquences, occupation GPU, temps de démarrage complet à froid, pic RSS CPU et performance sur machines à faibles ressources.

Le champ `end_to_end_partial_s` dans le JSON est une somme **partielle** qui exclut la génération des données, l'échauffement et la restauration, ainsi que des coûts de démarrage du contexte GPU. Il ne remplace pas une mesure complète du temps jusqu'au résultat.

## 3. Ce que cette expérience démontre — et ne démontre pas

**Démontré dans les conditions de l'essai :**
1. L'appariement CPU/GPU est réalisé à données, poids initiaux, architecture, paramètres d'optimisation et nombre de mises à jour identiques.
2. La charge de 32 768 exemples offre un avantage net au GPU T4 sur les cinq répétitions d'entraînement ; la charge de 1 600 n'offre pas d'avantage GPU robuste.
3. La RMSE reste presque égale entre les deux dispositifs pour les conditions observées.
4. Les temps d'inférence et les transferts doivent être distingués du temps d'entraînement ; les métriques mémoire ont des périmètres différents.

**Non démontré :** avantages de TL, évolution de schèmes, transformation scientifique du Disciple, formation d'une Tradition, efficacité énergétique, seuil général de sélection CPU/GPU, supériorité d'un backend, exigence normative nouvelle de `tllib` ou gain d'une opération TLC-FC. Il s'agit d'un **MLP PyTorch sans TL**, pas du moteur C++20 de tllib.

## 4. Étude 5 — Conséquences architecturales pour tllib (candidates, non décidées)

Les sources déjà en vigueur dans `tllib` restent l'autorité d'architecture produit : [ADR-005 : arrays/mémoire](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/adr/ADR-005-arrays-memory-interop.md) ; [ADR-006 : runtime/providers](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/adr/ADR-006-runtime-registry-providers-dispatch.md) ; [inventaire scientifique et numérique](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/SCIENTIFIC-DATA-TRACEABILITY.md). Cette expérience ne modifie aucune de ces décisions.

| Domaine | Réalité existante vérifiée dans tllib | Conséquence à **tester**, pas à imposer |
|---|---|---|
| **Instrumentation** | Issue de performance [#12](https://github.com/Tradition-Learning-Community/tllib/issues/12) ; moteur natif et bindings séparables | Définir des expériences C++ natif / API Python, séparer calcul, conversion, copie, chargement, allocations et temps total ; mesurer le coût de l'instrumentation |
| **Ressources** | `ExecutionContext` possède cancellation, deadline, executor explicite, options et correlation_id ; **pas de champ GPU dédié** constaté dans son code | Étudier la représentation de contraintes de calcul/mémoire **seulement** sur cas d'usage source et sans confondre avec la Capacité scientifique TL |
| **Interop numérique** | `ArrayView` actuel : vue CPU 1D/2D non-owning ; `int32`/`float64` ; copie hors API ; DLPack/GPU différés par ADR-005 | Tester les copies effectives et les durées de la frontière NumPy/buffer et C++ ; ne pas élargir `ArrayView` au GPU sur la seule base du benchmark PyTorch FP32 |
| **Providers** | Ports et enregistrements explicites via `CapabilityId`, sans sélection implicite d'un device | N'étudier un provider accélérateur que pour une **opération scientifique et un contrat existants** qui le justifient ; pas de provider CUDA/TL inventé |
| **Portabilité** | C++20 et API Python partageant un moteur scientifique ; CI et tests de conformité distincts | Vérifier le fonctionnement CPU-only, la disponibilité des dépendances, les erreurs de capacité manquante et la reproduction sur configurations réellement visées |

**Critères de décision proposés pour la suite (non scientifiques TL) :**
- Démontrer un besoin à partir d'une opération TLC-FC réellement exécutable ou conditionnellement exécutable et de ses **préconditions**, pas d'un scénario générique.
- Comparer au moins une baseline native du moteur C++20 avec l'appel Python associé ; conserver le même travail et le même oracle numérique avant de conclure à un surcoût d'interface.
- Distinguer un éventuel gain de calcul du coût complet des transferts et du cycle de vie des ressources.
- Tester les cas négatifs (ressource absente, dtype/shape invalide, durée de vie et aliasing des buffers) ; conserver les erreurs et contraintes prescrites.
- N'introduire **aucun** backend GPU, opérateur TL, seuil automatique, mesure d'énergie fictive ou obligation supplémentaire à partir de ces vingt mesures.

## 5. Prochaines mesures utiles

1. Compléter sur Kaggle **la granularité du même essai** : tailles intermédiaires (à protocole et code versionnés séparément), batches d'inférence plus grands, temps bout-en-bout à froid, puis expliciter les seuils de comparaison. Une courbe continue CPU/GPU n'est pas inférable des deux tailles actuelles.
2. Si disponible, relever séparément l'énergie et la puissance sur un hôte dont les compteurs sont accessibles ; éviter les extrapolations à partir du seul temps.
3. Ouvrir ensuite un **benchmark distinct de tllib** (C++ natif et bindings Python), apparié aux TLC-FC concernés et à l'instrumentation existante : aucune comparaison TL/ML ou gain de tllib n'a été réalisée ici.

**Périmètre de publication :** nouveau relevé d'expérience et analyse dans `docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/` sur la branche de design ; aucun changement de `maths/`, `registry/`, `handoff/`, de la branche `main` ou du dépôt `tllib`.
