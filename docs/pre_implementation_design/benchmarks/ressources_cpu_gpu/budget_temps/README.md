# TL-RSRC-BUDGET-REG-002 — Qualité de régression à budget de temps identique, CPU/GPU

**Statut :** protocole préparatoire, non normatif, sans TL. **Notebook Kaggle/Colab préparé et testé en mode CPU réduit ; comparaison CPU/GPU complète non exécutée.**  
**Date :** 2 décembre 2026.  
**Étude antérieure :** [TL-RSRC-CPU-GPU-REG-001](../README.md) et [analyse des mesures Kaggle](../ANALYSE_KAGGLE_2026-12-02.md).

## Objet

La première étude a gardé **150 mises à jour identiques** entre CPU et GPU et a mesuré le temps. Celle-ci garde un **budget de temps identique** et mesure le nombre de mises à jour terminées et la qualité du modèle obtenu. Il s'agit de deux questions distinctes. Le budget est un temps d'exécution locale et **non** une mesure de consommation énergétique, de coût monétaire ou de qualité scientifique TL.

**Questions :**
1. Combien de mises à jour CPU et GPU réalisent-ils pendant le même budget ?
2. La différence de nombre de mises à jour produit-elle une différence mesurable d'erreur de prédiction sur des données de test tenues à l'écart ?
3. Le lien entre davantage de calcul et meilleure qualité change-t-il selon la taille des données et le temps disponible ?

Cette étude est **sans Tradition Learning** ; aucun Maître, Disciple, Communauté, opération TLC-FC ni Tradition n'est implémenté ou évalué. Ne pas interpréter ses résultats comme des bénéfices TL.

## Paramètres préenregistrés

| Paramètre | Choix |
|---|---|
| Problème | Régression synthétique d'estimation de parcelles ; mêmes générateur, transformation des entrées et mécanisme de bruit que l'expérience 001 |
| Données d'entraînement | N=1 600 et 32 768, conditions distinctes |
| Test | 512 observations tenues à l'écart par condition |
| Architecture | MLP 3→64(tanh)→64(tanh)→1, soit 4 481 paramètres |
| Optimiseur | Adam, lr=0,01, FP32, lot complet |
| Budgets de calcul | 2 et 8 secondes d'entraînement par appareil |
| Répétitions | 3 graines, 20261202 à 20261204 |
| CPU | 2 threads intra-op PyTorch |
| Appariement | Pour (N, graine, budget), mêmes données, poids initiaux, modèle et paramètres sur CPU/GPU |
| Contrôle GPU | CUDA synchronisé **après chaque mise à jour** avant mesure et décision d'arrêt |

L'échauffement (5 mises à jour) est exclu du chronométrage, puis poids et optimiseur sont remis à l'état initial. Pour chaque couple (N, graine, budget), une exécution indépendante commence donc au même point. Les données sont gardées résidentes sur le dispositif pendant l'entraînement. Le chronomètre exclut génération des données, transfert initial, échauffement, restauration et évaluation.

**Borne du budget :** le programme arrête l'entraînement après la première mise à jour terminée dont le temps mesuré atteint ou dépasse le budget. Un **dépassement égal au coût de la dernière mise à jour, au maximum**, est possible. La durée effective et le dépassement sont enregistrés et doivent être contrôlés avant toute affirmation d'équité budgétaire.

**Limitation spécifique :** synchroniser CUDA après chaque mise à jour est une décision de mesure garantissant une comptabilité simple des travaux achevés ; elle peut dégrader les performances par rapport à une exécution GPU optimisée et ne doit pas devenir une règle de runtime tllib. L'ordonnancement et la puissance d'une plateforme Kaggle/Colab restent des facteurs non contrôlés.

## Indicateurs et analyse

- `steps_completed` et `updates_per_s` pour constater la quantité de calcul réalisée.
- `elapsed_train_s`, `overshoot_s` pour vérifier la réalité du budget.
- `test_rmse_kusd`, `test_mae_kusd` pour la qualité de prédiction sur observations inédites.
- `train_rmse_kusd` pour distinguer éventuellement une adaptation à l'entraînement d'une amélioration de généralisation.
- SHA-256 des données et des poids initiaux pour chaque couple d'exécutions.
- Mémoire GPU allouée par PyTorch **sans extrapolation à toute la VRAM** ; énergie non mesurée.

Analyser les **paires CPU/GPU** graine par graine, puis médianes et dispersion. Une différence de temps ou de nombre de mises à jour ne constitue pas une amélioration de la qualité du modèle. Trois répétitions restent exploratoires ; elles ne démontrent pas des généralisations statistiques.

## Exécution et archivage

Un **notebook Python autonome Kaggle/Colab** implémente le protocole, affiche les comparaisons, et exporte un ZIP `TL_RSRC_BUDGET_002_RESULTATS.zip` contenant `resultats_complets.json`, `mesures_individuelles.csv`, `paires_cpu_gpu.csv`, `programme_experience.py` et `README.txt`. Le notebook est remis comme artefact téléchargeable à l'expérimentateur ; **il n'est pas encore versionné dans le dépôt au moment de cette rédaction**. La source exécutable complète et les empreintes seront conservées avec les résultats reçus avant toute validation comparative.

**Vérification locale effectivement réalisée :** contrôle de syntaxe de toutes les cellules ; test de bout en bout du notebook avec N=80, budget 0,1 seconde et CPU uniquement, jusqu'à la création de l'archive ZIP. **Ce test réduit ne constitue pas une exécution du protocole préenregistré.** Aucune exécution CUDA de l'étude 002 n'est revendiquée.

## Conséquences architecturales pour tllib — seulement après mesures

L'étude pourrait éclairer les choix de mesure de ressources et la séparation des budgets de calcul du runtime. Elle ne permet pas d'exiger un support GPU. La bibliothèque scientifique reste fondée sur son moteur C++20 unique, ses providers explicites, ses contrats existants et l'interopérabilité réellement justifiée. Un benchmark **natif tllib** et une véritable opération TL seraient requis avant d'en tirer des conclusions sur l'efficacité de Tradition Learning.

Aucun changement à `maths/`, `registry/`, `handoff/`, `tllib` ou à `main`.
