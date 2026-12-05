# Noyau minimal, générativité et formes mémorables — appartenance et réalisation

**Groupe 11, première passe critique — 4 décembre 2026.** [Design LD-01–20](../../conception/FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md), [apprentissage informé](../../conception/APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md), [réemploi des recherches](../../conception/REEMPLOI_TRAVAUX_APPRENTISSAGE_EFFICACE_FAIBLES_RESSOURCES.md), branche au commit `2bbc8c36770802e8ab29e51c6da861909dc0eec5`. [Mathématiques du domaine 33](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/33-low-data-architecture/architectural-principles-for-low-data-environments.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/low-data-architecture/catalog.json), [index produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Objectifs, obligations et interdictions des 32 contrats consultés; opérations de 007/012/017/024/029/030 examinées plus précisément. Manuscrits et articles originaux non relus directement; les études de design sont la base de cette passe. Aucun test exécuté; propositions computationnelles non normatives.

## 1. Fonctionnement recherché

La Tradition peut comporter un noyau invariant qualifié et un noyau principiel minimal permettant de régénérer son contenu. Ni l'un ni l'autre ne doit être exigé à la fondation du système. Ne pas confondre ensemble d'objets/Principes, espace de représentations, dimension mathématique, cardinalité, taille en octets, nombre de paramètres et coût de calcul. La compacité scientifique ne découle pas de la compression d'un fichier. Le noyau invariant est raccordé aux études [Invariants](../fondements_transversaux/INVARIANTS.md) et [Fidélité](../tradition/FIDELITE.md); le lien contractuel 33→04 reste non résolu. Réutiliser instances, propriétés, fonctions et relations de provenance, sans nouvelle définition concurrente du noyau.

| Besoin | Réalisation candidate |
|---|---|
| Noyaux référencés | Collections de contenus et propriétés identifiés, référence de portée et révision; représentations mathématiques associées selon besoin. |
| Générateurs | Fonctions ou opérateurs fournis/définis, signatures, conditions et compositions, provenance de reconstruction. |
| Sélection de noyau | Si domaine fini et critères définis, recherche sur candidats, contraintes et comparaison de coût; pas d'optimiseur de minimalité sans J_sel. |
| Compression | Transformation de représentation, projection ou encodage selon domaine; mesure de reconstruction, test des propriétés et coût. |
| Formes mémorables | Représentations et supports de transmission (aphorisme, symbole, rite, chant) lorsqu'ils existent; pas quatre champs exigés pour tout contenu. |
| Rappel | Fonction d'accès/reconstruction, temps technique et protocole scientifique distincts; références vers la mémoire et les pratiques. |
| Robustesse | Épreuves de perturbation et vérification de propriétés, réemploi ER et Robustesse. |

## 2. Cas finis effectivement calculables

**Générativité discrète.** Pour un ensemble fini S d'éléments représentés, et des règles de production déterministes, explicitement données, de la forme « si les prémisses sont disponibles, ajouter la conclusion », un parcours de fermeture avec ensemble des éléments déjà obtenus peut établir exactement si la totalité d'un ensemble cible est générée dans ce modèle. Un index prémisse→règles et compteur des prémisses manquantes permet un parcours proportionnel au nombre d'éléments et d'occurrences de prémisses, sous hypothèses de règles finies, monotones et ajout unique. Préserver les témoins de dérivation et règles utilisées. Exemple purement algorithmique : A entraîne B, B et C entraînent D; {A,C} engendre B,D, alors que {A} ne donne pas C,D. Cette fermeture ne construit pas le noyau invariant TL ni ne démontre l'existentiel de 003 pour des opérateurs généraux. Si des opérateurs produisent de nouveaux états arbitraires, la fermeture peut être infinie, et la recherche bornée n'établit pas l'impossibilité. Un noyau minimal par inclusion n'est pas nécessairement minimum en cardinalité ou coût. N'entreprendre une optimisation que pour une fonction objectif et des contraintes définies; dans le cas fini, énumération exhaustive des sous-ensembles possible mais exponentielle. Réutiliser graphes, ensembles et outils de contraintes lorsque justifiés.

**Générativité numérique.** Dans le cas illustratif d'un modèle affine, le design donne la connaissance R(5+3A), où A est la superficie et R un indicateur route. Sans cette information, quatre coefficients (a,b,c,d) sont estimés dans a+bA+cR+dAR; si la relation est valide et fournie, il reste deux coefficients (a,b). Il s'agit de réduction de l'espace d'hypothèses, pas d'une garantie de diviser les données nécessaires par deux. Une règle connue fausse peut dégrader les prédictions. Comparer un modèle classique informé avec exactement cette relation au système TL. L'opérateur, sa portée et les propriétés réellement conservées sont plus importants que sa forme de stockage.

**Compression et reconstruction.** Une application non injective n'a pas d'inverse ordinaire sur tout son domaine. Pour un encodeur E et décodeur R explicitement définis, mesurer l'écart de R(E(x)) sur un ensemble de référence, puis examiner les propriétés de fidélité requises. Cela peut servir le besoin de 010/012 avec une directive révisée, sans prétendre construire E^-1. Pour un modèle vectoriel fini, projection orthogonale P sur un sous-espace donne P²=P; le résidu x-Px est orthogonal au sous-espace. Les méthodes de factorisation, bases creuses, compression technique, distillation et quantification sont des ressources candidates, pas des identités scientifiques. Ne pas imposer PCA ni un autoencodeur. Une représentation symbolique courte peut être calculée directement par le moyen classique sans stocker tous ses résultats.

Le triplet Q_comp distingue dimension relative, erreur et générativité; eta_gen n'est pas construit. Les deux premiers termes peuvent être négatifs si dimension de F dépasse dimension de référence ou erreur moyenne dépasse 1. Les unités de l'erreur doivent être compatibles avec 1. Mieux vaut conserver séparément les observables de dimension, cardinalité, bytes, erreur et couverture de génération avant de choisir une composition justifiée; pas de clamp ni d'identification dimension/cardinalité. La densité d'aphorisme demande ensemble de contenus évoqués et unité de longueur explicites; ne pas confondre nombre de tokens et quantité de sens. Une recherche de contenu peut exploiter des index existants, mais un résultat de recherche n'établit pas la compréhension.

## 3. Contrats TLC-FC-33-LOW-DATA-ARCHITECTURE-001–013

| ID | Statut | Obligation actuelle et piste |
|---|---|---|
| 001–003 | S | Descripteur, structure mixte, générativité existentielle; conserver référence, étudier opérations finies utiles. |
| 004–007 | C | Compacité, rappel, perturbations et perte moyenne; fonctions/collections/réductions communes, opérandes définis. |
| 008 | S | Minimalité J_sel, non-vide, isométrie non construite; pas d'optimisation fictive. |
| 009–010 | S | Produit des quatre formes, inverse non construit; représentations ouvertes, étudier encodeur/décodeur explicites. |
| 011–013 | C | Eta_size, eta_loss, densité sémantique; comparabilité et gardes, pas de bornage inventé. |

6 S/7 C. Les opérations détaillées 007/012 prennent un OpaqueValue et retournent un DescriptorEnvelope, avec conditions externes explicites; elles ne spécifient pas à elles seules un calcul numérique complet ni une API de reconstruction. Ne pas transformer 013 en détecteur universel d'évocation. Proposer de mutualiser les agrégats, vérifications et fonctions; déplacer les déclarations sans usage opérationnel vers outillage/documentation après révision. Aucun contrat modifié.

## 4. Appartenance candidate

| Composant | Contribution |
|---|---|
| Core/API C++ | Conditions de qualification, compositions génératives et propriétés de fidélité propres à TL, références communes. |
| Runtime & Providers | Invocation des opérateurs et examens, activités de reconstruction, effets et provenance. |
| Python API & Bindings | Composition et fourniture des encodeurs, décodeurs, fonctions et ressources classiques. |
| Data & Interoperability | Références, structures finies/implicites, représentations symboliques ou numériques et compatibilité. |
| Scientific Conformance | Oracles de fermeture et projection, reconstruction, préservation, minimalité distincte, traçabilité. |
| Performance | Index de règles, calcul à la demande, éviter expansion matérielle, mesurer coût total de génération. |
| Build | Réutiliser chaîne; aucune dépendance de compression/solveur imposée. |
| DX | Exemples de noyau absent, proposé, reconstruction partielle et réutilisation. |

Tests futurs : ensemble vide, règle cyclique, prémisse absente, fermeture finie, générateur sans terminaison prouvée, deux noyaux incomparables, encodeur non injectif, projection/rappel non disponibles, erreur hors plage, fidélité locale sans reconnaissance. Aucune expérience exécutée. Dépendances candidates : objets, propriétés, Tradition, Fidélité, ER, mémoire, fonctions/relations, Contexte, Artefacts et continuité.
