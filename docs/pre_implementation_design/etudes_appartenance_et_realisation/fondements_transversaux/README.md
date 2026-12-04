# Fondements transversaux — groupe 10

**Première passe critique — 4 décembre 2026.** [Méthode](../README.md), [design interactions/composition](../../conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md). Quatre fiches : [Huit dimensions](HUIT_DIMENSIONS.md), [Invariants](INVARIANTS.md), [Dynamiques](DYNAMIQUES.md), [Théorèmes](THEOREMES.md).

| Domaine | S | C | E | Total |
|---|---:|---:|---:|---:|
| 03 Huit dimensions | 11 | 0 | 0 | 11 |
| 04 Invariants | 10 | 0 | 0 | 10 |
| 05 Dynamiques | 7 | 0 | 0 | 7 |
| 06 Théorèmes | 9 | 0 | 0 | 9 |
| Total | 37 | 0 | 0 | 37 |

Les quatre fichiers mathématiques, les objectifs et interdictions des 37 contrats, le design interactions/composition et l'index de conception ont été consultés. Statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json), snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`. Produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Les acceptances, manifests individuels et manuscrits ne sont pas intégralement relus. Aucun test exécuté.

## 1. Une distinction architecturale importante

| Catégorie | Destination candidate |
|---|---|
| Déclaration, symbole, relation documentaire, état de preuve, fragment rejeté | Catalogue, traçabilité, documentation et outillage de conformité. |
| Structure réellement utilisée pour constituer et faire fonctionner TL | Représentation commune des instances, objets, relations, propriétés, états et activités. |
| Calcul mathématique général | Réutiliser fonctions et bibliothèques éprouvées, avec interop explicite; pas un nouveau kernel par équation. |
| Propriété scientifique propre à TL | Composition des opérations et conditions, preuves et résultats applicables; tests et règles d'effet distincts. |
| Simulation ou étude expérimentale | Modèle, hypothèses, moyens numériques et protocole explicites; pas exécution réelle par défaut. |

Les 37 contrats portent sur des déclarations, enregistrements et gardes de structure. Ils n'établissent ni les neuf calculs d'invariants ni les dynamiques des trois entités ni un moteur de preuves. Cela ne doit pas empêcher de concevoir leur réalisation. **Il faut instruire l'utilité de ces contrats, leur éventuelle migration vers la documentation/outillage, leur regroupement ou leur remplacement par des opérations qui servent réellement le fonctionnement.** Les règles de conformité actuelles restent applicables jusqu'à leur révision explicite; conserver la correspondance des IDs et l'historique. Ne pas modifier les manuscrits.

## 2. Existant vérifié et conséquences

Lecture ciblée de [shared/contracts.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/shared/contracts.hpp) et [runtime/registry.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/registry.hpp) :

- ScientificReference, ReferenceCollection, UnresolvedItem et OpaqueValue permettent déjà des représentations documentaires avec validation et wire canonique. Ce sont des mécanismes de handoff, pas des identités d'acteurs, des opérateurs mathématiques ni un état vivant. Réutiliser quand utile, simplifier ou remplacer après comparaison.
- FeatureRegistry::Builder::add refuse un handler exécutable pour une feature non runnable; dispatch renvoie STRUCTURAL_ONLY pour une feature structurelle. On ne peut pas annoncer l'exécution de ces 37 features au moyen d'un handler scientifique dans l'architecture actuelle.
- Le registre demande une provenance et des statuts explicites et vérifie dépendances; il ne constitue pas un moteur d'évolution ou un vérificateur de théorèmes. Une consultation générique du catalogue peut être plus adaptée que des API de construction spécifiques à chaque énoncé.
- Les contrats structurels emploient souvent construct/build/validate pour une représentation documentaire; il faut clarifier leur destination technique par rapport à dispatch. Ne pas ajouter un second runtime pour contourner ce refus. Une solution générée ou documentaire peut satisfaire le besoin de consultation; la conformité au détail du contrat doit être vérifiée séparément.
- Aucun changement de code ici, aucune décision de supprimer les huit contrats partagés, le registre ou leurs statuts. Leur coût et utilité seront évalués dans la seconde passe.

## 3. Mutualisations et pistes de réalisation

| Besoin | Réemploi et simplification |
|---|---|
| Huit fonctions et objets | Domaines 07–14 et cycle, références canoniques; pas de copie de l'anatomie. |
| Propriétés et conservation | Principe, Valeur, ER, Fidélité; prédicats et conditions, examens contextualisés. |
| Expressions, espaces et opérations | Représentation symbolique ou numérique, fonctions, graphes; choisir par opération et non par nom scientifique. |
| Invariants et métriques | Normes, information mutuelle, spectres, quadrature, comparaisons, gardes; distinguer preuve et estimation. |
| Dynamiques | Activités et événements, opérateurs, modèles finis et solveurs; pas de simulateur global obligatoire. |
| Feedback | Filtre multi-exponentiel à état fini dans un modèle stationnaire défini; partage avec Mémoire et Imprégnation. |
| Théorèmes | Hypothèses et résultats de référence, tests de propriétés et protocoles, pas de preuve fictive. |
| Traçabilité | Références et index générés, conserver source et distinction même si calcul partagé. |

Les fiches développent des cas analytiques : argmin du juste milieu non unique, compensation des deux facteurs identitaires, convention de Laplacien pour diffusion, bruit persistant et domaine de vitesse d'onde. Ces constats concernent les formulations résumées et leur applicabilité logicielle; pas de réexamen intégral des preuves théoriques. Les réalisations finies ou discrètes sont candidates lorsque leur utilité et correspondance aux propriétés recherchées peuvent être défendues, pas des substitutions silencieuses. Pas de dépendance externe sélectionnée dans cette passe.

## 4. Appartenance aux huit composants

| Composant | Contribution candidate |
|---|---|
| 01 Core C++20 & API C++ | Mécanismes scientifiques communs et compositions utiles, conditions de conservation et évolution; pas une classe par déclaration. |
| 02 Runtime & Providers | Activités et invocation de modèles/opérations autorisés, effets et continuité, pas d'exécution structurelle fictive. |
| 03 Python API & Bindings | Composition des fonctions, outils de simulation et analyses externes, façades et consultation. |
| 04 Data & Interoperability | Représentations, espaces, graphes, histoires, références et compatibilité. |
| 05 Scientific Conformance | Destination importante des hypothèses, oracles, validation structurelle, tests de propriétés, distinctions preuve/test/expérience. |
| 06 Performance & Optimization | Calcul creux, états implicites et filtres récurrents, mesurer coûts utiles plutôt que dupliquer calculs. |
| 07 Build, CI & Distribution | Catalogue généré, validation/traçabilité et qualification des dépendances réellement nécessaires. |
| 08 Developer Experience & Documentation | Consultation des énoncés, hypothèses et limites, exemples des opérations réellement disponibles. |

Aucune décision définitive de répartition par classe, langage, dépendance ou package; la science normative reste unique conformément au contrat produit actuel. Pas de second moteur de preuve, simulation ou représentation globale.

## 5. Progression

662/694 packages examinés dans la première passe (625+37). Restent les 32 packages du domaine 33 Low Data. Ces nombres mesurent la couverture du snapshot, pas la réalisation du produit ni un objectif de conservation du nombre de features. Les études transversales de conception sans domaine dédié restent ensuite à couvrir (Artefacts, Cadre pratique, Rites, maturation, parcours, composition/simulation, etc.). Aucun code, maths, handoff, issue ou milestone modifié.
