# Évaluation — appartenance et réalisation

**Première passe critique, groupe 05 — 4 décembre 2026.** [Design ER](../../conception/evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `1abcf1f8ea8898d3919198097f7ed9875b4d5523`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/18-evaluation/evaluation.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/evaluation/catalog.json), 20 contrats contract.json lus (objectifs, obligations et interdictions), statuts contrôlés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Produit main vérifié au commit `ee41bfcb73621f297c805ae0249d5fd5dc535204`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`. Manuscrits non relus intégralement dans cette passe. [Méthode](../README.md) et études [entités](../entities/README.md), [objets](../objects/README.md), [relations](../relations/README.md), [structures](../structures/README.md). Les solutions ci-dessous sont des propositions computationnelles et de révision de directives, non des contrats nouveaux ou des tests réalisés.

## 1. Travail à obtenir

ER permet d'examiner la progression et le fonctionnement individuel/collectif, d'exploiter les observations et de fournir les informations nécessaires aux décisions. Les sujets de design comprennent Disciple, Maître, objet, relation, Cohorte, Communauté, Cascade et système. Le domaine 18 formalise surtout l'évaluation du Disciple et certaines métriques systémiques : ne pas étendre arbitrairement toutes ses formules à tous les sujets.

Distinguer trois responsabilités : évaluation classique du travail IA, évaluation scientifique TL et évaluation expérimentale de l'apport de TL à la Mission. Les observations classiques sont réutilisables, mais n'attestent pas automatiquement une transformation ou une maîtrise. Un même résultat doit pouvoir être référencé depuis plusieurs examens sans copie ni changement d'autorité.

Le système ER à 12 composantes est une organisation scientifique. Les quatre espaces métriques technique, contextuel, éthique et réflexif, les quatre sources mentor/pairs/soi/Communauté et les quatre zones ER ne sont pas des champs numériques obligatoires de tout sujet ni quatre modules séparés. Les zones ne sont ni les trois caractérisations de développement ni les sept phases de formation.

## 2. Représentation et fonctionnement

Proposition à comparer lors de la seconde passe : réutiliser la gestion des instances, références, propriétés et activités. Une demande d'évaluation identifie le sujet, la propriété ou le mécanisme d'évaluation, la portée et le contexte, les observations et ressources pertinentes, ainsi que la source scientifique lorsqu'elle existe. Le résultat porte référence à ces entrées et à leur version, valeur ou constat, domaine d'interprétation et limites. Une valeur scalaire, booléenne, vectorielle ou un constat structuré peut suffire suivant l'opération; aucune échelle universelle.

Les mécanismes d'évaluation peuvent être fournis sous forme de fonctions ou opérateurs avec signatures et conditions, et composés avec les primitives du produit. Un évaluateur classique fourni par l'application peut rester externe. tllib doit assurer les relations, conditions, interprétations et compositions propres à TL, sans externaliser l'intégralité de son évaluation scientifique sous la forme d'une valeur opaque imposée au développeur. Une mesure ne devient pas une décision et une appréciation individuelle ne devient pas l'avis de la Communauté.

| Besoin | Réalisation candidate |
|---|---|
| Observation/mesure classique | Référence au résultat d'un protocole et à sa population observée; réutiliser sklearn.metrics, fonctions PyTorch/JAX/TensorFlow ou métriques de l'application. Pas de recalcul si le résultat existe et sa portée convient. |
| Évaluateur | Fonction/predicat ou composition de primitives; référence, arguments et domaine, erreurs et résultat. Éviter une classe native spécialisée par métrique. |
| Sources multiples | Collections de contributions référencées, sélection et filtre par critères définis, attribution à une source/instance, résultats partiels. |
| Mesures scientifiques | Réutiliser normes, produits, exponentielles, réductions, projections, intégrales et comparaisons; composer les formules utiles à TL. |
| Décision et diagnostic | Conserver le lien entre résultats, critères, jugement et autorité applicable; pas de déduction automatique à partir d'une note. |
| Temps, historique et preuves | Associer observations et évaluations à leur révision, période et contexte; permettre réévaluation sans écraser l'état courant. Historique technique ≠ mémoire scientifique. |

## 3. Déclinaisons des mathématiques

| Famille | Calculs et représentations à privilégier | Conditions ou questions à résoudre |
|---|---|---|
| Validité ER | Prédicats, comparaisons strictes, conjonctions, références de Valeurs et preuves de fiabilité | Pas de seuil de confiance ou de bienveillance universel; définir les propriétés dans le contexte considéré. |
| Technique m_t1–3 | Norme d'un produit Hadamard, dérivées et quadrature d'un signal, cosinus et facteur gaussien contextuel | Un tableau fini de compétences est possible si ses composantes et son échelle sont définies; pas de projection automatique d'objets hétérogènes. Dénominateurs non nuls et horizon valide. |
| Contextuel m_c1–3 | Espérance pondérée sur contextes, cosinus, somme et ratio, tanh | Réutiliser agrégats statistiques et algèbre. Une moyenne empirique est une estimation de l'espérance uniquement sous protocole/pondération justifiés; le choix de C_optimal ne se déduit pas des données seules. |
| Éthique m_e1–3 | Projection, norme pondérée, gradient, comparaison et intégration temporelle | Si actions et Valeurs ne partagent pas un espace, la projection doit être définie; préférer propriétés contextualisées dans un modèle concret si elles répondent au besoin. Ne pas assimiler une erreur ML à une mesure éthique. |
| Réflexif M_r | Fonctions ou propriétés de réflexivité définies pour des activités et observations pertinentes | La source n'en construit pas la famille. Étudier un mécanisme extensible de définition et de validation de telles propriétés, sans créer une métrique universelle. L'examen réflexif partiel peut être utile sans indice intégré. |
| Indice intégré | Réductions par famille, normalisations, interactions et pondérations | Gardes k_i>0, références min/max distinctes, échelles compatibles; pas de division ou poids par défaut. La normalisation ne garantit pas un score dans [0,1]. |
| Zones et transitions | Trois expressions de seuils, classification par intervalles, sigmoïde sur arguments définis | Seuils ordonnés et frontières explicites, pas de promotion. La notation sigma doit être liée à la fonction effectivement applicable. Une probabilité locale ne définit pas un processus de Markov. |
| Mentor, pairs, soi | Fonctions affines, filtre des pairs, moyenne et biais composés; données de caractéristiques fournies ou calculées par opérateurs définis | Une moyenne sur ensemble vide est indisponible. Ne pas substituer les prédictions d'un Maître à E_truth sans preuve. Réutiliser relations et observations, pas nouveau système d'identités. |
| Source Communauté | Référence à une appréciation ou décision pertinente de l'instance habilitée, avec méthode de mesure si nécessaire | Ne pas créer une note à partir du nombre de membres. Examiner des procédures opérationnelles définies par la communauté et la science, avant d'en faire une source scalaire dans E_total. |
| Agrégation multisource | Somme pondérée, produit de puissances, synergie et contrôle des contraintes | Si les sources sont des appréciations non numériques, conserver les appréciations; l'agrégation numérique demande domaines compatibles, poids, exposants et synergie. Zéro/base négative et puissances réelles: vérifier domaine. |
| Adaptation des poids | RHS et optimiseur fourni pour problème défini; éventuel apprentissage de pondérations à partir de données de référence | Les RHS ne garantissent pas la conservation de la somme des poids. Une projection sur simplexe serait une modification du modèle, à évaluer puis proposer explicitement. Pas de poids estimés sans observations de précision/confiance. |
| Efficacité, santé, équité procédurale, biais | Normes, ratios, somme pondérée, moyenne/variance/corrélation conditionnelles | Les valeurs et mesures doivent conserver leur portée; une variance et un biais additionnés demandent des unités/échelles compatibles. Ne pas confondre équité procédurale (18) et distributive (21). |

### 3.1 Réalisation finie et approximations

Si des états compatibles sont donnés à des instants ordonnés, dérivées par différences divisées et intégration par quadrature constituent des pistes. Les fenêtres, pas et lissage ne sont pas des choix universels TL. Une indicatrice sur accélération peut être très sensible au bruit et à la discrétisation; comparer à des trajectoires analytiques, vérifier convergence et tester les points proches des seuils. Utiliser un gradient analytique ou AD quand la fonction est disponible et différentiable; une dérivée numérique n'est pas un fait scientifique en elle-même. Les espaces de Hilbert n'imposent pas de calcul infinidimensionnel; une représentation finie avec norme et projection définies peut suffire.

L'efficacité de 015 pose une question produit: à temps et distance initiale fixés, elle croît avec la distance résiduelle à l'idéal; à résidu constant, un biais ou une variance plus élevés réduisent l'indice. Si on veut minimiser le résidu, cette réduction liée au biais n'est pas automatiquement souhaitable. Ne pas déclarer la direction d'optimisation. Proposer de séparer les observables (écart à la cible, temps/coût, biais/incertitude) et de définir une composition/scoring seulement selon le comportement recherché et vérifié. Conserver le calcul brut sous le contrat actuel; une directive révisée peut être plus utile qu'une formule difficile à interpréter. Même si l'idéal n'est pas connu (Mission ouverte), des propriétés, comparaisons et mesures techniques locales peuvent fonctionner.

## 4. Contrats et regroupement des travaux

Préfixe TLC-FC-18-EVALUATION-. S=structural_only, C=conditionally_executable, E=executable.

| IDs | Statut | Travail réel |
|---|---|---|
| 001 | C | Admissibilité, confiance/transparence/bienveillance/Valeurs/fiabilité |
| 002–004 | C | Trois métriques techniques, trois contextuelles, trois éthiques, chacune avec opérandes nécessaires |
| 005 | C | Indice intégré exige t,c,e,r et normalisations/interactions |
| 006 | C | RHS des poids de progression |
| 007–008 | C | Seuils/zones et probabilité de transition, pas de transition automatique |
| 009–010 | C | Evaluation mentor et RHS de ses poids avec E_truth et Phi_m fournis |
| 011 | C | Sélection stricte des pairs et moyenne non vide |
| 012 | C | Auto-évaluation affine et biais |
| 013–014 | C | Agrégation quatre sources, poids valides et RHS de pondération |
| 015 | C | Efficacité brute avec réserves |
| 016 | E | Somme pondérée des cinq composantes de santé |
| 017–018 | C | Equité procédurale et statistiques conditionnelles du biais |
| 019–020 | S | Lacunes E_community/M_r et garde des agrégations |

Total 2 S/17 C/1 E. 011 exige une population retenue non vide; 013 toutes les quatre sources et toutes les contraintes de poids; 007 seuils ordonnés et labels exacts. Une absence ne doit pas devenir zéro ni conduire à une renormalisation cachée. Les deux directives structurelles pourraient devenir des gardes explicites de composition plutôt que deux services de descripteurs publics. Examiner la nécessité de chaque provider : demander une norme, moyenne ou gradient déjà disponible peut être inutile si tllib sait la calculer à partir des ressources et fonctions définies; demander une interprétation scientifique non construite reste différent. Le calcul de primitives peut être réutilisé dans de nombreuses features. Ne pas faire 20 moteurs ni imposer l'opaque comme représentation générale.

## 5. Cas concrets et tests candidats

Cas du design P1 immobilier : le modèle affine peut satisfaire a>=0 dans le domaine conditionnel et produire de fortes erreurs. Un autre modèle peut avoir RMSE faible mais violer la propriété. Enregistrer deux constats différents, réutiliser le calcul de RMSE de l'application, évaluer le prédicat pertinent. L'examen de la mobilisation du Principe, des Compétences et de la transformation nécessite les relations et manifestations du Disciple. La situation de vraie rupture (P5) ne se traite pas nécessairement comme l'observation aberrante (P4). Aucun test de ces exemples n'est déclaré réalisé.

Oracle analytique proposé : santé 016 avec cinq termes (1,2,3,4,5) et coefficients tous égaux à 1 donne 15; aucune normalisation/clamp. Deux vecteurs égaux non nuls donnent cosinus 1, un vecteur nul est hors domaine. Tester pairs vides, évaluations contradictoires, seuils non ordonnés, poids incompatibles, absence de M_r ou de source communautaire, min=max, évaluation d'une révision ancienne, métrique non numérique, et Mission sans idéal connu. Tests d'attribution : résultat de travail, manifestation d'une propriété et évaluation TL distincts. Comparer ML/IML/TL avec informations et budgets comparables, sans attribution causale sur une simple différence avant/après.

## 6. Appartenance candidate aux huit composants

| Composant | Travail |
|---|---|
| 01 Core/API C++ | Composition scientifique des évaluations, propriétés et conditions, représentation des résultats et sources, gardes communes; moteur scientifique unique, pas de noyau de statistique réinventé. |
| 02 Runtime | Invocation des évaluateurs et providers, contexte, annulation, portée, disponibilité partielle et résultats; ne pas imposer des appels cachés à Régulation. |
| 03 Python | Définir et composer des évaluations via primitives, associer fonctions de métriques externes et sources, consulter observations et résultats; pas de double moteur. |
| 04 Data | Accès aux observations, références de modèles/états, types et domaines, formes, unités, masques/populations, vues temporelles et provenance. |
| 05 Conformance | Oracles des 20 features, conditions et interdictions; tests de réutilisation et attribution, approximations et cohérence des compositions. |
| 06 Performance | Coût des réductions, filtrage, quadrature, différentiation, évaluations répétées; partager observations et éviter copies. |
| 07 Build | Réutiliser pipeline; bibliothèques numériques/metrics uniquement selon besoins, intégrations optionnelles. |
| 08 DX | Evaluer un sujet ou travail précis, fournir une fonction classique, interpréter résultats partiels, comprendre différences entre métrique, évaluation et décision. |

Candidats externes: [sklearn.metrics](https://scikit-learn.org/stable/modules/model_evaluation.html) pour métriques classiques, NumPy/Eigen pour algèbre, SciPy pour statistiques/optimisation/quadrature selon modèle, AD du framework du développeur. Documentation sklearn consultée; aucune dépendance retenue. Dépendances de conception: acteurs, objets, relations, propriétés, activités, états et preuves, contexte, temps, mémoire, Cohorte et Cascade, Régulation, robustesse/équité et validation. Les autres domaines seront étudiés séparément. Aucun test exécuté.

## Complément — réemploi de protocoles d'évaluation complets

Quand le travail possède déjà un évaluateur, réemployer son protocole (population, métrique, état du modèle, séparation des données, résultats et limites), non seulement la fonction de score. Pour apprentissage en flux, [River progressive_val_score](https://riverml.xyz/latest/api/evaluate/progressive-val-score/) est un candidat de comparaison progressive : prédire avant d'apprendre l'observation et tenir compte du délai de disponibilité des labels. Pour sous-populations, [Fairlearn MetricFrame](https://fairlearn.org/main/user_guide/assessment/index.html) est un candidat d'agrégation d'observations classiques. Ni l'un ni l'autre n'est une évaluation scientifique universelle de TL. Le core conserve la portée, les références et les règles des examens ; il peut calculer lui-même les opérations source définies, sans imposer un évaluateur externe. Tests PD07 : éviter fuite temporelle, mesurer sur la bonne révision, distinguer observation manquante de jugement négatif, résultat technique identique mais conditions scientifiques différentes. Aucun nouvel évaluateur interne ni nouvelle métrique.
