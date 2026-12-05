# Entities — synthèse de première passe

**4 décembre 2026 — non normative.** [Méthode](../README.md). Études : [Maître](MAITRE.md), [Disciple](DISCIPLE.md), [Communauté](COMMUNAUTE.md). Design au commit `917f2b4c2813ac1bf864ce5f39d5263670872fae`; contrat produit au commit `ee41bfcb73621f297c805ae0249d5fd5dc535204`; specs verrouillées au commit `07439babd59c657354e3200ed24c55e2e3eeb72c`.

## 1. Couverture constatée

34 contrats et manifestes examinés (lecture par familles et vérification des statuts, pas audit complet de chaque acceptance). Maître 16 (7 structurels + 9 conditionnels); Disciple 10 structurels; Communauté 8 structurels. Ces catégories décrivent les permissions **actuelles** et non les limites de la science ou du design. Les opérations structurelles et évaluations conditionnelles ont des obligations vérifiables dès maintenant. Les anatomies mathématiques ont également été étudiées pour des réalisations exactes finies, des approximations et des questions ouvertes.

## 2. Existant réel, à réutiliser ou réexaminer

| Code inspecté au commit produit | Constat | Suite proposée |
|---|---|---|
| [core/identity.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/core/identity.hpp) | FeatureId, DomainId, Version, Fingerprint et statuts de contrats | Conserver distinction catalogue/instance; ne pas détourner FeatureId en identifiant d'acteur. Étudier un mécanisme d'identité d'instance commun; sa représentation est à décider. |
| [shared/contracts.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/shared/contracts.hpp) | ScientificReference, ReferenceCollection, UnresolvedItem, OpaqueValue, StructuredError, Traceability, DescriptorEnvelope | Réutiliser les huit contrats partagés; examiner leur capacité réelle et coût. Ces références de spécifications ne sont pas automatiquement celles d'instances vivantes. Une génération de descripteurs/validateurs à partir du handoff peut réduire la répétition, si l'autorité et les preuves sont préservées. |
| [runtime/registry.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/registry.hpp) | FeatureRegistry, FeatureHandler, CapabilityRequirement, ProviderAccess | Réutiliser dispatch et gates; ne pas confondre registre de fonctionnalités et gestion de système TL. Évaluer une composition commune de traitements structurels/conditionnels. |
| [providers/provider.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/providers/provider.hpp) et [execution_context.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/execution_context.hpp) | Registre explicite, signatures de payload, provenance, contrôle d'accès et annulation | Examiner coût du transport opaque par string/bytes, lifetime, effets, compatibilité de données. Un provider de calcul générique peut être préférable à un provider qui externalise toute la science. Pas de remplacement ni d'extension avant besoin démontré. |
| [core/array_view.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/core/array_view.hpp) | Vue CPU non propriétaire, rang 1/2, int32/float64 | Suffit à certains échanges; ne pas l'élargir à des tenseurs GPU, symboles ou graphes sans preuve. Examiner l'interopérabilité par vues/handles et backends de l'application. |
| [bindings/python/tllib/__init__.py](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/bindings/python/tllib/__init__.py) | Dataclasses Python, validation native des IDs, wrappers de registry et callbacks, inspect_buffer | Exemple existant de composition Python au-dessus du natif, sans classe native homonyme pour chaque façade. Préserver source unique de vérité. Examiner les besoins de wrappers supplémentaires, non le nombre de classes. |

Les entités complètes, leur identité d'instance, leur anatomie opérationnelle et un système TL vivant ne sont pas établis par ces headers. Le constat porte sur les fichiers et surfaces inspectés, non une preuve d'absence exhaustive dans tout le dépôt. Le code est une base révisable : conserver les mécanismes qui se défendent, proposer remplacement ou suppression après démonstration du coût, de la redondance et de la couverture des obligations. Ne pas supprimer une obligation normative parce qu'une réalisation est redondante.

## 3. Registre de besoins à confronter avec les autres groupes

| Besoin candidat | Origine et distinction | Destination candidate |
|---|---|---|
| Identité d'individu, rôle, instance et ressource | Maître/Disciple et C-D2; rôle et appartenance peuvent évoluer | 01, 03 pour façade |
| Références, collections, descripteurs, provenance | 34 contrats, mécanismes déjà présents | 01/shared, 05 |
| Représentation formelle des expressions et espaces | Fibrés, uplets, produits, prédicats, équations | 01/04; ne pas décider un AST universel |
| Projections, compositions et opérateurs | K/S0, P/F/T/G; fonctions internes et externes | 01 pour science, 02 invocation, 04 compatibilité, 03 composition |
| Graphes et complexes | Valeurs, relations, filiation, cohésion | 04 représentation/interop, 01 sens TL, 06 coût |
| Calcul numérique général | Normes, entropie, KL, spectre, gradients, optimisation, solveurs | 04/02 interop et provider; 01 composition scientifique, 06 performance |
| Ressources et capacités | Modèles, estimateurs, données, fonctions et environnements externes | 04/02, 03 interfaces |
| États et trajectoires | États et acquisitions TL distincts de checkpoints | 01/02; propriété et continuité à étudier |
| Activités et interventions | Guidage, feedback, contributions, décisions | 01 règles TL, 02 invocation et contexte |
| Connaissance partielle et qualification | Inconnu/absent, structure vs science | 01/05, 03 consultation |
| Continuité et mémoire | Identité persistante, histoire, filiation, mémoire scientifique | 01/02, 04 échange si pertinent; stockage non décidé |

Ce registre est une liste d'hypothèses, non le résultat de la seconde passe. Le fait qu'un besoin apparaisse dans plusieurs entités est un indice de mutualisation, pas une décision de classe commune, de langage ou de module. Un mécanisme de représentation mathématique générique peut être intéressant, mais tenseur, fonction, graphe et expression ont des propriétés distinctes. Étudier une famille de primitives et protocoles plutôt que créer un type universel sans preuve. Un mécanisme d'individu commun n'est pas une nouvelle entité fondamentale.

## 4. Quelques pistes déjà défendables à comparer

- **Exact pour un modèle fini :** collections de simplexes avec fermeture par faces; fibré trivial fini et projection; graphe complet au sens des observations définies; fonctions avec signatures; structures composites et références. Pas besoin d'un moteur mathématique propriétaire pour les représenter.
- **Approximation à valider :** projection sur sous-espace fini, troncature d'une somme directe, fenêtre de convolution, discrétisation des dynamiques, estimateurs de distributions. Comparer à référence, mesurer résidu/convergence, distinguer défaut de données et défaut scientifique.
- **Questions scientifiques :** identification des espaces, des observables et des coefficients; distinction des formulations et invariants; résolution des blockers. Préparer de vrais exemples opérationnels, examiner aussi les restrictions excessives. Une proposition de nouvelle sémantique doit être révisée en amont avant de devenir normative.

Documentation externe vérifiée : [GUDHI SimplexTree](https://gudhi.inria.fr/python/latest/simplex_tree_ref.html) pour complexes finis, [SciPy rel_entr](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.rel_entr.html) pour entropie relative, [csgraph](https://docs.scipy.org/doc/scipy/reference/sparse.csgraph.html) et [eigsh](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.eigsh.html) pour graphes/spectre sous hypothèses, [solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) pour ODE, [torch.func](https://docs.pytorch.org/docs/stable/func.api.html) pour transformations différentiables. Outils candidats réutilisables, pas de dépendance décidée. Comparer coût, licence, couverture, maintenance et portabilité avant adoption. Réutilisation externe possible sans installation obligatoire dans tllib.

## 5. Appartenance des travaux du groupe (provisoire)

| Composant | Contenu identifié, non liste finale d'issues |
|---|---|
| 01 Core C++20 & API C++ | Conservation des fondations pertinentes, identité/rôles et composition des entités, opérations scientifiques autorisées et représentations exactes. Étudier un assemblage de mécanismes communs plutôt qu'une classe C++ complète par entité. |
| 02 Runtime & Providers | Traitement conditionnel, préparation/refus, invocation, compatibilité et effets. Les domaines portent leur sémantique, le runtime ne la devine pas. |
| 03 Python API & Bindings | Abstractions et orchestration utilisateur, wrappers légers, callbacks et intégration des ressources externes; même moteur natif, pas une réplique de toutes les classes C++. |
| 04 Data & Interoperability | Représentations structurées, numériques et symboliques, adaptateurs de graphes et fonctions si utiles, références externes, ownership et copies; ne pas attribuer toute persistance à cette équipe. |
| 05 Scientific Conformance | Couverture des 34 contrats, préservation, refus, oracles indépendants; évaluer les propositions de modèles finis, conditions, erreurs d'approximation. |
| 06 Performance & Optimization | Mesurer les primitives communes et traitements; coûts d'intégration, tailles, appels et copies; utiliser algorithmes existants. |
| 07 Build, CI & Distribution | Chaîne actuelle, optionnalité et compatibilité des dépendances, qualification native/Python, pas d'infrastructure par entité. |
| 08 Developer Experience & Documentation | Utilisation des trois entités, rôle/ressource, activités et contexte, distinction des résultats scientifiques et techniques. |

Pas de nouvelle issue par composant et par feature. Les travaux scientifiques communs et spécifiques seront consolidés après les autres groupes. L'ordre de développement dépendra des interfaces et prérequis réels, pas du parcours utilisateur ou de l'ordre du catalogue.

## 6. Suite et limites

Première passe entities terminée sur le périmètre documentaire ciblé. Les objets sont le prochain groupe. Avant implémentation, vérifier acceptances de chaque lot, résoudre les questions scientifiques nécessaires, mesurer les solutions candidates, décider les interfaces communes et les dépendances. Aucun test, benchmark ou exécution scientifique réalisé; aucune décision de remplacement de code, de modification de contrats, d'API finale ou de milestones.
