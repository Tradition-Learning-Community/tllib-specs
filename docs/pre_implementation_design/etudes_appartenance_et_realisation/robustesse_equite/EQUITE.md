# Équité — appartenance et réalisation

**Première passe critique, groupe 06 — 4 décembre 2026.** [Design commun robustesse, équité et observabilité](../../conception/ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `075b243d77c7c61623257ec7a79abddb87320ffd`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/21-fairness/fairness.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/fairness/catalog.json), 18 contract.json examinés (objectifs, obligations et interdictions), statuts contrôlés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Produit main vérifié au commit `ee41bfcb73621f297c805ae0249d5fd5dc535204`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`. Les manuscrits ne sont pas relus intégralement ici; les références aux chapitres 3.17, 23 et 24 sont celles du design. [Méthode](../README.md), [ER](../evaluation_regulation/README.md), [relations](../relations/RELATIONS_30.md). Les déclinaisons et révisions proposées sont candidates, pas des lois nouvelles ni des résultats de tests.

## 1. Fonctionnement à obtenir

L'équité TL examine la distribution juste de l'accès, de la reconnaissance et des bénéfices de transmission, sans assimiler justice à uniformité. Le design distingue les écarts techniques (sorties, performances), les conditions de participation et les décisions scientifiques de transmission et reconnaissance. Une disparité peut révéler un problème à examiner; elle ne suffit pas à caractériser un biais illégitime. Les cinq composantes statistiques, algorithmiques, culturelles, cognitives et traditionnelles sont des perspectives de la source, pas cinq attributs obligatoires ou cinq estimateurs déjà construits.

Réutiliser le système ER: observations, sujets/populations, sources indépendantes, critères et contextes, décisions, interventions et réévaluation. Ne pas créer un deuxième système de scoring ni une gouvernance automatique. Les catégories d'examen sont fournies ou définies par un protocole pertinent, pas inférées arbitrairement des acteurs. La pluralité des Maîtres peut fournir des contributions distinctes sans fusion automatique ni transfert de légitimité à une moyenne.

## 2. Mécanismes computationnels candidats

| Besoin | Réalisation simple | Réutilisation et conditions |
|---|---|---|
| Comparaison de populations/contextes | Sélection, partition ou masques, effectifs, agrégations de métriques, écart/ratio et incertitude | Réutiliser tables et sources du développeur; préciser population, groupe, observables, taille, recouvrement et contrôle des contextes. Pas de catégorie scientifique déduite d'un label technique. |
| Robustesse procédurale R_proc | Maximum d'écarts absolus d'espérances, facteurs de transparence et justice | Même mécanisme d'agrégation que ER/Robustesse. Espérance empirique sous hypothèses, groupe non observé ≠ score zéro. |
| Biais multiples | Références de mesures caractérisées, somme pondérée, corrélations et distance traditionnelle | Les cinq composantes peuvent rester hétérogènes tant qu'elles ne sont pas opérationnalisées sur des échelles compatibles. Ne pas déduire tous les biais d'un tableau de confusion. |
| Correction de décision | Expression scalaire sur y,z et valeurs compatibles, vérification du dénominateur | Une correction technique est une action candidate, pas une décision TL autorisée ni une garantie de justice. |
| Optimisation sous contraintes | Objectif et fonctions de contraintes fournis; solveur existant, vérifier faisabilité et résultats | Réutiliser SciPy, solveur du framework, ou méthodes d'apprentissage équitable lorsque la tâche convient. Ne pas réimplémenter KKT/optimiseur pour TL. |
| Pluralité des Maîtres | Contributions référencées, facteurs de crédibilité/diversité/alignement, choix sur ensemble de candidats défini | Réutiliser collections et évaluations ER; seuls des scores compatibles peuvent être agrégés. Ne pas réduire Maître à un modèle ou imposer un vote. |
| Diversité cognitive et complémentarité | Réductions par paires, divergence KL, distances, max et ratios | Réutiliser algèbre et statistiques, garder orientation de KL et garde k>=2; coût quadratique des paires, estimation si justifiée. |
| Alignement et contraintes dynamiques | Expression de coût, prédicats contextualisés, gradient/variation temporelle si définis | Un mécanisme PINN/IML ou contrainte classique peut servir, mais ne représente pas automatiquement les Valeurs TL. |
| Responsabilité temporelle | Observation d'actions et effets, intégrale sur trajectoire définie | Réutiliser traces et quadrature, distinguer amélioration, dégradation et maintien stable de l'alignement. |
| Équité contextuelle | Minimum de trois ratios de performance, fidélité et alignement | Partager la primitive de réduction avec ROBUSTNESS-028 après examen des opérandes. Seuil 0,6 spécifique et non calibré universellement. |

### 2.1 Outils existants et frontière de réutilisation

[Fairlearn MetricFrame](https://fairlearn.org/main/api_reference/generated/fairlearn.metrics.MetricFrame.html), documentation consultée, permet de calculer des métriques globales et par groupes fournis, ainsi que des différences/ratios, avec variables de contrôle selon le protocole. C'est une option de ressource externe pour les examens techniques avec données compatibles, non une définition de l'équité TL. Les métriques de scikit-learn, agrégations tabulaires, statistiques et méthodes d'optimisation classiques restent réutilisables. Ne pas imposer Fairlearn, ni ses hypothèses de données ou d'apprentissage supervisé à toute Mission TL. Pour de simples comptages d'accès à une Pratique, une agrégation de références d'activités suffit; éviter toute dépendance ML pour cela. Respecter les limites de connaissance, de confidentialité et d'admissibilité des données de groupe. Les écarts de reconnaissance ou de transmission requièrent preuves, contextes, conditions et autorité, non une classification de personnes par un modèle.

Exemple du design : comparer erreurs et effectifs par quartier pour une régression de parcelles. L'écart peut provenir de différences d'observations, de portée, de distribution, de modèle ou de ressources. Un diagnostic peut conduire à vérifier les données, adapter une Pratique ou modifier le guidage; les effets doivent être réexaminés. Une amélioration de parité ne prouve pas l'équité de transmission. Dans un autre cas, examiner quelles unités ont eu accès aux activités et quelles contributions ont été reconnues; utiliser les relations et preuves existantes, pas le dataset du modèle par défaut.

## 3. Révisions à instruire pour un produit utile

### 3.1 Robustesse procédurale et agrégation des biais

001 donne R_proc=1-D_max C_trans V_just. Avec D_max=0,5 et facteurs passant ensemble de 1 à 0, le résultat passe de 0,5 à 1. Si des valeurs faibles de transparence/justice sont défavorables, l'indice augmente paradoxalement quand ces qualités diminuent. Il peut sortir de [0,1] pour des facteurs ou écarts non bornés. Une orientation de facteurs différente pourrait être intentionnelle, mais doit être explicitée. Étudier la séparation de l'écart, de la transparence et de la justice en observables distincts et leurs conditions, ou une composition monotone validée selon le comportement recherché. Aucun clamp dans 001. 003 additionne les corrélations sur i!=j: chaque paire est comptée deux fois si corrélations symétriques. Ce peut être un choix de coefficient, pas un motif de correction automatique; examiner l'échelle et le sens des composantes avant agrégation.

### 3.2 Correction de décision

004 calcule y/[1+alpha(z)(E[y|z]-E[y])] multiplié par fidélité et alignement. Le dénominateur peut être nul ou négatif, le résultat sortir du domaine de y, et des unités incompatibles rendent l'addition à 1 incohérente. Pour une décision catégorielle, une multiplication scalaire n'a pas automatiquement de sens. Exemple analytique: alpha=1, écart=-1 donne un dénominateur nul; ne pas ajouter epsilon ni produire une décision. Pour un score continu et un objectif spécifié, examiner les contraintes de domaine, les transformations monotones/solutions contraintes existantes et le résultat mesuré sur populations de référence. Une correction plus simple et défendable peut remplacer la directive après revue; ne pas promettre la suppression de biais à partir de cette seule expression. Le mécanisme ER de proposition/autorisation/action/effet reste applicable.

### 3.3 Optimisation et signe du lagrangien

005 décrit une minimisation de E[L]+lambda D_trad avec trois bornes supérieures de biais et deux bornes inférieures de performance/fidélité. 006 écrit les deux termes de bornes inférieures sous la forme (valeur-minimum), sans signe des multiplicateurs. Sous la convention usuelle g(theta)<=0 avec multiplicateurs non négatifs, ils deviennent minimum-valeur. L'objectif du lagrangien affiché omet aussi explicitement lambda D_trad de la formulation de minimisation (sauf s'il est inclus dans L, ce qui doit être établi). **Proposition :** choisir une convention explicite de contraintes, conserver l'objectif effectif, puis appeler un solveur existant (p. ex. [scipy.optimize.minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html) pour les problèmes compatibles) avec les fonctions de contraintes. Vérifier indépendamment faisabilité et qualité de la solution. Pas de correction silencieuse de 006, pas de garantie de convergence globale. Cela peut être nettement plus simple que programmer un moteur dual dédié à TL.

### 3.4 Pluralité des Maîtres et alignement

007 donne un facteur proportionnel et non un poids normalisé. Si les facteurs sont non négatifs et la somme positive, une normalisation pour combiner des probabilités est une option de design à justifier; tous facteurs nuls ne justifient pas des poids uniformes. 008 ajoute un terme d'entropie. Si l'entropie calculée ne dépend pas du candidat y (ex. entropie d'une distribution fixe), elle est constante dans l'argmax; si elle dépend de y, son signe peut favoriser ou pénaliser une propriété particulière. Définir sur quoi porte l'entropie et examiner les effets de l'objectif. Aucun consensus ni choix de Maître inféré d'un score statistique. 009 utilise KL orientée sur paires i<j, donc changer l'ordre des Maîtres peut changer la valeur. Si la diversité doit être indépendante de l'ordre, étudier une divergence symétrique ou une autre mesure appropriée; ne pas changer 009 sans révision. Cas de support incompatible et k<2 à traiter.

011–014 : les coûts de violation, contraintes et robustesse éthique doivent être définis. Ajouter une quantité de robustesse à minimiser peut favoriser une baisse de robustesse si son coefficient est positif et si sa valeur augmente avec la propriété souhaitée. Examiner le sens et les signes, plutôt que chercher un optimiseur qui masquerait le problème. 013 contient un produit scalaire de gradients potentiellement négatif; 014 intègre une norme de variation, donc une situation durablement alignée et constante peut donner zéro. Distinguer le niveau, les variations, les actions responsables et leurs effets; instruire une mesure adaptée à l'usage réel au lieu d'en faire une note générale de responsabilité. Une dérivée sur une trajectoire scientifique doit être justifiée; sur observations discrètes, une approximation documentée peut suffire à un examen local. Le biais résiduel de 015 n'est pas légitime du seul fait de subsister après optimisation.

## 4. Couverture des 18 contrats

Préfixe TLC-FC-21-FAIRNESS-. S=structural_only, C=conditionally_executable, E=executable.

| IDs | Statut | Travail |
|---|---|---|
| 001 | C | R_proc brut, maximum et espérances, aucun bornage |
| 002 | S | Espace des cinq composantes de biais |
| 003–004 | C | Biais agrégé, correction réciproque et garde CorrectionDenominatorZero |
| 005 | S | Objectif et contraintes d'optimisation |
| 006–007 | C | Lagrangien brut, facteur proportionnel Maître |
| 008 | S | Objectif argmax de pluralité, ambiguïtés d'entropie |
| 009–010 | C | Diversité cognitive, complémentarité, gardes population/somme |
| 011–014 | C | Coût d'alignement, contrainte dynamique <=0, efficacité avec m>0, responsabilité et horizon non nul |
| 015 | S | Borne de décroissance et biais résiduel non opérationnalisé |
| 016 | C | Minimum de ratios contextuels, gardes |
| 017 | E | Prédicat strict E_ctx > 0,6 |
| 018 | S | Limites et frontière de dépendance 20 -> 21 |

5 S/12 C/1 E. Les contrats 002,005,008,015,018 sont principalement descriptions ou gardes; examiner leur utilité en tant qu'opérations publiques. Les problèmes d'optimisation peuvent être étudiés concrètement malgré l'interdiction actuelle de sélectionner un solveur dans ces packages. Les évaluations de 001,003,009,016 utilisent agrégats, corrélations, distances, KL et minima communs; ne pas multiplier les interfaces opaques quand ces primitives peuvent être composées directement. Les valeurs sémantiques non définies exigent en revanche une caractérisation et des preuves. Préserver les restrictions jusqu'à évolution explicite. La dépendance scientifique de 20 vers 21 pour R_proc n'impose pas une dépendance de compilation réciproque ni un appel runtime caché.

## 5. Appartenance candidate et tests

| Composant | Travail |
|---|---|
| 01 Core/API C++ | Conditions, propriétés et compositions scientifiques d'équité, interprétation et contraintes; réutiliser ER, objets et primitives communes. |
| 02 Runtime | Exécution d'évaluateurs et interventions autorisées, orchestration de solveurs/ressources externes et réévaluation, provenance et effets. |
| 03 Python | Définition des examens, composition de mécanismes communs et intégration d'outils d'équité externes, consultation de contributions. Pas de classe C++ homonyme obligatoire pour chaque façade. |
| 04 Data | Populations, masques, contextes, références, mesures, distributions et fonctions, alignement des données et observation partielle. |
| 05 Conformance | Oracles des 18 contrats, garde de singularité, signes et propriétés, tests des révisions candidates et attribution, comparateurs expérimentaux. |
| 06 Performance | Agrégations par groupes, paires de Maîtres, réduction de copies, calculs/solveurs ciblés; mesurer avant spécialiser. |
| 07 Build | Chaîne existante; Fairlearn et autres outils ML externes/optionnels selon besoins, aucune dépendance de groupe imposée. |
| 08 DX | Exemples d'accès, reconnaissance, écarts techniques, pluralité, limites de mesures et interventions. |

Cas futurs : groupe absent/peu observé, populations incompatibles, score hors [0,1], dénominateur nul/négatif, décision catégorielle, contraintes infaisables, poids nuls, inversion de l'ordre des Maîtres, k=1, m=0, horizon nul, valeur exactement 0,6, avis divergents, correction sans autorisation, écart légitime/non établi, intervention technique sans transformation. Aucun test exécuté. Dépendances candidates : ER, relations, entités, objets, propriétés, opérations de comparaison et statistiques, activités, temps, contexte, mémoire, fidélité et robustesse. Distinguer les dépendances scientifiques des dépendances logicielles et mutualiser les primitives sans fusionner les domaines.

## Complément — instruments d'équité déjà disponibles

Pour une tâche de prédiction et des groupes définis, [Fairlearn](https://fairlearn.org/main/user_guide/assessment/index.html) offre un mécanisme complet de mesure désagrégée et des outils de mitigation spécialisés. Réemployer ces outils via l'hôte si les métriques et populations correspondent à la question ; éviter un second moteur de fairness ML. Les sorties sont des observations contextualisées, pas des évaluations automatiques de justice de transmission, de légitimité ou de pluralité des Maîtres. Une mitigation est une Pratique ou intervention à examiner, pas un droit de modifier automatiquement les Valeurs ou décisions. Tests : groupes absents, effectifs et portée, métrique incompatible, résultat technique sans qualification TL, modification du modèle suivie d'un nouvel examen. Aucun changement des contrats, des seuils et des RV associés.
