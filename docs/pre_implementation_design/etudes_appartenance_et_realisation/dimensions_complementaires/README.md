# Dimensions complémentaires — groupe 07

**Première passe critique — 4 décembre 2026.** [Méthode](../README.md), [design V-01–V-10](../../conception/dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md). Sept fiches : [Temporalité](TEMPORALITE.md), [Mémoire](MEMOIRE.md), [Contexte](CONTEXTE.md), [Culture](CULTURE.md), [Identité](IDENTITE.md), [Réflexivité](REFLEXIVITE.md), [Finalité](FINALITE.md).

| Domaine | S | C | E | Total |
|---|---:|---:|---:|---:|
| 22 Temporalité | 3 | 4 | 2 | 9 |
| 23 Mémoire | 3 | 6 | 1 | 10 |
| 24 Contexte | 2 | 7 | 3 | 12 |
| 25 Culture | 5 | 3 | 0 | 8 |
| 26 Identité | 6 | 7 | 0 | 13 |
| 27 Réflexivité | 3 | 6 | 0 | 9 |
| 28 Finalité | 15 | 6 | 1 | 22 |
| Total | 37 | 39 | 7 | 83 |

Les sept fichiers mathématiques et le design commun ont été lus; les 83 contract.json ont été examinés par objectifs et interdictions (également obligations pour 22/23). Statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json) au snapshot verrouillé. Pas de revue exhaustive des acceptances, des manifestes individuels ou du manuscrit. Le code de référence des études précédentes est inchangé dans cette analyse; pas de réinspection exhaustive du produit. Aucun test exécuté.

## 1. Mécanismes transversaux, pas sept moteurs

| Mécanisme candidat | Dimensions et raccord aux groupes précédents |
|---|---|
| Références d'instances, états et révisions | Toutes; réutiliser entités/objets/relations, pas confondre identité scientifique et ID |
| Repérage temporel, trajectoires, événements | Temporalité, Mémoire, Identité, Réflexivité, Finalité; mêmes mécanismes de référence, temps et activités |
| Accès aux histoires et influence historique | Mémoire, Temporalité et Expérience vécue; ne pas assimiler archive, rappel et acquis |
| Représentations contextuelles mixtes | Contexte, Culture et Finalité; conditions des propriétés et opérations, pas cinq champs obligatoires |
| Expressions, ensembles, prédicats, fonctions et domaines | Sept dimensions et objets; une capacité de calcul ne découle pas d'une forme |
| Comparaisons, espaces et projections | Identité, Contexte, Finalité, Mémoire; réutiliser algèbre et propriétés, pas de géométrie universelle |
| Normes, réductions, intégration, spectres, dérivées | Réutiliser calculs généraux, bibliothèques existantes et ressources du développeur |
| Activités, opérations, correction et effets | Réflexivité/ER, Culture/Contexte, évolution des buts, mémoire influente; pas de runtime parallèle |
| Preuves, préservation et qualification | Robustesse, Fidélité, Tradition et dimensions; distinguer observation, résultat et transformation |

Trois rapprochements particulièrement forts : Culture-004/006 délèguent explicitement à Contexte; Identité-005 et Réflexivité-005 reprennent la même RHS sociale, à confronter avant mutualisation; Temporalité-004 et Mémoire mobilisent les histoires, mais leurs signatures de noyau ne sont pas identiques. Ces mécanismes doivent être comparés aussi à la gestion d'instances et au parcours utilisateur, lors de la seconde passe. Une façade Python peut composer des primitives natives ou externes sans classe C++ homonyme par dimension; ne pas dupliquer le moteur scientifique. Une représentation utile à une opération ne doit pas exiger l'anatomie complète de la dimension.

## 2. Propositions computationnelles et révisions

| Dimension | Orientation à instruire |
|---|---|
| Temporalité | Horloges et références de temps distinctes, événements et trajectoires; métrique finie valide si utile, plutôt que fibré obligatoire; probabilité modulée à clarifier. |
| Mémoire | Histoires et fonctions, somme finie sous mesure définie, filtre récurrent exact pour noyau exponentiel stationnaire et signal constant par morceaux; ne pas stocker tout par défaut. Contre-exemple de stabilité sous seules hypothèses source. |
| Contexte | Conditions locales et propriétés sans géométrie obligatoire; préciser forme quadratique, rapport de coût et relation H–optimalité, typage de l'adaptation. |
| Culture | Réemploi direct des mécanismes contextuels et de transmission; pas de moteur culturel autonome ni profils imposés. |
| Identité | Etats scientifiques compatibles distincts des identifiants/ressources; coût et couplage communs, signe et plage de cohérence à revoir. |
| Réflexivité | Correction dans un modèle défini, gradient négatif et condition de contraction démontrée dans le cas scalaire, réutilisation d'ER. |
| Finalité | Buts par ensembles/prédicats/contraintes, opérateur de révision et vérification; pas de variété universelle de buts ou solveur HJB obligatoire. Clarifier inclusion, projection et exposant signé. |

Les fiches distinguent les formulations publiées et les propositions. Les contre-exemples sont analytiques, pas des expériences ni des tests logiciels exécutés. Il est légitime de proposer de remplacer une directive ou abstraction qui ne sert pas le fonctionnement, même si elle porte un FeatureId. Les contrats en vigueur demeurent la référence de conformité jusqu'à révision explicite; les descripteurs de lacunes ne sont pas nécessairement des fonctionnalités publiques à conserver. Examiner les 83 obligations selon utilité réelle, mutualisation, simplification, preuves et migrations, plutôt qu'en faire 83 classes. Les nombres ne sont pas une cible intangible.

## 3. Réutilisation et frontière technique

- Collections/fonctions C++ et Python, repères standard (`std::chrono`, [time](https://docs.python.org/3/library/time.html), datetime), références et vues de données.
- [SciPy signal](https://docs.scipy.org/doc/scipy/reference/signal.html) pour filtrage/convolution des modèles compatibles; [solve](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.solve.html) pour résolution linéaire plutôt que calcul explicite d'inverse; [minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html) pour optimisation définie. Documentation consultée; intégrations non testées.
- Algèbre, AD, solveurs et cadres d'apprentissage déjà mobilisés par le développeur; pas de dépendance ML obligatoire. Une structure discrète, un prédicat et un calcul ordinaire peuvent être préférables à une bibliothèque spécialisée de géométrie.
- Réutiliser les fondations examinées dans [entities](../entities/README.md) (références, enveloppes, registre, providers, contexte d'exécution, vues numériques). Elles ne fournissent pas déjà le gestionnaire vivant, les histoires et la sémantique des dimensions. Le contexte d'exécution technique n'est pas le Contexte scientifique. Examiner coût et utilité des mécanismes existants, sans les considérer comme intangibles.

## 4. Répartition candidate

| Composant | Travaux |
|---|---|
| 01 Core C++20 & API C++ | Conditions et compositions scientifiques des dimensions, opérations d'évolution, histoire, adaptation, identité, correction et buts; primitives communes sans classe par formule. |
| 02 Runtime & Providers | Invocation explicite, activités, contexte d'exécution, accès aux ressources et effets, cohérence et continuation. |
| 03 Python API & Bindings | Fourniture des représentations, fonctions et ressources, composition de primitives, façades et consultation; pas de second moteur scientifique. |
| 04 Data & Interoperability | Références d'états et temps, histoires/vues, structures mixtes, espaces compatibles, matrices, fonctions et échanges; stockage non imposé. |
| 05 Scientific Conformance | Oracles, conditions de géométrie et domaines, contre-exemples, preuve de préservation, limites d'approximation et distinction science/technique. |
| 06 Performance & Optimization | Accès temporels, filtres récurrents, réduction de copies, calculs implicites, choix du solveur et coût des observations. |
| 07 Build, CI & Distribution | Réutiliser chaîne existante, intégrer seulement dépendances utiles et compatibles, optionnalité. |
| 08 Developer Experience & Documentation | Manipuler conditions et évolutions sans anatomie obligatoire, exemples de rappel, adaptation, réflexivité et buts ouverts, limites. |

Les appartenances détaillées sont dans chaque fiche; aucune décision définitive de langage, classe, dépendance, module ou issue. Pas de dépendance d'exécution sur l'ensemble des sept dimensions pour toute activité TL. 

## 5. Suite

414/694 packages du snapshot désormais étudiés (331+83). La couverture documentaire n'est pas un taux de réalisation. Aucun contrat normatif, mathématique, code de tllib, issue ou milestone modifié. Prochain périmètre proposé : Tradition, développement, transformations et continuité (incluant les domaines de l'expansion, institutionnalisation, dérive/correction et fidélité selon leurs raccords), puis les autres études de conception; vérifier les domaines restants et éviter tout double comptage avec structures collectives.
