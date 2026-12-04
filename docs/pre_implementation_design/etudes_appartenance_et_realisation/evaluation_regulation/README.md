# Évaluation–Régulation — groupe 05

**Première passe critique — 4 décembre 2026.** [Méthode](../README.md). [Design conjoint ER](../../conception/evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md). [Évaluation](EVALUATION.md) et [Régulation](REGULATION.md), deux fiches pour un système scientifique conjoint, pas deux moteurs indépendants.

| Domaine | S | C | E | Total |
|---|---:|---:|---:|---:|
| 18 Évaluation | 2 | 17 | 1 | 20 |
| 19 Régulation | 6 | 14 | 0 | 20 |
| Total | 8 | 31 | 1 | 40 |

Statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json); 40 contract.json lus (objectifs, obligations, interdictions), lecture plus détaillée des opérations 18-007/011/013 et 19-005/006/016. Les acceptances et manifestes individuels ne sont pas intégralement réexaminés. Aucun test effectué. Les domaines voisins 20/21/22/23 et 34 sont à traiter séparément, sans double comptage.

## 1. Besoins à consolider avec les groupes précédents

| Mécanisme | Réemploi et apport ER |
|---|---|
| Propriété/critère et portée | Objets (Principe, Valeur, Capacité, Compétence); expression, prédicat, comparateur, domaine et contexte. |
| Observations et mesures | Pratique, Expérience vécue, relations; résultats classiques fournis, provenance et population. |
| Fonctions et opérateurs | Primitives mathématiques communes, callbacks/providers et composition; pas de classe par métrique. |
| Sources et appréciations | Entités, relations, Cohorte et Communauté; sélection, identité, rôle, autorité, avis contradictoires. |
| Agrégation et décision | Réductions et pondérations, conditions de validité; ne pas fusionner hétérogène et inconnu. |
| Activités et effets | Exécution, proposition, autorisation, intervention, constat, réévaluation; cohérence des instances. |
| État, versions et temps | Révision et période observée, résultats tardifs, historiques sans confusion avec mémoire TL. |
| Calculs numériques | Normes, cosinus, matrices, exponentielles, softmax, statistiques, différentiation, intégration; réutiliser outils existants. |
| Qualification scientifique | Mesure, évaluation, diagnostic, décision et effet séparés; distinguer activité classique, transformation et réussite de Mission. |

Les quatre sources d'évaluation peuvent partager le même mécanisme de contribution et de référence sans perdre leur identité scientifique. Les calculs réutilisent les mêmes primitives que les objets et structures. Les conditions de validité peuvent être composées de prédicats communs. La régulation réutilise le système d'activités et d'effets au lieu de créer un second runtime.

## 2. Orientations critiques et propositions

- Les directives actuelles utilisent fréquemment des valeurs finales opaques (normes, gradients, statistiques) alors que ces opérations peuvent être calculées à partir des fonctions et données disponibles. Distinguer provider de calcul général, fournisseur d'observation, et décision scientifique; examiner les cas où le provider reporte inutilement tout le travail au développeur.
- Les familles réflexive et communautaire manquantes ne doivent pas empêcher les évaluations partielles utiles. Concevoir leur réalisation par propriétés et preuves contextualisées puis étudier les compositions; ne pas inventer des zéros, scores ou normes universelles.
- Le signe de A dans le système de régulation conduit à une divergence dans un exemple scalaire élémentaire; proposer une convention de correction stable pour un modèle défini et réviser la directive après validation. Les poids W_f nécessitent une loi de forme cohérente, par exemple l'étude d'un gradient d'objectif explicitement défini. Ne pas simplement stocker ces contradictions comme fonctionnalités finales.
- La formule d'efficacité mérite une révision de son interprétation et éventuellement une séparation des observables de distance, coût et incertitude. Un calcul correct peut ne pas servir la décision.
- Représenter, calculer ou approximer en fonction des opérations réellement nécessaires; garder les directives actuelles comme traçabilité jusqu'à leur révision explicite. Les nombres de features et de classes ne sont pas des objectifs.

## 3. Répartition candidate

| Composant | Contribution |
|---|---|
| 01 Core C++20 & API C++ | Conditions, compositions et résultats scientifiques communs, opérations ER et règles d'effets; primitives partagées, pas une classe native par formule. |
| 02 Runtime & Providers | Exécution d'activités et évaluateurs, capacités, contexte, cohérence, erreurs et effets externes. |
| 03 Python API & Bindings | Composition, configuration, intégration de fonctions/ressources classiques et consultation des résultats. |
| 04 Data & Interoperability | Observations, types/espaces, matrices, traces, résultats et références, compatibilité et accès aux ressources. |
| 05 Scientific Conformance | Oracles des calculs, conditions, révision des anomalies, preuves d'attribution et tests d'intervention. |
| 06 Performance & Optimization | Réutilisation d'algèbre, calculs statistiques, filtrage et évaluations locales; coût des copies, répétitions et AD. |
| 07 Build, CI & Distribution | Chaîne existante et dépendances justifiées/optionnelles, aucune bibliothèque ML imposée. |
| 08 Developer Experience & Documentation | Cas d'évaluation/régulation de travaux réels, intégration externe, résultats partiels, décisions et effets. |

Existant de produit inchangé depuis les études précédentes : références, enveloppes, statuts, registry, providers, contextes et ArrayView; voir [inventaire critique](../entities/README.md). Ces fondations ne constituent pas déjà le service ER vivant. Evaluer leur utilité et leur coût; ne pas conserver une abstraction uniquement parce qu'elle existe. Les décisions de langage, classes, placement et dépendances seront prises après la confrontation transversale.

## 4. Validation et suite

Comparer évaluations classiques, apprentissage informé par une propriété sans TL, et TL sur des protocoles comparables. Examiner réellement les effets d'une intervention; ne pas proclamer amélioration causale sans comparateurs. Les cas proposés dans les fiches sont des oracles et expériences futures, pas des résultats de tests.

278 des 694 packages du snapshot sont désormais couverts par cette première passe documentaire (34+90+5+109+40). Le nombre mesure la couverture du snapshot, pas le taux de réalisation ou le nombre cible de travaux. Aucun contrat, code, issue ou milestone modifié. Prochain périmètre proposé : dimensions complémentaires du design, ou robustesse/équité si traitées en groupe immédiatement après ER; suivre l'organisation réelle du design et éviter double comptage.
