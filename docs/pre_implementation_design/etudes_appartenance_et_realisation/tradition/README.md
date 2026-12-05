# Tradition — groupe 08

**Première passe critique — 4 décembre 2026.** [Méthode](../README.md), [design A–B–C](../../conception/TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [parcours complément/exécution/continuité](../../conception/parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md). Six fiches : [Développement et transformations](DEVELOPPEMENT_TRANSFORMATIONS.md), [Continuité](CONTINUITE.md), [Expansion](EXPANSION.md), [Institutionnalisation](INSTITUTIONNALISATION.md), [Dérive et correction](DERIVE_CORRECTION.md), [Fidélité](FIDELITE.md).

| Domaine | S | C | E | Total |
|---|---:|---:|---:|---:|
| 30 Expansion | 15 | 13 | 1 | 29 |
| 31 Institutionnalisation | 25 | 12 | 0 | 37 |
| 32 Dérive et correction | 6 | 9 | 3 | 18 |
| 35 Fidélité | 10 | 5 | 3 | 18 |
| Total | 56 | 39 | 7 | 102 |

Les quatre fichiers mathématiques et les objectifs des 102 contract.json ont été lus, ainsi que les interdictions de 30-001–015. Statuts contrôlés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Pas de revue exhaustive des champs, acceptances, manifestes ou manuscrits. Contrat produit et architecture relus, inspection ciblée de l'arbre du code; produit main inchangé. Aucun test ni modification normative.

## 1. Mécanismes transversaux candidats

| Besoin | Réemploi |
|---|---|
| Identités et références, associations multiples | Entités, objets, relations et structures; ne pas créer un super-objet propriétaire |
| Transformations et expressions | Objets, fonctions, propriétés, contraintes, contexte; utiliser les moyens classiques |
| Provenance, versions et vues | Relations, activités, états, observations et mémoire; une seule source par information |
| Conditions de fidélité et préservation | Propriétés, noyau 04, ER, Contexte; comparaison, projection ou prédicat adaptés |
| Contributions, reconnaissance et décisions | Communauté, ER et activités; avis, preuves, décisions et effets distincts |
| Branches et centres | Cascade, 29, graphes et références; divergence technique ≠ schisme |
| Codification, canon et curriculum | Expressions, séquences, DAG et filtres; réutiliser outils existants, pas de grammaire universelle |
| Diagnostic et correction | ER, propriétés, agrégats et optimisation définie; pas d'algorithme de réforme parallèle |
| Continuité et portabilité | Références, état, dépendances et effets; adaptateurs de ressources, formats existants, capture cohérente |

Les cinq responsabilités logiques d'export ne sont pas cinq classes obligatoires. La sauvegarde technique, la réutilisation d'acquis et la transmission interne restent distinctes. Une façade Python peut composer primitives et outils existants, sans classe native homonyme; la science de référence doit rester unique et accessible via les deux API conformément au contrat actuel. Une évolution architecturale serait à justifier et valider.

## 2. Simplifications et révisions à instruire

- Expansion : graphe et événements lorsque plus pertinents qu'une PDE spatiale; modèle discret uniquement avec correspondance explicite. Réexaminer mesure de traduction et faisabilité d'adaptation.
- Institutionnalisation : DAG et filtres, calcul Gini par tri dans son domaine, comparer au calcul quadratique; ne pas coder un gestionnaire de rôles ou de réforme redondant. Clarifier tau_adapt, coût de codification et convention de période.
- Dérive : conditions et observations distinctes; garde de division et prédicats communs. Epreuve de suppression sur moyens isolés, pas destruction de patrimoine. Reset différent de restauration; évaluer références d'origine et courante séparément.
- Fidélité : modèle de correction contractant dans un sous-espace fini défini, contre-exemple pour signe opposé; les quatre sources ne sont pas des opérateurs d'état. Utiliser ER et propriétés du noyau, étudier une loi défendable au lieu de conserver une somme hétérogène comme fonctionnalité finale.
- Continuité : paquet relatif à l'usage, références externes, capture cohérente et réconciliation; réutiliser formats/états natifs plutôt qu'un sérialiseur universel de modèles. Une archive ou un manifeste ne constitue pas la Tradition.

Les directives existantes sont révisables. Des calculs simples et conditions de validité peuvent être mutualisés, et des descripteurs de lacunes déplacés vers la documentation/outillage ou retirés après révision justifiée. Ne pas imposer 102 services, classes ou kernels. Les contrats actuels restent la référence de conformité jusqu'à révision explicite. Les contre-exemples et solutions sont analytiques/candidates, pas résultats d'implémentation.

## 3. Appartenance candidate

| Composant | Travail |
|---|---|
| 01 Core C++20 & API C++ | Instances et conditions scientifiques, compositions de transformation, préservation, intégration et continuité; primitives réutilisables |
| 02 Runtime & Providers | Activités de transmission, correction, invocation des ressources, capture/reprise et gestion d'effets |
| 03 Python API & Bindings | Façades, composition des mécanismes, intégration des outils classiques, export/import et consultation |
| 04 Data & Interoperability | Références, révisions, contenus, graphes et ressources, formats et compatibilité, I/O |
| 05 Scientific Conformance | Oracles, gardes, propriétés de fidélité et attribution, tests de portabilité, cohérence et sécurité |
| 06 Performance & Optimization | Index, déduplication, Gini par tri, calculs et épreuves ciblées, coûts de capture et de restauration |
| 07 Build, CI & Distribution | Pipeline unique, qualification des dépendances nécessaires, compatibilité de formats et distribution |
| 08 Developer Experience & Documentation | Fondation, contribution, réutilisation, transmission, continuation, branches et limites |

Aucune dépendance définitive. Documentation externe consultée : [PyTorch checkpoint](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html), [zipfile](https://docs.python.org/3/library/zipfile.html), [NetworkX algorithms](https://networkx.org/documentation/stable/auto_examples/algorithms/index.html), [SciPy minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html). Réutilisation candidate, intégrations non testées. Le format .tl et le placement final de la persistance demeurent ouverts. Le contrat produit n'autorise pas une seconde science normative en Python.

## 4. Progression et périmètre restant

516/694 packages du snapshot étudiés en première passe (414+102). Les 178 packages restants appartiennent aux domaines 03, 04, 05, 06, 33, 34. La couverture documentaire ne représente pas un taux d'implémentation ni une obligation de conserver 694 packages. Les études transversales de conception sans domaine dédié (Artefacts, Cadre pratique, Rites, parcours, interactions/composition, etc.) restent à traiter selon leurs besoins. Prochain groupe proposé : Cycle de transmission (34), avec sept phases et transmission secondaire, puis études connexes et domaines restants, sans double comptage. Aucun code, contrat, maths, issue ou milestone modifié.
