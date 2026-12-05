# Parcours développeur, exemples et documentation
> Spécification de réalisation consolidée ; orientations de conception adoptées, interfaces et preuves produit à qualifier. Baselines : conception `f6a61247f18faafe2989f325b5c0ac1b42927754`, produit `ee41bfcb73621f297c805ae0249d5fd5dc535204`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`. Aucun test produit exécuté dans ce lot. Les contrats et acceptances du snapshot ont priorité ; les résultats historiques ne sont pas des preuves de réalisation.

## 1. Contrat d'expérience développeur

Le développeur fournit Mission et Problème, ressources, capacités/ports et conditions utiles ; tllib constitue ce qui est permis et laisse évoluer les instances. Ni saisie exhaustive de l'anatomie TL ni nouvel algorithme obligatoire pour l'utilisateur. Une application peut employer plusieurs systèmes et Traditions ; la bibliothèque n'administre pas l'application. Voir [CONSTITUTION](../system/CONSTITUTION.md), [OPERATIONS](../system/OPERATIONS.md) et [API](../interfaces/API.md).

| Responsabilité développeur | Entrée et observation attendue | Exemple à documenter après preuve |
|---|---|---|
| Constituer | Mission/Problème explicites, rôles, moyens et conditions ; rapport de constitution, insuffisances identifiées | Fondation minimale, ressource disponible ou absente ; pas de preuve d'apprentissage. |
| Consulter | Instance/révision et portée ; références et observations accessibles selon autorité | État courant et historique, absence de propriété connue, descripteur non exécutable. |
| Compléter | Rôle ou moyen nouveau, association, conditions de décision | Arrivée/départ d'un participant sans recréer le système ; alias de ressource. |
| Exécuter | Demande contextualisée, port autorisé, conditions effectivement vérifiées ; résultat et effets séparés | Calcul local prouvé, provider absent/refus, activité réellement effectuée, réexamen après effet incertain. |
| Continuité | Capture de système ou réemploi de Tradition, ressources et compatibilité explicites | Continuation d'un système existant, réutilisation de Tradition dans un autre système, héritage intergénérationnel distinct ; refus d'une capture incompatible. |

Le développeur peut poursuivre le même système après un résultat, ajouter un travail, consulter pendant l'activité si une vue cohérente existe, et borner ou arrêter les activités dans leur périmètre réalisable ; la reprise dépend des moyens disponibles. Ce tableau ne prescrit pas cinq appels séquentiels ni une API supplémentaire. Employer les noms réellement adoptés dans les bindings ; ne pas fournir de code Python fictif pour une classe System encore non livrée.

## 2. Exemples et progression

| Livraison | Exemples C++ et Python à produire/tester |
|---|---|
| I1 | Installation et consommateur C++; import wheel; opérations COHORT-002/EVALUATION-016 et gardes FAIRNESS-017/ROBUSTNESS-034 sur entrées valides/invalides lorsque exposées. Port MASTER-003 avec fixture déclarée. Constitution minimale sans qualification fabriquée. |
| I2 | Travail contextualisé, observations, condition, évaluation et intervention ; deux ressources, effets incertains, indépendance des activités ; première Pratique et transmission si scientifiques et prouvées. |
| I3 | Cohortes et branches coexistantes, filiation/relais selon preuves, mémoire et continuité, réemploi de Tradition et reprise distincts. Un exemple de comparaison A/B/C avec limites et coût complet, seulement lorsque réellement exécuté. |
| I4 | Exemple de chaque surface supportée, guide de migration/compatibilité, index des limitations et des preuves, installation et reproduction sur plateformes annoncées. |

Commencer avec classification/régression ou une autre tâche concrète déjà définie, pas un moteur par famille. Les simulations et jeux historiques servent à construire cas et contre-cas, pas à annoncer la validation de ces exemples. Pour chaque exemple publié : prérequis, versions et snapshot, installation, commande complète, entrées/outputs observés, erreurs, preuve C++/Python et lien vers contrat ; distinguer code exécutable, pseudo-code et illustration. En particulier ne pas appeler Maître un modèle, Cohorte un cluster, Tradition un checkpoint, acquisition une accuracy, schème une feature isolée. L'absence de solution connue du Maître n'interdit pas une Mission.

## 3. Guide de contribution

Les huit composants se réfèrent aux mêmes spécifications ; choisir issue et section applicable selon [PROGRAM](PROGRAM.md) et ORGANISATION, pas un dossier séparé de conception par profil. Consulter [CONTRIBUTOR-QUICKSTART.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/CONTRIBUTOR-QUICKSTART.md) et les règles de review/readiness. Les noms des targets/ports, options, signatures, types de retour, erreurs et ownership documentés doivent provenir du code adopté. Maintenir la documentation et les stubs avec les changements, tests de snippets si possible et consommateur installé ; contrôler qu'un exemple ne dépend pas d'un chemin du dépôt ou d'un provider implicite. Ne pas exposer de résultat scientifique fictif pour simplifier l'exemple.

## 4. Réception documentaire (#10, C08)

Guide de démarrage réellement exécuté, exemples natifs/Python cohérents et résultats vérifiables, limites par mode de contrat et état de réalisation, référence API issue du code, explication du contexte et de la continuité, migration du snapshot/versions documentée, indications de contributions ciblées. Un exemple réussi ne remplace ni JUnit normatif ni les gates de release. Décrire les quatre niveaux de justification sans promesse excessive. Adapter la documentation publique après adoption du référentiel, sans changer l'autorité des contrats dans tllib-specs.

### Raccord final : six familles et onze éléments

L'étude des parcelles est un exercice de design sans TL sur une base hypothétique de 10 000 observations, non une expérience réalisée ; elle est distincte des benchmarks historiques. Même base illustrative, six Problèmes/Finalités/Tâches et choix de colonnes/cibles possibles. Les onze éléments analytiques ne sont pas onze classes ni onze opérations séquentielles ; le modèle existe à l'initialisation et l'évaluation peut intervenir pendant l'apprentissage. La décision exige des transitions, récompenses et une dynamique que le CSV statique ne contient pas. Seuil médian, quatre clusters, trois composantes et hyperparamètres sont des choix d'exercice. La Mission TL n'est pas substituée au Problème/Finalité/Tâche. Utiliser les six fiches comme exemples/contre-exemples de réemploi des moyens, non comme prescriptions pour les entités ou schèmes. TL n'est pas une septième famille ; l'évolution d'un modèle est un apprentissage lorsqu'elle comporte acquisition/modification effective.

Pour les cinq responsabilités développeur : vues et index ciblés, références/révisions, ports et autorité explicites, concurrence/réconciliation/reprise, parité de consultation et composition ; exemples de constitution→travaux→continuation sans imposer cette séquence. La spécification des responsabilités n'est pas un planificateur ni une signature déjà adoptée.

Sources de ce raccord ciblé : [EXERCICES_PARCELLES_SIX_FAMILLES_11_ELEMENTS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/EXERCICES_PARCELLES_SIX_FAMILLES_11_ELEMENTS.md) ; [PARCOURS_SYSTEME_TL.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/etudes_transversales/PARCOURS_SYSTEME_TL.md) ; [SIX_FAMILLES_OPERATIONNELLES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/fondements/SIX_FAMILLES_OPERATIONNELLES.md).

## Deux parcours de développement, une seule science

Pour contribuer à la bibliothèque, partir de PROGRAM : choisir un travail et la carte correspondante, lire la section de réalisation, ses interfaces, données d'obligation et tests. Le mainteneur/C05 prépare les obligations exactes et leurs preuves ; le développeur de contribution n'a pas à refaire la lecture des manuscrits, maths, registries, IR ou handoffs. Lorsque la carte est incomplète, demander la définition manquante au propriétaire du travail, plutôt que fabriquer une représentation ou une règle locale. Les huit composants sont des responsabilités de contribution, pas huit packages ou huit moteurs.

| Profil | Travail avant intégration | Preuve de raccord |
|---|---|---|
| C++20 | Support interne, calculs, opérations et tests natifs ; compiler sans Python. | Contrats communs, consommation native et intégration des ports nécessaires. |
| Runtime/providers | Liaisons de ressources, exécution, effets et tests de port. | Registry, ownership et conditions réels. |
| Python | Façade, stubs, conversions, tooling, tests et scénarios contre interface convenue ; doubles isolés. | Bindings du même moteur, wheel installée, mapping d'erreurs et parité. |
| Data/interop, conformité, performance, build, documentation | Travail transversal sur contrats et données communs, préparation de tests, qualification et exemples. | Preuves dans le périmètre réel ; pas de simulation présentée comme produit. |

Pour **utiliser** tllib, le développeur de l'application ne gère ni la mémoire interne ni les primitives privées. Il constitue, consulte, complète, exécute et poursuit ses systèmes avec les moyens prévus ; les participants peuvent mobiliser les activités scientifiques disponibles selon leurs conditions, sans devoir reprogrammer le fonctionnement TL à chaque génération. Un exemple Python décrivant plusieurs participants, des Principes et des artefacts n'est un exemple d'exécution scientifique qu'après intégration et preuves ; aucun compteur d'itérations ni d'artefacts n'établit la Tradition. Les exemples de doubles, les prototypes, les tests natifs et les parcours intégrés sont identifiés explicitement.

Le guide futur du produit est harmonisé après réception de ce référentiel ; aucune modification à CONTRIBUTING, aux ADR, à la documentation ou au backlog de tllib ici.

### Raccord R1 — indépendance des familles, paradigmes et moyens

Les six familles décrivent la finalité principale du développement de modèles ; elles sont une classification pratique, non exclusive et non démontrée irréductible. Ne pas les confondre avec les paradigmes (supervisé, auto-supervisé, renforcement, etc.), architectures (arbre, Transformer, CNN, etc.), mécanismes d'apprentissage (résolution algébrique, descente de gradient, EM, mémorisation, etc.) ou catégories de modèles (LLM, World Model, etc.). Une architecture peut servir plusieurs finalités ; la prédiction successive d'éléments dans un générateur ne le requalifie pas automatiquement en régression. Une politique peut mobiliser des représentations et fonctions de valeur. Un exemple applicatif peut combiner plusieurs familles, ressources et systèmes TL ; ne pas imposer une enum exhaustive, une hiérarchie de classes ou un moteur par famille.

Le cycle classique problème/finalité → moyens → apprentissage → acquis → évaluation/vérification → utilisation/évolution est un cadre d'étude sans TL, non un workflow TL imposé. L'évolution devient apprentissage lorsqu'une acquisition ou modification effective a lieu. Voir [SIX_FAMILLES_OPERATIONNELLES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/fondements/SIX_FAMILLES_OPERATIONNELLES.md). Les exemples et benchmarks historiques de EXPERIMENTATION restent dans leur portée.
