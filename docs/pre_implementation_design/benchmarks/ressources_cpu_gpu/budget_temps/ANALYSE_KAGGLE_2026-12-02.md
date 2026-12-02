# TL-RSRC-BUDGET-REG-002 — Analyse CPU/GPU à budget de temps égal

**Statut : résultats exécutés et analysés ; sans Tradition Learning ; préparation non normative.**  
Date des enregistrements : 2 décembre 2026. Source : archive remise par l'expérimentateur `TL_RSRC_BUDGET_002_RESULTATS.zip`, produite sous Kaggle.  
Protocole : [README.md](README.md). Données appariées intégrales : [PAIRES_KAGGLE_2026-12-02.csv](PAIRES_KAGGLE_2026-12-02.csv).

## 1. Contrôles réalisés sur l'archive

- ZIP valide, sans erreur d'intégrité ; **10 049 octets** et 5 entrées : `resultats_complets.json`, `mesures_individuelles.csv`, `paires_cpu_gpu.csv`, `programme_experience.py`, `README.txt`.
- **24 exécutions distinctes** : 2 tailles d'échantillon × 2 budgets × 3 graines × 2 devices. **12 paires CPU/GPU** vérifiées. Les 24 clés `(N, budget, graine, device)` sont uniques.
- Pour chaque paire : SHA-256 **identiques** des données train/test et des poids initiaux ; paramétrage commun. Toutes les 12 paires contiennent CPU et GPU.
- La copie [CSV des 12 paires](PAIRES_KAGGLE_2026-12-02.csv) a un **blob Git identique octet par octet** à `paires_cpu_gpu.csv` de l'archive : `16fd5c9b9a7c2c925cb5c74a7278aa234e9b8401`.
- Empreintes pour récupération/contrôle de provenance : ZIP SHA-256 `b62c34a2630db00886905894d2b9b18ddaf6f594c2c15889e170465953246e68` ; JSON SHA-256 `3b6af03661738023da0fb38d95088b7e8e7c555a524cc249c2596f1c3fc40d12` ; programme exécuté SHA-256 `efe96329796bae1e96902048f12f54c00bbc6d709b774aced1c9fb3f563c918b`.
- Métadonnées : Python 3.13.16, PyTorch 2.11.0+cu130, CUDA runtime 13.0, GPU Tesla T4, Linux 6.18.55+ x86_64 ; deux threads PyTorch CPU. **L'identité exacte du processeur CPU n'est pas enregistrée par cette seconde expérience** (`processor=x86_64`) ; ne pas la reconstituer à partir de suppositions.
- 5 mises à jour d'échauffement hors budget, restauration des poids et optimiseur, synchronisation GPU à chaque mise à jour terminée, entraînement en lot complet FP32 et Adam à taux fixe 0,01.
- Budgets effectivement dépassés d'au plus **0,03623 s**, la dernière mise à jour pouvant dépasser le seuil : borne et dépassement consignés. Exclut transfert, échauffement, génération et évaluation. **Énergie non mesurée.**

L'archive complète contient aussi les **24 relevés individuels** ; seul son tableau apparié exact est publié dans ce répertoire. L'archive et son programme restent accessibles sous leur forme originale remise dans la conversation ; cette publication ne prétend pas que le JSON brut ou les sources d'exécution sont déjà stockés dans Git.

## 2. Résultats bruts synthétisés

**RMSE test** : erreur en milliers USD fictifs (plus petit = meilleur). Chaque médiane provient de **3 graines**. Les "mises à jour" sont des mises à jour d'optimisation effectivement achevées durant le budget.

| N | Budget | CPU : mises à jour médianes | GPU T4 : mises à jour médianes | CPU : RMSE médiane | GPU : RMSE médiane |
|---:|---:|---:|---:|---:|---:|
| 1 600 | 2 s | 1 073 | 959 | 0,811704 | 0,811689 |
| 1 600 | 8 s | 4 249 | 3 794 | 0,825107 | 0,811407 |
| 32 768 | 2 s | 53 | 931 | 2,076738 | **0,793921** |
| 32 768 | 8 s | 213 | 3 798 | 0,829499 | **0,794551** |

### Quantité de calcul

- Pour **N=1 600**, le **CPU** termine environ 11–12 % de mises à jour en plus (comparaison par graine) ; la qualité de test est proche à 2 s. Le petit écart médian de qualité à 8 s ne suffit pas à conclure à une supériorité robuste du GPU.
- Pour **N=32 768**, le **GPU** termine environ **17,57×** plus de mises à jour à 2 s et **17,85×** à 8 s (médianes des ratios appariés). C'est une mesure de débit des entraînements, pas un gain intrinsèque de la règle d'apprentissage.

### Qualité et trajectoires (12 paires, non triées)

Les valeurs GPU–CPU négatives indiquent une meilleure RMSE GPU :

| N | Budget | Δ RMSE GPU–CPU pour les graines 20261202, 20261203, 20261204 (kUSD) |
|---:|---:|---|
| 1 600 | 2 s | −0,000187 ; −0,000057 ; −0,000015 |
| 1 600 | 8 s | +0,001515 ; **+0,442302** ; −0,019533 |
| 32 768 | 2 s | **−1,081355 ; −1,282924 ; −1,308753** |
| 32 768 | 8 s | **+0,266508** ; −0,016054 ; −0,051154 |

**Observation A — Grand lot, budget court.** À N=32 768 et 2 s, le GPU donne une erreur de test inférieure dans **les 3 paires**, de façon importante. Son nombre de mises à jour est beaucoup plus élevé. L'interprétation raisonnable est qu'il a progressé davantage dans l'optimisation **à temps égal** sur cette tâche.

**Observation B — Grand lot, budget long.** À N=32 768 et 8 s, le GPU réalise bien plus de mises à jour mais ne produit une meilleure RMSE que dans **2 paires sur 3**. Pour la graine 20261202, il atteint **1,0960068 kUSD** contre **0,8294990 kUSD sur CPU**. Il ne faut ni supprimer ni lisser cette inversion.

**Observation C — Petit lot, budget long.** À N=1 600 et 8 s, le GPU (graine 20261203) termine avec **RMSE test 1,267408 kUSD**, contre 0,825107 sur CPU, et sa **RMSE train est 1,317342**. Cet épisode n'établit **pas** à lui seul un surapprentissage : l'erreur d'entraînement augmente également. Une instabilité ou oscillation de la trajectoire Adam à taux fixe, ou un autre facteur de dynamique d'optimisation, est **une hypothèse à tester**, non un diagnostic démontré.

**Observation D — Plus longtemps n'implique pas systématiquement mieux.** Certaines RMSE de test augmentent entre 2 et 8 s sur les mêmes données et les mêmes graines, CPU comme GPU. La comparaison porte sur les **derniers paramètres au budget**, sans sauvegarde du meilleur checkpoint et sans ensemble de validation intermédiaire.

## 3. Interprétation causale et limites

**Ce que les paires contrôlent :** données de chaque taille, architecture, poids initiaux, taux d'apprentissage, type de calcul, graine et budget nominal. Elles **ne contrôlent pas** le nombre de mises à jour : c'est précisément la variable mesurée en conséquence du débit CPU/GPU.

**Ce qui n'est pas prouvé :** que le GPU produit toujours un meilleur modèle ; qu'un GPU améliorerait les contenus représentationnels au-delà de son débit ; qu'un temps CPU/GPU égal représente un même budget d'énergie, prix, mémoire ou environnement ; que l'amélioration observée serait un bénéfice de Tradition Learning.

**Précautions :** 3 graines seulement ; aucun second run indépendant sous conditions identiques ; matériel partagé ; courbes d'apprentissage non enregistrées pendant l'entraînement ; taux d'apprentissage fixe pouvant induire des fluctuations ; taille du jeu synthétique changée entre conditions N ; pas de mesure énergétique ; aucune opération TL ; aucune exécution native `tllib`.

Les différences entre CPU et GPU à 8 s peuvent dépendre de **l'instant de l'évaluation et du nombre de mises à jour atteint**, en plus d'effets numériques mineurs ; les mesurer à égalité de budget n'identifie pas isolément leur mécanisme.

## 4. Implications pour Étude 5 et expérience suivante

**Implications candidates, non normatives :**

1. **Instrumenter séparément la quantité de travail et la qualité obtenue.** Une mesure de temps sans qualité, ou une mesure de qualité sans budget, ne permet pas de caractériser l'utilité d'une ressource.
2. **Journaliser checkpoints et trajectoires d'apprentissage.** Le comportement atypique à 8 s appelle des observations intermédiaires de loss train/validation, gradient et stabilité numérique, **pas** la suppression d'observations gênantes.
3. **Distinguer budget de temps, mémoire, énergie et coût économique.** Un GPU ne peut être qualifié d'économe énergétiquement sur la seule base d'une accélération.
4. **Préserver l'indépendance des ressources et rôles TL.** Une ressource GPU, un modèle MLP et un nombre de mises à jour ne définissent ni Maître, ni Disciple, ni Capacité scientifique TL.

**Étude suivante proposée :** expérience **003** à protocole distinct, même régression, avec courbes d'apprentissage et évaluations régulières **sur validation séparée**, comparaison du **dernier checkpoint** et du **meilleur checkpoint choisi exclusivement par validation** à temps identique, afin d'examiner si les dégradations à 8 s viennent de la trajectoire d'optimisation. Conserver un jeu de test strictement réservé à la mesure finale. Un second axe ensuite : budget énergétique si instrumentable. Pour `tllib`, un benchmark natif C++20/Python fondé sur les TLC-FC réels, non les chiffres PyTorch.

**Aucun changement** à `maths/`, `registry/`, `handoff/`, `main`, ni au dépôt `tllib`. Le document et les données servent uniquement à la conception et à la planification d'essais.
