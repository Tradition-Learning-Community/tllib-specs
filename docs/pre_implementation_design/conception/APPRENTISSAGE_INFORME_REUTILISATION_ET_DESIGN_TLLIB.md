# Apprentissage informé, transmission et conception de tllib

**Date : 28 novembre 2026. Statut : document de conception préparatoire, non normatif, à examiner.**

Ce document consolide les échanges scientifiques ouverts à la suite de la présentation de Tradition Learning (TL) à IndabaX et de l'orientation proposée par le Prof. Dr Cédric OVENEKE vers le Physics-Informed Machine Learning. Il rassemble les acquis de l'étude PIML, PINNs, Informed Machine Learning (IML) et des domaines voisins, leurs conséquences pour la conception de tllib, les erreurs à éviter, les frontières du système TL et les travaux expérimentaux nécessaires.

Il ne redéfinit pas TL, ne complète pas ses équations et ne valide aucun nouveau contrat, aucune API, aucune dépendance obligatoire. Il ne constitue pas une preuve d'originalité ni de performance. Le manuscrit scientifique et les sources publiées dans `maths/`, puis les contrats dans `registry/` et `handoff/`, conservent leurs autorités respectives. Les orientations de conception exprimées ici devront être confrontées aux contrats précis avant réalisation. Les études documentaires antérieures et les expériences sans TL ne valent pas exécution scientifique de TL.

## 1. Pourquoi cette étude change notre manière de concevoir la bibliothèque

Le problème initial était de comprendre comment faire apprendre des systèmes d'IA sans dépendre exclusivement d'un grand nombre d'observations, notamment lorsque les données sont rares, coûteuses ou biaisées. Tradition Learning propose un cadre plus large : constituer, transmettre, intégrer et faire évoluer un héritage de connaissances au sein d'un système de relations et d'apprentissages.

Une tentation était de concevoir de zéro les mécanismes informatiques permettant d'introduire des connaissances dans les modèles, d'en contrôler l'acquisition, d'agir sur leur fonctionnement interne et de transférer les acquis. Or ces problèmes, pris séparément, ont fait l'objet de décennies de travaux.

Le résultat de cette étude n'est donc ni l'abandon de TL, ni son assimilation à une technique existante. Il s'agit d'un changement de stratégie :

- réutiliser les algorithmes et infrastructures numériques qui satisfont effectivement les besoins ;
- adapter les interfaces lorsque les mécanismes existants doivent être intégrés dans un système TL ;
- implémenter spécifiquement la sémantique scientifique prescrite de TL ;
- démontrer expérimentalement les effets propres à son organisation, plutôt que revendiquer les bénéfices de mécanismes déjà connus.

TL n'est pas une alternative obligatoire à ML, DL, RL ou aux autres familles de méthodes. Une application peut en mobiliser plusieurs, avec ou sans TL. L'économie de données est un objectif de recherche important, et non une condition qui définirait toute Mission ou tout Problème.

## 2. Fondements communs de l'apprentissage informé

À partir de quelques observations, plusieurs fonctions candidates peuvent rendre compte des mêmes valeurs. Une connaissance indépendante des observations peut restreindre les solutions admissibles ou favoriser les hypothèses cohérentes avec le phénomène. Cette information complémentaire peut prendre des formes bien plus variées que des données étiquetées.

Les notions classiques à distinguer sont les suivantes.

| Notion | Signification utile |
|---|---|
| Connaissance a priori | Information disponible indépendamment des observations d'entraînement considérées. Ne pas confondre avec une distribution a priori bayésienne, cas particulier. |
| Biais inductif | Hypothèses structurelles ou préférences qui orientent la généralisation. Le terme « biais » ne désigne pas ici nécessairement une erreur. |
| Espace des hypothèses | Ensemble des fonctions ou solutions candidates que la méthode peut représenter. |
| Contrainte | Condition imposée exactement ou approximativement à une solution ou à un comportement. |
| Régularisation | Mécanisme orientant la sélection des solutions ; il ne constitue pas toujours une connaissance explicite du domaine. |
| Efficacité en données | Performance obtenue pour un budget d'observations donné. |
| Généralisation | Comportement sur des situations non rencontrées pendant l'entraînement. |
| Identifiabilité | Possibilité de distinguer les paramètres ou solutions à partir des informations disponibles. |

Une information supplémentaire correcte peut réduire l'ambiguïté ; une information incorrecte peut au contraire favoriser une mauvaise solution. La connaissance n'est donc pas intrinsèquement bénéfique. Son origine, sa portée, sa fiabilité et son utilisation importent.

## 3. PIML : les connaissances physiques comme informations exploitables

### 3.1. Périmètre

Le Physics-Informed Machine Learning exploite des connaissances physiques dans les méthodes d'apprentissage. Il comprend notamment les PINNs, les processus gaussiens informés par la physique, les architectures respectant des symétries, les réseaux hamiltoniens ou lagrangiens, les modèles hybrides physique-ML et les opérateurs neuronaux informés par la physique.

La revue de Karniadakis et al. (2021) distingue un continuum allant de problèmes essentiellement déterminés par les lois physiques à des problèmes surtout déterminés par les observations, avec une zone intermédiaire où la physique est partiellement connue. Dans cette zone, les données peuvent compléter une équation, identifier des coefficients ou révéler les limites du modèle physique.

Trois voies d'intégration sont particulièrement utiles :

| Voie | Exemple | Enseignement de conception |
|---|---|---|
| Information incorporée aux observations | Simulation, génération d'exemples respectant une loi | Distinguer observation réelle, observation synthétique et règle de génération. |
| Biais inductif | Architecture invariante ou équivariante, conservation imposée par construction | Une propriété peut être réalisée structurellement, sans être apprise. |
| Biais d'apprentissage | Pénalité pour violation d'une équation | Une connaissance peut guider l'optimisation sans être encodée comme règle dans les poids. |

Ces voies peuvent être combinées. Le PIML n'est pas exclusivement un terme supplémentaire dans une fonction de coût.

### 3.2. PINNs : formulation et fonctionnement

Les réseaux neuronaux informés par la physique modernes ont été structurés par Raissi, Perdikaris et Karniadakis (2017–2019), à la suite de travaux antérieurs sur la résolution neuronale d'équations différentielles, notamment Lagaris et al. (1998).

Un exemple de problème direct est :

```math
\partial_t u + \mathcal{N}[u;\lambda]=0.
```

Le réseau représente une approximation $u_\theta(t,x)$ ; le résidu est :

```math
r_\theta(t,x)=\partial_t u_\theta+\mathcal{N}[u_\theta;\lambda].
```

Une formulation pédagogique générale de l'objectif est :

```math
\mathcal{L}=w_d\mathcal{L}_d+w_r\mathcal{L}_r+w_b\mathcal{L}_b+w_i\mathcal{L}_i.
```

Les termes évaluent respectivement les données observées, le résidu physique, les conditions aux limites et les conditions initiales. Leur présence dépend du problème. Le résidu peut être évalué en des points de collocation dont la sortie réelle n'a pas été mesurée. Cette propriété permet de produire des signaux de contrôle sans acquérir autant d'observations expérimentales.

Le réseau apprend généralement une solution d'une loi connue, et non la loi elle-même. Dans un problème inverse, des paramètres inconnus de la loi peuvent être estimés conjointement aux paramètres du réseau. Cette identification exige suffisamment d'informations et des hypothèses adéquates : une équation ne garantit pas l'unicité de la solution.

La différentiation automatique permet de calculer les dérivées du réseau par rapport à ses entrées pour former le résidu, puis de différencier l'objectif par rapport aux paramètres entraînables. Elle ne nécessite pas de réécrire analytiquement toutes les dérivées. Elle demeure soumise aux limites de précision numérique, au coût mémoire et au coût des dérivées d'ordre élevé. Les fonctions d'activation doivent être compatibles avec la régularité exigée : ReLU, par exemple, possède une dérivée seconde nulle presque partout, ce qui limite certaines formulations fortes d'ordre deux.

Les modèles en temps discret de Raissi exploitent des schémas de Runge–Kutta, en plus des modèles en temps continu. C'est un exemple concret de réutilisation d'une méthode numérique mature au sein d'un apprentissage neuronal.

### 3.3. Contraintes fortes, contraintes souples et correction externe

Une contrainte souple pénalise la violation. Elle peut ne pas être exactement respectée après entraînement. Une contrainte forte construit une solution satisfaisant une propriété particulière par construction. Par exemple, pour imposer deux valeurs nulles aux extrémités de l'intervalle unité, une représentation possible est $u_\theta(x)=x(1-x)N_\theta(x)$.

Une troisième possibilité consiste à projeter ou corriger une prédiction après sa production. La sortie corrigée peut être valide alors que le modèle sous-jacent ne respecte pas la propriété sans ce dispositif.

Il faut donc distinguer :

- conformité obtenue par l'architecture ;
- conformité favorisée pendant l'optimisation ;
- conformité obtenue par intervention externe ;
- connaissance effectivement acquise et utilisée par le modèle.

Les trois premières ne prouvent pas la quatrième. Une conformité forte ne garantit que la propriété effectivement imposée, pas la justesse générale du modèle.

### 3.4. Variantes et mécanismes réutilisables

| Famille | Apport | Limite |
|---|---|---|
| PINNs classiques | Résolution et identification à partir de résidus différentiables | Optimisation difficile pour certains problèmes |
| Contraintes fortes | Satisfaction exacte d'une propriété ciblée | Paramétrage parfois restrictif |
| VPINNs et hp-VPINNs | Formulations faibles, intégration et décomposition locale | Choix des fonctions tests, quadrature et stabilité |
| cPINNs et XPINNs | Décomposition du domaine et coordination des solutions locales | Cohérence et coût aux interfaces |
| B-PINNs | Inférence et quantification de l'incertitude | Sensibilité aux hypothèses probabilistes et coût |
| Pondération adaptative / NTK | Régulation des termes de coût et des gradients | Pas de solution universelle aux conflits |
| RAR et échantillonnage adaptatif | Contrôles supplémentaires dans les régions difficiles | Risque de couverture insuffisante ailleurs |
| PINNACLE (sélection adaptative) | Sélection conjointe de points physiques et expérimentaux | Coût de sélection et dépendance au problème |
| PINNs causaux et curriculum | Progression tenant compte des difficultés ou de l'ordre temporel | Choix de la progression et dépendance à la dynamique |
| Modèles hybrides | Correction d'un modèle physique ou apprentissage de parties inconnues | Risque de propager les erreurs du modèle initial |

Ces mécanismes ne sont pas mutuellement exclusifs. La régulation des termes d'une loss, la sélection adaptative, la décomposition numérique ou le traitement de l'incertitude sont des outils possibles ; ils ne deviennent pas pour autant des opérations scientifiques TL.

### 3.5. Résultats et limites établis

L'article fondateur montre la faisabilité de plusieurs problèmes directs et inverses (Burgers, Schrödinger, Allen–Cahn, Navier–Stokes, Korteweg–de Vries). L'une des expériences de Burgers rapporte une erreur relative L2 de l'ordre de 6,7 × 10⁻⁴ avec 100 valeurs initiales/aux limites et 10 000 points de collocation. Ce résultat concerne un problème numérique spécifié, non une garantie de performance générale sur les données rares.

Krishnapriyan et al. (2021) montrent des échecs dus à l'optimisation malgré une capacité de représentation adéquate. Wang et al. (2021) mettent en évidence des déséquilibres de gradients. Mishra et Molinaro établissent des bornes conditionnelles utilisant les propriétés de stabilité des problèmes. Grossmann et al. (2024) rapportent que les PINNs classiques ne dépassent pas les éléments finis en précision et temps de résolution sur leurs problèmes comparés, même si l'évaluation après entraînement peut être avantageuse. Le benchmark PINNacle de Hao et al. (2024), distinct de la méthode PINNACLE, étend la comparaison à plusieurs équations et variantes.

Les limites à conserver pour toute conception :

- capacité de représentation et convergence de l'optimiseur sont deux questions différentes ;
- un faible résidu sur les points évalués n'est pas une garantie globale de justesse ;
- les équations peuvent être fausses, approximatives ou incomplètes ;
- les objectifs peuvent être contradictoires et leurs gradients mal équilibrés ;
- discontinuités, multi-échelles, dimensions élevées, chaos et conditions mal posées compliquent la résolution ;
- moins de mesures ne signifie ni moins de calcul ni moins d'information totale ;
- les méthodes numériques classiques constituent des références indispensables.

## 4. Informed Machine Learning : une taxonomie plus générale

L'IML n'est pas fondé exclusivement sur la physique. Von Rueden et al. (publication en ligne 2021, volume IEEE 2023) le caractérisent par l'intégration explicite de connaissances préexistantes issues d'une source indépendante, à côté des données usuelles. Cette définition fournit une classification de méthodes, non une nouvelle ontologie de l'apprentissage.

### 4.1. Trois axes

| Axe | Catégories |
|---|---|
| Source | Connaissances scientifiques ; connaissances générales du monde ; expertise. |
| Représentation | Équations algébriques ; équations différentielles ; résultats de simulation ; invariances spatiales ; règles logiques ; graphes de connaissances ; relations probabilistes ; feedback humain. |
| Point d'intégration | Données d'entraînement ; espace des hypothèses ; algorithme d'apprentissage ; hypothèse finale. |

Les catégories ne sont pas toutes disjointes. Une équation peut produire une simulation ; des règles peuvent être converties en graphe ; une expertise intuitive peut fournir un feedback sans explication complète. Une source, une représentation et un mécanisme sont des dimensions différentes.

### 4.2. Les huit formes et les possibilités d'exploitation

| Représentation | Exploitation possible | Précaution |
|---|---|---|
| Équations algébriques | Contraintes d'égalité/inégalité, relations entre variables | Domaine de validité et unités |
| Équations différentielles | Résidus, solveurs, identification inverse | Régularité, conditions, stabilité |
| Simulations | Exemples synthétiques, modèles substituts, apprentissage hybride | Écart simulation-réalité |
| Invariances spatiales | Architecture, transformations de données | Symétrie réellement pertinente |
| Règles logiques | Inférence, logique différentiable, vérification | Contradiction et approximation |
| Graphes de connaissances | Relations, raisonnement, graphes neuronaux | Couverture, erreurs et provenance |
| Relations probabilistes | A priori bayésiens, modèles graphiques, incertitude | Calibration et choix des distributions |
| Feedback humain | Corrections, démonstrations, préférences | Bruit, coût, biais et contexte |

Cette liste n'est pas une limite de représentation pour TL et ne correspond en aucune façon aux huit objets fondamentaux. Elle sert à inventorier des mécanismes possibles et leurs interfaces.

### 4.3. Où la connaissance agit

L'intégration aux données produit, sélectionne ou enrichit des exemples. L'intégration à l'espace des hypothèses modifie les solutions représentables (architecture, classes de fonctions ou contraintes fortes). L'intégration à l'algorithme guide la recherche de solutions (optimisation, pénalités, sélection adaptative, feedback). L'intégration à l'hypothèse finale vérifie ou corrige la solution obtenue.

Le choix du point d'intégration dépend du problème, de la nature du contenu et de l'effet recherché. Il faut pouvoir observer si la connaissance agit sur les données, sur la structure, sur l'apprentissage lui-même ou uniquement sur la sortie. Il ne faut pas imposer une loss à toute forme de connaissance.

### 4.4. Apports de l'ouvrage Informed Machine Learning (Schulz et Bauckhage, 2025)

L'ouvrage collectif en accès libre étend la compréhension pratique des mécanismes au-delà des réseaux informés par la physique. Les chapitres fournissent des cas d'usage et des pistes d'évaluation. Le tableau ci-dessous constitue une lecture de conception des contributions, pas une reproduction exhaustive de leurs résultats.

| Chapitre | Sujet | Leçon pour la conception |
|---|---|---|
| 1 | Introduction et taxonomie | Séparer représentation, source et intégration. |
| 2 | Refroidissement industriel et jumeau numérique | Associer expertise, simulation, optimisation et contrôle du résultat. |
| 3 | AITwin | Séparer les interfaces d'accès au domaine de la méthode IA. |
| 4 | Résistance mécanique de textiles non tissés | Combiner plusieurs modèles de régression et connaissances structurelles. |
| 5 | Homogénéité des textiles | Les modèles substituts peuvent éviter certaines simulations coûteuses, après validation. |
| 6 | Fatigue des matériaux | Les a priori et l'inférence bayésienne peuvent orienter des expériences coûteuses ; vérifier la sensibilité aux a priori. |
| 7 | Régression sous contraintes de forme | Monotonie et convexité peuvent guider la généralisation sans être des observations supplémentaires. |
| 8 | Propriétés des verres | Des informations physico-chimiques peuvent faciliter l'extrapolation ; davantage de caractéristiques peut aussi dégrader certaines prédictions. |
| 9 | Propriétés et indications de médicaments | Les relations entre objets peuvent être exploitées au moyen de graphes. |
| 10 | Sélection de données moléculaires | La diversité et la couverture des données comptent autant que le nombre brut dans certains problèmes. |
| 11 | Apprentissage multi-agent coopératif | Exploiter des connaissances de coordination ; les gains ne se transfèrent pas automatiquement à de plus grandes équipes. |
| 12 | SVM et équations différentielles | Des méthodes d'optimisation peuvent mobiliser le calcul différentiel sans réseaux profonds. |
| 13 | Réglage de solveurs linéaires | L'apprentissage peut améliorer l'utilisation d'un outil numérique existant plutôt que le remplacer. |
| 14 | Détection d'anomalies | Les relations probabilistes et l'incertitude peuvent informer le diagnostic. |

L'ouvrage montre que l'apprentissage informé n'est pas attaché à une modalité, un modèle ou une famille de tâches. Il ne fournit toutefois pas une méthode universelle qui garantit automatiquement la pertinence de toute connaissance, la convergence, la robustesse ou la frugalité.

## 5. Les autres domaines dont il faut tirer parti

L'IML et les PINNs ne couvrent pas seuls les problèmes de transmission, d'évolution et de collaboration. Il faut étudier les mécanismes déjà éprouvés dans d'autres champs, sans les assimiler les uns aux autres.

| Domaine | Acquis mobilisables | Limite ou frontière |
|---|---|---|
| Knowledge Distillation | Transfert de sorties, distributions, représentations ou autres comportements entre modèles | Transmet aussi des erreurs ; ne constitue pas automatiquement un héritage TL. |
| Born Again Neural Networks | Des étudiants successifs peuvent dépasser leurs enseignants sur certaines tâches | Succession de modèles, sans filiation scientifique TL par elle-même. |
| Continual Learning | Apprentissage successif, replay, régularisation, préservation d'acquis | Oubli catastrophique, coût du replay et compromis plasticité-stabilité. |
| Lifelong Learning | Acquisition prolongée et réutilisation de connaissances entre tâches | Continuité d'un apprenant non équivalente à la transmission entre générations. |
| Iterated Learning | Étudier l'effet de transmissions répétées sur le contenu appris | Risque de dérive, simplification et dépendance au canal de transmission. |
| Cultural Evolution | Accumulation, sélection et transformation de connaissances au fil des transmissions | Les modèles culturels humains ne doivent pas être transposés littéralement. |
| Multi-Agent Learning | Collaboration, communication et coordination d'unités d'apprentissage | Interférence, non-stationnarité, attribution des contributions. |
| Meta-Learning | Acquisition d'une capacité d'adaptation ou d'une stratégie d'apprentissage | Une stratégie optimisée ne constitue pas nécessairement une Tradition. |
| Transfer Learning | Réutilisation de représentations et de paramètres d'un modèle | Transfert négatif, dépendance au domaine source. |
| Active Learning | Choix informé de nouvelles observations ou demandes de feedback | Coût d'acquisition, biais de sélection. |
| Curriculum Learning | Ordonnancement d'expériences ou de difficultés | Un ordre pédagogique n'est pas une génération. |
| Representation Learning | Acquisition de représentations internes exploitables | Difficulté d'interprétation et de séparation des contenus. |
| Mechanistic Interpretability | Sondes, interventions et analyses causales internes | Portée locale, dépendance à l'architecture et aux interventions choisies. |
| Neuro-Symbolic AI | Articulation de calcul numérique et d'inférence symbolique | Coût et incompatibilités de représentation. |
| Multi-Task Learning | Représentations et paramètres communs à plusieurs tâches | Transfert négatif et conflits de gradients. |
| Federated Learning | Coordination d'apprentissages distribués sans collecte centralisée systématique des données brutes | Hétérogénéité, communication, confidentialité non garantie par le seul protocole. |

Exemples de combinaison possible : utiliser une technique de distillation pour un transfert entre deux ressources distinctes, un mécanisme de replay pour préserver des acquis, et un opérateur issu de l'IML pour guider un apprentissage local. L'organisation scientifique de ces activités est à établir suivant les contrats TL. Aucun de ces mécanismes n'est obligatoire et aucun domaine ne doit devenir l'architecture de tllib.

## 6. Cadre propre au Tradition Learning

### 6.1. Inspiration humaine et abstraction computationnelle

La transmission des traditions humaines est une source d'inspiration, pas un modèle biologique, psychologique, moral ou social à reproduire littéralement. Les algorithmes de colonies de fourmis exploitent certains mécanismes d'exploration et de renforcement inspirés des fourmis, sans modéliser leurs pattes ou leur anatomie complète. Il en va de même pour les réseaux neuronaux ou les algorithmes génétiques : l'abstraction retient des propriétés pertinentes et les formalise.

TL doit être conçu dans sa propre signification scientifique et computationnelle. Les mots Maître, Disciple, Communauté, Valeurs, Vertus, Pratique ou Expérience vécue ne doivent pas être interprétés uniquement dans leur sens humain ordinaire. Cette orientation n'autorise cependant pas à supprimer leurs fonctions scientifiques, à réinterpréter arbitrairement le manuscrit ou à remplacer ses mathématiques. Lorsqu'une condition demeure ambiguë dans une réalisation informatique, elle doit faire l'objet d'une question scientifique explicite.

### 6.2. Les contenus ne sont pas nécessairement intelligibles pour l'humain

Une loi physique écrite par un scientifique est un exemple de contenu formalisé, mais elle n'épuise pas les possibilités de TL. Un contenu peut être fourni par le développeur, transmis par un acteur, acquis pendant l'apprentissage, découvert par un Disciple, modifié après confrontation à une situation ou produit par plusieurs contributions.

Une relation découverte dans un espace de représentation multidimensionnel peut être exploitable par une IA sans être exprimable dans un langage humain intuitif. Un Disciple peut, en principe, découvrir un contenu que ni le Maître ni le développeur ne connaissait. L'origine humaine n'est pas une condition générale à décréter pour tous les objets TL.

Il faut distinguer l'intelligibilité humaine, la représentation computationnelle, l'exploitabilité, l'évaluabilité et la transmissibilité. Une représentation opaque peut rester manipulable et susceptible d'être évaluée. Inversement, l'absence d'explication humaine ne prouve ni vérité, ni pertinence, ni reconnaissance scientifique.

Une corrélation découverte n'est pas automatiquement un Principe. Une représentation transférée n'est pas automatiquement un Message. Un artefact validé pour une tâche n'est pas automatiquement la Tradition. Les contenus candidats doivent être examinés selon les définitions, relations et conditions propres aux objets concernés. Les voies précises de découverte, de reconnaissance et de validation restent à confronter aux contrats.

### 6.3. Trois entités, huit objets et une Mission ouverte

Les trois entités sont le Maître, le Disciple et la Communauté. Le Maître peut orienter et transmettre sans posséder la solution de la Mission. Les Disciples peuvent apprendre, découvrir, contribuer et éventuellement dépasser le Maître dans des compétences. La Communauté intervient dans les relations collectives, la mémoire, la régulation et la transmission selon les sources scientifiques applicables.

Une cohorte est un regroupement de Disciples, pas une quatrième entité. Une génération exprime une filiation ; elle n'est pas un numéro d'époque d'entraînement. Arrivées, départs, branches, cascades, Maîtres-relais et générations coexistantes doivent rester possibles dans les conditions prévues par la science.

Les huit objets fondamentaux conservent leurs identités et leurs fonctions distinctes. Le tableau indique des candidats techniques susceptibles de les soutenir, sans établir d'équivalences.

| Objet | Dimension à préserver | Exemples de moyens computationnels à examiner |
|---|---|---|
| Message | Contenu que le Maître cherche à transmettre par un ou plusieurs Discours, sans compréhension identique garantie | Contenu symbolique, numérique ou structuré, éventuellement opaque ou partiel ; à distinguer des supports de Discours et des schèmes du Disciple. |
| Principes | Propriétés mathématiques structurantes pouvant guider ou cadrer l'interprétation des Messages | Expression formelle contextualisée (domaine et propriété réunis si pertinent), relation, invariance ou contrainte ; sans mécanisme universel de guidage imposé. |
| Valeurs | Orientation et appréciation de l'activité | Préférences, critères d'évaluation et optimisation multi-objectifs, selon leur adéquation scientifique. |
| Vertus | Dispositions et propriétés comportementales selon la formalisation TL | Suivi de stabilité, régulation et évaluation de comportements dans diverses situations. |
| Capacités | Potentiel et réalisabilité | Ressources, opérateurs et possibilités d'action ; une ressource seule ne constitue pas une Capacité. |
| Compétences | Maîtrise actualisée et manifestée | Activités, épreuves, évaluations et démonstrations de maîtrise. |
| Pratique | Activité intégratrice et méthodologique | Exercices, apprentissage actif, interactions, simulation, activités répétées ou variées. |
| Expérience vécue | Schèmes effectivement acquis ou modifiés, intégrés et conservés dans le parcours du Disciple | Supports de contenus internes et mémoire ; des traces peuvent aider sans qu'un log ou un checkpoint constitue l'objet. |

Un objet peut mobiliser plusieurs mécanismes ; un mécanisme peut contribuer à plusieurs fonctions. Les objets ne sont ni huit métadonnées d'une feature, ni huit couches, ni huit loss terms. Leur définition scientifique ne vient pas des bibliothèques utilisées.

La Mission et le Problème sont des concepts computationnels distincts et ne sont pas synonymes de tâche ML, de slogan métier, de fonction de coût ou de solution connue. Une Mission peut rester ouverte. Le fait qu'une ressource fournisse un solveur ne signifie pas que le système possède déjà l'héritage nécessaire à sa Mission.

### 6.4. La Tradition n'est ni un modèle ni un ensemble de poids

La Tradition est un héritage vivant, intégré, évolutif et transmissible. Une application peut exploiter plusieurs systèmes TL et plusieurs Traditions. Un checkpoint, un graphe, un ensemble de schèmes, une solution, un registre d'expériences ou une collection de modèles peut soutenir une Tradition sans se confondre avec elle.

Trois situations doivent rester distinctes :

1. transmission interne d'une génération, cohorte ou branche à une autre au sein d'un système ;
2. réutilisation d'une Tradition par un développeur dans un autre système ;
3. continuation du même système avec son histoire et ses relations.

Il ne faut pas ramener ces situations au chargement de poids ou au transfer learning. Les opérations, la provenance et la filiation pertinentes sont celles prévues par les sources scientifiques.

## 7. Disciple : unité d'apprentissage, non synonyme de modèle

### 7.1. Indépendance des identités

L'orientation retenue pendant la discussion est de ne pas identifier systématiquement un Disciple à un modèle IA autonome. Le Disciple est considéré comme une unité scientifique d'apprentissage. Un modèle est une structure ou une ressource computationnelle qui peut soutenir l'activité d'un ou de plusieurs acteurs.

De même qu'un réseau comprenant dix couches et des milliers de neurones peut constituer un seul modèle, plusieurs Disciples peuvent contribuer à l'apprentissage d'un modèle commun. L'analogie ne signifie pas qu'un Disciple est une couche, un neurone, une tête d'attention, un worker ou un optimiseur.

```text
Système TL : rôles, relations, contenus, filiation
    Disciple A ──┐
    Disciple B ──┼── activités scientifiques utilisant une ressource commune
    Disciple C ──┘                        │
                              modèle IA partagé
```

La correspondance entre acteurs et ressources est une question de conception ; elle ne doit pas être fixée universellement à un-pour-un. Configurations candidates à qualifier scientifiquement :

| Configuration | Question de conception |
|---|---|
| Un Disciple et un modèle dédié | Distinguer l'état scientifique et l'état du modèle. |
| Plusieurs Disciples et un modèle partagé | Identifier les contributions, les accès et les interférences. |
| Un Disciple mobilisant plusieurs modèles | Distinguer ressources, activités et acquis. |
| Ressources partagées partiellement | Gérer la portée des modifications et les dépendances. |
| Disciple utilisant une méthode non neuronale | Préserver l'indépendance du paradigme. |
| Acteurs utilisant des simulateurs, solveurs ou environnements | Vérifier les conditions et capacités nécessaires sans créer d'identité automatique. |

Ces configurations ne sont pas déclarées exécutables par le présent document. Il faut vérifier les conditions normatives relatives aux acteurs, aux relations, à la transformation et aux capacités, notamment lorsque des ressources sont mutables et partagées.

### 7.2. Exemple de collaboration dans un modèle unique

Une application de reconnaissance visuelle peut rencontrer des images contenant un chien, une tasse et l'intérieur d'une maison. Des activités différentes peuvent viser les formes, les textures, les relations spatiales, les facteurs de contexte ou la robustesse aux variations. Plusieurs Disciples pourraient intervenir dans ces activités en utilisant les mêmes représentations ou des ressources partiellement distinctes. Deux Disciples pourraient aussi contribuer à un même contenu acquis.

Ce n'est pas un découpage obligatoire par catégories, couches, tâches ou schèmes. Le modèle commun peut être un réseau, une combinaison de modèles, un arbre ou une autre structure adaptée. L'exemple indique seulement qu'une collaboration scientifique ne nécessite pas de dupliquer les modèles.

### 7.3. Questions techniques soulevées par le partage

Le partage d'une ressource ne prouve pas l'existence de plusieurs apprentissages scientifiques. Il faut pouvoir examiner la provenance d'une modification, le contexte de l'activité, les autorisations d'accès, les contributions et leurs effets. Une mise à jour d'un modèle partagé peut modifier simultanément le comportement de plusieurs acteurs sans que leurs transformations scientifiques soient identiques.

Les difficultés sont les suivantes : conflits de gradients et transfert négatif, modifications concurrentes, perte d'acquis, attribution de contributions distribuées, reproductibilité, visibilité des changements, gestion des versions et continuité de l'identité scientifique malgré un changement de ressource.

Les méthodes de multi-task learning, continual learning, multi-agent learning, gestion de versions et exécution concurrente offrent des solutions partielles. Il n'y a pas de nécessité de créer un modèle par Disciple, ni de choisir dès maintenant une stratégie universelle d'optimisation, d'agrégation ou de verrouillage. Les choix d'exécution doivent dériver des contrats concernés et de la nature des ressources.

## 8. Schèmes, acquisition et observation des transformations

### 8.1. Définition et limites

Le terme de travail « schème » désigne un élément de ce qu'un **Disciple comprend et se représente d'un Message**, éventuellement partiellement ou incorrectement, sous l'effet des Pratiques, Principes, Capacités et autres conditions pertinentes. Pour une unité IA, cette compréhension peut être portée par un contenu représentationnel interne acquis ou modifié pendant l'apprentissage, susceptible de contribuer à son fonctionnement. Les caractéristiques, relations et régularités cherchées peuvent déjà exister dans les observations ; leur représentation interne n'est pas pour autant préexistante. Un schème peut être distribué ou non isolable. **Message ≠ Discours ≠ schèmes du Disciple** : le Discours présente des informations, souvent fournies par les Sources d'apprentissage, sans garantir la compréhension. Voir [Message individuel](objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md) et [Principe individuel](objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md).

Le schème ne se confond pas avec son support : poids, neurone, activation, embedding, feature, état ou artefact. Il n'est pas un neuvième objet fondamental de TL. Dans certains algorithmes, il est difficile de distinguer mémorisation d'exemples et abstraction acquise ; il ne faut pas postuler un inventaire de schèmes universellement accessible.

### 8.2. Quatre distinctions à préserver

| Situation | Ce qu'elle permet d'affirmer | Ce qu'elle ne démontre pas |
|---|---|---|
| Connaissance disponible | Un contenu est accessible à l'acteur ou au mécanisme. | Son utilisation effective. |
| Connaissance appliquée | Un mécanisme agit sur l'apprentissage ou la sortie. | Son assimilation interne. |
| Contenu acquis | Une modification représentationnelle est étayée par des observations adaptées. | Son utilisation causale ou sa reconnaissance comme objet TL. |
| Transformation et transmission TL | Phénomènes à constater selon les contrats scientifiques. | Elles ne se déduisent pas d'une simple modification de paramètres ou d'un score. |

L'exploitation d'un schème existant peut ne provoquer aucune acquisition durable. Une propriété imposée par une architecture peut être satisfaite sans avoir été apprise. Une règle externe appliquée en inférence peut corriger la sortie sans modifier le modèle. La conformité observable et l'assimilation sont donc différentes.

Une image contenant chien, tasse et fenêtre garde les mêmes pixels : ce Discours visuel peut porter plusieurs contenus, mais les Messages que le Maître cherche à transmettre et les schèmes compris ou acquis dépendent aussi des Principes, Pratiques, Capacités et conditions d'apprentissage. Les activités peuvent conduire à des contenus internes distincts ou partagés. Un modèle peut aussi apprendre une corrélation parasite (appareil photographique, fond d'image, couleur ou contexte) au lieu du phénomène recherché. Le score global peut rester bon tant que le parasite est corrélé à la cible.

### 8.3. Instruments existants

| Instrument | Ce qu'il peut mesurer | Limite |
|---|---|---|
| Sondes linéaires | Décodabilité d'une information | Décodabilité ≠ utilisation causale. |
| CKA, SVCCA | Similarité de représentations | La similarité dépend de la méthode et n'identifie pas des schèmes individuels. |
| Ablations, activation patching et interventions causales | Effets d'une perturbation ciblée | Les effets sont conditionnels à l'intervention et peuvent être distribués. |
| Tests contrefactuels / hors distribution | Sensibilité aux facteurs parasites et robustesse | Ne suffisent pas à identifier le mécanisme interne. |
| Comparaison d'états et de trajectoires | Évolution observable des supports et manifestations | Une différence de poids ne prouve pas une acquisition. |
| Distillation | Transmission de certains comportements ou représentations | Ni identité du contenu ni conservation de tous les acquis garanties. |

L'Amnesic Probing d'Elazar et al. illustre le besoin de dépasser la simple décodabilité. Il faut choisir des méthodes adaptées au type de modèle : coefficients pour une régression, chemins pour un arbre, dépendances pour un modèle probabiliste, activations et interventions pour un réseau, politiques et valeurs pour certains agents.

Les six familles opérationnelles déjà étudiées sans TL restent des références : régression, classification, clustering, génération, représentation, politique de décision. Le terme schème est transversal à ces familles ; TL n'en constitue pas une septième.

## 9. Conséquences pour la constitution et le design de tllib

### 9.1. Frontières et responsabilités

La constitution d'un système TL couvre les six responsabilités déjà identifiées dans [CONSTITUTION_ET_FRONTIERES.md](CONSTITUTION_ET_FRONTIERES.md) : Mission et Problème, inventaire des ressources, rôles initiaux, association des Capacités nécessaires, vérification des conditions scientifiques, mise à disposition du système. Elles ne constituent pas obligatoirement une séquence rigide.

Le développeur fournit les éléments nécessaires ; tllib constitue les structures permises. Il ne doit pas être contraint de renseigner toute l'anatomie des objets, des connaissances ou des participants futurs. La fondation doit rester minimale et évolutive. Une connaissance peut apparaître après constitution ; la présence d'un support informatique ne doit pas faire inventer son contenu scientifique.

Distinguer quatre niveaux de réalisation :

- système structurellement constitué ;
- opération scientifiquement exécutable au regard de ses conditions et moyens ;
- apprentissage effectivement constaté ;
- développement d'une Tradition.

La disponibilité d'une structure, l'appel réussi d'un provider ou le résultat d'un entraînement ne garantit pas les niveaux suivants.

### 9.2. Architecture et autorité

Les README des deux dépôts, le contrat produit et l'architecture de tllib indiquent un moteur scientifique de référence C++20 unique, des interfaces C++ et Python, un runtime explicite, des providers et une interopérabilité numérique. Les spécifications publiées sont verrouillées par snapshot ; elles ne sont pas une dépendance scientifique dynamique de l'exécution. L'interface Python ne doit pas constituer un second moteur normatif.

L'organisation conceptuelle proposée est la suivante :

```text
Application utilisatrice
  └── un ou plusieurs systèmes TL
       ├── API C++ / Python
       ├── moteur scientifique : entités, objets, relations et opérations
       ├── runtime : capacités disponibles, contexte et dispatch explicite
       └── providers / ressources : calcul, modèles, solveurs, données, environnements
```

Il ne s'agit pas d'une nouvelle arborescence ou d'une obligation de créer quatre modules. Ce schéma explicite les frontières. Le code de référence de TL reste responsable de la sémantique scientifique ; les ressources réalisent les calculs et activités pour lesquels elles sont qualifiées.

Les contrats peuvent être exécutables, conditionnellement exécutables ou seulement structurels. Les composants externes ne peuvent fournir arbitrairement une sémantique absente du contrat. Les ambiguïtés et exigences non résolues doivent rester explicites et être signalées aux responsables scientifiques.

### 9.3. Ce qu'il est pertinent de réutiliser

| Outil candidat | Utilisation possible | Modalité à évaluer |
|---|---|---|
| PyTorch / LibTorch | Tenseurs, réseaux, différentiation automatique, optimisateurs | Provider Python ou intégration C++ adaptée au besoin. |
| DeepXDE | PINNs, résidus, contraintes, collocation, problèmes inverses | Provider ou prototype Python ; référence expérimentale. |
| JAX | Différentiation et transformations de programmes numériques | Provider/prototype Python explicite. |
| SciML / NeuralPDE.jl | Solveurs, équations différentielles et méthodes hybrides | Référence expérimentale ou adaptateur qualifié ; pas de dépendance Julia imposée. |
| SciPy | Optimisation, calcul scientifique et solveurs | Référence/prototypage ou provider Python. |
| SymPy | Calcul symbolique, expressions et transformations | Outillage ou provider lorsque nécessaire. |
| Logic Tensor Networks | Logique différentiable | Prototype/provider selon les contrats. |
| PyTorch Geometric | Calcul et apprentissage sur graphes | Provider adapté aux ressources graphes. |
| Avalanche | Apprentissage continu, scénarios, baselines, replay | Référence expérimentale et provider éventuel. |
| Z3 | Vérification de contraintes logiques et mathématiques | Adaptateur explicite si une opération le justifie. |
| NumPy, DLPack, BLAS/LAPACK | Échange de données et calcul numérique mature | Respecter les contrats d'arrays et décisions existants. |

Les bibliothèques spécialisées sont des candidats, non un manifeste de dépendances. Avant de retenir un outil, examiner licence, maintenabilité, compatibilité plateforme, support des types et appareils, gestion des erreurs, propriété et durée de vie des buffers, coûts de copie, déterminisme et tolérances, traçabilité, couverture du besoin, tests et limites scientifiques.

Une bibliothèque Python peut servir à l'expérimentation ou fournir une capacité via un port explicite si le contrat le permet. Elle ne doit pas devenir une dépendance obligatoire du cœur C++ ni implémenter une seconde version de la science TL. Un benchmark favorable ne suffit pas à choisir un backend universel.

### 9.4. Procédure de décision par contrat

Pour chaque fonctionnalité concernée, partir du Feature Handoff Package publié et de ses dépendances partagées. Identifier son statut, ses entrées/sorties, ses invariants, ses conditions et ses oracles. Séparer ensuite :

| Nature du besoin | Traitement |
|---|---|
| Sémantique scientifique TL | Implémentation de référence conforme au contrat. |
| Calcul général mature | Réutilisation si la correspondance est démontrée. |
| Capacité conditionnelle | Provider explicite et qualifié pour le besoin. |
| Représentation ou structure sans sémantique exécutable | Représenter sans simuler une exécution inexistante. |
| Ambiguïté scientifique | Signaler le Feature ID et la question ; ne pas inventer un défaut ou un seuil. |
| Hypothèse de recherche | Prototype et expérience hors des obligations normatives. |

Les étapes de qualification sont : vérifier l'existant, établir la correspondance observable, identifier les écarts, choisir le moyen minimal, vérifier les invariants et les oracles, tester la parité C++/Python applicable, mesurer le coût, documenter les résultats réellement observés. Ce procédé n'ajoute aucun état scientifique et ne modifie aucune exigence de conformité.

## 10. Expérimentations : démontrer sans confondre les phénomènes

### 10.1. Principes

Les références sans TL déjà conservées dans [benchmarks/sans_tl](../benchmarks/sans_tl/README.md) fournissent un point de départ. Elles portent sur des modèles IA et des mécanismes d'apprentissage, pas sur la maturation TL. Les nouveaux tests doivent conserver les conditions comparables et introduire des références informées solides, non simplement opposer TL à un réseau naïf.

Les protocoles proposés ici sont des hypothèses de travail, pas de nouveaux tests normatifs ni des résultats exécutés.

| Expérience | Références à comparer | Question |
|---|---|---|
| Phénomène physique à peu de mesures | Régression/réseau ordinaire, PINN, solveur classique et système TL conforme lorsqu'il sera disponible | Effet de l'information physique et coût de son exploitation. |
| Classification à faible volume et facteur parasite | CNN, transfer learning, IML, système TL conforme | Acquisition, robustesse, généralisation et effet des connaissances valides ou erronées. |
| Suite de tâches et transmissions | Continual learning, distillation, Born Again Neural Networks, iterated learning, TL | Conservation, transfert, enrichissement et dérive au fil des transmissions. |
| Collaboration sur un modèle commun | Apprentissage centralisé, multi-task learning, méthodes multi-agents appropriées, TL | Interférences, contributions, coordination et effets sur les acquis. |
| Mission ouverte avec connaissance partielle | Baselines de recherche active, identification inverse ou découverte de relations, TL | Capacité à découvrir des contenus inconnus, sans assimiler la découverte à la validation scientifique. |

### 10.2. Contrôles et mesures

Comparer à budget d'observations, accès à l'information auxiliaire, ressources et protocole connus. Utiliser plusieurs graines, des séparations de données reproductibles, des tests hors distribution et des situations où les connaissances sont correctes, partielles, contradictoires ou erronées. Éviter toute fuite de données via la construction des connaissances ou la sélection des modèles.

Mesurer séparément :

- performance de la tâche, calibration et incertitude lorsque pertinent ;
- volume d'observations réelles, synthétiques, non étiquetées et coût d'acquisition des connaissances ;
- temps d'entraînement et d'inférence, calcul, mémoire et ressources matérielles ;
- robustesse face aux facteurs parasites, changement de domaine, nouveaux contextes ;
- conformité aux propriétés considérées, avec identification de ce qui est imposé, appris ou corrigé ;
- rétention des acquis, oubli, transfert positif ou négatif, dérive au fil des transmissions ;
- observations internes adaptées aux modèles et interventions causales lorsque faisables ;
- provenance, filiation et autres propriétés scientifiques TL uniquement selon les oracles autorisés.

Les métriques usuelles sont des mesures expérimentales, pas des seuils de maturité TL. Il ne faut pas retirer arbitrairement un objet fondamental et présenter le système amputé comme un TL scientifiquement valide. Une ablation peut porter sur une réalisation, un moyen numérique, une information disponible ou un mécanisme optionnel si le contrat le permet. Une variante non conforme doit être nommée comme telle.

### 10.3. Critère d'intérêt pour la suite

Le cas particulièrement instructif est celui d'un système avec des participants successifs ou coexistants qui rencontrent des situations différentes, acquièrent de nouveaux contenus, les transmettent, les transforment et contribuent éventuellement à un héritage plus riche. Le Maître n'a pas nécessairement la solution ; les participants peuvent exploiter plusieurs ressources, voire un modèle commun.

L'expérience doit permettre de distinguer l'effet des mécanismes IML ou de distillation réutilisés de l'effet de l'organisation scientifique TL. Une amélioration obtenue grâce à un meilleur optimiseur, à plus de calcul ou à davantage d'information auxiliaire ne doit pas être attribuée automatiquement à TL.

## 11. Originalité scientifique : ce qui peut être revendiqué et ce qui reste à établir

L'introduction de connaissances pendant l'apprentissage, les contraintes, la coopération, l'apprentissage progressif, la conservation d'acquis et la succession de modèles ne sont pas des nouveautés en soi. La littérature sur la distillation, Born Again Neural Networks, iterated learning et cultural evolution montre notamment que la transmission successive et l'amélioration ou l'évolution du contenu existaient déjà comme sujets de recherche.

L'originalité potentielle à examiner porte sur l'articulation des trois entités, des huit objets et de leurs relations au sein d'une Mission ; sur les mécanismes de transmission, transformation, évaluation-régulation et mémoire ; sur les contributions et la filiation de générations et branches coexistantes ; sur la constitution et le développement d'un héritage intégré, plutôt que sur un simple transfert de paramètres. L'indépendance des rôles et des supports computationnels est une orientation architecturale importante pour cette étude.

Cette articulation doit être comparée aux travaux existants, en particulier aux systèmes multi-agents, à la transmission culturelle artificielle, à l'apprentissage continu et aux travaux sur les représentations et les connaissances. La présence d'un vocabulaire différent ou d'une structure plus riche ne démontre pas une supériorité scientifique. La priorité est d'implémenter les mécanismes autorisés, d'établir les preuves de conformité et de mesurer ce qu'ils apportent effectivement.

## 12. Garde-fous à appliquer pendant la conception

| Erreur à éviter | Conduite de conception |
|---|---|
| Tout réécrire | Inventorier et qualifier les composants existants avant développement. |
| Réduire TL à des contraintes d'entraînement | Préserver les entités, les huit objets et leurs relations scientifiques. |
| Imiter littéralement l'humain | Utiliser l'inspiration comme point de départ, respecter l'abstraction mathématique. |
| Exiger l'intelligibilité humaine de tout contenu | Distinguer compréhension humaine, représentation, exploitation et validation. |
| Confondre conformité et assimilation | Observer les transformations effectives et les moyens qui produisent la conformité. |
| Considérer toute connaissance comme vraie | Examiner validité, provenance, portée, contradictions et incertitude. |
| Identifier un Disciple à un modèle, une couche ou un worker | Séparer identité scientifique, activité et support computationnel. |
| Confondre poids, schèmes et Tradition | Distinguer support, contenu, acquis et héritage. |
| Imposer un paradigme | Préserver l'universalité et les six familles de référence. |
| Confondre génération et phase d'entraînement | Préserver la filiation ; ne pas imposer une synchronisation par niveaux. |
| Confondre peu de données et peu de calcul | Mesurer toutes les ressources indépendamment. |
| Comparer à des références trop simples | Employer des baselines modernes et des solveurs classiques pertinents. |
| Revendiquer prématurément une nouveauté | Établir l'état de l'art puis isoler et tester la contribution spécifique. |
| Décréter une équation, un seuil ou un opérateur manquant | Respecter les autorités scientifiques et les statuts des contrats. |
| Créer un framework de providers surdimensionné | Ajouter seulement les capacités nécessaires aux contrats et usages qualifiés. |

## 13. Continuité du travail

Les huit étapes de l'étude sont consolidées au niveau documentaire : fondements des PINNs, taxonomie IML, mécanismes d'intégration, représentations internes, comparaison avec TL, réutilisation logicielle, expérimentations et originalité. Leur qualification contractuelle et expérimentale reste ouverte.

Les décisions de travail sont de préserver les frontières scientifiques, ne pas assimiler les Disciples aux modèles, autoriser l'étude de contenus non intelligibles humainement, et réutiliser les méthodes appropriées. Elles ne constituent pas une validation de nouvelles obligations normatives.

Le prochain chantier utile est l'examen des contrats ciblés de la constitution et de l'exécution des systèmes TL, puis des activités de transmission, transformation et acquisition associées. Pour chaque besoin, identifier les composants déjà disponibles dans tllib, les moyens externes mobilisables, les conditions scientifiques à respecter et les tests. Les questions non résolues doivent rejoindre le processus de revue approprié ; les résultats d'étude ne doivent pas provoquer une réécriture générale des spécifications.

## 14. Références et traçabilité

### 14.1. Corpus externe

**Fondements PIML, PINNs et IML**

- Lagaris, Likas, Fotiadis (1998), *Artificial Neural Networks for Solving Ordinary and Partial Differential Equations*, [DOI](https://doi.org/10.1109/72.712178).
- Raissi, Perdikaris, Karniadakis (2019), *Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations*, [DOI](https://doi.org/10.1016/j.jcp.2018.10.045), [code et exemples](https://maziarraissi.github.io/PINNs/).
- Karniadakis et al. (2021), *Physics-informed machine learning*, [DOI](https://doi.org/10.1038/s42254-021-00314-5).
- Von Rueden et al. (2021/2023), *Informed Machine Learning – A Taxonomy and Survey of Integrating Prior Knowledge into Learning Systems*, [DOI](https://doi.org/10.1109/TKDE.2021.3079836).
- Schulz, Bauckhage (éd., 2025), *Informed Machine Learning*, [ouvrage et quatorze chapitres en accès libre](https://doi.org/10.1007/978-3-031-83097-6).

**Variantes, analyses critiques et références expérimentales**

- Kharazmi, Zhang, Karniadakis, *Variational Physics-Informed Neural Networks for Solving Partial Differential Equations*, [prépublication](https://arxiv.org/abs/1912.00873).
- Jagtap et al., *Conservative physics-informed neural networks*, [DOI](https://doi.org/10.1016/j.cma.2020.113028).
- Yang, Meng, Karniadakis, *B-PINNs: Bayesian Physics-Informed Neural Networks*, [DOI](https://doi.org/10.1016/j.jcp.2020.109913).
- Wang, Teng, Perdikaris (2021), *Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks*, [DOI](https://doi.org/10.1137/20M1318043).
- Krishnapriyan et al. (2021), *Characterizing Possible Failure Modes in Physics-Informed Neural Networks*, [prépublication](https://arxiv.org/abs/2109.01050).
- Mishra, Molinaro, *Estimates on the generalization error of physics-informed neural networks for approximating PDEs*, [DOI](https://doi.org/10.1093/imanum/drab093).
- Wu et al. (2023), étude des échantillonnages adaptatifs fondés sur les résidus, [DOI](https://doi.org/10.1016/j.cma.2022.115671).
- Wang et al., *An Expert's Guide to Training Physics-informed Neural Networks*, [prépublication](https://arxiv.org/abs/2308.08468).
- Wang, Sankaran, Perdikaris, *Respecting causality is all you need for training physics-informed neural networks*, [prépublication](https://arxiv.org/abs/2203.07404).
- Grossmann et al. (2024), *Can physics-informed neural networks beat the finite element method?*, [article](https://academic.oup.com/imamat/article/89/1/143/7680268).
- Hao et al. (2024), *PINNacle: A Comprehensive Benchmark of Physics-Informed Neural Networks for Solving PDEs*, [benchmark](https://github.com/i207M/PINNacle).

**Domaines voisins et représentations : points d'entrée pour la qualification ultérieure**

- Hinton, Vinyals, Dean (2015), *Distilling the Knowledge in a Neural Network*, [prépublication](https://arxiv.org/abs/1503.02531).
- Furlanello et al. (2018), *Born Again Neural Networks*, [ICML](https://proceedings.mlr.press/v80/furlanello18a.html).
- Kirkpatrick et al. (2017), *Overcoming catastrophic forgetting in neural networks*, [DOI](https://doi.org/10.1073/pnas.1611835114).
- Kirby, Cornish, Smith (2008), *Cumulative cultural evolution in the laboratory*, [DOI](https://doi.org/10.1073/pnas.0707835105).
- Finn, Abbeel, Levine (2017), *Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks*, [ICML](https://proceedings.mlr.press/v70/finn17a.html).
- Kornblith et al. (2019), *Similarity of Neural Network Representations Revisited*, [ICML](https://proceedings.mlr.press/v97/kornblith19a.html).
- Elazar et al. (2021), *Amnesic Probing: Behavioral Explanation with Amnesic Counterfactuals*, [ACL Anthology](https://aclanthology.org/2021.tacl-1.10/).

Les références ci-dessus sont des points d'entrée, non une revue exhaustive de tous les champs. Les discussions antérieures ont examiné des articles, leurs formulations et plusieurs résultats ainsi que les chapitres de l'ouvrage de 2025 ; elles n'ont pas établi une lecture intégrale vérifiée de toutes les pages et démonstrations. Les domaines voisins nécessitent une lecture ciblée avant toute revendication d'originalité ou sélection définitive d'une méthode. Les chiffres publiés sont des résultats rapportés, pas reproduits par TLC dans ce travail.

### 14.2. Sources internes et continuité

- [Mission, entités, huit objets et Tradition](../fondements/MISSION_ENTITES_HUIT_OBJETS_ET_TRADITION.md).
- [Schèmes — notes de travail](../fondements/SCHEMES_NOTES_DE_TRAVAIL.md).
- [Six familles opérationnelles](../fondements/SIX_FAMILLES_OPERATIONNELLES.md).
- [Constitution et frontières](CONSTITUTION_ET_FRONTIERES.md).
- [Mission : représentation mathématique unifiée](MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md).
- [Questions ouvertes](QUESTIONS_OUVERTES.md).
- [Expérimentations de référence sans TL](../benchmarks/sans_tl/README.md).
- [Architecture de tllib](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md).
- [Contrat produit tllib](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md).
- [Dépôt tllib-specs](https://github.com/Tradition-Learning-Community/tllib-specs) : sources scientifiques, registry, handoff et oracles.

**Limites de la consolidation :** aucune expérience nouvelle n'a été exécutée, aucune intégration de bibliothèque n'a été qualifiée, aucune conformité de nouveaux mécanismes n'a été attestée. Le document ne remplace pas la lecture des contrats exacts. Les exemples sont des hypothèses de conception ou des illustrations, et non des modèles obligatoires de TL.
