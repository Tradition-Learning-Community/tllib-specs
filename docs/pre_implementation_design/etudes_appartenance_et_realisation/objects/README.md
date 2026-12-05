# Objects — synthèse du groupe 02, première passe

**4 décembre 2026 — non normative.** [Méthode](../README.md), [groupe entities](../entities/README.md). Design au commit `444783fd54053494d44c5d18cb06eaf8cd319442`; specs consommées `07439babd59c657354e3200ed24c55e2e3eeb72c`; code de tllib `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Huit objets, sept documents de conception, huit fiches afin de distinguer Pratique et Expérience vécue sans les isoler scientifiquement.

## 1. Couverture et constats

| Objet | Fiche | Contrats | Statut exécution (index généré) |
|---|---|---:|---|
| Message | [étude](MESSAGE.md) | 6 | structural_only |
| Principe | [étude](PRINCIPE.md) | 10 | structural_only |
| Valeurs | [étude](VALEUR.md) | 14 | conditionally_executable |
| Vertus | [étude](VERTU.md) | 10 | structural_only |
| Capacités | [étude](CAPACITE.md) | 15 | structural_only |
| Compétences | [étude](COMPETENCE.md) | 13 | structural_only |
| Pratique | [étude](PRATIQUE.md) | 10 | structural_only |
| Expérience vécue | [étude](EXPERIENCE_VECUE.md) | 12 | structural_only |
| Total | | 90 | 76 structurels, 14 conditionnels |

Les huit catalogues et 90 contract.json ont été lus par opérations, objectifs, modes et interdictions. Les statuts proviennent de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json), qui indique le snapshot exact; les manifestes de VALUES-001/006/013/018 ont été contrôlés directement, pas les 90 manifestes individuels. Les acceptances ne sont pas encore toutes relues. Le statut des Valeurs appelle un examen : les 14 contrats requièrent des opérations structurelles, 018 comporte la validation de matrice carrée et coefficients [-1,1], les autres formes ne deviennent pas évaluables du seul statut conditionnel. Distinguer traitement informatique exécutable et effet scientifique, qualifier chaque opération.

## 2. Besoins à conserver pour la consolidation (pas de classes décidées)

| Besoin et réutilisation envisageable | Origine | Frontière |
|---|---|---|
| Identité, référence, attribution et provenance d'objet | Huit objets et entities | FeatureId ≠ identité d'instance; même contenu ≠ même objet scientifique |
| Référence de contenu/support, accès aux sources | Message, Pratique, Expérience | Utiliser objets de l'application, pas une copie par objet |
| Expression, prédicat et domaine | Principe, Valeur, Vertu, Capacité, Compétence | AST source intact vs vue calculable; pas un objet math universel imposé |
| Ordre partiel, comparateur, relation | Valeur, Principe, Capacité/Compétence | Incomparabilité, inconnus, types et contexte; pas de totalisation |
| Propriété temporelle et trace | Vertu, Expérience, dynamiques des autres objets | Trace finie vs modèle et preuve; pas de score ni d'historique exhaustif |
| Propriété opératoire, témoin et manifestation | Capacité/Compétence | Potentialité vs fait constaté vs maîtrise; mécanisme commun possible, pas objet fusionné |
| Espaces, fonctions, signatures, projections et composition | Tous, notamment Capacité/Compétence/Pratique | Compatibilité des espaces; fonctions de science TL vs fonctions générales |
| Matrices, formes, collections, graphes, validation | Valeurs-018 et entities, espaces composites | Réutiliser ArrayView si adapté, ne pas transformer chaque structure en tenseur |
| Opérations numériques générales | Dérivées, normes, ODE/SDE, optimisation, spectre | Backends existants si définis, pas de duplication de solveurs |
| Définition/instance/activité et ressources | Pratique, Message, entités | Exécution classique ≠ effet scientifique; réutiliser framework externe |
| Etat, acquisitions, observations et preuves | Compétence, Vertu, Expérience | Ressource/support ≠ objet TL; schème non neuvième objet |
| Mémoire, continuité, versions | Expérience et entities | Référence stable, provenance et récupération; pas de format de stockage décidé |
| Traitement structurel source-bound | 90 packages | Préserver exactitude, différences de modes/erreurs, ordre et identités; ne pas dédupliquer par nom |

Les mécanismes partagés apparaissent progressivement. Un même constructeur de référence, représentation formelle, prédicat, comparateur, fonction et activité peut servir à plusieurs objets. Les classes scientifiques conservent leur sens et leurs relations. Une éventuelle façade Python peut composer des primitives C++ sans posséder une classe C++ homonyme. Pas de répartition définitive par langage dans cette passe.

## 3. Existant, réutilisation et examen critique

Le commit de tllib n'a pas changé depuis le groupe entities. Les [fichiers inspectés](../entities/README.md#2-existant-réel-à-réutiliser-ou-réexaminer) contiennent FeatureId, DomainId, statuts, ScientificReference, ReferenceCollection, OpaqueValue, DescriptorEnvelope, Traceability, FeatureRegistry, ProviderRegistry, ExecutionContext, ArrayView CPU et adaptateurs Python. Réutiliser plutôt que recréer ces primitives; vérifier si elles suffisent à un AST exact, à la validation de matrice 018 et à des identités/ressources vivantes. Aucun gestionnaire universel d'objet TL ni d'expression mathématique exécutable n'est établi par ces surfaces. Les collections source et l'index de fonctionnalités ne sont pas des systèmes TL vivants.

Pistes de révision : regrouper constructeurs et validateurs paramétrés par métadonnées au lieu de 90 implémentations autonomes; génération offline depuis le handoff si elle préserve les contrats et les tests indépendants; examiner la duplication de références et le coût du port string/bytes pour les données volumineuses; séparer structures normatives et formes applicatives. L'existant n'est pas intangible, mais aucune suppression ou substitution sans étude des usages, migrations, performance, couverture des obligations et tests. Ne pas déplacer toute la science dans un callback opaque simplement pour déclarer un statut exécutable.

| Réutilisation candidate | Usage |
|---|---|
| C++ standard/Python | Identités, collections, produits finis, références, compositions et contrôles simples |
| SymPy/SymEngine (à évaluer) | Calcul symbolique; préserver séparément la syntaxe normative non simplifiée |
| NumPy/Eigen, SciPy | Matrices, opérations numériques, [linprog](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html), [solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) sous conditions |
| Frameworks IA externes | Ressources et mécanismes classiques; [torch.func](https://docs.pytorch.org/docs/stable/func.api.html), [TensorFlow GradientTape](https://www.tensorflow.org/guide/basic_training_loops), [sklearn.clone](https://scikit-learn.org/stable/modules/generated/sklearn.base.clone.html); JAX selon intégration |
| Vérification temporelle et géométrie | Bibliothèques spécialisées à examiner seulement lorsque le modèle concret les exige; pas de choix ici |

La présence d'une bibliothèque dans ce tableau ne constitue ni une dépendance interne ni une obligation de l'installer. Les cinq références d'API SciPy, PyTorch, TensorFlow et sklearn ci-dessus ont été consultées; autres bibliothèques sont candidates de l'étude précédente. Une ressource fournie par le développeur peut rester externe. Utiliser, hériter si substituable, adapter, encapsuler, composer, mutualiser, programmer ce qui manque. Examiner les mécanismes PINN/SciML, continual learning et autres travaux selon les besoins précis, sans assimilation aux objets TL.

## 4. Appartenance aux huit groupes (travaux candidats)

| Composant | Travail identifié |
|---|---|
| 01 Core C++20 & API C++ | Identités et représentations de référence, opérations de construction/validation des 90 features, associations et composition scientifique; mécanismes communs plutôt que huit moteurs. Séparer sémantique des domaines et base core/shared. |
| 02 Runtime & Providers | Exécution et composition permises, invocation explicite des activités/ressources, gates, effets, contexte, gestion des refus. Ne pas décider la signification des objets dans le runtime. |
| 03 Python API & Bindings | Abstractions utilisateur et composition des primitives, adaptateurs de ressources et fonctions, configuration/observation. Le type Python peut être une façade sans binding direct homonyme; moteur scientifique de référence unique conservé. |
| 04 Data & Interoperability | Expressions, matrices et structures, types et domaines, liens et accès aux données, références de modèle/état, ownership, formes et compatibilité; la continuité scientifique n'est pas une simple tâche de stockage. |
| 05 Scientific Conformance | Contrats exacts, 018 validation, test d'ordre/cardinalité et refus; modèles finis, contre-exemples, oracles et erreurs d'approximation; preuves d'attribution distinctes. |
| 06 Performance & Optimization | Coût de représentation et composition, copie de ressources, projection et calculs, taille des traces; benchmark avant kernel spécifique. |
| 07 Build, CI & Distribution | Réutiliser pipeline natif/Python, sélectionner dépendances optionnelles et exigences de compatibilité/licence; aucun framework ML obligatoire déduit des 90 contrats. |
| 08 Developer Experience & Documentation | Usage de contenus et expressions, configuration de Pratique, intégrations avec outils classiques, distinctions entre capacités, manifestations et acquis, preuves et limites. |

## 5. Questions scientifiques/architecturales ciblées (non bloquantes globalement)

- Principe : propriété contextualisée vs triplet complet, propriété vérifiée vs guidage. Ne pas attendre un interpréteur universel pour faire fonctionner une propriété concrète.
- Valeurs : statut conditionnel du handoff vs opérations requises structurelles; ordre et comparabilité, catégories de matrice. Réexaminer les réserves à partir des calculs réels.
- Vertus : somme de distances peut ne pas isoler un minimum unique; formalisme temporel ne prouve pas disposition. 
- Capacité/Compétence : correspondance des espaces et métriques, existence d'un témoin vs manifestation et maîtrise; mutualisation candidate du mécanisme de propriété, sans fusion des objets.
- Pratique : contrat de l'opérateur scientifique vs invocation d'algorithme classique, exposition et feedback, partage de ressources. Réutiliser code classique et déterminer seulement la composition propre à TL.
- Expérience : trace/opérateur de sens/espace de sens, schèmes non exhaustifs, preuve de conservation et attribution. Une sérialisation de descripteur ne suffit pas.

## 6. Progression

Première passe objects terminée sur le périmètre ciblé; avec entities, 124 des 694 packages du snapshot sont recensés et étudiés par groupes, sans prétendre avoir exécuté la science. Les relations seront le groupe suivant. Reprendre ensuite les besoins communs, les variantes, redondances et frontières, puis construire les travaux autonomes par composant. Aucune modification de maths, registry, handoff, code tllib, issues ou milestones. Aucun benchmark, test d'acceptance ou expérience TL exécuté.
