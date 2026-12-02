# Tradition Learning — Qualité de l'apprentissage, vitesse et efficacité des ressources

**Statut :** consolidation de conception pré-implémentation, non normative, soumise à revue.  
**Produit :** `tllib`, moteur scientifique C++20 unique, API C++/Python, runtime et providers explicites.  
**Date :** 2 décembre 2026.  
**Périmètre :** contribution computationnelle du fonctionnement intégré de TL aux apprentissages IA ; efficacité en données, transmission, orientation, frugalité, capitalisation, architecture low-data et calibration scientifique. Cette consolidation remplace la première rédaction du groupe 3 au même emplacement, sans modifier les contrats ni rouvrir les fondements.

## 1. Orientation et autorité

La disponibilité de données et de ressources de calcul influence les expériences qu'un développeur peut entreprendre. Dans des environnements où les accélérateurs et les budgets sont difficiles d'accès, notamment en Afrique, cette contrainte est particulièrement importante. Elle n'est pourtant pas une condition constitutive de TL.

**Concevoir TL dans son universalité, puis mesurer les conséquences de son fonctionnement sur la qualité, la vitesse et l'efficacité de l'apprentissage.** Il n'y a pas de mode scientifique LowData, BigData, CPU ou GPU, ni de seuil matériel qui détermine la nature de TL. Les dispositifs, bibliothèques numériques, modèles et algorithmes restent exploités selon les pratiques informatiques ordinaires. Les préconditions propres aux opérations et les limitations matérielles effectives demeurent applicables.

Notre question est de savoir comment les trois entités, les huit objets, les trente relations, les structures et les opérations scientifiques de TL peuvent contribuer ensemble à mieux apprendre, à atteindre une qualité donnée plus rapidement et à mieux utiliser les moyens disponibles. Il ne s'agit ni d'ajouter une couche d'optimisation générique au-dessus d'un entraînement, ni d'inventer une nouvelle théorie. Les avantages, y compris la généralisation, la robustesse, la réduction des biais et le faible besoin en observations, restent des hypothèses à éprouver.

### 1.1. Sources et continuité

- Manuscrit développé `TraditionLearning.pdf` (748 pages PDF, pagination imprimée décalée d'une page) : §12.1.1–12.1.4, §13.1.1–13.1.4, §13.2.1–13.2.2 et §25.2–25.9.
- Manuscrit `Tradition Learning - main.pdf` (148 pages) : §2.4–2.5, §3.1.1, §3.9.1, §3.20.1 et discussion des axiomes communautaires ; l'objectif low-data et la nécessité de calibration y précèdent le développement architectural détaillé.
- [Mathématiques du domaine 33](../../../maths/33-low-data-architecture/architectural-principles-for-low-data-environments.md), [catalogue des handoffs](../../../handoff/domains/low-data-architecture/catalog.json), [gel scientifique](../../../reports/handoff/low-data-architecture/scientific-freeze.md), [statuts individuels](../../../registry/domain-finalization/low-data-architecture/feature-status.yaml), [questions à arbitrer](../../../registry/domain-progress/low-data-architecture/decision-required.yaml). La source mathématique lue sur main a le blob 06bf42f0adfb98be51afe83bb4d0ca8e8f28177d, identique à celui du gel.
- [Constitution et frontières](CONSTITUTION_ET_FRONTIERES.md), [apprentissage informé](APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md), [Tradition A–B–C](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [robustesse et observabilité](ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md), [composition et simulation](INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md).
- [tllib : README](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/README.md), [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PRODUCT-CONTRACT.md), [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARCHITECTURE.md), [fondations avant domaines](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/FOUNDATION-BEFORE-DOMAINS.md), [runtime natif](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/NATIVE-RUNTIME-PROVIDERS.md).

La première rédaction s'appuyait sur le snapshot de conception 940f3457077f97d2d6c5fa15943cc0417170af3a. La consolidation reprend les études disponibles sur la branche au commit c6a61df2618323588f6c3d411b7f406cb6f0ed07, ainsi que les réflexions A–E et les deux synthèses de travail du 2 décembre 2026. Les contrats publiés, et non cette note, déterminent les obligations exécutables. Aucun nouvel audit exhaustif des 694 packages n'est effectué.

- [Onze éléments et six familles de travaux IA](EXERCICES_PARCELLES_SIX_FAMILLES_11_ELEMENTS.md), [schèmes](../fondements/SCHEMES_NOTES_DE_TRAVAIL.md), [entités](entities/README.md), [objets](objects/README.md), [relations](relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [structures collectives](structures/README.md), [sept phases](SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [dimensions complémentaires](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md), [évaluation–régulation](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md).

## 2. Le travail d'apprentissage et les ressources

Les onze éléments identifiés dans les travaux sans TL restent valables. Leur articulation peut évoluer au cours d'un système TL, sans correspondance univoque avec ses concepts scientifiques.

| Élément classique | Contribution computationnelle à étudier |
| --- | --- |
| Problème | Approfondir collectivement la compréhension du problème, sans confondre celui-ci avec la Mission |
| Finalité | Orienter les activités et apprécier les résultats |
| Tâche | Articuler les activités complémentaires |
| Sources d'apprentissage | Sélectionner, confronter et exploiter les observations et autres sources |
| Ressources | Partager et mobiliser les moyens pertinents |
| Algorithme d'apprentissage | Exploiter des méthodes disponibles, compatibles ou complémentaires |
| Modèle | Recevoir et intégrer les contributions computationnelles sans identité automatique avec le Disciple |
| Configuration | Adapter les activités à partir des acquis et évaluations |
| Critère d'apprentissage | Mobiliser les connaissances et orientations pertinentes, sans assimiler les objets TL à des termes de perte |
| Évaluation | Confronter résultats, acquis et effets dans leur portée respective |
| Mécanisme de modification | Appliquer les interventions autorisées sur les structures accessibles |

Les onze éléments sont des responsabilités d'analyse et non onze classes obligatoires. Régression, classification, clustering, génération, représentation et politique de décision constituent des exemples de travaux, pas des catégories scientifiques de TL. La Mission peut rester ouverte, le Maître ignorer la solution et les Disciples découvrir.

### 2.1. Ce que les expériences sans TL ont établi

Les mesures existantes isolent deux questions : la vitesse d'exécution d'un travail donné et la qualité obtenue dans un délai donné.

| Expérience | Conditions | Observation |
| --- | --- | --- |
| [REG-001, CPU initial](../benchmarks/ressources_cpu_gpu/RESULTATS_INITIAUX.md) | MLP, lot complet, 150 mises à jour, 3 graines, 1 600 / 32 768 observations | Médianes 0,1676 / 4,3983 s ; RMSE 0,872 / 0,875 kUSD fictifs ; aucun GPU dans cette première exécution |
| [REG-001, CPU/Tesla T4 Kaggle](../benchmarks/ressources_cpu_gpu/ANALYSE_KAGGLE_2026-12-02.md) | Même charge de 32 768 observations, 150 mises à jour, 5 graines appariées | 6,025861 s CPU / 0,320552 s GPU ; rapport 18,79840 ; RMSE médianes 0,875169337 / 0,875169814 |
| [BUDGET-REG-002, Kaggle](../benchmarks/ressources_cpu_gpu/budget_temps/ANALYSE_KAGGLE_2026-12-02.md) | 32 768 observations, budget 2 s, 3 graines appariées | 53 / 931 mises à jour médianes ; RMSE 2,076738 / 0,793921 (CPU/GPU) |
| Même essai à 8 s | 32 768 observations, 3 graines | 213 / 3 798 mises à jour ; RMSE 0,829499 / 0,794551 ; une des trois paires est défavorable au GPU |

À nombre de mises à jour égal, le gain de débit du GPU sur la grande charge ne modifie pratiquement pas la qualité obtenue. À temps égal, davantage de mises à jour peut améliorer le résultat, mais ne le garantit pas ; les petites charges ne présentent pas systématiquement un avantage GPU. Les chronométrages sont spécifiques aux environnements et aux protocoles (échauffement, transferts et synchronisation explicités dans les analyses). L'énergie n'a pas été mesurée ; le temps égal ne signifie pas coût, énergie ou mémoire égaux. Le CPU initial n'est pas celui de la comparaison appariée. Les données individuelles publiées et la provenance restent dans les dossiers de benchmark. Ces essais ne démontrent aucun effet de TL.

La puissance de calcul conditionne ce qu'il est possible d'exécuter dans un budget donné ; elle ne suffit pas à déterminer ce qui est appris. L'objectif est de rechercher une meilleure qualité, un temps moindre à qualité comparable, et une meilleure efficacité globale. La frontière de Pareto peut servir à analyser les compromis entre mesures informatiques, sans produire un score scientifique TL. À titre d'illustration exclusivement, des couples fictifs (qualité sur 10, minutes) pourraient être CPU sans TL (4,60), CPU avec TL (6,40), GPU sans TL (8,20), GPU avec TL (9,15). Ce ne sont ni des observations ni des objectifs numériques garantis.

### 2.2. Distinction des ressources, budgets et informations

| Ressource ou contrainte | Ce qui doit rester distinct | Conséquence de conception |
| --- | --- | --- |
| Données | Quantité, qualité, couverture, annotations, observations indépendantes, accès | Inventorier les sources réellement accessibles ; ne pas confondre absence d'annotation et absence de toute information |
| Connaissances et transmission | Principes, Message, autres objets, Discours, démonstrations et acquis | Exploiter les contenus disponibles par les relations et opérations TL autorisées |
| Calcul | CPU, GPU, temps, mémoire, transferts, énergie, disponibilité | Mobiliser le backend compatible et mesurer le coût réel, pas un score scientifique |
| Supports et continuité | Supports scientifiques identifiés et représentation numérique, sauvegardes, provenance | Préserver la possibilité de reprise et les conditions de transmission ; pas de confusion entre copie de fichiers et redondance scientifique |
| Acteurs et contexte | Disponibilité des Maîtres, activités des Disciples, participation communautaire, contexte | Traiter la disponibilité et l'exécution des opérations au cas par cas |
| Calibration | Paramètres scientifiques, données d'estimation, incertitude et domaine de validité | Ne pas remplacer l'inconnu par une valeur arbitraire ni par une mesure de performance IA |

**LD-01 — Universalité.** Low-data est une situation et un objectif de fonctionnement, pas une condition constitutive supplémentaire. La réduction de données ne dispense pas de la Mission, des rôles, des relations ou des conditions scientifiques pertinentes.

**LD-02 — Budgets distincts.** Les limites de données, de calcul, de temps et d'accès sont des contraintes d'exécution ou d'expérience selon leur nature. Elles n'identifient pas les Capacités scientifiques du Disciple ni les limites théoriques de transmission du Maître. Une opération admissible scientifiquement peut rester indisponible matériellement.

## 3. Contribution du fonctionnement scientifique intégré

Les études de définition et de représentation déjà menées conservent leur autorité de conception dans leurs périmètres. Les tableaux suivants identifient des contributions potentielles, pas de nouvelles définitions, équations, fonctions normatives ou dépendances entre contrats.

### 3.1. Les trois entités

| Entité | Contribution recherchée | Risque à maîtriser |
| --- | --- | --- |
| Maître | Mobiliser maîtrise, connaissances, Principes, Pratiques et moyens de Guidage ; transmettre et apprendre des retours des Disciples, même sans connaître la solution | Dépendance permanente, goulot central, interventions redondantes |
| Disciple | Unité scientifique d'apprentissage : acquérir, investiguer, exploiter, recevoir et contribuer ; trajectoire et acquis propres | Répétition intégrale des activités, conflit de modifications, attribution fictive |
| Communauté | Mémoire collective, confrontation, reconnaissance, régulation et continuité des contributions ; propriétés collectives propres | Coordination et évaluations globales excessives, propagation de conclusions erronées |

Un Disciple n'est ni un modèle, ni une couche, ni un neurone, ni un worker. Un Maître n'est pas nécessairement un modèle enseignant. Un participant peut mobiliser plusieurs modèles ; plusieurs participants peuvent partager un modèle ou certaines ressources ; des ressources distinctes restent également possibles. La Communauté n'est ni une collection de modèles ni une base de données. Le nombre de participants ne fixe pas le nombre de modèles, datasets, optimiseurs ou processus.

### 3.2. Les huit objets fondamentaux

| Objet | Nature conservée | Contribution recherchée |
| --- | --- | --- |
| Message | Contenu susceptible d'être compris, distinct du Discours qui le présente | Acquisition et transmission de contenus sans redécouverte systématique |
| Principes | Contenus structurants contextualisés | Orienter l'interprétation et la formation des schèmes ; examiner les contradictions |
| Valeurs | Orientations axiologiques | Apprécier et prioriser les connaissances, activités et résultats |
| Vertus | Dispositions durables et adaptables | Stabilité, discernement, ouverture aux corrections justifiées |
| Capacités | Potentiels dynamiques, éventuellement latents | Mobiliser et développer les possibilités d'action |
| Compétences | Maîtrises actualisées et démontrables | Exploiter les savoir-faire développés dans de nouvelles activités |
| Pratique | Moyen d'apprendre, définition distincte de sa réalisation | Exercer et adapter les activités d'apprentissage avec les moyens classiques |
| Expérience vécue | Acquis représentationnels intégrés et conservés | Permettre aux activités futures de bénéficier des apprentissages antérieurs |

Ces objets ne sont ni huit métadonnées de features, ni huit couches ou pertes. Le Principe peut orienter la compréhension d'un Message ; la Pratique mobilise les Capacités et peut contribuer au développement des Compétences, des Vertus et des acquis intégrés. Les Valeurs peuvent orienter cette activité. Les interactions ne constituent pas huit étapes obligatoires.

Les contre-épreuves existantes sur la conservation/révision justifiée (observation aberrante versus véritable changement de régime) illustrent la distinction : une Valeur oriente l'appréciation, une Vertu concerne une disposition durable, une Compétence une maîtrise manifestée. Une méthode robuste imposée n'établit aucune de ces acquisitions à elle seule. Ne pas inventer un score ou un hyperparamètre TL pour les représenter.

### 3.3. Les trente relations

| Relation Entité–Entité | Contribution possible |
| --- | --- |
| Maître–Disciple | Guidage et transmission individualisés |
| Maître–plusieurs Disciples | Organisation collective et complémentarité, sans la réduire à une somme de relations individuelles |
| Maître–Maître | Complémentarité des maîtrises et interventions |
| Disciple–Disciple | Collaboration, confrontation et transmission des acquis |
| Maître–Communauté | Enrichissement, régulation et continuité de la transmission |
| Disciple–Communauté | Accès aux acquis disponibles, contribution et reconnaissance |

| Objet | Maître–Objet | Disciple–Objet | Communauté–Objet |
| --- | --- | --- | --- |
| Message | Présentation/transmission | Compréhension | Circulation |
| Principes | Guidage | Incorporation/exploitation | Examen et préservation |
| Valeurs | Orientation | Intégration | Régulation |
| Vertus | Exemplarité | Développement | Reconnaissance des manifestations |
| Capacités | Développement | Mobilisation/actualisation | Soutien collectif |
| Compétences | Formation | Maîtrise | Validation |
| Pratique | Démonstration/guidage | Exercice/adaptation | Partage de moyens |
| Expérience vécue | Exploitation pour transmettre | Intégration/mobilisation | Continuité |

Une activité peut mobiliser plusieurs relations : référencer une seule fois les ressources et observations communes, tout en distinguant les effets propres de chaque relation. Ni propagation automatique à toutes les relations voisines ni trente traitements à chaque itération. Les compositions scientifiques spécifiques et les preuves de complétude demeurent celles des sources.

### 3.4. Structures, phases et dimensions

| Concept | Contribution computationnelle envisagée |
| --- | --- |
| Cohorte | Collaboration structurée, complémentarité et synergie entre Disciples |
| Génération et filiation | Continuité des parcours et transmissions dans la Tradition |
| Cascade, Maîtres-relais | Propagation, préservation, adaptation et extension des possibilités de transmission |
| Branches | Exploration et différenciation sans remise en cause automatique des acquis |
| Tradition | Héritage vivant, intégré, évolutif et transmissible |
| Temporalité | Activités et évolutions à plusieurs échelles |
| Mémoire | Influence opératoire du passé, distincte d'une archive |
| Contexte et culture | Portée d'exploitation et fonctionnement partagé |
| Identité et réflexivité | Continuité des participants, examen et adaptation de leur propre fonctionnement |
| Finalité et téléologie | Orientation évolutive des activités |
| Évaluation–Régulation | Observation, examen, décision et intervention appropriées |
| Robustesse, équité, interactions et composition | Examiner perturbations, appréciations et compositions selon leurs contrats |

La Cohorte n'est pas une quatrième entité ; une Génération exprime une continuité de filiation et non une profondeur de graphe, un lot ou un niveau synchronisé. Les participants, relations, Cohortes, Maîtres-relais et branches peuvent apparaître, évoluer et coexister sous leurs conditions scientifiques. La promotion d'un Disciple ne découle pas d'un score ou d'une itération.

Les sept phases — Initiation, Imprégnation, Guidage, Incorporation, Intégration, Validation, Autonomisation — décrivent le parcours scientifique, pas un pipeline informatique imposé. La compression, la générativité, la ritualisation, l'amplification, la redondance et la résistance au bruit sont traitées en §6 ; elles conservent leurs fonctions.

## 4. Les cinq axes A–E : effets et moyens transversaux

A–E ne sont ni cinq modules ni cinq modes à activer. Ils servent à relier les concepts existants à leur fonctionnement computationnel et aux effets recherchés.

### A — Efficacité en données et investigation

Un schème est un terme de travail pour un contenu représentationnel interne acquis ou modifié (relation, régularité, caractéristique, corrélation, abstraction, etc.), susceptible de contribuer au fonctionnement. Message, Discours et schème restent distincts ; le schème n'est pas un neuvième objet, une feature, une activation ou un poids. Il peut être distribué, opaque, erroné, latent ou non isolable. Les poids, arbres, distributions, politiques, mémoires et structures symboliques peuvent en être des supports. Distinguer acquisition, consolidation, modification, combinaison, correction, perte et meilleure exploitation d'un acquis sans modification nécessaire.

Les besoins d'apprentissage peuvent concerner des connaissances absentes, partielles, trompeuses, non consolidées, mal exploitées, non combinées ou encore inconnues. Ce sont des catégories diagnostiques de travail, non des états TL. Examiner le comportement, les contenus internes accessibles (une information décodable n'est pas nécessairement causalement utilisée), les acquis disponibles et l'environnement ; rechercher les moyens pertinents. Il n'existe pas d'inventaire universel des schèmes.

| Traitement informatique possible | Fonction |
| --- | --- |
| Observation | Examiner une situation |
| Application | Exploiter une connaissance disponible |
| Vérification | Examiner sa validité et son applicabilité |
| Approfondissement | Compléter ou consolider |
| Apprentissage | Acquérir un contenu nouveau |
| Correction | Réviser un acquis |

Une répétition peut consolider, un exemple apparemment redondant révéler une contradiction et un échec informer une activité future. L'utilité ne se connaît pas toujours avant le calcul. Aucune règle générale ne permet d'écarter définitivement un élément parce qu'il a déjà été examiné.

Les moyens d'investigation et les résultats existants peuvent orienter des Pratiques : observations ciblées, comparaison, démonstration, exploration, sollicitation d'un participant, mobilisation d'un Principe, ressources externes ou environnement. Le système ne crée pas une information indisponible.

### B — Transmission computationnelle

Distinguer transfert de support, présentation/transmission du contenu, acquisition et intégration chez le destinataire. Plusieurs formes techniques, directes, indirectes ou par reconstruction, sont envisageables :

| Forme | Supports ou moyens candidats |
| --- | --- |
| Paramétrique | Poids, coefficients, composants compatibles |
| Représentationnelle | Représentations intermédiaires, alignement ou projection |
| Comportementale | Sorties, distributions, décisions |
| Structurelle | Règles, graphes, fonctions et relations |
| Démonstrative | Exemples, actions et trajectoires |
| Méthodologique | Procédures, Pratiques et méthodes |
| Générative | Contenus permettant de reconstruire d'autres connaissances |

Deux architectures différentes peuvent acquérir des contenus comparables sans représentations identiques. Ne pas exiger l'extraction exhaustive des schèmes. Vérifier accès, compatibilité, portée, adaptation, acquisition et effets ; un modèle exécutable peut lui-même servir de ressource. La copie d'un support, la distillation ou la fidélité des sorties ne garantissent pas une transmission scientifique réussie. Un contenu transmis peut être inadéquat dans un nouveau contexte.

### C — Apprentissage orienté

Les objets et relations TL doivent agir effectivement sur les activités : sources, configuration, initialisation, architecture, espace des hypothèses, critères, algorithmes, mécanismes de modification, représentations internes ou évaluations, selon les moyens disponibles. Un même Principe peut être mobilisé par des Pratiques ciblées, une contrainte structurelle, une orientation de l'optimisation ou un examen de résultats, sans devenir nécessairement un terme de loss.

Démonstration, questionnement, correction et silence sont des opérateurs existants du Guidage (manuscrit développé, chapitre 17). Leurs contrats déterminent les opérations scientifiques ; une réalisation informatique candidate ne leur est pas automatiquement équivalente. Le Maître peut guider une découverte dont il ignore le résultat. Les activités peuvent être proposées par le Maître ou émerger des initiatives du Disciple et des interactions autorisées.

Distinguer observation, mesure, évaluation, diagnostic, décision autorisée, intervention et constatation de ses effets. Un calcul de correction n'est pas une mutation automatique ; un gain de score ne prouve ni Compétence ni transformation scientifique. L'intervention doit être reliée à une activité effectivement réalisable sur les ressources ; un journal d'événements autour de fit() ne suffit pas.

### D — Frugalité computationnelle

Distinguer coût d'exécution des opérations et quantité de travail d'apprentissage nécessaire. Transmission, générativité, Guidage, Pratiques adaptées, spécialisation, collaboration, continuité et régulation peuvent réduire la redondance, mais introduisent aussi des coûts. Ne pas inventer de fréquence d'évaluation, seuil d'utilité, ordonnanceur scientifique ou règle universelle de suppression de calcul. Les optimisations techniques usuelles restent possibles selon les contrats ; voir §9. Mesurer le coût complet plutôt que la seule durée du modèle final.

### E — Capitalisation progressive

Les acquisitions, Pratiques, évaluations, connaissances, limites, contradictions et échecs antérieurs peuvent contribuer aux activités suivantes. Préserver leur portée, origine, conditions et révisions. Une erreur passée n'établit pas une interdiction universelle ; un acquis peut être erroné, latent ou jamais réutilisé. L'enrichissement de la Tradition n'impose pas la croissance de tous les modèles. Mobiliser les éléments nécessaires, maintenir les relations et la mémoire vivante, et permettre la poursuite ou la correction.

La [constitution](CONSTITUTION_ET_FRONTIERES.md) conserve ses six responsabilités non nécessairement séquentielles : Mission/Problème, ressources, rôles initiaux, Capacités, vérification des conditions, mise à disposition. Ne pas exiger toute l'anatomie ni un noyau déjà connu. Distinguer système constitué, opération scientifiquement exécutable, apprentissage constaté et Tradition développée.

La fondation, la réutilisation d'une Tradition par un développeur et la continuation d'un système sont distinctes de l'héritage interne entre participants et générations. Le format .tl demeure une proposition de portabilité (acquis réutilisables ou situation de continuation, autonome ou référencée), sans imposer un format physique, la copie exhaustive ou la reconnaissance automatique d'une transmission.

## 5. Fil rouge : une source de 1 000 observations et un travail évolutif

### 5.1. Organisation hypothétique des activités

Quatre Disciples D0–D3 peuvent contribuer au même travail et éventuellement au même modèle. Par exemple, dix éléments chacun lors des premières activités ; des recouvrements volontaires peuvent être utiles pour confronter deux interprétations. Les Disciples peuvent également investiguer des contenus différents dans les mêmes observations. Si deux unités ont examiné vingt éléments, elles peuvent communiquer leurs résultats, mais l'absence de nouveauté pour elles ne prouve pas l'inutilité de ces éléments pour un autre Disciple.

Le Maître dispose éventuellement du Principe de monotonie conditionnelle des prix des parcelles (P1 de l'étude des Principes) : à caractéristiques comparables admissibles, augmenter la superficie ne devrait pas diminuer le prix prédit du seul fait de cette augmentation. D0 peut l'exploiter, D1 comparer les effets avec et sans ce contenu, D2 examiner les limites et D3 utiliser les conclusions pertinentes dans ses Pratiques. Si la propriété est valable, elle peut guider d'autres observations ; si une contradiction apparaît, réexaminer le contexte et les acquis. Le Principe ne fournit pas les prix, ne vaut pas universellement et n'atteste pas automatiquement une acquisition.

Lorsque 126 éléments distincts ont été examinés, certains Disciples peuvent, sous conditions, devenir Maîtres-relais ; par exemple l'un d'eux forme sept nouveaux Disciples, lesquels peuvent constituer une Cohorte et bénéficier des travaux antérieurs. Ils pourraient alors traiter 400 nouveaux éléments plus efficacement (526 éléments distincts au total dans l'illustration), tandis que les premiers participants continuent leurs activités. Les nombres 10, 126, 400 et 7 ne sont ni des paramètres, ni des seuils, ni des résultats de TL. Le progrès est une hypothèse, non un effet automatique du nombre de participants.

```text
Mission et problème
        |
Maître(s) <--> Disciple(s) <--> Communauté
        |          |                |
        +---- objets, relations, activités et acquis ----+
                         |
      ressources classiques : données, modèle(s), algorithmes
                         |
             observations et effets examinés
                         |
              nouvelles activités / continuité
```

Cette organisation scientifique ne se confond pas avec la parallélisation, même si elle peut en bénéficier. Il s'agit de distribuer et articuler le travail d'acquisition, d'investigation, de correction et de réutilisation, plutôt que seulement répartir des calculs. Pas de synchronisation globale obligatoire, de modèle par Disciple ou de suppression automatique des données traitées.

### 5.2. Contre-épreuve synthétique : route et indice parasite

L'[expérience de régression sans TL](../benchmarks/sans_tl/01_regression/ETUDE_DETAILLEE.md) met en évidence la confusion initiale entre R (route) et P (indice indirect) : pendant 300 observations, P=R ; le générateur synthétique contient une interaction A·R et aucun effet propre de P. L'observation reste synthétique, et sa règle n'est pas une vérité immobilière réelle.

Exemple de constitution et d'exploitation à éprouver, sans nouvelle règle TL :

1. Mission et problème : estimer le prix sur des situations de parcelles, avec une portée comprenant des configurations encore non observées. Le Maître ne doit pas nécessairement connaître le générateur.
2. Ressources disponibles : quelques observations, éventuels renseignements sur l'accès, méthodes de régression et de pratique/évaluation, contextes distincts. Ne pas donner au système TL la formule cachée si le comparateur ne dispose pas d'information équivalente, sauf bras expérimental déclaré.
3. Des Disciples peuvent exploiter des méthodes différentes et observer des effets différents ; Maître et Communauté peuvent, selon leurs capacités, transmettre des contenus et examiner les contradictions. Une règle générale proposée ou une connaissance apportée n'est pas un acquis individuel constaté.
4. Une activité ciblée peut confronter les cas où R et P divergent, si cette ressource existe ; l'Évaluation–Régulation distingue les résultats techniques, l'évolution d'une représentation et l'examen des transformations scientifiques. Aucune opération de sélection de données TL n'est inventée.
5. Si un contenu génératif a été constitué et reconnu, il peut être porté par une représentation compacte et réutilisé dans les conditions prévues. Un autre Disciple peut pratiquer, reconstruire et proposer une correction ; un résultat favorable n'établit pas seul une transmission fidèle.
6. Si les informations permettant de dissocier R et P n'existent nulle part, conserver la limite d'identification. TL ne crée pas une information absente par simple répétition ou pluralité d'algorithmes.

**LD-19 — Utilisation du faible volume.** Les activités peuvent mobiliser une connaissance structurante, une démonstration, une pratique, un autre participant ou un environnement, sans réduire TL à l'ajout de features. Le bénéfice attendu est une meilleure exploitation d'informations pertinentes et de l'héritage, pas la promesse d'obtenir toute solution à partir de n'importe quel petit échantillon.

Exemple analytique complémentaire : si une relation valide entre superficie A et contribution de la route est connue, par exemple 5+3A dans le générateur fictif, un modèle a+bA+R(5+3A) n'estime plus que deux coefficients au lieu de quatre dans a+bA+cR+dAR. Cela illustre la reconstruction et la réduction conditionnelle de l'espace des hypothèses, pas une preuve de TL. Il faut comptabiliser l'acquisition de la relation, vérifier sa portée et comparer à une méthode classique qui dispose de la même information.

## 6. Mécanismes scientifiques d'architecture low-data

### 6.1. Noyau minimal, générativité et compression

Le §12.1.1 et les définitions de §13.2.1 placent le noyau minimal dans le noyau invariant, avec compacité, mémorabilité, générativité et robustesse. La compression et les formes mémorables de §13.2.2 visent la conservation et la reconstruction de contenus, pas seulement une réduction de stockage.

**Ce que la bibliothèque doit pouvoir exploiter :**

- Un noyau invariant identifié avec sa portée, son autorité, ses versions, les contenus et relations qui le constituent ; un noyau minimal proposé, lorsque le système en dispose.
- Les références aux formes de représentation et aux opérateurs effectivement disponibles, aux éléments qu'ils représentent et aux résultats de reconstruction ou d'évaluation.
- Les transformations de représentation distinctes des transformations scientifiques (étude B) ; les examens de fidélité et les décisions de régulation appropriées.
- Des représentations compactes (par exemple opérateur mathématique, programme, graphe ou modèle) lorsque les conditions le permettent. Un opérateur compact peut porter un contenu transmissible, mais la qualification de son rôle dépend de son usage scientifique, pas de son format.

**LD-03 — Fondation ouverte.** Ne pas exiger un noyau minimal au moment de toute constitution TL ; représenter une proposition, une qualification ou une absence de noyau selon les contrats applicables. La Tradition se développe ; un noyau supposé ne devient pas invariant par déclaration du développeur.

**LD-04 — Compacité sans confusion.** Dimension, cardinalité, taille en octets et complexité du calcul ne sont pas interchangeables. Les usages mixtes de N_min et N_inv ne justifient pas de choisir un espace commun universel. Les contraintes de compacité sont traitées seulement suivant leurs préconditions.

**LD-05 — Générativité sans solveur inventé.** La relation existentielle des générateurs et le coût J_sel non défini ne fournissent pas une procédure de sélection optimale. Une reconstruction concrète requiert un opérateur disponible et autorisé ; sa réussite sur un échantillon ne démontre pas la générativité globale.

**LD-06 — Deux compressions distinctes.** La compression scientifique des noyaux et la codification en formes mémorables préservent les signatures et occurrences de la source. Quantification, pruning, distillation, compression de fichiers, factorisation ou encodage latent sont des possibilités informatiques, à mesurer séparément. Ne pas supposer une inverse à une compression non injective, ni assimiler fidélité scientifique à un écart de poids ou à une distance arbitraire.

### 6.2. Transmission, pratique, mémoire et amplification

Le §12.1.2 place le Maître comme support primaire ; §12.1.3–12.1.4 insistent sur pratique, répétition, ritualisation et mémoire. §13.1.2–13.1.4 et §13.2 décrivent redondance, amplification, correction et résistance au bruit. L'objectif produit est d'exploiter ces mécanismes lorsqu'ils sont effectivement constitués et spécifiés, même avec peu d'observations.

| Mécanisme | Exploitation proposée dans tllib | Frontière à conserver |
| --- | --- | --- |
| Maître comme support | Références aux contenus, capacités de transmission, activités, disponibilités et preuves | Un modèle préentraîné, une documentation ou un expert externe ne devient pas Maître par sa seule richesse informationnelle |
| Pratique répétée | Activités contextualisées, observations successives, traces de changement, mémoire et évaluation | Répéter les mêmes exemples ou faire des epochs n'est pas automatiquement une nouvelle Expérience vécue |
| Formes mémorables et rituel | Supports réutilisables, opérations d'ancrage et de rappel qualifiées, conservation de leurs relations | Un scheduler, un cache ou une routine répétée n'est pas automatiquement un rituel scientifique |
| Maîtres-relais et cascade | Transmission et filiation reconnues, recours aux structures existantes et à leurs conditions | Une probabilité favorable ou une copie de modèle ne constitue pas un Maître-relais |
| Redondance | Identifier quels supports portent quels éléments, tester disponibilité et reconstruction | Copies issues de la même source ne présument pas indépendance, ni pluralité |
| Amplification | Examiner exemplarity, activité collective et transmission selon les opérandes disponibles | Ne pas multiplier artificiellement les données, les preuves ou les acquis |
| Correction et bruit | Relier perturbations, observations, évaluations, décisions et interventions effectives | Un filtre numérique, une moyenne, une projection ou un débruitage ne constitue pas par défaut une correction scientifique |

**LD-07 — Exploitation sélective des ressources.** Le développeur apporte des sources, des capacités et des conditions ; les participants peuvent acquérir, produire et transmettre de nouveaux contenus. Les opérations de transmission et de transformation sélectionnées doivent rester rattachées aux huit objets et aux relations scientifiques existantes. Ne pas imposer une recette fixe de huit étapes, de huit entrées ou d'un modèle unique.

**LD-08 — Pratique et mémoire.** Réutiliser les études [Pratique et Expérience vécue](objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md) et [dimensions complémentaires](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md). Conserver l'identité de l'activité et les observations utiles plutôt que dupliquer par défaut tous les tenseurs. La limite de ritualisation n'est pas garantie par des incréments décroissants.

**Raccord des supports de transmission.** Le domaine 33 et le manuscrit développé (§13.2, définition 13.22) considèrent les supports qui portent effectivement des éléments du noyau (Maîtres, Pratiques, symboles, lieux). Réutiliser les références aux supports, ressources, présentations et contenus déjà accessibles (voir [Message et Discours, §2.2](objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md)). Conserver la relation de portage lorsqu'elle est établie, sa portée, provenance et disponibilité ; une référence inaccessible, un support perdu, ou deux copies issues de la même origine ne permettent pas de présumer reconstruction, pluralité ou indépendance. Les moyens numériques ordinaires restent disponibles sans imposer un registre scientifique universel des fichiers. Le design de [Artefacts, Livre sacré et corpus validé](ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md) précise la production de sources numériques, leur réutilisation contextualisée et leur coût complet. Les rites restent à étudier séparément.

**LD-09 — Continuité et redondance.** Réutiliser l'étude A–B–C pour la portabilité, la provenance et la reprise. Une restauration informatique réussie n'est ni une reconstruction générative démontrée, ni la continuité scientifique automatiquement reconnue. La perte d'un support peut rendre certaines activités impossibles tout en laissant d'autres accessibles.

**LD-10 — Bruit et pluralité.** Préserver l'indépendance comme hypothèse explicite avant la relation de réduction de variance ; ne pas normaliser silencieusement les proportions chevauchantes de H_dist. Réutiliser l'Évaluation–Régulation et les examens du groupe 1. Aucun mécanisme universel de suppression du biais ne découle de la redondance.

**Accès par Cadre pratique.** Le [Cadre pratique — conception pré-implémentation](CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md) réutilise les associations et ressources communes pour accéder aux activités, participants et Artefacts pertinents sans parcourir systématiquement tous les Disciples. Mesurer le coût de constitution, d'entretien et d'utilisation des index, ainsi que l'exactitude de l'accès ; ne pas transformer un gain de recherche ou de configuration en gain d'apprentissage démontré. Les cinq axes et les références classiques informées restent les mêmes.

## 7. Raccordement aux 32 handoffs du domaine 33

Le gel scientifique recense 163 objets *occurrence-scoped* de registre (pas 163 objets fondamentaux TL), 64 relations scientifiques de source, 146 frontières provider/non résolues et 17 groupes de collisions de symboles. Il fixe 32 fonctionnalités : 21 conditionnellement exécutables, 11 structurelles, aucune inconditionnellement exécutable.

Les numéros ci-dessous sont les suffixes exacts de TLC-FC-33-LOW-DATA-ARCHITECTURE-NNN, consultables dans le catalogue. S = structural_only ; C = conditionally_executable. Le statut C ne promet ni calcul complet ni disponibilité d'un provider : le contrat individuel et ses tests déterminent l'opération autorisée.

| Fonctionnalités | Statuts | Responsabilité de conception |
| --- | --- | --- |
| 001–003 | S, S, S | Descripteur de source, structure mixte des noyaux, générativité existentielle |
| 004–008 | C, C, C, C, S | Compacité, encodage/rappel, perturbation, relation L_comp, frontière J_sel |
| 009–013 | S, S, C, C, C | Formes mémorables, inverse E, triplet Q_comp, fidélité et densité sémantique |
| 014–017 | C, C, C, C | Densité d'incorporation, capacité de transmission et Q_rep, exposition, éligibilité/probabilité de relais |
| 018–021 | S, C, C, C | Accumulation/limite de ritualisation, similarité/perte, efficacité mnésique, ancrage et rappel |
| 022–024 | C, S, C | Robustesse aux pertes de supports, redondance/H_dist, qualité de reconstruction |
| 025–027 | C, C, S | Amplification par exemplarité et Communauté, R_eff et amplification en cascade |
| 028–032 | C, C, C, S, S | Loi du bruit, hypothèse d'indépendance, filtre, correction et collision, contraction/résistance globale |

Exemples d'exigences examinées dans les contrats individuels : 004 refuse l'identification dimension/cardinalité ; 007 n'autorise pas l'invention de C, de la projection ou de la norme ; 012 ne suppose pas d'inverse ; 017 ne construit ni seuil de maturité ni simulateur de transition ; 021 ne clippe pas une probabilité non qualifiée ; 025 conserve l'approximation ; 029 exige l'indépendance ; 032 ne construit ni algorithme de reconstruction ni preuve de résistance globale.

**LD-11 — Autorité par occurrence.** Même symbole ne signifie pas même objet (C compression/correction, lambda, sigma, kappa, etc.). Le rapprochement fonctionnel avec les autres études est une composition candidate, non une dépendance scientifique confirmée. Le lien 33→04 reste non résolu ; aucune autre dépendance scientifique ou runtime ne doit être ajoutée à ce domaine par cette étude.

**LD-12 — Dispatch conditionnel.** Respecter les opérations et statuts du handoff : enregistrer un handler réel seulement pour ce qu'il peut exécuter ; préserver les relations structurelles sans les appeler comme des calculs. Fournir un provider uniquement lorsqu'une capability explicitement autorisée et ses contrats existent. Ne pas inventer une API scientifique pour rendre exécutables des frontières ouvertes.

## 8. Calibration scientifique : huit paramètres structurels du chapitre 25

Le chapitre 25 distingue les paramètres structurants d'une Tradition ou Communauté, et leurs indicateurs et possibilités d'ajustement. Ils ne sont pas tous des nombres libres à optimiser, et plusieurs ne sont observables que sur une trajectoire ou un ensemble de participants. Les pistes ci-dessous sont des raccordements de conception, non des identifications d'opérateurs ni des formules nouvelles.

| Paramètre du manuscrit | Indices du manuscrit | Raccord candidat / précaution |
| --- | --- | --- |
| Intensité de Mission (§25.2) | Engagement, rétention, attraction, cohésion | Mission/Finalité et traces d'engagement ; pas de poids de loss automatique |
| Densité communautaire (§25.3) | Interactions, liens, clustering, entraide | Réseau de relations, Communauté et temporalité ; préserver le sens des liens |
| Pression environnementale (§25.4) | Menaces, opportunités, changements, concurrence | Contexte et perturbations ; variable observée, pas nécessairement contrôlable |
| Taux d'adaptation (§25.5) | Fréquence, amplitude, délai de réponse, innovations reconnues | Transformations, fidélité et régulation ; distinguer changement périphérique et noyau |
| Niveau de résistance (§25.6) | Seuil de rupture, récupération, survie | Robustesse et continuité ; l'échec d'un test matériel ne suffit pas |
| Taux de reproduction (§25.7) | Transmetteurs reconnus, temps de génération, réussite | Filiation et transmission ; distinguer R du R_eff du domaine 33 sans contrat d'identité |
| Sensibilité aux seuils (§25.8) | Zone de transition, fluctuations, probabilité de transition | Dynamique, bifurcations, ER ; aucune valeur par défaut ni transition simulée imposée |
| Temps de maturation (§25.9) | Durée du parcours, variance, âge d'accès à maîtrise | Temporalité et parcours, reconnaissance de maîtrise ; epochs ≠ maturation |

Le manuscrit court cite également les seuils et bornes du Maître, du Disciple et de la Communauté. Le domaine 33 présente ses propres besoins (seuils de compacité/rappel/qualité/relais, coefficients de croissance, reconstruction, bruit, etc.). Leurs valeurs, unités et domaines peuvent manquer ; le rapprochement des huit paramètres ci-dessus ne fournit pas ces données.

### 8.1. Modalités de traitement dans le produit

| Nature | Comportement de conception |
| --- | --- |
| Constante ou contrainte explicitement fixée par le contrat | Préserver la valeur ou condition normative ; ne pas l'ajuster librement |
| Paramètre défini et fourni pour un contexte | Vérifier les préconditions, provenance et domaine d'application ; transmettre au calcul autorisé |
| Paramètre empiriquement estimable | Accepter le résultat d'une méthode qualifiée et des observations pertinentes ; ne pas présumer identifiabilité |
| Quantité ou opérateur non défini | Préserver la frontière et l'impossibilité de calcul scientifique ; une hypothèse de simulation reste une hypothèse |
| Option d'un algorithme externe | Conserver sa nature technique, même si elle affecte la performance ; pas de promotion scientifique automatique |

**LD-13 — Provenance de calibration.** Conserver, par les représentations et métadonnées de provenance déjà étudiées, la référence de la quantité et son occurrence, source/contrat, portée (système, Tradition, contexte, période), unité/type si défini, méthode, observations, version et limites. Les estimations, intervalles d'incertitude ou résultats de sensibilité ne sont utilisés que s'ils existent et sont pertinents ; ne pas créer un schéma obligatoire universel.

**LD-14 — Pas de calibration automatique par défaut.** Le chapitre 25 ne définit pas de fonction de coût globale, de jeu de données de calibration ni de solveur universel. Une valeur peut être apportée par le développeur ou résulter d'un examen/estimation admissible ; la bibliothèque ne la légitime pas automatiquement. Distinguer apprentissage des paramètres d'un modèle, calibration scientifique et décision de régulation.

**LD-15 — Évolution et faible identifiabilité.** Un changement de contexte ou de paramètre doit préserver la provenance des résultats antérieurs. Si les données ne distinguent pas deux effets, garder l'incertitude ou l'indétermination au lieu de choisir un coefficient plausible. Une estimation ne vaut que sur sa portée ; éviter la fuite des données de test vers la calibration.

## 9. Architecture opérationnelle et maîtrise des surcoûts

### 9.1. Raccord au socle réel

Le code natif [ExecutionContext](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/execution_context.hpp) porte annulation et deadline ; [ProviderRegistry](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/providers/provider.hpp) impose identités, contrats et validateurs, et gère les indisponibilités. Le [test runtime/providers](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/tests/runtime_provider_test.cpp) couvre des fixtures, pas la science low-data. Le [contrat Arrays/Numerics](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARRAYS-NUMERICS-CONTRACT.md) exige des preuves pour les choix de backend et d'interopérabilité.

**LD-16 — Stratégies numériques optionnelles.** Réutiliser calcul par lots ou incrémental, représentations creuses, accès différé, partage de vues et accélérateurs seulement si l'opération, l'ownership, les contrats, le device et la précision le permettent. Une stratégie moins coûteuse n'est admissible que si les exigences de conformité restent satisfaites. Ne pas imposer une dépendance GPU, un backend d'entraînement, un format de tenseur ou une copie mémoire systématique.

**LD-17 — Disponibilité et interruption.** Les contraintes matérielles peuvent limiter les activités exécutables à un moment donné ; le runtime existant permet annulation, délai et erreurs de provider. N'ajouter ni ordonnanceur distribué universel, ni relance silencieuse, ni changement implicite de méthode. Une opération interrompue ne doit pas être rapportée comme transformation réussie ; les effets externes et la reprise suivent les décisions IC et ER.

**LD-18 — Pas de deuxième moteur.** Utiliser C++20 pour les opérations scientifiques définies et le runtime commun pour les appels explicites. Les outils Python, bibliothèques de calcul et modèles externes ne sont pas des implémentations scientifiques parallèles. Tout besoin de nouvelle primitive commune doit passer par les gates du produit et une preuve de nécessité.

L'application et les moyens numériques classiques restent distincts du système TL. Le moteur scientifique C++20, ses API et le runtime constituent la source d'exécution unique ; la gestion des instances, activités et ressources doit raccorder les opérations scientifiques aux traitements numériques effectifs. Les interfaces d'accès et d'action sur les ressources ne sont pas encore une API universelle définie par le port provider. Les payloads, validateurs et capacités existants ne doivent pas être détournés pour simuler une exécution scientifique. Ne pas créer de deuxième moteur, moteur de tenseurs, ordonnanceur ou infrastructure distribuée sans nécessité démontrée. Réutiliser les bibliothèques mûres et les méthodes existantes (distillation, transfert, apprentissage informé/actif/continu, régression symbolique, imitation, interprétabilité, etc.) comme moyens techniques, non comme équivalents scientifiques.

### 9.2. Responsabilités techniques à couvrir

| Responsabilité | Attendu |
| --- | --- |
| Constitution et identité | Suivi évolutif des systèmes, participants, objets et relations |
| Ressources et interopérabilité | Accès, partage, remplacement, compatibilité, ownership et durée de vie |
| Activités et investigation | Articulation des travaux, accès aux résultats et contenus accessibles, adaptation des activités |
| Transmission, Guidage, Pratique et transformation | Relier les opérations autorisées aux interventions effectives et examiner leurs effets |
| Évaluation–Régulation et structures collectives | Examiner, décider, intervenir, soutenir la continuité, sans fausse qualification |
| Mémoire, provenance et portabilité | Référencer les acquis, révisions, preuves, contributions et dépendances nécessaires |
| Exécution, instrumentation et conformité | Dispatch, providers, mesures de coût et tests conformes au snapshot |

Ces responsabilités ne prescrivent ni nouveaux domaines ni modules indépendants. Le développeur fournit les formulations, ressources, capacités et conditions ; la bibliothèque fournit les mécanismes réutilisables nécessaires au fonctionnement TL. Il ne doit pas être obligé de réimplémenter lui-même les interactions scientifiques.

### 9.3. Maîtriser le coût de fonctionnement

| Risque | Orientation technique, sous réserve des conditions scientifiques |
| --- | --- |
| Modèle, optimiseur ou dataset dupliqué par participant | Partage contrôlé, séparation seulement lorsque nécessaire |
| Répétition des investigations ou calculs | Réutiliser les résultats encore valides, vérifier portée et provenance |
| Communication tous-à-tous | Mobiliser les relations pertinentes ; ne pas dupliquer les transmissions et résultats |
| Évaluation globale à chaque itération | Évaluation contextualisée et proportionnée, sans supprimer les examens nécessaires |
| Synchronisation et concurrence mutables | Activités indépendantes lorsque possible ; cohérence locale, contrôle des versions, attribution et réconciliation des effets externes |
| Conflits et perte d'acquis | Examiner les interférences sur les ressources partagées avant de déclarer des effets scientifiques |
| Prolifération des cohortes et relais | Développement sous les conditions scientifiques, pas de multiplication automatique |
| Stockage et conversion excessifs | Références, vues, représentations adaptées, chargement à la demande lorsque justifié |
| Diffusion d'erreurs ou abandon prématuré de données | Confrontation, contrôle de couverture, possibilité de réexamen et régulation |

Un cache ne peut remplacer automatiquement une opération contextuelle ou à effets externes. Une annulation n'interrompt pas nécessairement un provider bloquant ; respecter la coopération, les diagnostics et la réconciliation prévus. Une copie mémoire, une empreinte ou un vote ne prouve pas indépendance, fidélité ou légitimité scientifique.

Illustration comptable, non métrique TL : si le travail de référence coûte 1 000 unités fictives, que 400 sont évitées et que l'organisation TL ajoute 150 unités, le coût net est 750 (25 % d'économie), uniquement à qualité comparable et avec des unités additives. Si les surcoûts dépassent le travail évité, le coût augmente. Ce bilan ne fixe aucun seuil scientifique.

## 10. Expérimentation : qualité, vitesse, efficacité et continuité

Réutiliser les [six familles sans TL](../benchmarks/sans_tl/README.md), le [protocole CPU/GPU](../benchmarks/ressources_cpu_gpu/README.md) et le [protocole à budget de temps](../benchmarks/ressources_cpu_gpu/budget_temps/README.md). Les résultats observés sont présentés en §2.1.

| Comparaison | Contrôle et résultat recherché |
| --- | --- |
| À budget comparable | Mêmes sources disponibles, informations auxiliaires, modèle initial, algorithme, matériel et budget déclaré ; comparer qualité, généralisation et robustesse |
| À qualité comparable | Mesurer temps, calcul, observations effectivement mobilisées, RAM/VRAM, stockage, communications, transferts et énergie instrumentée |
| Efficacité en données | Budgets d'observations variés, tests indépendants, courbes et dispersion ; distinguer accès, annotations et utilisation effective |
| Information supplémentaire | Référence classique optimisée, référence informée sans TL disposant des mêmes connaissances, système TL conforme |
| Contribution d'un mécanisme | Ablations et contrôles lorsque les contrats sont exécutables et les conditions comparables |
| Continuité et capitalisation | Coût initial et cumulé, transmission, adaptation, conservation, perte de supports, reprise et révision |
| Généralisation, biais et robustesse | Situations nouvelles, associations trompeuses et perturbations pertinentes ; éviter la fuite d'information |
| Calcul et interopérabilité | CPU/GPU appariés quand disponibles, coût bout-en-bout, précision, configurations et versions |
| Calibration | Estimation et validation séparées, portée, sensibilité et échecs d'identification |

Le travail effectivement exécuté n'a pas à être identique lorsqu'une réduction de travail est précisément l'objet de l'étude. En revanche, si les configurations, critères ou architectures divergent, déclarer le facteur et prévoir les contrôles appropriés. Appariement des graines et splits, répétitions, dispersion et résultats défavorables doivent être conservés. Évaluer aussi des références classiques capables de sélection, de transfert ou de parallélisation, pour ne pas attribuer à TL un bénéfice provenant uniquement d'une technique déjà disponible.

**LD-20 — Mesures séparées.** Les métriques de tâche, coûts de calcul, volumes d'informations et mesures scientifiques admissibles restent distincts. Rapporter aussi le coût des ressources héritées, des providers, des activités de Maître et de Communauté, et des données synthétiques lorsqu'elles sont utilisées. Le fait d'utiliser peu de données locales ne signifie pas que l'ensemble du système a été formé sans données massives. Les comparaisons de faibles ressources doivent annoncer les informations disponibles, l'unité de comparaison et la qualité exigée, sans inventer un score TL agrégé.

## 11. Cas d'acceptation à préparer

Ces cas de design complètent, sans les remplacer, les acceptance.json normatifs. Aucun n'est annoncé exécuté par cette étude.

| ID | Situation | Attendu |
| --- | --- | --- |
| LD-T01 | Constitution sans noyau connu, ou avec nombreuses observations | Pas de rejet au seul motif du volume ou de l'absence du noyau proposé |
| LD-T02 | Noyau minimal proposé mais structure mixte non qualifiée | Pas de conversion automatique en vecteur/ensemble universel |
| LD-T03 | Taille numérique faible et cardinalité inconnue | Pas de conclusion sur la compacité scientifique |
| LD-T04 | J_sel non défini ou inverse absent | Pas de sélection optimale ni de reconstruction simulée comme fait |
| LD-T05 | Dénominateur nul, opérande absent, dimension incompatible | Respect du comportement prévu par le contrat ; aucun résultat scientifique fictif |
| LD-T06 | Forme compacte ou fichier compressé | Qualification indépendante de la fidélité et de la taille en octets |
| LD-T07 | Reprises répétées des mêmes données | Ne pas compter automatiquement plusieurs expériences ou preuves indépendantes |
| LD-T08 | Incréments décroissants sans convergence démontrée | Aucune ritualisation déclarée par extrapolation |
| LD-T09 | Deux supports dérivés de la même source | Pas d'indépendance présumée ni réduction de variance automatique |
| LD-T10 | p_s chevauchants ou quantité d'entropie non définie | Pas de normalisation/clipping silencieux |
| LD-T11 | Perte d'un support, fragments disponibles | Examen conditionnel de reconstruction ; distinction sauvegarde / héritage |
| LD-T12 | Probabilité de relais calculable mais maturité non reconnue | Aucune promotion automatique |
| LD-T13 | Symboles C, lambda ou R rencontrés dans plusieurs expressions | Références par occurrence ; pas de fusion de sémantique |
| LD-T14 | Valeur scientifique manquante ou provenance incompatible | Ne pas employer une valeur par défaut ou un hyperparamètre ML |
| LD-T15 | Estimation contextuelle puis contexte différent | Résultats antérieurs préservés ; validité réexaminée |
| LD-T16 | Provider indisponible / annulation / délai | Erreur ou non-exécution conforme au runtime ; pas de réussite scientifique |
| LD-T17 | Optimisation mémoire ou backend différent | Vérifier conformité, ownership, précision et coût avant adoption |
| LD-T18 | Données où P=R et aucune information discriminante disponible | Limite d'identification conservée |
| LD-T19 | Évaluation appariée low-data avec et sans TL | Budget, information, coût, performance et preuves distingués |
| LD-T20 | Contrat structurel 032 et simulation favorable | Aucun théorème ni stabilisateur universel déclaré démontré |

Cas complémentaires de conception, non exécutés :

| ID | Situation | Attendu |
| --- | --- | --- |
| LD-T21 | Même système sur ressources modestes ou puissantes | Pas de mode scientifique conditionné par le matériel ou le volume de données |
| LD-T22 | Plusieurs Disciples partagent un modèle mutable | Pas de duplication imposée ni attribution automatique de chaque modification à tous |
| LD-T23 | Deux Disciples ont examiné un élément | Pas d'exclusion définitive ; conserver portée, possibilité de confrontation et de réexamen |
| LD-T24 | Acquis transmis entre architectures différentes ou schèmes non isolables | Exploitation conditionnée par les moyens compatibles ; aucune acquisition proclamée par copie |
| LD-T25 | Guidage produit une intervention techniquement applicable | Raccordement à une activité réelle ; distinguer préparation, réception, exécution et effets |
| LD-T26 | Une activité mobilise plusieurs relations | Provenance commune référencée une fois, effets scientifiques examinés séparément |
| LD-T27 | Nouveaux participants rejoignent un travail en cours | Continuité et activités concurrentes possibles ; pas de génération synchronisée ni promotion automatique |
| LD-T28 | Organisation TL coûte davantage ou dégrade la qualité | Résultat rapporté sans masquer les surcoûts ni supprimer les obligations scientifiques |

## 12. Statut de la conception et passage à l'implémentation

- Les six décisions ouvertes LDA-DEC-001 à 006 demeurent intactes : liaison 33→04, structure des noyaux, J_sel, convergence, normalisation H_dist et reconstruction/résistance globale.
- La disponibilité d'une définition normative, d'une méthode de mesure, des unités et des valeurs des paramètres du chapitre 25 doit être vérifiée au niveau de chaque contrat concerné. Ce document n'est pas un catalogue exhaustif de calibration des 36 domaines.
- La sélection du noyau, les reconstructeurs, la correction collective, les conditions quantitatives de stabilité et la preuve des gains low-data exigent encore adjudications scientifiques et/ou expériences. Pas de dépendance fictive ni de nouveau domaine de calibration.
- Le moteur, les providers et les tests de fondation existent ; la mise en œuvre des fonctionnalités du domaine 33 et les benchmarks TL restent à faire et à valider.

Les réflexions générales sont consolidées ; ne pas relancer les études de définition des mêmes concepts. Les décisions LD-01 à LD-20 sont conservées comme orientations préparatoires ; les cas LD-T01 à LD-T28 sont des vérifications de design et ne remplacent pas les acceptance.json.

Le travail restant est technique et scientifique ciblé : correspondance entre mécanismes, contrats et composants ; interfaces d'accès et d'intervention sur les ressources ; organisation dynamique des activités et modifications concurrentes ; gestion et persistance des instances vivantes ; implémentation et conformité des 36 domaines selon le contrat produit, résolution autorisée des frontières ouvertes ; expérimentations, documentation utilisateur, packaging et publication. Ne pas inventer des calculs pour les fonctionnalités structurelles ou conditionnelles. Les questions ouvertes se traitent dans leur périmètre lors de l'implémentation, sans réécrire la théorie.

**Conclusion :** faire fonctionner TL dans son universalité, exploiter les moyens informatiques classiques et permettre à ses mécanismes scientifiques de contribuer effectivement aux apprentissages. La qualité, la vitesse, la frugalité et la capitalisation ne sont pas des modes indépendants : ce sont des effets recherchés du fonctionnement intégré. Le bénéfice réel reste à établir expérimentalement, avec le coût complet de TL et les conditions comparables. Aucun code, contrat, seuil, objet ou opérateur scientifique n'est ajouté par cette consolidation ; aucun test ni nouvelle expérience n'est déclaré exécuté.
