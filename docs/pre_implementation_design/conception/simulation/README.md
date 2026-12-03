# Simulations du design pré-implémentation de Tradition Learning

**Statut :** exercices mentaux et documentaires, non normatifs et non exécutés scientifiquement.  
**Objet :** éprouver la cohérence de la conception avant le codage et conserver la progression des constats dans des documents datés.  
**Autorités :** manuscrits TL → contrats et handoffs de `tllib-specs/main` → décisions préparatoires de conception → produit réel `tllib/main`.

## Méthode commune

Une simulation suit **un système TL identifiable** depuis la demande du développeur et sa Constitution jusqu'à ses activités, apprentissages éventuels, relations, vie communautaire, filiations, Cascades, Tradition possible et Continuité. Les événements doivent conserver l'état du système, sans recommencer la fondation à chaque étape.

Les trois perspectives sont toujours distinguées :

1. **Développeur :** Mission, Problème, ressources, Capacités, demandes, configuration, observations et responsabilités de l'application.
2. **`tllib` :** opérandes, références, invocations et ressources réellement utilisables, contraintes scientifiques, résultats, refus, providers, concurrence et persistance.
3. **Système TL résultant :** Maîtres, Disciples, Communauté, huit objets, relations, Pratiques, acquisitions éventuelles, Cohortes, générations, transmissions, branches et Tradition éventuelle.

La simulation doit être **réaliste, sans scénario favorable imposé** : certaines activités peuvent réussir, d'autres non, et certaines restent indéterminées. À chaque obstacle scientifique, conserver la limitation puis continuer explicitement sous hypothèse conditionnelle si nécessaire pour étudier les mécanismes suivants. Distinguer fait documentaire, résultat numérique classique, hypothèse conditionnelle et effet scientifique non établi.

**La vérification de couverture** examine notamment les 3 entités, 8 objets, 30 types de relations, 7 phases, dimensions complémentaires, Évaluation–Régulation, Mémoire, Cadre pratique, Artefacts, Livre sacré, rites/ritualisation, Cohortes, Générations, Cascade, Tradition, faible volume de ressources, robustesse, équité, reprises et plusieurs systèmes TL. Elle ne force pas toutes ces dimensions à être scientifiquement exécutées.

Chaque étude conserve : scénario et ressources ; déroulement événementiel ; hypothèses ; état final des instances et acquis ; matrice de couverture ; constats de conception référencés ; limites contractuelles ; décisions encore nécessaires ; verdict. **Un cas documentaire ne remplace jamais un test de conformité ni la preuve d'une transformation TL.**

## Études consignées

| ID | Date | Sujet | Couverture et résultats | État |
| --- | --- | --- | --- | --- |
| **SIM-001** | 2026-12-03 | [Estimation immobilière : S0 de la Constitution à la Continuité](01_SIMULATION_INTEGRALE_IMMOBILIERE.md) | 30 événements E01–E30 ; H1–H4 ; 30 relations examinées ; 7 phases et 7 dimensions ; 13 constats F01–F13 ; priorités F01, F02–F03, F04–F05, F09–F11 | Étude documentaire achevée ; aucune correction ni implémentation annoncée |
| **SIM-002** | 2026-12-03 | [Classification d'images 7×7 : S2, repère trompeur et continuité](02_SIMULATION_INTEGRALE_CLASSIFICATION_IMAGES.md) | 40 événements E01–E40 ; H1–H6 ; 30 relations et 8 objets examinés ; 12 constats SIM2-F01–F12 ; comparaison complète avec F01–F13 ; résultats sans TL non réattribués | Étude documentaire achevée ; aucune exécution TL ni correction de code revendiquée |
| **SIM-003** | 2026-12-03 | [Clustering non supervisé : S3, organisations évolutives et transmission](03_SIMULATION_INTEGRALE_CLUSTERING.md) | 40 événements E01–E40 ; H1–H6 ; couverture des 30 relations, 8 objets, 7 phases ; 14 constats SIM3-F01–F14 ; comparaison avec SIM-001 F01–F13 et SIM-002 SIM2-F01–F12 | Étude documentaire achevée ; aucun entraînement TL ou gain de performance revendiqué |
| **SIM-004** | 2026-12-03 | [Génération et transfert learning : modèle préentraîné Qwen2.5-0.5B](04_SIMULATION_INTEGRALE_GENERATION_TRANSFERT_LEARNING.md) | 40 événements E01–E40 ; H1–H6 ; modèle de base B, tokenizer, adaptateurs LoRA A0/A1 ; 30 relations et 8 objets couverts ; 16 constats SIM4-F01–F16 ; comparaison avec les 39 constats précédents | Étude mentale/documentaire achevée ; **aucun modèle Qwen adapté, aucune exécution scientifique TL ou amélioration mesurée** |
| **SIM-005** | 2026-12-03 | [Décision : politique séquentielle dans un environnement fictif](05_SIMULATION_INTEGRALE_DECISION_POLITIQUE.md) | 40 événements E01–E40 ; H1–H6 ; 30 types de relations et 8 objets examinés ; 18 constats SIM5-F01–F18 ; les 55 constats de SIM-001–004 réexaminés ; RL hors ligne, actions et retours différés | Étude documentaire achevée ; **aucun entraînement TL, aucune politique S5 exécutée et aucun gain mesuré** |
| **SIM-006** | 2026-12-03 | [Apprentissage de représentations : S6, espaces latents et schèmes](06_SIMULATION_INTEGRALE_APPRENTISSAGE_REPRESENTATIONS.md) | 40 événements E01–E40 ; H1–H6 ; PCA, IncrementalPCA, NMF, autoencodeur, contrastif ; 30 relations et 8 objets examinés ; 20 constats SIM6-F01–F20 ; 73 constats antérieurs réexaminés ; verdict transversal sur les six familles | **Cycle documentaire achevé** ; aucune exécution scientifique TL, aucun gain mesuré ni correction normative revendiqués |

### Apport différentiel de SIM-002

SIM-002 examine des classifications binaires de 7×7 pixels déjà étudiées **sans TL**. Elle met en évidence l'observabilité partielle des représentations internes, le **risque d'attribution causale fallacieuse** des améliorations après changement de distribution, les fonctions numériques partagées, la concurrence, les frontières des contrats structurels et la non-reproductibilité de l'expérience depuis les seuls Markdown du dépôt (archive brute séparée). Les cinq responsabilités fonctionnelles du parcours restent consolidées ; une prise en charge scientifique TL complète et des gains de robustesse/efficacité **ne sont pas démontrés**. Les 13 constats de SIM-001 sont réexaminés sans être déclarés résolus à tort.

### Apport différentiel de SIM-003

SIM-003 examine le regroupement non supervisé de 3 200 observations synthétiques, à partir du [benchmark existant sans TL](../../benchmarks/sans_tl/03_clustering/ETUDE_DETAILLEE.md). Elle distingue **cluster statistique, Cohorte TL, sous-communauté, Génération et coefficient de clustering du graphe communautaire**. Elle met à l'épreuve la différence entre *k* prescrit et nombre de groupes découvert, les labels de clusters arbitraires, les fonctions disponibles selon l'algorithme (K-Means, MiniBatch, GMM, DBSCAN sans `predict` standard), les étiquettes d'audit exclues de l'apprentissage, les indicateurs incompatibles et le changement de distribution. Un **point documentaire à vérifier** concerne les décomptes de deux sondes DBSCAN, sans contradiction prouvée. Les 14 constats `SIM3-F01` à `SIM3-F14` sont classés ; F01–F13 et SIM2-F01–F12 sont réexaminés sans prétendre à une résolution expérimentale. Aucun gain TL ni nouvelle qualification scientifique n'a été démontré.

### Apport différentiel de SIM-004

SIM-004 examine **le transfert learning à partir d'un véritable modèle génératif préentraîné** ([Qwen2.5-0.5B base](https://huggingface.co/Qwen/Qwen2.5-0.5B)) utilisé comme **ressource informatique**, et non comme Maître. Deux adaptations LoRA hypothétiques sont suivies sur les séquences de l'[étude historique sans TL 04_generation](../../benchmarks/sans_tl/04_generation/ETUDE_DETAILLEE.md) : le benchmark existant utilise cinq générateurs entraînés sans ce préentraînement et n'est donc pas une mesure du transfert. Le scénario fait apparaître les dépendances **base/tokenizer/adapter**, l'activation d'adapters, la tokenisation multi-tokens, le changement de distribution après 400 séquences, la contamination train/test, l'oubli ou transfert négatif possibles, les états de reprise et la différence **transfert de poids / apprentissage du Disciple / héritage de Tradition**. Les 16 constats `SIM4-F01` à `SIM4-F16` et la confrontation aux 39 précédents sont conservés. Aucune qualité du transfert, aucune opération scientifique TL ni aucun gain n'a été expérimentalement établi.

### Apport différentiel de SIM-005

SIM-005 suit un système S5 de **décision séquentielle**, à partir du [benchmark sans TL 06_politique_decision](../../benchmarks/sans_tl/06_politique_decision/ETUDE_DETAILLEE.md) : 3 200 transitions d'un environnement synthétique (attendre, irriguer, récolter), Q-Learning, Expected SARSA, Dyna-Q et DQN. Elle éprouve **récompense RL ≠ Valeur TL ; choix de politique ≠ décision communautaire ; transitions de collecte externes ≠ décisions des Disciples ; planification Dyna ≠ interactions réelles**. Un marqueur trompeur cesse d'être corrélé après la transition 400 ; l'amélioration historique ne peut être attribuée à TL. Le scénario souligne la séparation entre état simulé et environnement réel, les risques d'effet externe non annulable, les interfaces RL diverses, la concurrence et les évaluations scientifiquement conditionnelles. **18 constats SIM5-F01 à SIM5-F18** et une confrontation aux 55 constats précédents sont conservés. Un reliquat éditorial limité d'un tableau du benchmark est identifié sans altération de source. **Aucune opération TL ni amélioration expérimentale n'est revendiquée.**

**Ordre des simulations :** à la demande du projet, la cinquième simulation porte sur la **Décision** (famille **6/6** des benchmarks d'origine). la sixième est désormais consacrée à **l'Apprentissage de représentations** (famille **5/6** d'origine). Les numérotations des benchmarks historiques ne sont pas modifiées.

### Apport différentiel de SIM-006

SIM-006 examine **l'apprentissage de représentations**, dernière famille du cycle, à partir de [05_representation sans TL](../../benchmarks/sans_tl/05_representation/ETUDE_DETAILLEE.md) : 3 200 images 7×7 utilisées **sans étiquettes de classe** à l'entraînement, cinq méthodes (PCA, IncrementalPCA, NMF, autoencodeur, contrastif). Elle teste l'incompatibilité possible de deux sorties pourtant toutes deux 4D, la non-identifiabilité de coordonnées latentes, le recalcul vs l'incrémental, la différence entre reconstruction et utilité aval, ainsi que l'invariance au marqueur **encouragée par les augmentations**. Les **20 constats SIM6-F01 à SIM6-F20** et la relecture **individualisée des 73 constats antérieurs** sont conservés. Pas d'acquis scientifique TL attesté, pas de schèmes exhaustivement identifiés, aucun bénéfice TL expérimental mesuré.

**Clôture du cycle :** six simulations, **230 événements documentaires et 93 identifiants de constats** (non équivalents à 93 défauts). [Verdict transversal et priorités de réalisation](06_SIMULATION_INTEGRALE_APPRENTISSAGE_REPRESENTATIONS.md#12-verdict-sim-006-et-cl%C3%B4ture-du-cycle-des-six-simulations). Le design fonctionnel est largement consolidé, mais une chaîne TL scientifiquement exécutable de bout en bout reste non démontrée. Le prochain cap utile est l'implémentation conforme et les tests, pas une nouvelle déclaration de réussite.

## Suivi de l'évolution

Les études ou tests futurs seront consignés **dans de nouveaux fichiers clairement datés** plutôt que de réécrire silencieusement SIM-001 à SIM-006. Elles devront renvoyer aux constats déjà repérés et distinguer :

- **Confirmé :** le même risque ou défaut demeure, avec source et nouveau contexte.
- **Précisé :** le problème était plus localisé qu'initialement observé.
- **Infirmé :** une réponse vérifiée existe déjà dans le design ou le code.
- **Résolu :** une modification identifiable a été réalisée puis vérifiée ; citer le commit ou le test.
- **Ouvert :** aucune conclusion suffisante.

Ces étiquettes constituent un **suivi documentaire**, pas des états scientifiques TL. Il faut dater les vérifications et ne pas qualifier de « résolu » un simple projet de correction.

## Résultat initial à préserver

SIM-001 conclut que la conception générale est largement couverte, mais que la simulation ne démontre pas une exécution scientifique TL complète. Quatre raccords sont prioritaires :

1. Constitution et qualification initiale, surtout M0 et C0 ;
2. contenu/intervention vers fonction numérique et Pratique effectivement mobilisée ;
3. résultats informatiques, ressources partagées, observations et acquis TL ;
4. initiatives, cohérence, interruption, reprise et continuité intergénérationnelle.

Les autres constats F06–F08, F10 et F12–F13 restent documentés. La simulation ne modifie ni les mathématiques ni les contrats de `tllib-specs`.
