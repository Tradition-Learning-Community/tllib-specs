# Robustesse — appartenance et réalisation

**Première passe critique, groupe 06 — 4 décembre 2026.** [Design commun robustesse, équité et observabilité](../../conception/ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `075b243d77c7c61623257ec7a79abddb87320ffd`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/20-robustness/robustness.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/robustness/catalog.json), 35 contract.json examinés (objectifs, obligations et interdictions), statuts contrôlés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Produit main vérifié au commit `ee41bfcb73621f297c805ae0249d5fd5dc535204`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`. Les manuscrits ne sont pas relus intégralement ici; les références aux chapitres 3.17, 23 et 24 sont celles du design. [Méthode](../README.md), [ER](../evaluation_regulation/README.md), [relations](../relations/RELATIONS_30.md). Les déclinaisons et révisions proposées sont candidates, pas des lois nouvelles ni des résultats de tests.

## 1. Fonctionnement à obtenir

La robustesse TL concerne la préservation du noyau identitaire et la possibilité d'une adaptation contrôlée face aux perturbations. Elle ne se limite ni à la résistance d'un estimateur au bruit ni à la disponibilité informatique. Le design distingue ressource/travail, instance scientifique et système/Tradition; une observation peut alimenter plusieurs examens, sans établir automatiquement une propriété à un autre niveau.

Les quatre aspects (structurel, procédural, contextuel, éthique) et les huit facteurs de l'indice systémique sont deux décompositions de la source. Ne pas les transformer en douze champs obligatoires, ni chercher une moyenne universelle. L'aspect procédural relève de l'Équité (domaine 21); réutiliser ses opérations applicables. Les propriétés structurelles de graphe et le rayon de perturbation sont deux examens distincts. Un système connecté n'est pas nécessairement capable de conserver ses contenus.

## 2. Mécanisme de réalisation commun

Réemployer la chaîne d'observation et d'évaluation du groupe 05 : sujet et portée, état de référence, perturbation ou contexte modifié, protocole, résultats avant/après ou comparateurs, conditions scientifiques examinées, preuves et limites. Les examens peuvent porter sur une ressource, une relation, une Cohorte, une Cascade ou une Tradition sans copier ces instances. L'environnement et les ressources de l'application peuvent fournir des perturbations et mesures; la science propre à TL organise leur mobilisation, la préservation, la transmission et la régulation.

Une perturbation peut être une fonction sur des données, une modification contrôlée du contexte, une suppression simulée de relation, ou une variation d'une propriété. Ne pas réaliser un départ de Maître réel simplement pour mesurer son impact : distinguer simulation sur vue/snapshot isolé, observation d'un départ réel et modification autorisée. Une même interface technique d'expérience peut composer ces moyens; aucune obligation d'un moteur de perturbation universel. Préserver graine et protocole lorsqu'ils sont pertinents, population et conditions de comparaison. Ne pas copier tous les poids pour chaque essai; l'isolation et la restauration effectives dépendent de la ressource.

| Besoin scientifique | Réalisation candidate | Réemploi et limites |
|---|---|---|
| Robustesse structurelle sous perturbations | Recherche sur ensemble de perturbations fini, ou optimisation sous contraintes sur espace défini | Réutiliser fonctions de performance, prédicats de fidélité et solveurs; ne pas interpréter l'infimum source comme rayon de sécurité sans examen (voir §3). |
| Robustesse de graphe | Vue du réseau pertinent, degrés, moyenne, Laplacien et valeur propre, connexité | Même infrastructure graphes des relations et structures collectives. Un Laplacien non orienté à poids positifs ne s'applique pas automatiquement à un graphe dirigé. |
| Robustesse contextuelle et éthique | Table d'observations par contexte, ratios, produits et minimum | Réutiliser propriétés, comparateurs et agrégats. Ensemble fini exact pour le périmètre connu; minimum échantillonné pas preuve sur tous contextes. Performances, références, fidélité et alignement doivent être comparables. |
| Robustesse intégrée | Produits pondérés, covariance et pénalité de gradient sur espaces définis | Calcul en log possible pour facteurs positifs; zéro et poids incompatibles à traiter explicitement. La covariance exige des observations conjointes. Pas de correspondance 4↔8 inférée. |
| Principes transférables | Propriétés contextuelles, comparaison et témoin d'adaptation; recherche sur candidats définis | Réutiliser représentation du Principe, domaine, prédicats et solveurs. Quantificateurs sur domaines finis évaluables; échantillonnage ne démontre pas forall. |
| Abstraction et transfert | Opérateur sur contenus; optimisation d'objectif défini; projection et composition de fonctions | Pas de nouvel algorithme général d'abstraction. Une projection sur sous-espace fini ou une contrainte concrète peut suffire; la distance traditionnelle n'est pas une distance entre poids par défaut. |
| Guidage | Fonctions d'alignement, poids, distribution si définie, entropie/KL et information mutuelle | Réutiliser outils probabilistes; distinguer score non normalisé, distribution et guidage scientifique. Les estimations d'information demandent hypothèses, supports et protocole. |
| Connaissance structurée | Graphes et coûts sur sommets/arcs, cohérence et contraintes | Réutiliser les vues et index relationnels, algorithmes de graphes. Un graphe de connaissances n'est pas la Tradition; minimiser sa taille ne garantit pas conservation. |
| Adaptation fidèle | Combinaison d'opérateurs/modèles existants, contrôle de propriétés | Utiliser modèle de base et modèle adapté fournis (si sorties compatibles), fonctions de contexte, gradient si défini. Ne pas imposer un fine-tuning. |
| Dynamique, stabilité, résilience | RHS finis, spectres, quadrature, intégration, simulation d'événements et contrôles | Réutiliser algèbre/solveurs, ER et Cascade. Une dérivée par rapport à la Tradition requiert représentation et direction définies; un graphe variable ne devient pas un vecteur différentiable. |
| Indice et seuils | Compositions numériques et comparateurs | Seuil strict 0,75 spécifique à 034; ne pas le calibrer silencieusement ni en faire une certification globale. |

## 3. Questions critiques et solutions utiles à instruire

### 3.1 Rayon de perturbation : corriger l'objectif avant de coder

002 conserve min_f inf_p {||p|| : Perf(f,p)>=theta_crit ET fidélité(f,p)>=phi_min}. Si p=0 appartient à l'espace de perturbations et que les deux propriétés tiennent à l'état initial, l'infimum est 0 pour chaque fonction admissible concernée. Exemple : une propriété initialement satisfaite et un ensemble de perturbations contenant zéro. Ainsi, le résultat peut être nul pour un système robuste. Même en excluant zéro, des perturbations arbitrairement petites admissibles peuvent produire le même problème.

**Proposition non normative :** si le besoin est la marge avant défaillance, étudier l'infimum des normes des perturbations qui violent au moins une des deux conditions; ou une vérification sur une boule spécifiée. Préciser le traitement d'un ensemble de défaillances vide et d'un état déjà défaillant, la portée du domaine et le rôle du min sur fonctions essentielles. Sur un ensemble fini défini, une recherche exhaustive est simple, exacte pour ce périmètre; sur un ensemble continu, optimiser ou borner avec hypothèses et preuves. Une recherche d'attaque numérique fournit souvent un témoin de défaillance, pas une certification universelle. Comparer l'utilité des deux directives avant leur révision. Aucun remplacement silencieux du contrat 002.

### 3.2 Transfert et guidage

012 conserve T_0+alpha(T_0-T_adapt)+beta grad. Avec T_0=2, T_adapt=4, alpha=0,5 et terme de gradient nul, le résultat est 1 et non 3. L'écart à l'adaptation augmente. Si l'intention est une interpolation, T_0+alpha(T_adapt-T_0) donne 3 et se justifie pour alpha dans [0,1] dans un espace affine compatible. Si l'intention est une correction dans une direction opposée, le signe source peut être défendable. Étudier l'objectif et les cas concrets; proposer une révision explicite plutôt qu'inverser automatiquement.

016 multiplie une softmax normalisée par une fidélité dépendant de l'issue. Deux issues équiprobables et fidélités 1 et 0,5 donnent 0,5 et 0,25, somme 0,75. L'expression peut être un poids de guidage non normalisé; ce n'est pas en général une loi de probabilité. Étudier si le produit doit être utilisé comme score, comme sous-probabilité dans un modèle défini, ou normalisé pour une sélection conditionnelle avec masse totale positive. Ne pas faire cette normalisation dans l'opération actuelle. 017 est seulement une proportionnalité; un posterior nécessite espace, support et constante de normalisation. 018 nécessite H(P) non nul et une interprétation du rapport H(G)/H(P); pas de clamp. Réutiliser softmax/logsumexp et KL existants au lieu d'un moteur probabiliste TL.

### 3.3 Mesures, adaptation et sens

Les formules 004, 027, 028 et FAIRNESS-016 partagent des ratios, facteurs de fidélité/alignement et minima. Mutualiser les réductions et validations, non les significations. La similarité de deux contextes n'est pas leur comparabilité universelle. 027 peut devenir négatif dès que la distance entre contextes dépasse la norme du contexte de référence. Si le besoin est une mesure bornée, étudier un facteur de distance adapté (p. ex. décroissance continue positive) après fixation de la géométrie et des exigences, sans remplacer la formule brute ou l'écrêter. Les deux indices structurels ne sont pas interchangeables. Le produit simple des huit facteurs et le produit pondéré avec pénalités doivent être instruits comme expressions distinctes; avec poids 1/8, facteurs tous 0,5 et pénalités nulles, le premier vaut 1/256, le second 0,5. Un seuil identique n'aurait donc pas la même interprétation.

035 multiplie l'inverse de la dispersion par un minimum de dérivée. Une trajectoire parfaitement constante peut rendre le dénominateur nul; une dérivée minimale négative peut rendre l'indice négatif. Distinguer stabilité, capacité de récupération et vitesse de récupération, proposer mesures sur événements et trajectoires effectivement définies; éviter de transformer l'epsilon-régularisation en loi scientifique. Les seuils 0,75 et autres doivent être évalués sur des situations et objectifs définis. La robustesse est une propriété relative à des perturbations et conditions, non un booléen absolu.

## 4. Couverture des 35 contrats

Préfixe TLC-FC-20-ROBUSTNESS-. S=structural_only, C=conditionally_executable, E=executable.

| IDs | Statut | Travail |
|---|---|---|
| 001–003 | S | Quatre composantes, rayon, référence procédurale au domaine 21 |
| 004–005 | C | Minimum des produits contextuel/éthique, gardes de dénominateur |
| 006 | S | Correspondance 4/8 non construite |
| 007–008 | C | Produit pondéré et pénalités; RHS des poids fourni |
| 009–010 | S | Transférabilité quantifiée et objectif d'abstraction |
| 011–012 | C | Distance traditionnelle et transfert, signe source |
| 013–014 | S | Garde du signe et borne de généralisation sans preuve |
| 015–016 | C | Inégalité de préservation; expression de guidage non normalisée |
| 017 | S | Proportionnalité du posterior |
| 018 | C | Efficacité du guidage et garde H(P) |
| 019 | S | Convergence non certifiée |
| 020 | C | Coût de connaissance structurée et borne |
| 021 | S | Objectif d'apprentissage structurel |
| 022–023 | C | Cohérence du graphe et robustesse spectrale |
| 024 | S | Deux définitions structurelles non assimilées |
| 025–028 | C | Contexte fidèle, prédiction adaptée, adaptabilité, minimum contextuel |
| 029–030 | C | Conditions de robustesse globale, borne de préservation |
| 031–032 | C | Quatre RHS couplés et conditions spectrales de stabilité |
| 033 | C | Indice brut de santé |
| 034 | E | Comparaison stricte Q_rob > 0,75 |
| 035 | C | Résilience et gardes |

12 S/22 C/1 E. Les fonctionnalités structurelles de garde (006,013,024) ne justifient pas nécessairement des services publics séparés; intégrer les règles dans les contrats utiles et conserver traçabilité. Les 033/034 constituent naturellement calcul puis prédicat, testables séparément, pas deux moteurs. Une interdiction actuelle de construire un Laplacien, une norme, une covariance ou un optimiseur dans une feature ne signifie pas que la bibliothèque doit imposer au développeur de calculer ces primitives à la main. Étudier leur composition avec mécanismes communs et réviser les directives trop restrictives. Les opérandes scientifiques non construits restent une question distincte. Respecter les comportements publiés jusqu'à révision explicite.

## 5. Réutilisations et appartenance

La documentation d'[ART (Adversarial Robustness Toolbox)](https://adversarial-robustness-toolbox.readthedocs.io/en/main/) a été consultée : moyens existants d'épreuve de sécurité/robustesse des modèles compatibles avec plusieurs frameworks. Candidat externe pour des essais pertinents sur modèles, pas pour simuler une rupture de Tradition ni qualifier une robustesse TL. [SciPy minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html) pour optimisation définie et [logsumexp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.logsumexp.html) pour sommes exponentielles stables; utiliser AD et modèles du développeur, graphes et algèbre étudiés précédemment. Aucune dépendance imposée ni intégration testée.

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Conditions et compositions scientifiques, portée des examens, propriétés de préservation et résultats; réutiliser mécanismes des objets et ER, pas de classe par formule. |
| 02 Runtime | Activités d'épreuve, invocation de ressources et opérateurs, isolation selon capacités disponibles, effets, réévaluation et réconciliation. |
| 03 Python | Composition de mécanismes communs, définition de protocoles/perturbations, intégration des outils ML externes, consultation; pas de second moteur. |
| 04 Data | Références de contextes, états, graphes, distributions, observations, matrices, domaines et unités; éviter copies de ressources. |
| 05 Conformance | Oracles des 35 contrats, contre-exemples, tests de préservation et limites des approximations, distinction empirique/certifiée. |
| 06 Performance | Réductions, graphe creux, calcul stable de produits, épreuves ciblées, budget et coût des simulations; benchmark avant nouveaux kernels. |
| 07 Build | Chaîne existante; intégrer dépendances justifiées, ART et outils spécialisés facultatifs/externes. |
| 08 DX | Exemples par contexte, perturbation, départ simulé, préservation, comparateurs et interprétation des résultats. |

Dépendances candidates : propriétés, fonctions, relations/graphes, états/activités, ER, Équité, Cascade, contexte, temps, mémoire, invariants et fidélité, Mission. Cas futurs : p=0, support incomplet, facteur nul, cosinus/KL invalide, produit sous-flux, 0,75 exact, signe du transfert, masse probabiliste différente de 1, graphe déconnecté, perturbation réelle vs simulée, ressource partagée, fidélité absente, adaptation réussie sans preuve scientifique. Aucun test exécuté.
