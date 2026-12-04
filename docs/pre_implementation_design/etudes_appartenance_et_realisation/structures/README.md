# Structures collectives — groupe 04

**Première passe, 4 décembre 2026.** [Méthode](../README.md). [Design structures](../../conception/structures/README.md). Trois fiches : [Cohorte](COHORTE.md), [Génération](GENERATION.md), [Cascade](CASCADE.md). Snapshot produit et scientifique inchangés depuis les groupes précédents.

| Domaine | S | C | E | Total |
|---|---:|---:|---:|---:|
| 16 Cohorte | 5 | 9 | 3 | 17 |
| 29 Propagation générationnelle | 14 | 9 | 5 | 28 |
| 17 Cascade | 52 | 12 | 0 | 64 |
| Total | 71 | 30 | 8 | 109 |

Statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json), objectifs des 109 contrats lus et regroupés. Lecture ciblée plus détaillée de COHORT-003/007/011, CASCADE-027, GENERATIONAL-PROPAGATION-006/009/020. Pas de revue exhaustive des acceptances ni des manifestes individuels, pas de tests exécutés. Le domaine 29 traite la propagation et non une opération complète de reconnaissance des générations. Les autres domaines associés (invariants, temporalité, ER, transmission secondaire, Tradition) seront examinés dans leurs groupes sans double comptage.

## 1. Mécanismes communs à conserver pour la seconde passe

| Besoin | Réemploi et apport propre |
|---|---|
| Gestion d'identités et participations | Entités/relations; Cohortes et Générations ont des identités distinctes, appartenance multiple possible |
| Collections, graphes et vues multicouches | Réutiliser gestion relationnelle; graphes de pairs, de lignée, de transmetteurs, doctrinal ont des sémantiques distinctes |
| Vecteurs, matrices, espaces et fonctions | Réutiliser les primitives numériques; profils 12, six coefficients, graphes creux, agrégats |
| Ordres, propriétés et prédicats | Réutiliser Principes, Valeurs et mécanismes de conditions; T3, mutation, enveloppes, émergence et correction |
| Activités et opérations scientifiques | Collaboration, transmission, ramification, fusion, préservation et régulation; s'appuyer sur runtime/relations, ne pas externaliser toute la science |
| Evolution et continuité | Arrivées/départs, affiliations, multi-filiations, branches et révisions; états et preuves partagés, pas de synchronisation |
| Modèles dynamiques finis | RHS, voisinage, intégration, événements et bruit si défini; réutiliser outils mathématiques, simulations distinctes du fonctionnement vivant |
| Evaluation et mesures | Réductions, normes, produits, distances, graphes, gardes; mêmes primitives, interprétations différentes |
| Réutilisation de ressources | Modèles, données, fonctions et solveurs du développeur restent externes; pas de copie par participant ou branche |

## 2. Simplifications à instruire

- La représentation de douze traits n'a pas besoin de produit tensoriel de dimension 81. Proposer une structure de quatre triplets et une révision de la directive incohérente.
- Les gardes de division, opérations arithmétiques et prédicats des domaines 16/29/17 peuvent être composés à partir de mécanismes communs; un FeatureId n'impose pas une classe ou moteur.
- Le graphe variable et ses dérivées peuvent être étudiés par événements discrets et états numériques entre événements, si le modèle et les observables sont défendus; ne pas coder un tenseur de graphes sans utilité.
- Les 52 features structurelles de Cascade n'épuisent pas le besoin de fonctionnement. Étudier les opérations réelles de transmission, préservation, ramification et fusion, et simplifier les directives de conservation de symboles lorsqu'elles ne servent pas l'usage. Une représentation opaque n'est pas une solution par défaut.
- La reconnaissance de Génération peut s'appuyer sur des affiliations et preuves contextualisées, sans classificateur universel. Les calculs de reproduction ne sont pas des opérateurs d'appartenance.

Ces propositions s'ajoutent aux besoins d'entities, objects, relations. Les choix de classes, C++/Python, dépendances et refonte des contrats seront consolidés ensuite.

## 3. Destinations candidates

| Composant | Contribution |
|---|---|
| 01 Core/API C++ | Primitives partagées, structures collectives et composition scientifique des opérations; règles de transmission et préservation |
| 02 Runtime | Activités et providers, modifications cohérentes, gestion des effets et continuité |
| 03 Python | Composition de primitives, accès aux structures et outils classiques, simulation et orchestration |
| 04 Data | Références, graphes, matrices, espaces numériques, propriétés, vues et échanges |
| 05 Conformance | Oracles, cas limites, vérification des compositions et des réalisations discrètes, distinction résultat technique/science |
| 06 Performance | Mesures de coûts, calcul creux, projection, simulation et éviter copies; réutilisation de calculs existants |
| 07 Build | Chaîne existante et dépendances justifiées/optionnelles |
| 08 DX | Formation et évolution non synchronisées, exemples de relais et branches, limites et résultats réels |

## 4. Progression

238 des 694 packages du snapshot ont été examinés dans la première passe (34 entités + 90 objets + 5 relations + 109 structures). Les nombres sont une mesure de couverture documentaire, pas une exigence de maintenir ces 694 packages ni un taux d'implémentation. Aucun contrat, code, issue ou milestone modifié. Prochain groupe : evaluation_regulation, selon le design réel.
