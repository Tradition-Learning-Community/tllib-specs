# Huit dimensions fondamentales — appartenance et réalisation

**Groupe 10, première passe critique — 4 décembre 2026.** [Mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/03-huit-dimensions-de-tl/huit-dimensions-de-tl.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/huit-dimensions/catalog.json), 11 contract.json consultés par objectifs et interdictions, statuts contrôlés dans l'[index produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, branche design au commit `b4378d2c1eca5f2bc7d6b380120f7028485d5683`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Design interactions/composition](../../conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [méthode](../README.md). Les manuscrits et démonstrations complètes n'ont pas été relus directement. Les propositions sont computationnelles et non normatives; aucune révision de théorie, aucun test exécuté.

## 1. Portée et réemploi

Le domaine 03 synthétise les huit objets déjà étudiés dans [objects](../objects/README.md). Il ne constitue ni une nouvelle famille de huit objets, ni huit attributs numériques associés à chaque feature ML, ni un espace vectoriel global. La synthèse articule quatre catégories fonctionnelles : ancrage sémantique (Message), rationalité structurelle (Principes), orientation axiologique (Valeurs et Vertus), réalisation opérationnelle (Capacités, Compétences, Pratique, Expérience vécue). Conserver ces fonctions et leurs relations. Le théorème CNS est traité dans [Théorèmes](THEOREMES.md); sa couverture ne signifie pas que toutes les instances sont initialisées lors de la constitution.

| Objet | Fonction et réalisation déjà étudiée à réutiliser |
|---|---|
| Message | Contenu de sens, Discours et contexte; références, représentations et fonctions de transmission, pas équivalence entre Message et données brutes. |
| Principe | Domaine, essence et guidage; propriété ou expression contextualisée, conditions et relation au Message; ne pas dupliquer le triplet dans chaque opération. |
| Valeur | Orientation, ordre et poids contextuels, transmission; structures composites et propriétés; pas de perte scalaire obligatoire. |
| Vertu | Disposition, développement et juste milieu; propriétés et modèles locaux, pas moyenne arithmétique par défaut. |
| Capacité | Potentiel et activation; ressources associées, espaces/ensembles quand utiles, représentation partielle. |
| Compétence | Actualisation démontrable; activités, manifestations et conditions, pas simple score. |
| Pratique | Opération située, exposition et feedback; algorithmes externes et activités de TL, conditions distinctes. |
| Expérience vécue | Traces et interprétation intégrée; références à histoires, observations et états, pas journal seul. |

Le quadruplet du Message, le triplet du Principe, le 10-uplet de Valeur, les sous-espaces de Capacité et les produits de Compétence sont des formalismes scientifiques à exploiter lorsqu'ils servent une opération. Aucun besoin de copier leur anatomie complète dans une structure transversale. Une expression mathématique peut être représentée par une fonction, un prédicat, un arbre symbolique ou une structure numérique selon les capacités requises. La composition ne résout pas les mappings d'espace absents.

## 2. Déclinaisons utiles

- La convergence Message–Principes peut mobiliser un opérateur d'interprétation ou de synthèse réellement défini et des contraintes; pour une itération finie, conserver les candidats et examiner propriétés, résidu et arrêt. Une suite convergente de nombres ne prouve pas révélation ou transformation.
- Le juste milieu par argmin de somme de distances n'identifie pas toujours un point unique. Dans R, défaut=0, excès=2, toute valeur de [0,2] minimise |x|+|x-2|. Si le besoin est une disposition équilibrée contextualisée, examiner propriétés et critères propres à la Vertu; ne pas sélectionner le milieu 1 arbitrairement. Raccord au groupe 02, pas un nouveau solveur.
- Une capacité latente de dimension infinie n'impose pas une allocation infinie. Une base finie, un sous-espace, un opérateur implicite ou une fonction peuvent représenter les aspects utiles; l'approximation doit préciser ce qu'elle conserve et son domaine. Une mesure non nulle exige mesure et domaine définis. La simple taille d'un tenseur ne mesure pas le potentiel.
- Les quatre lois temporelles du domaine sont des références à des dynamiques des objets; réutiliser les opérations effectivement définies et les mécanismes [Dynamiques](DYNAMIQUES.md), au lieu d'implémenter une seconde version par domaine.
- Ne pas déduire l'équivalence de deux Principes ou invariances d'un nom identique. Lorsqu'un calcul commun est possible, préserver les références scientifiques et conditions différentes. Un adaptateur technique ne constitue pas la transformation d'un objet.

## 3. Couverture des 11 contrats

Préfixe TLC-FC-03-HUIT-DIMENSIONS-DE-TL-. Tous structural_only; 003/004 ne figurent pas au catalogue.

| ID | Obligation actuelle | Orientation de réalisation |
|---|---|---|
| 001 | Profil de trois déclarations de Principe | Références ordonnées et rôles; réemploi du domaine 08 et outillage documentaire. |
| 002 | Convergence Gamma, phases et limite opaques | Conserver déclaration, étudier opérateur effectif dans son domaine. |
| 005 | Index de quatre lois temporelles | Index généré et références aux opérations définies. |
| 006 | Deux équations symboliques, limite et argmin | Représentation partagée; calcul séparé si sémantique et domaine connus. |
| 007–009 | Groupes d'invariants, invariances partielles et deux déclarations distinctes de Principe | Provenance et propriétés de référence; aucune équivalence automatique. |
| 010–012 | Cinq aspects de Capacité, métrique riemannienne opaque, mesure latente non nulle | Raccord domaine 11; représenter/opérer selon besoin; révision des directives sans utilité publique. |
| 013 | Activation, complétude, nécessité distinctes | Référence aux contrats de Capacité et à CNS; pas de booléen de suffisance. |

Le travail scientifique spécifique doit rester dans les objets, interactions et propriétés concernés. Ces 11 packages ne justifient pas 11 classes publiques ou moteurs. Les regroupements purement déclaratifs peuvent être servis par catalogue généré, documentation ou validation de conformité, après examen et révision explicite des directives. Conserver la traçabilité de chaque ID; ne pas supprimer les objets ou leurs fonctions.

## 4. Appartenance candidate

| Composant | Contribution |
|---|---|
| Core/API C++ | Composition des opérations scientifiques des huit objets, mécanismes communs de conditions/représentation; pas de deuxième anatomie. |
| Runtime | Invocation des opérations définies, activités et résultats; pas de dispatch scientifique des descripteurs structurels. |
| Python | Façades des objets et composition avec fonctions et ressources classiques. |
| Data | Références, représentations ouvertes, espaces et conversions explicites. |
| Conformance | Couverture des huit fonctions, préservation d'identité, distinction des déclarations, tests de composition. |
| Performance | Eviter duplication des objets et calculs, mesurer représentations finies/implicites. |
| Build | Réutiliser specgen/index et chaîne existante; aucune dépendance nouvelle imposée. |
| DX | Exemples d'objets traversant les activités, documentation des propriétés et frontières. |

Dépendances : domaines 07–14, relations, invariants, dynamiques, CNS, cycle. Tests candidats : référence commune de Principe, expressions différentes sans équivalence établie, argmin non unique, mesure absente, anatomie partielle, activité valide sans initialisation totale. Aucun test exécuté.
