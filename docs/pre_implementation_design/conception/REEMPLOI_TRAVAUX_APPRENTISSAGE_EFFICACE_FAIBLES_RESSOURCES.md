# Réemploi des travaux scientifiques sur l'apprentissage efficace et les faibles ressources — étude pour tllib

**Date :** 2 décembre 2026.  
**Statut :** revue de littérature et orientations de réemploi, **pré-implémentation non normative**.  
**Portée :** qualité de l'apprentissage, efficacité en données, temps de calcul, mémoire, communication, transmission informatique et réutilisation des acquis.  
**Produit concerné :** tllib, bibliothèque de constitution et de fonctionnement des systèmes Tradition Learning (TL).  
**Réalisation :** synthèse documentaire ; aucune méthode extérieure intégrée, aucun test TL exécuté, aucune revendication de performance ou d'originalité démontrée.

## 1. Objet, positionnement et limites de cette étude

Le but de cette revue est de recenser des recherches **déjà publiées**, leurs résultats et leurs réalisations réutilisables, afin de ne pas reconstruire les algorithmes ou les méthodes établis. Le problème traité n'est pas « quelle bibliothèque sait multiplier des matrices ? » : il concerne les découvertes qui permettent, dans certaines conditions, **de mieux apprendre avec moins de données, moins de calcul, moins de mémoire ou une meilleure exploitation des acquis**.

TL n'a pas vocation à remplacer Machine Learning, Deep Learning, Reinforcement Learning, Transfer Learning, Transformers, PINN, SciML, modèles statistiques ou méthodes numériques ordinaires. Une application peut les utiliser avec TL, ou sans TL. Les mécanismes de TL conservent leur identité scientifique propre : Maître, Disciple, Communauté ; Message, Principes, Valeurs, Vertus, Capacités, Compétences, Pratique, Expérience vécue ; relations, transmission, transformation, mémoire, évaluation-régulation, cohortes, générations, cascades et Tradition.

Trois modes de réemploi sont distingués :

1. **Résultat scientifique ou idée :** comprendre une propriété démontrée, une hypothèse ou une limite ; l'utiliser comme connaissance de conception ou comme comparateur, sans la transformer en loi TL.
2. **Méthode mathématique ou algorithme :** employer une méthode connue lorsqu'une activité informatique, une ressource ou une Pratique compatible en a besoin, avec ses hypothèses, paramètres et garanties propres.
3. **Code scientifique existant :** consommer une implémentation publiée, ou s'en servir comme référence expérimentale, après contrôle de licence, version, maintenance, dépendances, coût et conformité.

**Règle de lecture :** un résultat présenté ci-dessous est attribué à ses auteurs et à son protocole. Aucune accélération, économie ou propriété annoncée pour un article n'est une preuve de bénéfice de TL. Les descriptions sont des synthèses originales, non des reprises textuelles des articles ; les références primaires sont données systématiquement.

### 1.1. Documents de conception déjà existants

Cette étude **complète**, sans les redéfinir :

- [Apprentissage informé, PIML, PINNs, SciML et conception tllib](APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md) : connaissance préalable, biais inductif, mécanismes informés, schèmes, interdisciplinarité et frontière TL/ressources. **Les formulations PINN et leur revue ne sont pas répétées ici.**
- [Qualité de l'apprentissage, vitesse et efficacité des ressources](FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md) : trois objectifs de performance, deux expériences CPU/GPU sans TL, contribution potentielle des entités, objets et relations, surcoûts, low-data et calibration ; décisions LD-01 à LD-20.
- [Constitution et frontières](CONSTITUTION_ET_FRONTIERES.md), [30 relations](relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Évaluation–Régulation](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Tradition, continuité et réemploi](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [composition et simulation](INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md).
- [Benchmarks CPU/GPU sans TL](../benchmarks/ressources_cpu_gpu/), [six familles de travaux IA et onze éléments](EXERCICES_PARCELLES_SIX_FAMILLES_11_ELEMENTS.md).

L'autorité scientifique demeure celle des manuscrits TL, des mathématiques de **tllib-specs/main**, puis de ses contrats et handoffs. Cette branche documentaire n'ajoute aucun opérateur, seuil, formule, preuve, objet, entité, fonctionnalité TLC-FC ou statut d'exécution. Le produit suit le [contrat](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) et l'[architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) de tllib : moteur scientifique C++20 unique, accès C++/Python, runtime et providers explicites.

## 2. Question et hypothèses de recherche

La question spécialisée est : **comment des moyens scientifiques et informatiques existants peuvent-ils soutenir le fonctionnement de TL, en particulier lorsque les observations, annotations, GPU, mémoire ou budgets sont limités, sans redéfinir TL ni sacrifier les conditions de ses opérations ?**

Les trois effets à rechercher expérimentalement sont :

- **Qualité à budget comparable :** meilleure performance de tâche ou meilleure qualité d'acquis observables avec des moyens comparables.
- **Temps ou travail à qualité cible :** moins de temps, d'opérations ou de ressources pour atteindre un résultat de même niveau.
- **Efficacité dans la durée :** coût et qualité sur plusieurs travaux successifs ou coexistants, lorsqu'une transmission, une continuation ou un réemploi sont effectivement établis.

Ce sont des hypothèses et objectifs de mesure, pas des propriétés garanties de TL. Un GPU plus rapide ne produit pas automatiquement un meilleur apprentissage à nombre de mises à jour égal. À temps égal, davantage de mises à jour peut aider ou non. Les benchmarks existants sans TL documentent cette distinction ; ils ne constituent pas une expérience TL. La consommation énergétique n'y a pas été mesurée.

**Low-data et faibles ressources ne sont pas des modes scientifiques TL.** Les contraintes sont matérielles, informationnelles ou expérimentales ; elles n'imposent aucun « if GPU », « if Big Data », type de modèle, nombre de Disciples ou relation privilégiée. Il faut distinguer budget de calcul local, données locales et coût des ressources préentraînées ou héritées.

## 3. Enseigner et organiser les apprentissages : antécédents scientifiques

### 3.1. Curriculum Learning — Bengio, Louradour, Collobert et Weston (2009)

**Source :** [Curriculum Learning, ICML 2009](https://mlanthology.org/icml/2009/bengio2009icml-curriculum/).

- **Stratégie :** organiser la présentation des observations et les difficultés plutôt que s'en remettre exclusivement à un ordre aléatoire. Les auteurs rapprochent les curricula des méthodes de continuation en optimisation.
- **Résultat/avantage :** des curricula particuliers améliorent la généralisation dans leurs expériences. Le rôle possible sur la vitesse de convergence est étudié comme hypothèse, non comme théorème universel.
- **Limites/coûts :** la notion de difficulté est dépendante du problème ; construire un bon ordre ou le maintenir peut coûter du calcul et détériorer la couverture de cas importants.
- **Réemploi TL :** résultats sur l'ordre des activités et algorithmes de curriculum **dans une Pratique compatible** ; aucune correspondance imposée avec les sept phases scientifiques ou avec les Générations TL.
- **Disponibilité :** source théorique publiée ; aucune dépendance logicielle particulière n'est exigée.

### 3.2. Machine Teaching — Xiaojin Zhu (2015)

**Source :** [Machine Teaching: An Inverse Problem to Machine Learning and an Approach Toward Optimal Education, AAAI 2015](https://mlanthology.org/aaai/2015/zhu2015aaai-machine/).

- **Stratégie :** inverser le problème d'apprentissage : avec un algorithme et une cible connus, chercher les exemples permettant d'enseigner cette cible ; recourir aux formulations de complexité d'enseignement et d'optimisation inverse.
- **Résultat/avantage :** montre mathématiquement qu'un ensemble d'enseignement peut, dans certains cadres, être bien plus petit qu'un jeu d'entraînement ordinaire.
- **Limites/coûts :** cible et mécanisme de l'apprenant supposés connus dans la formulation classique ; calcul de l'ensemble optimal difficile et conditions d'identifiabilité parfois absentes.
- **Réemploi TL :** mathématiques de l'efficacité informationnelle de l'enseignement, sous leurs hypothèses. **Un Maître TL peut ignorer la solution ; TL n'exige donc pas de modèle cible connu.**
- **Disponibilité :** article et résultats théoriques ; pas de bibliothèque générale officielle retenue.

### 3.3. Super-Teaching — Ma, Nowak, Rigollet, Zhang et Zhu (2018)

**Source :** [Teacher Improves Learning by Selecting a Training Subset, AISTATS 2018](https://proceedings.mlr.press/v84/ma18a.html).

- **Stratégie :** examiner quand un sous-ensemble d'exemples choisi par un enseignant produit une meilleure estimation que l'ensemble complet ; explorer une optimisation de la sélection.
- **Résultat/avantage :** garanties précises pour l'estimation de la moyenne gaussienne et un classificateur à grande marge en dimension un ; expériences sur régression et classification.
- **Limites/coûts :** hypothèses fortes, portée limitée des théorèmes et recherche du sous-ensemble éventuellement coûteuse.
- **Réemploi TL :** principes mathématiques de sélection informée, comme moyens ou comparateurs ; ne jamais conclure qu'une réduction d'exemples est favorable pour tous les Disciples.

### 3.4. Learning to Teach — Fan, Tian, Qin, Li et Liu (2018)

**Sources :** [article ICLR 2018](https://arxiv.org/abs/1805.03643) ; [publication Microsoft Research](https://www.microsoft.com/en-us/research/publication/learning-to-teach/).

- **Stratégie :** un enseignant algorithmique apprend à sélectionner des données, fonctions de perte ou espaces d'hypothèses en fonction du retour d'un modèle apprenant, notamment par Reinforcement Learning.
- **Résultat/avantage :** les auteurs rapportent une précision proche des références avec moins de données utilisées et moins d'itérations dans plusieurs expériences de réseaux neuronaux.
- **Limites/coûts :** apprentissage de l'enseignant lui-même, coût des essais et problème de transfert vers de nouveaux apprenants ; les gains locaux ne comptent pas automatiquement le coût total.
- **Réemploi TL :** stratégies d'enseignement adaptatif comme algorithmes informatiques possibles et référence pour mesurer le **coût du guidage**. Les deux modèles artificiels ne sont pas, par définition, Maître et Disciple TL.
- **Disponibilité :** formulation scientifique accessible ; aucune bibliothèque officielle maintenue et qualifiée n'est retenue ici.

**Conclusion de cette famille :** l'ordre et le choix de ce qui est enseigné constituent des problèmes mathématiques réels. TL peut mobiliser ces résultats dans ses ressources et Pratiques sans modifier ses relations ou faire du Maître un agent RL obligatoire.

## 4. Sélection des observations et évitement de calculs peu productifs

### 4.1. Active Learning — travaux antérieurs, synthèse Settles (2009)

**Source :** [Active Learning Literature Survey](https://minds.wisc.edu/items/37538f44-36ae-413e-8967-e6c831e17a8e).

- **Stratégie :** identifier quelles observations non étiquetées devraient recevoir une annotation, par incertitude, désaccord ou représentativité.
- **Avantage :** peut réduire le coût d'annotation à qualité donnée.
- **Limites :** accès à un oracle, choix et calcul du critère, couverture insuffisante, incertitude parfois mal calibrée ; l'absence d'étiquettes n'implique pas l'absence d'information.
- **Réemploi TL :** acquisition ciblée d'observations lorsqu'une ressource ou une Pratique le justifie. Aucun objet TL « oracle » supplémentaire.

### 4.2. Dataset Distillation — Wang, Zhu, Torralba et Efros (2018)

**Sources :** [publication](https://publications.ri.cmu.edu/dataset-distillation) ; [code](https://github.com/ssnl/dataset-distillation).

- **Stratégie :** optimiser quelques observations synthétiques pour qu'un algorithme produise en peu de mises à jour un comportement comparable à celui obtenu avec un ensemble plus volumineux.
- **Résultat/avantage :** exemple marquant : dix images synthétiques issues de MNIST peuvent produire une précision élevée dans le cadre d'une initialisation de réseau fixée ; le résultat ne signifie pas que ces dix images sont dix données naturelles représentatives.
- **Limites/coûts :** construction du jeu distillé, sensibilité à l'architecture et à l'initialisation, possible perte de qualité et information initiale importante.
- **Réemploi TL :** technique de condensation de données pour activités compatibles ; aucune assimilation d'un dataset synthétique à un noyau invariant TL ou à une Tradition.
- **Implémentation :** dépôt de recherche public, licence MIT signalée dans les métadonnées GitHub ; compatibilité actuelle non testée.

### 4.3. Selective Backprop — Jiang et collaborateurs (2019)

**Source :** [Accelerating Deep Learning by Focusing on the Biggest Losers](https://arxiv.org/abs/1910.00762).

- **Stratégie :** utiliser les pertes après passage avant pour décider si la rétropropagation coûteuse d'un exemple est effectuée.
- **Résultat/avantage :** jusqu'à environ 3,5 fois plus rapide pour atteindre certaines erreurs cibles dans les expériences rapportées.
- **Limites/coûts :** passages avant toujours nécessaires, priorité aux pertes élevées pouvant surreprésenter du bruit, validité limitée à des configurations adaptées.
- **Réemploi TL :** exemple d'économie **computationnelle** dans une procédure différentiable ; aucun mécanisme TL universel de suppression d'activités ne découle de cette méthode.

### 4.4. Data Valuation via Reinforcement Learning (DVRL) — Yoon, Arık et Pfister (2020)

**Sources :** [ICML 2020](https://proceedings.mlr.press/v119/yoon20a.html) ; [code DVRL](https://github.com/google-research/google-research/tree/master/dvrl).

- **Stratégie :** entraîner un estimateur des valeurs d'utilisation des observations ; un signal de récompense fondé sur la performance de tâche dirige leur sélection.
- **Résultat/avantage :** résultats favorables en détection de données corrompues, adaptation de domaine et apprentissage robuste ; améliorations rapportées par les auteurs dans leurs protocoles.
- **Limites/coûts :** réseau supplémentaire, expériences de sélection, risque de fuite par l'évaluation et valeur propre à la tâche et au modèle.
- **Réemploi TL :** algorithme et code possibles pour un travail de sélection ; la « valeur des données » prédictive n'est pas l'objet fondamental **Valeurs** de TL.
- **Implémentation :** code dans google-research ; licence du dépôt parent Apache-2.0, licences locales et dépendances à vérifier avant tout réemploi.

### 4.5. Deep Learning on a Data Diet — Paul, Ganguli et Dziugaite (2021)

**Source :** [NeurIPS 2021](https://papers.neurips.cc/paper/2021/hash/ac56f8fe9eea3e4a365f29f0f1957c55-Abstract.html).

- **Stratégie :** calculer précocement des scores d'importance d'exemples, notamment GraNd (norme de gradient) et EL2N (norme d'erreur de prédiction).
- **Résultat/avantage :** sur CIFAR-10, les auteurs rapportent le retrait de 50 % du jeu d'entraînement avec une légère amélioration de la précision, dans leur protocole.
- **Limites/coûts :** calcul initial des scores, dépendance aux architectures, risque d'éliminer des cas rares, très difficiles ou utiles au changement de contexte.
- **Réemploi TL :** mesures et résultats sur l'utilité relative d'observations, utilisables dans des Pratiques de classification compatibles ; pas de suivi universel de schèmes à partir de GraNd ou EL2N.

### 4.6. GRAD-MATCH — Killamsetty et collaborateurs (2021)

**Sources :** [ICML 2021](https://proceedings.mlr.press/v139/killamsetty21a.html) ; [CORDS](https://github.com/decile-team/cords).

- **Stratégie :** choisir des sous-ensembles dont les gradients approchent ceux de l'entraînement ou de la validation complète, par techniques de sélection telle qu'orthogonal matching pursuit.
- **Résultat/avantage :** garanties théoriques dans le cadre de la publication et compromis empiriques favorables précision/coût de calcul.
- **Limites/coûts :** calculs de gradients et sélection supplémentaires ; dépend des propriétés de la tâche et de l'optimisation différentiable.
- **Réemploi TL :** mathématiques/algorithmes réutilisables lorsqu'une Pratique appropriée choisit des données ; aucun contrat TL de transformation n'est déduit d'un gradient.
- **Implémentation :** bibliothèque spécialisée CORDS, licence MIT dans les métadonnées vérifiées, incluant aussi des méthodes de sélection voisines.

### 4.7. RHO-LOSS — Mindermann et collaborateurs (2022)

**Sources :** [ICML 2022](https://proceedings.mlr.press/v162/mindermann22a.html) ; [code officiel](https://github.com/OATML/RHO-Loss).

- **Stratégie :** privilégier les observations approximativement **apprenables, utiles et pas encore apprises**, plutôt que les exemples seulement faciles ou à perte élevée.
- **Résultat/avantage :** sur Clothing-1M, les auteurs rapportent **18 fois moins d'étapes** et **deux points de précision finale supplémentaires** relativement à la sélection uniforme dans leur comparaison.
- **Limites/coûts :** estimation de perte irréductible et entraînement préalable, calculs de sélection, dépendance à la tâche ; « 18 fois moins d'étapes » ne signifie pas automatiquement « 18 fois moins de temps ou d'énergie sur tout le système ».
- **Réemploi TL :** idée, algorithme et code très pertinents pour examiner l'utilisation d'observations déjà exploitées, bruyantes ou peu informatives ; **ne pas confondre « learned » au sens du modèle RHO-LOSS et acquis scientifique d'un Disciple TL**.
- **Implémentation :** dépôt de recherche RHO-Loss, licence Apache-2.0 indiquée dans les métadonnées GitHub ; intégration non testée.

**Conclusion de cette famille :** il existe de vraies méthodes pour éviter certains calculs ou réduire les annotations et observations exploitées. Le bénéfice net exige toutefois de comptabiliser leur phase de sélection, leurs modèles auxiliaires et les cas qu'elles peuvent écarter à tort.

## 5. Apprentissage continu, transmission de comportements et adaptation rapide

### 5.1. Knowledge Distillation — Hinton, Vinyals et Dean (2015)

**Source :** [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531).

- **Stratégie :** entraîner un modèle compact à reproduire des distributions de prédictions ou comportements d'un enseignant plus grand.
- **Avantages :** modèle final potentiellement plus économique à utiliser ; transfert de signaux plus riches que les étiquettes dures.
- **Limites :** coût caché de constitution de l'enseignant, transfert possible de biais/erreurs et perte de connaissances lors de la compression.
- **Réemploi TL :** technique informatique de transfert pour les modèles compatibles ; ne prouve ni Message transmis, ni Expérience vécue, ni filiation TL. Les réalisations modernes existantes peuvent être exploitées sans recopier le papier.

### 5.2. Prioritized Experience Replay — Schaul et collaborateurs (2016)

**Source :** [Prioritized Experience Replay, ICLR 2016](https://mlanthology.org/iclr/2016/schaul2016iclr-prioritized/).

- **Stratégie :** réutiliser de manière non uniforme les transitions d'un tampon de rejouement RL, en les priorisant notamment selon leur erreur de différence temporelle.
- **Avantage :** amélioration rapportée sur 41 des 49 jeux Atari comparés au rejeu uniforme.
- **Limites :** priorité aux données bruitées, biais d'échantillonnage et coûts de stockage/actualisation des priorités.
- **Réemploi TL :** algorithme de RL disponible pour une Pratique de décision compatible ; tampon de transitions ≠ mémoire scientifique TL ≠ Expérience vécue.

### 5.3. Gradient Episodic Memory (GEM) — Lopez-Paz et Ranzato (2017)

**Sources :** [NeurIPS 2017](https://mlanthology.org/neurips/2017/lopezpaz2017neurips-gradient/) ; [code historique](https://github.com/facebookresearch/GradientEpisodicMemory).

- **Stratégie :** conserver des exemples de tâches passées et calculer des mises à jour sous contraintes pour limiter la dégradation des performances antérieures.
- **Avantages :** atténuation de l'oubli catastrophique et transfert positif possible.
- **Limites :** mémoire d'exemples, gradients et projections supplémentaires ; les contraintes peuvent limiter certaines adaptations nouvelles.
- **Réemploi TL :** méthode possible de Continual Learning ; **ne pas confondre rétention des performances d'un modèle et transformation scientifique ou continuation de la Tradition**.
- **Implémentation :** dépôt d'origine **archivé** au moment de la vérification ; métadonnées de licence GitHub non concluantes. Le code historique n'est pas proposé comme dépendance directe de tllib. La bibliothèque [Avalanche](https://github.com/ContinualAI/avalanche) est un candidat plus général pour l'expérimentation de stratégies de continuité.

### 5.4. Model-Agnostic Meta-Learning (MAML) — Finn, Abbeel et Levine (2017)

**Sources :** [ICML 2017](https://proceedings.mlr.press/v70/finn17a.html) ; [code historique](https://github.com/cbfinn/maml).

- **Stratégie :** méta-apprendre une initialisation facilitant l'adaptation à de nouvelles tâches à partir de peu d'exemples.
- **Avantages :** travaux de classification few-shot, de régression et de RL où quelques mises à jour deviennent utiles après méta-entraînement.
- **Limites :** méta-entraînement coûteux, transfert incertain lorsque les tâches diffèrent, dépendance au calcul différentiable.
- **Réemploi TL :** algorithmes d'adaptation rapide comme ressources d'un travail donné. **Une Génération TL n'est pas une époque de méta-apprentissage.**
- **Implémentation :** code public mais environnement technique ancien ; priorité à une implémentation spécialisée déjà compatible plutôt qu'à son intégration brute.

### 5.5. Prototypical Networks — Snell, Swersky et Zemel (2017)

**Sources :** [NeurIPS 2017](https://proceedings.neurips.cc/paper_files/paper/2017/hash/cb8da6767461f2812ae4290eac7cbc42-Abstract.html) ; [code](https://github.com/jakesnell/prototypical-networks).

- **Stratégie :** apprendre un espace de représentation où une catégorie nouvelle peut être représentée par un prototype calculé sur quelques exemples.
- **Avantages :** résultats de classification few-shot exploitant un biais inductif structurant.
- **Limites :** coût et pertinence de l'espace appris en amont, couverture et transfert entre domaines, portée surtout classificatoire.
- **Réemploi TL :** méthode possible pour la classification à faible volume de données, sans imposer des prototypes ou embeddings à tous les schèmes ni à tous les modèles.

### 5.6. On Tiny Episodic Memories — Chaudhry et collaborateurs (2019)

**Source :** [article](https://arxiv.org/abs/1902.10486).

- **Stratégie :** comparer l'apprentissage continu avec de très petites mémoires d'observations antérieures et des mécanismes de rejeu.
- **Avantages :** montre qu'un petit nombre d'exemples conservés peut avoir un effet important sur la rétention dans les tâches étudiées.
- **Limites :** sélection de ce qu'il faut mémoriser, capacité limitée dans la durée et dépendance à la similarité des tâches.
- **Réemploi TL :** recherches sur le coût informatique de la conservation et du réemploi ; la mémoire TL ne se réduit pas à une réserve d'exemples.

### 5.7. Low-Rank Adaptation (LoRA) — Hu et collaborateurs (2021–2022)

**Sources :** [publication](https://arxiv.org/abs/2106.09685) ; [loralib](https://github.com/microsoft/LoRA) ; [PEFT](https://github.com/huggingface/peft).

- **Stratégie :** adapter certains grands réseaux préentraînés en entraînant des matrices de faible rang, sans modifier l'ensemble des paramètres de base.
- **Avantages :** moins de paramètres entraînables, mémoire d'optimisation réduite et adaptation locale possible à coût inférieur au fine-tuning intégral dans certains modèles.
- **Limites :** le modèle de base et son préentraînement restent nécessaires ; la méthode ne convient pas à toutes les architectures ou familles de problèmes.
- **Réemploi TL :** méthode technique d'adaptation de modèles compatible avec des Pratiques appropriées ; aucun lien obligatoire entre paramètres LoRA et huit objets TL.
- **Implémentation :** loralib ou PEFT, ce dernier disposant d'un écosystème de méthodes PEFT ; vérifier les versions et licences de chaque modèle de base.

**Conclusion de cette famille :** l'héritage informatique d'un apprentissage et les performances antérieures peuvent parfois être exploités efficacement. Toutefois, transfert de paramètres, distillation de sorties, réutilisation d'exemples et développement scientifique d'une Tradition sont quatre phénomènes différents.

## 6. Travail collectif et contraintes de communication

### 6.1. Federated Learning / FedAvg — McMahan et collaborateurs (2017)

**Sources :** [AISTATS 2017](https://proceedings.mlr.press/v54/mcmahan17a.html) ; [bibliothèque Flower](https://github.com/flwrlabs/flower).

- **Stratégie :** conserver les données sur des clients informatiques, effectuer des mises à jour locales et agréger ces contributions à un modèle global.
- **Résultat/avantage :** réduction de 10 à 100 fois du nombre de tours de communication par rapport à une SGD distribuée synchronisée, selon les expériences du papier.
- **Limites/coûts :** calcul local persistant, hétérogénéité des données, indisponibilité des participants, communication et risque de transfert négatif. Réduire le nombre de messages n'est pas économiser automatiquement toutes les ressources.
- **Réemploi TL :** résultats et bibliothèque de coordination **si une application** souhaite exploiter un entraînement fédéré. Clients informatiques ≠ Disciples ; serveur d'agrégation ≠ Communauté ; FedAvg ≠ Cascade TL.
- **Implémentation :** Flower, licence Apache-2.0 d'après les métadonnées GitHub vérifiées ; ne pas créer un framework fédéré dans tllib sans nécessité propre aux contrats.

## 7. DeepSeek : efficacité obtenue par co-conception algorithmique et matérielle

### 7.1. DeepSeek-V3 — rapport de décembre 2024

**Sources :** [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) ; [dépôt](https://github.com/deepseek-ai/DeepSeek-V3) ; [DualPipe](https://github.com/deepseek-ai/DualPipe).

- **Stratégie :** combiner DeepSeekMoE et routage sélectif d'experts, Multi-head Latent Attention, équilibrage de charge sans perte auxiliaire classique, objectif Multi-Token Prediction, calcul FP8 et recouvrement calcul/communication.
- **Résultat/avantage :** 671 milliards de paramètres au total, environ 37 milliards activés par token ; le rapport estime le coût du calcul de l'entraînement final à 2,788 millions d'heures GPU H800, soit 5,576 millions de dollars au tarif hypothétique de 2 dollars/heure-GPU.
- **Limites/coûts :** 14,8 billions de tokens, environ 2 048 GPU H800 ; coûts préalables de recherche, données, équipements et essais hors de ce montant. Ce n'est **pas** un entraînement from scratch sur petit ordinateur ni un cas de très peu de données. Les techniques sont spécialisées.
- **Réemploi TL :** principe général de mobiliser les calculs informatiques appropriés et d'éviter les communications inutiles ; techniques MoE/MLA/FP8/DualPipe uniquement quand une ressource de modèle les justifie. **Un expert MoE n'est pas un Maître ou un Disciple TL.**
- **Implémentation :** poids et code publiés pour certaines fonctions d'utilisation/inférence ; DualPipe fournit un code spécialisé. La publication ne donne pas nécessairement tous les éléments permettant de reproduire tout l'entraînement et l'ensemble des coûts.

### 7.2. DeepSeekMath / GRPO — 2024

**Sources :** [DeepSeekMath](https://arxiv.org/abs/2402.03300) ; [code DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math) ; [TRL](https://github.com/huggingface/trl).

- **Stratégie :** Group Relative Policy Optimization compare les récompenses des réponses d'un groupe et évite une architecture de critique séparée dans la configuration décrite.
- **Avantages :** économie potentielle de calcul/mémoire associée au réseau critique dans certaines procédures RL et capacités de raisonnement améliorées dans les expériences concernées.
- **Limites/coûts :** plusieurs réponses à générer, récompenses à définir, optimisation toujours coûteuse ; non applicable à tous les paradigmes.
- **Réemploi TL :** GRPO comme algorithme RL de certaines ressources ou Pratiques, et connaissance scientifique sur l'élimination de composants coûteux. **Récompense RL ≠ Évaluation–Régulation TL.**
- **Implémentation :** [TRL](https://github.com/huggingface/trl) implémente GRPO dans les workflows compatibles ; licence Apache-2.0 selon les métadonnées GitHub.

### 7.3. DeepSeek-R1 — janvier 2025

**Sources :** [rapport](https://arxiv.org/abs/2501.12948) ; [dépôt](https://github.com/deepseek-ai/DeepSeek-R1).

- **Stratégie :** développer le raisonnement par RL sur un modèle préentraîné, puis combiner données initiales de qualité, étapes supervisées, RL, génération/sélection de réponses et distillation vers des modèles plus petits.
- **Avantages :** résultats compétitifs sur plusieurs tests de raisonnement ; diffusion de modèles distillés plus faciles à exploiter sur des infrastructures moins puissantes que celle nécessaire au préentraînement du grand modèle.
- **Limites/coûts :** coût du modèle de base, de la génération des réponses, des vérificateurs et des étapes de post-entraînement ; risque de confondre économie d'utilisation locale et dépense totale. Les performances dépendent des tâches.
- **Réemploi TL :** algorithmes déjà publiés de RL et de distillation, séparation entre acquisition initiale coûteuse et usage ultérieur plus frugal ; **une distillation de modèles ne prouve pas un héritage intergénérationnel TL**.
- **Implémentation :** poids/code d'utilisation publics pour plusieurs modèles ; vérifier séparément les conditions des poids et les licences des bases Qwen/Llama utilisées pour les modèles dérivés.

**Conclusion DeepSeek :** leur efficacité résulte d'un assemblage particulier de science et d'ingénierie. Le résultat démontre l'intérêt de concevoir le travail informatique autour de contraintes concrètes ; il ne fournit pas un opérateur universel de « faible ressource » pour TL.

## 8. Raccord à l'apprentissage informé, PINN et SciML

Le document [Apprentissage informé, PIML, PINNs et conception tllib](APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md) traite déjà l'utilisation de lois, connaissances a priori, biais inductifs, contraintes fortes/souples, simulations, modèles hybrides, observations symboliques et retours. Il documente les limites, travaux et bibliothèques de calcul pertinentes (dont DeepXDE et l'écosystème SciML).

**Le présent document n'ajoute pas un « Principe = régularisation » ni un « Message = donnée synthétique ».** Il étend le panorama par des travaux d'enseignement, de sélection, d'adaptation, de continuité, de distribution et de calcul efficace. Les huit objets TL ne correspondent pas aux huit types d'information de l'Informed Machine Learning ; leur articulation dépend des définitions et contrats TL.

Exemple correct de complémentarité : une Pratique informatiquement fondée sur un modèle PINN peut utiliser un solveur, un algorithme d'échantillonnage adaptatif et un calcul différentiel existants ; le fonctionnement scientifique TL, ses participants, ses relations, ses conditions de transmission et ses évaluations restent des responsabilités distinctes.

## 9. Carte de réemploi : quels travaux, pour quels besoins ?

| Besoin computationnel | Références ou méthodes pertinentes | Ce qu'on peut réutiliser | Limite TL essentielle |
| --- | --- | --- | --- |
| Ordonner des observations et activités d'un algorithme | Curriculum Learning, Learning to Teach | Méthodes de présentation et stratégies adaptatives | Le parcours scientifique TL ne devient pas un curriculum |
| Chercher un petit ensemble d'enseignement | Machine Teaching, Super-Teaching | Mathématiques d'enseignement optimal si ses hypothèses sont réunies | Maître n'a pas obligation de connaître la solution |
| Réduire le coût d'annotation | Active Learning | Sélection/oracle et évaluations | Aucune information absente n'est créée |
| Réduire les exemples et calculs d'entraînement | RHO-LOSS, GRAD-MATCH, Data Diet, DVRL, Selective Backprop | Algorithmes de sélection, scores, implémentations et résultats théoriques | Score de modèle ≠ acquis scientifique du Disciple |
| Condenser un entraînement | Dataset Distillation | Optimisation d'observations synthétiques | Dataset synthétique ≠ noyau invariant TL |
| Réutiliser des comportements | Knowledge Distillation, DeepSeek-R1 | Algorithmes de distillation et modèles disponibles | Distillation ≠ transmission TL validée |
| Prévenir certains oublis | GEM, petites mémoires, Replay | Projections, tampons et outils Continual Learning | Replay ≠ mémoire TL ≠ Tradition |
| Adapter avec peu d'exemples | MAML, Prototypical Networks, Transfer Learning | Algorithmes de méta-apprentissage/few-shot | Non universels ; apprentissage initial coûteux |
| Adapter avec moins de paramètres | LoRA / PEFT | Algorithmes et outils pour architectures compatibles | Paramètres appris ≠ schèmes/objets TL |
| Répartir un entraînement | FedAvg / Flower | Communications et agrégation | Fédération informatique ≠ Communauté TL |
| Optimiser de grands modèles | DeepSeek-V3, GRPO, DualPipe | Techniques et réalisations spécialisées | MoE/GRPO ne sont pas des lois TL |
| Exploiter lois et connaissances préalables | PIML, PINN, SciML, IML (document voisin) | Bibliothèques, méthodes, mathématiques adaptées | Principe TL ≠ loi physique ou loss imposée |

Cette carte ne représente **aucune nouvelle hiérarchie normative entre les huit objets** et ne signifie pas qu'une application TL doit employer toutes les méthodes.

## 10. Inventaire des implémentations candidates : statut et prudence de licence

Les références ci-dessous sont des projets scientifiques existants. La présence d'un dépôt, d'une licence permissive ou de commits récents ne prouve ni son adéquation au contrat TL ni son fonctionnement dans le produit. Les métadonnées de licence ont été consultées sur GitHub au 2 décembre 2026 ; **elles ne dispensent pas d'examiner les fichiers LICENSE, modèles, données, dépendances et versions précises avant adoption**.

| Projet | Usage potentiel | Licence du dépôt signalée | Position provisoire |
| --- | --- | --- | --- |
| [CORDS](https://github.com/decile-team/cords) | GRAD-MATCH, GLISTER, CRAIG, méthodes de sélection | MIT | Candidat d'expérimentation et référence d'algorithmes |
| [RHO-Loss](https://github.com/OATML/RHO-Loss) | Sélection par perte réductible | Apache-2.0 | Code de recherche à qualifier |
| [DVRL / google-research](https://github.com/google-research/google-research/tree/master/dvrl) | Valeur d'observations | Apache-2.0 au dépôt parent | Code de recherche ; vérifier fichiers locaux |
| [Dataset Distillation](https://github.com/ssnl/dataset-distillation) | Condensation d'exemples | MIT | Code de recherche historique |
| [Avalanche](https://github.com/ContinualAI/avalanche) | Continual Learning, rejeu, baselines | MIT | Candidat d'expérimentation spécialisé |
| [GEM original](https://github.com/facebookresearch/GradientEpisodicMemory) | Référence historique de projection | Métadonnée non concluante ; dépôt archivé | **Ne pas intégrer directement sans examen juridique et technique** |
| [MAML original](https://github.com/cbfinn/maml) | Méta-apprentissage | MIT | Référence historique ; dépendances anciennes |
| [Flower](https://github.com/flwrlabs/flower) | Entraînement fédéré | Apache-2.0 | Candidat applicatif lorsque fédération utile |
| [PEFT](https://github.com/huggingface/peft) | LoRA et adaptations paramétriques | Apache-2.0 | Candidat pour modèles compatibles |
| [TRL](https://github.com/huggingface/trl) | GRPO et post-entraînement RL | Apache-2.0 | Candidat pour travaux RL adaptés |
| [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) | Modèles et code publiés | MIT pour le dépôt | Étude spécialisée ; vérifier licences de poids |
| [DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1) | Modèles distillés et usages | MIT pour le dépôt | Étude spécialisée ; vérifier modèles sous-jacents |
| [DualPipe](https://github.com/deepseek-ai/DualPipe) | Recouvrement calcul/communication | MIT | Référence d'infrastructure distribuée |
| [DeepXDE](https://github.com/lululxvi/deepxde) | PINN et calcul informé (étude voisine) | LGPL-2.1 | Réemploi spécialisé avec examen des obligations |

**Décision de méthode, non décision de dépendance :** aucun de ces projets n'est ajouté automatiquement à tllib. Les algorithmes peuvent être utilisés via l'application ou des providers explicitement qualifiés ; le moteur TL ne doit pas devenir un assemblage obligatoire de frameworks externes.

## 11. Effets possibles, coûts et pièges de mesure

| Gain recherché | Ce qui peut le produire dans certains travaux | Surcoût à compter | Conclusion à ne pas tirer |
| --- | --- | --- | --- |
| Moins d'exemples étiquetés | Active Learning, Machine Teaching, Transfer Learning | Oracle, enseignant, préentraînement, sélection | TL crée les informations absentes |
| Moins de mises à jour | RHO-LOSS, GRAD-MATCH, Selective Backprop | Estimation, scores, forward, réévaluation | Moins d'étapes = même réduction de temps/énergie |
| Qualité supérieure à budget donné | Curriculum, bonnes connaissances, sélection | Informations préalables et optimisation auxiliaire | Gain causé par TL sans contrôle |
| Adaptation à peu de données | MAML, Prototypical Networks, PEFT | Apprentissage préalable, modèle de base, biais de domaine | Entraînement total à faible coût |
| Moins d'oubli | GEM, Replay, Tiny Memories | Tampon, projections, contrôles | La mémoire informatique est la Tradition |
| Coût inférieur de déploiement | Distillation, LoRA, modèles distillés | Grand enseignant et distillation | Coût initial de l'enseignant nul |
| Moins de communication | FedAvg, DualPipe | Calcul local, synchronisation, disponibilité | Plus de participants TL = plus de vitesse |
| Moins de mémoire activée | MLA, MoE, FP8 selon contexte | Routage, mémoire totale, précision, conversion | Applicable à tout algorithme et toute modalité |

Le contenu disponible, l'information effectivement acquise, la modification informatique, la Compétence constatée, la transformation scientifique du Disciple et le développement de la Tradition **ne sont pas synonymes**. L'utilisation d'une technique de sélection ne qualifie pas son effet scientifique TL.

## 12. Conséquences concrètes pour le design de tllib

### 12.1. Réemployer sans substituer

- **Science TL :** implémenter uniquement les opérations autorisées par les manuscrits, les mathématiques et les handoffs de tllib-specs. Les contrats peuvent être exécutables, conditionnellement exécutables ou uniquement structurels.
- **Méthodes générales déjà connues :** exploiter les algorithmes et bibliothèques éprouvés lorsqu'un travail et ses ressources l'exigent. Aucun nouvel optimiseur, solveur, framework fédéré ou système RL n'est à reconstruire par défaut.
- **API et runtime :** conserver moteur C++20 unique, API C++/Python, registry et providers explicites, interopérabilité numérique et contrôles de conformité. Une bibliothèque Python spécialisée ne doit pas devenir un second moteur scientifique normatif.
- **Acteurs et ressources :** un Disciple ne correspond pas obligatoirement à un modèle ; plusieurs Disciples peuvent partager une ressource, un Disciple peut exploiter plusieurs modèles. Ne pas imposer une copie de modèle ou un accélérateur par rôle.
- **Relations et activités :** ne mobiliser que les relations/contrats scientifiquement pertinents ; aucune activation automatique des trente types de relations ni mise à jour globale par chaque opération.
- **Mémoire et continuité :** préserver provenance, références et effets établis sans dupliquer systématiquement toutes les données. Importer un fichier, distiller des poids ou reprendre un entraînement ne démontre pas la formation d'une Tradition.
- **Évaluation–Régulation :** distinguer mesure technique, constat scientifique, diagnostic, décision, intervention et effet observé. Un calcul numérique de correction ne modifie pas automatiquement un Disciple ou une ressource.

### 12.2. Critère pratique de choix d'une méthode déjà publiée

Avant tout réemploi informatique, partir d'**un besoin réel** associé à une activité et, lorsqu'il existe, au contrat TLC-FC exact :

1. Identifier la fonction informatique recherchée et les données/ressources réellement disponibles.
2. Vérifier que le besoin n'est pas déjà couvert par le moteur, le runtime, l'application ou un provider en place.
3. Vérifier la correspondance mathématique de l'algorithme externe avec ses hypothèses et la portée de son résultat ; distinguer article, code de référence, version et licences.
4. Choisir entre simple réemploi par l'application, outil d'expérience, adaptateur/provider explicite ou, seulement si nécessaire, composant technique intégré.
5. Préserver invariants, ownership, erreurs, provenance, conditions d'exécution, absence de faux succès et cohérence avec les tests existants.
6. Mesurer coût et qualité avant d'annoncer un bénéfice ; ne pas considérer une comparaison de benchmarks ordinaires comme preuve scientifique TL.

Aucun nouveau planificateur, inventaire universel des schèmes, « score global TL », règle de sélection de données, table de correspondance objet–algorithme ou dépendance obligatoire à PINN, DeepSeek, Transformers, RL, GPU ou LoRA n'est proposé.

## 13. Protocole de recherche pour établir un éventuel gain propre à TL

Les expériences futures peuvent exploiter les six familles de travaux sans TL déjà constituées et les cas de continuation, contributions et partage de ressources **sans transformer ces exemples en définition générale de TL**.

**Trois comparateurs nécessaires lorsque la méthode extérieure est pertinente :**

- **A — Référence classique sans TL :** modèle, algorithme, données, ressources et protocole explicités.
- **B — Référence sans TL mais avec méthode existante :** même tâche et accès à l'information équivalent, exploitant par exemple curriculum, sélection, distillation, PINN ou continual learning.
- **C — Système TL fonctionnel, avec les mêmes moyens existants lorsqu'ils sont applicables :** opérations TL conformes et responsabilités scientifiques observables séparées.

Le contraste B–C est essentiel : une amélioration uniquement due à LoRA, un Principe externe, davantage d'observations, de modèles préentraînés ou un meilleur échantillonnage **ne suffit pas** à attribuer une efficacité supplémentaire à TL. L'expérience peut conclure à un gain, à une absence de gain, à une dégradation ou à une impossibilité d'attribution.

**Mesures distinctes :** qualité de tâche, erreur ou métriques de décision adaptées ; observations et annotations réelles, synthétiques ou héritées ; temps total, temps à qualité cible, nombre de mises à jour, mémoire RAM/VRAM, communications, transfers, coûts de providers, temps de l'enseignant, coût de création des ressources en amont, énergie si mesurée ; robustesse, oubli et transfert lorsque pertinents. Les résultats TL sont évalués uniquement selon leurs propres contrats et preuves, jamais par conversion implicite d'une métrique ML en Compétence ou Vertu.

**Contrôles :** même budget et matériel dans les comparaisons pertinentes, graines multiples, séparation des ensembles, information auxiliaire de même statut, absence de fuite du test, signalement des échecs et cas défavorables, conditions de licence et versions reproductibles. Des comparaisons à budget fixe et à qualité cible répondent à des questions différentes ; l'énergie ne doit pas être devinée depuis la durée.

**Continuité :** mesurer aussi plusieurs activités successives et le coût cumulé de construction, transmission, réemploi et adaptation. Le coût initial peut être supérieur mais amorti ensuite ; le contraire est également possible. Le nombre de participants n'est pas une mesure suffisante de parallélisme utile ou d'efficacité.

**Statut :** aucun essai scientifique TL ou intégration des bibliothèques mentionnées n'est exécuté par ce document. Les benchmarks CPU/GPU déjà publiés restent **sans TL**.

## 14. Synthèse retenue et frontière avec les questions ouvertes

Les recherches antérieures montrent que, sous conditions, il est possible d'obtenir des avantages en sélectionnant mieux des observations, en adaptant leur présentation, en apprenant à enseigner, en conservant des acquis informatiques, en transférant des comportements ou en réorganisant le calcul.

Les coûts de ces mécanismes sont réels : enseignant ou prédicteur auxiliaire, génération d'exemples, préentraînement, mémoire, communication, vérification et sélection. **La question utile pour tllib est celle de la contribution nette et mesurable de leur mobilisation par des travaux exécutés au sein de systèmes TL scientifiquement conformes.**

La présente revue justifie **le réemploi ciblé**, non une nouvelle science de l'efficacité ni une pile de bibliothèques obligatoires. Pour la suite du produit, les familles à conserver comme références de travail sont :

- enseignement et guidage : Machine Teaching, Super-Teaching, Curriculum Learning, Learning to Teach ;
- utilité des données et calculs : RHO-LOSS, GRAD-MATCH, DVRL, Data Diet, Selective Backprop, Active Learning ;
- continuité et transmission informatique : GEM, Replay, mémoires réduites, distillation, MAML et PEFT ;
- calcul collectif et spécialisation : FedAvg, DeepSeekV3, DeepSeekMath/GRPO et DeepSeek-R1 ;
- connaissance a priori et méthodes numériques : PIML, PINN et SciML **déjà couverts par le document voisin**.

Les questions normatives ouvertes (notamment celles de la reconnaissance scientifique, de la générativité, de la mémoire et de la calibration) restent dans les sources qui les portent. Une technique extérieure ne peut les résoudre par simple correspondance de vocabulaire. La détermination d'un gain TL supplémentaire demeure expérimentale.

**Conclusion de conception :** réutiliser les sciences, algorithmes et réalisations disponibles ; développer et tester ce qui appartient réellement à TL ; permettre le fonctionnement dans les limites effectives des données et ressources sans conditions scientifiques matérielles arbitraires ; mesurer honnêtement l'apport et le coût total.

## 15. Références et traçabilité

Les liens des sections 3 à 7 renvoient aux articles d'origine et aux dépôts correspondants. Pour une bibliographie primaire, les ouvrages centraux sont :

- Bengio et al. (2009), *Curriculum Learning*, ICML.
- Zhu (2015), *Machine Teaching: An Inverse Problem to Machine Learning and an Approach Toward Optimal Education*, AAAI.
- Hinton, Vinyals & Dean (2015), *Distilling the Knowledge in a Neural Network*.
- Schaul et al. (2016), *Prioritized Experience Replay*, ICLR.
- Lopez-Paz & Ranzato (2017), *Gradient Episodic Memory for Continual Learning*, NeurIPS.
- Finn, Abbeel & Levine (2017), *Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks*, ICML.
- Snell, Swersky & Zemel (2017), *Prototypical Networks for Few-shot Learning*, NeurIPS.
- McMahan et al. (2017), *Communication-Efficient Learning of Deep Networks from Decentralized Data*, AISTATS.
- Ma et al. (2018), *Teacher Improves Learning by Selecting a Training Subset*, AISTATS.
- Fan et al. (2018), *Learning to Teach*, ICLR.
- Wang et al. (2018), *Dataset Distillation*.
- Jiang et al. (2019), *Accelerating Deep Learning by Focusing on the Biggest Losers*.
- Chaudhry et al. (2019), *On Tiny Episodic Memories in Continual Learning*.
- Yoon, Arık & Pfister (2020), *Data Valuation using Reinforcement Learning*, ICML.
- Paul, Ganguli & Dziugaite (2021), *Deep Learning on a Data Diet*, NeurIPS.
- Killamsetty et al. (2021), *GRAD-MATCH*, ICML.
- Hu et al. (2021/2022), *LoRA: Low-Rank Adaptation of Large Language Models*.
- Mindermann et al. (2022), *Prioritized Training on Points that are Learnable, Worth Learning, and not yet Learnt*, ICML.
- DeepSeek-AI (2024), *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models*.
- DeepSeek-AI (2024), *DeepSeek-V3 Technical Report*.
- DeepSeek-AI (2025), *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*.

**Traçabilité de cette étude :** lecture des documents de conception voisins sur la branche documentaire, examen ciblé des sources primaires publiques et vérification des métadonnées GitHub des projets logiciels cités. Les chiffres restent attribués à leurs auteurs. La vérification des métadonnées de licence ne constitue ni audit juridique, ni installation, ni test de compatibilité, ni validation scientifique des méthodes. Aucune modification des mathématiques, du registre, des handoffs normatifs ou du code de tllib n'est effectuée.
