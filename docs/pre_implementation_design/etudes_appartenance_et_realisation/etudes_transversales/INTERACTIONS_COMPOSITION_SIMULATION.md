# Interactions, composition et simulation — appartenance et réalisation

**Groupe 12, première passe critique — 4 décembre 2026.** Sources de conception : [IC-01–19](../../conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Six simulations](../../conception/simulation/README.md), [Bilan SIM-006](../../conception/simulation/06_SIMULATION_INTEGRALE_APPRENTISSAGE_REPRESENTATIONS.md) au commit `e43142e64001e5700c446b736c947675cf59bdf6`. Contrats de référence : snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c` ; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Aucun nouveau domaine ou TLC-FC dénombré ; réemploi des études précédentes. Propositions non normatives, manuscrits non relus directement dans cette passe, aucun test exécuté.

## 1. Sources mathématiques et réalisation

Les textes [intégration suprême](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/integration/synthesis-and-supreme-integration.md) et [vers l'implémentation](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/integration/towards-implementation.md) ont été lus directement. Ils proposent une hiérarchie de métamodèles, un produit fibré sur TLS, des interactions, des indicateurs et un système couplé. Ils ne construisent ni les applications de fibration ni le champ total fermé, et ne constituent pas un 37e domaine. Les cinq dimensions d'observation et huit paramètres de calibration sont déjà étudiés dans groupes 06/11. Le produit doit permettre la composition utile, pas construire par défaut une tour infinie, un vecteur global de TL ou un simulateur complet.

| Besoin | Réalisation candidate |
|---|---|
| Représentations multiples | Références du même sujet, espace/base, version, contexte et portée ; changement de représentation explicite. |
| Produit fibré fini | Si projections a:A→B et c:C→B définies, paires compatibles a(x)=c(y), éventuellement jointure indexée ; pas de géométrie différentiable induite. |
| Métamodèle | Vue enrichie d'un état et dérivées/histoires disponibles, fonctions de passage définies selon usage ; pas de foncteur universel. |
| Composition | Types, domaines, signatures, unités, versions, effets et conditions ; sélectionner/adopter une conversion explicite si réellement définie. |
| Couplage | Modèles et opérateurs de raccord sur espaces compatibles, Jacobien/AD et solveurs lorsque utiles. |
| Simulation | Sous-système explicite, état initial, paramètres et hypothèses, événements ou équations ; ressource externe, résultats séparés des effets réels. |

Un produit fibré d'ensembles avec base de références peut être représenté paresseusement par association sur clés communes. Cela satisfait exactement le produit fibré dans Sets pour les applications définies, pas les fibrations du manuscrit. Ne pas matérialiser toutes les paires si une requête ciblée suffit. Deux tableaux de forme (100,4) produits par PCA et NMF peuvent avoir des espaces non comparables. La transformation de base orthogonale Q sur des coordonnées d'un même espace euclidien préserve la norme et les distances si Q^T Q=I ; vérifier la correspondance effective, pas seulement la forme. Un alignement estimé ne prouve pas identité des schèmes. Les signatures de fonctions et les bases/version des ressources deviennent des besoins d'interop et de composition à qualifier.

## 2. Révisions computationnelles

Meta(X)=(X,grad X,Hess X,M(X),I(X)) et X ont des types différents dans Phi_meta. Dans un modèle produit fini, la projection sur la première composante restitue X exactement ; cela ne mesure pas la cohérence des composantes ajoutées. Examiner séparément propriétés de fidélité de projection et compatibilité des dérivées/histoires, pas soustraire tuple et vecteur. Les facteurs de H_dim peuvent être négatifs (norme de dérivée 3, norme F+epsilon=2 donne -0,5) ; inverse de sensibilité dans F_flex est singulier si dérivée nulle. Ne pas imposer un score d'harmonie global ; vérifier les propriétés nécessaires aux opérations et expliciter les conditions. Le produit peut fonctionner avec des sous-systèmes définis même sans F_total. Les affirmations de théorème restent à examiner dans leur portée scientifique ; pas de preuve numérique fictive.

Exemple analytique de couplage fini pour éprouver un solveur, non loi TL : x'=-a x+k y, y'=-b y, a,b>0. Matrice triangulaire avec valeurs propres -a,-b ; stabilité exponentielle de ce système linéaire homogène. Une simulation avec solveur existant peut être comparée à solution analytique (cas a=b : y=y0 exp(-at), x=(x0+k y0 t)exp(-at)). Elle ne valide pas le champ TL global. Des événements discrets de départ ou arrivée peuvent être modélisés dans un scénario distinct ; ne pas modifier les relations réelles. Pour un modèle de crise, garder référence de départ, perturbation, paramètres, méthode, aléa et résultats. Le modèle de simulation n'est pas l'environnement réel, ni la simulation mentale une expérience. Réutiliser SciPy/solveurs/AD candidats des études précédentes ; aucune intégration nouvelle. Les compatibilités des opérations et des effets doivent être définies au-delà du dispatch d'une feature.

## 3. Exploiter les six simulations déjà menées

| Simulation | Événements | Constats | Épreuve particulière |
|---|---:|---:|---|
| SIM-001 régression | 30 | 13 | Fondation et qualification, transmission et continuité |
| SIM-002 classification | 40 | 12 | Marqueur trompeur et attribution |
| SIM-003 clustering | 40 | 14 | Cluster ≠ Cohorte, interfaces variées |
| SIM-004 génération | 40 | 16 | Base/tokenizer/adaptateur LoRA hypothétique, reprise |
| SIM-005 décision | 40 | 18 | Action externe ≠ décision TL, simulation ≠ réel |
| SIM-006 représentations | 40 | 20 | Bases, versions, schèmes et comparabilité |
| Total documentaire | 230 | 93 | Identifiants de constats, pas 93 défauts indépendants |

Bilan relu dans SIM-006 §12 et index, pas réexamen intégral de chacun des six scénarios. Les constats prioritaires sont déjà connus : qualification initiale, contenu→fonction/Pratique→résultat→examen/effet, états et ressources compatibles, provenance et reprise, initiatives et continuité. Transformer ces constats en tests d'intégration, pas 230 features. Trois perspectives développeur/tllib/système et quatre niveaux de justification à préserver. Réutiliser benchmarks classiques et comparateur informé (groupe 11) ; les archives d'origine n'ont pas été réexécutées. Les scénarios ne prouvent pas une opération TL déjà disponible. Tests IC-T : type incompatible, espace même dimension/base différente, composition avec effet, perturbation isolée, comparaison de solveur, état partiel, absence de paramètre, non-mutation de S0 et reproductibilité. 
## Appartenance candidate

| Composant | Contribution |
|---|---|
| 01 Core/API C++ | Compatibilité et compositions scientifiques, propriétés et règles de raccord, pas de F_total inventé. |
| 02 Runtime & Providers | Activités et invocation des modèles, effets, isolation et coordination locale. |
| 03 Python API & Bindings | Composition de fonctions/solveurs, scénarios et analyses, pas de deuxième science normative. |
| 04 Data & Interoperability | Espaces, bases, unités, références, signatures et interop, vues de scénarios. |
| 05 Scientific Conformance | Oracles analytiques, compatibilité, isolation, hypothèses et distinction simulation/expérience. |
| 06 Performance & Optimization | Calcul implicite, jointures ciblées, coût des solveurs, copies et échanges. |
| 07 Build, CI & Distribution | Qualification des outils/versions, reproduction des scénarios, chaîne commune. |
| 08 DX & Documentation | Exemples de composition et simulation partielle, limites et hypothèses. |

Aucune décision définitive de classe, langage, dépendance ou répartition. Réutiliser les fondations et mécanismes des groupes précédents ; revoir les directives si elles ne permettent pas le fonctionnement utile.

## Complément — réemploi d'environnements et de mécanismes multi-acteurs

Pour une simulation ou un travail décisionnel réellement multi-agent, [PettingZoo AEC/Parallel](https://pettingzoo.farama.org/api/aec/) et [RLlib MultiAgentEnv](https://docs.ray.io/en/latest/rllib/multi-agent-envs.html) sont des ressources candidates : ils gèrent les échanges d'observations/actions et permettent des populations ou calendriers d'activité définis par l'environnement. Réutiliser leur simulation, collecte, politiques et exécution si le travail est de cette nature. Ne pas assimiler agent, policy, épisode, reward ou cycle à Disciple, génération, évaluation ou phase scientifique. Ne pas introduire une dépendance RL pour les cinq autres familles ni un ordonnanceur TL concurrent. Les associations, admissions, filiation, autorité, conditions et conséquences scientifiques restent gérées dans le core.

Pour des activités multiples sur moyens non RL, commencer par composition locale et executor existant. Un environnement externe garde sa propre horloge et ses règles ; les observations/effets sont attribués et vérifiés dans la situation TL. Tests PD03/04/08/09 : arrivées/départs non synchronisés, plusieurs acteurs partageant une même ressource, simulation isolée ne modifiant pas système vivant, résultat externe sans effet autorisé, absence d'environnement RL. Ce sont des candidats de réemploi documentaires, pas des intégrations testées.
