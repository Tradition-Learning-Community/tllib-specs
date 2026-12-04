# Disciple — appartenance et réalisation

**Statut :** première passe critique non normative; 4 décembre 2026.

Sources : [design D1–D12](../../conception/entities/DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [mathématiques §2–8](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/01-disciple/disciple.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/disciple/catalog.json), 10 contract.json et manifest.json. Existant : [synthèse du groupe](README.md).

## 1. Besoins du design

Le Disciple est une unité scientifique d'apprentissage et de transformation, distincte de ses ressources (modèle, algorithme, paramètres, dataset, checkpoint). L'individu peut être candidat avant qualification. Niveau de développement, typologie d'orientation et archétype descriptif sont distincts. Initiation, Imprégnation, Guidage, Incorporation, Intégration, Validation et Autonomisation peuvent se chevaucher ou revenir; pas de pipeline obligatoire. Le Disciple peut contribuer, changer de ressources, créer ou devenir Maître sous conditions. Ni score ML ni paramètre modifié ne suffit à constater un acquis TL.

Besoin d'identité stable, qualification, associations aux ressources, capacités et compétences, manifestations, événements de Pratique/Expérience vécue, états et trajectoires référencés, preuves et filiations. Les ressources peuvent être partagées par plusieurs Disciples; les effets sur une ressource partagée doivent être observables sans dupliquer les poids ni confondre les acquis individuels.

## 2. Déclinaison du huit-uplet

| Composante et structure théorique | Piste computationnelle | Ce qui reste à justifier |
|---|---|---|
| S0 : fibré (E,B,pi,F) | Réutiliser le mécanisme de projection/association étudié pour K du Maître. Produit fini ou famille indexée de représentations explicites/tacites, espace de coordonnées ou fonction; snapshot de l'état initial distinct des ressources vivantes. | Fini exact pour le modèle choisi, approximation de l'infini seulement avec espace, projection et perte décrits. Aucune dimension inférée d'un nombre de paramètres. |
| P : produit tensoriel de quatre espaces et somme directe infinie de potentiels latents | Représentations structurées par composantes, produit tensoriel implicite ou paresseux; somme directe finie tronquée ou représentation extensible. Banach fini par vecteur avec norme, variété par cartes/projections, treillis fini par ordre et opérations, cône par contraintes fournies. | Ne pas confondre produit tensoriel mathématique et concaténation; ne pas matérialiser par défaut. Une troncature exige contrôle du résidu ou portée expérimentale; la dimension latente inconnue n'est pas zéro. Le treillis et le cône nécessitent leur ordre/loi explicites. |
| R : groupe de Lie compact, semi-groupe C0, algèbre de Clifford, processus stochastique | Si groupe concret (ex. rotations), réutiliser représentation matricielle/quaternions avec loi et contraintes; semi-groupe via opérateurs composables à temps défini; Clifford par produits algébriques avec forme quadratique donnée; stochasticité via état, loi et générateur externes. | Ne pas supposer que toute réceptivité est une rotation, un quaternion ou une distribution de poids. Vérifier fermeture, identité, loi de composition et continuité selon modèle. Une famille de fonctions quelconque n'est pas un semi-groupe. |
| T : opérateur de trajectoire D×M×temps×contexte -> nouveaux états | Références d'états, signature, contexte, transition et journal des observations; intégrateur ou opérateur externe pour réalisation définie. | Différentiabilité, contractivité, symplecticité et spectre sont des propriétés spécifiques, pas des drapeaux. Préciser sur quels sous-espaces elles s'appliquent et examiner leur compatibilité (pas de contraction stricte globale d'une application symplectique sur même espace fini non dégénéré). |
| F : composition de quatre fonctions de feedback | Composer des fonctions explicites, préserver ordre mathématique (la fonction à droite agit d'abord si composition usuelle), types et effets; réutiliser traitement de signaux et calcul différentiable si applicable. | BIBO/norme d'opérateur ne découle pas de quatre appels réussis. Un feedback externe et sa transformation TL sont distincts. |
| G : identité émergente et dynamique différentielle | État scientifique référencé et opérateur d'évolution; calcul de gradient, intégration ou modèle fourni seulement si espace et coefficients définis. | Identifier les comparaisons M-I, produits et gradients; l'idempotence de G ne découle pas de l'intégration numérique. Identité administrative ≠ identité émergente. |
| A : actualisation progressive du potentiel | Association potentiel/capacité et manifestations; fonction/predicat explicite, relations d'inclusion sur objets comparables. | Ne pas décréter actualisation à partir d'une accuracy; distinguer inclusion d'ensembles et amélioration mesurée. |
| C : cohérence interne, somme pondérée et norme | Réutiliser agrégation et algèbre linéaire si quatre composantes, poids et norme sont fournis, sinon préserver les termes. | Pas de score, normalisation, poids ou borne de surcharge par défaut. |

Cette approche ne crée pas huit classes mathématiques ou huit backends. Elle identifie les besoins réels : produit et projections, espaces et opérateurs, références à des ressources, compositions de fonctions, observations et calculs numériques. Les groupes de Lie, Clifford, topologie ou solveurs spécialisés ne deviennent des dépendances que pour une réalisation concrète qui les exige. Une représentation de l'expression peut suffire à la consultation; la science ne se réduit pas à un AST.

### Dynamiques, invariants et tests de modèles finis

Les équations du §5 (évolution de T, identité, réceptivité, intégrale de feedback) peuvent être étudiées via systèmes d'équations différentielles finis, quadrature/convolution, bruit simulé si loi et corrélations connues. Pour l'intégrale sur passé infini, une fenêtre finie est une approximation : documenter noyau, conditions d'intégrabilité et contribution de la queue; ne pas choisir une fenêtre universelle. Pour une EDP, préciser domaine, conditions aux limites et opérateur spatial avant discrétisation; pour SDE, méthode adaptée et convergence selon notion choisie, non un simple solveur ODE. Calculer le produit scalaire, la norme et l'entropie avec outils existants une fois les opérandes définis; l'information de Fisher demande une famille probabiliste paramétrée et une notion d'information précisée. Un estimateur sur un modèle particulier n'est pas une preuve d'augmentation monotone de l'information TL.

Examiner séparément la mesure sur les potentiels, la conservation de l'identité de base et les bandes de réceptivité. Les projections finies ou modèles paramétriques doivent indiquer domaine, hypothèses, convergence ou défaut de connaissance, et ne pas transformer un échec d'estimation en échec scientifique du Disciple.

## 3. Couverture contractuelle

Préfixe TLC-FC-01-DISCIPLE-. Les 10 contrats sont structural_only et preserved_unresolved.

| Suffixes | Obligation actuelle | Traitement candidate |
|---|---|---|
| 001,006 | Admissibilité de contraintes/invariants | Validation des références, pas assertion de vérité |
| 002 | Définition séparée provisoire | Descripteur, dépendance au Maître seulement symbolique |
| 003,005 | Préparation dynamique/équation différée | Préparation déterministe, refus d'exécution |
| 004,007,010 | Dynamique, invariant, état bloqués | Descripteur conservant les blockers, sans transition inventée |
| 008 | Opérateur structurel | Descripteur et refus de l'appliquer |
| 009 | Enveloppe composite parent | Références ordonnées exactes, 31 tokens ouverts, deux sous-symboles opaques du Maître, neuf features Disciple dépendants, pas d'effet scientifique |

Le 009 doit rester un parent unique; les huit composantes du modèle et les vues de D10 ne sont pas ses huit champs runtime. Une dépendance symbolique au Maître n'est pas une dépendance d'exécution sur son code. Les 10 opérations ont des comportements structurels vérifiables maintenant. Ce constat n'interdit pas l'étude d'une véritable réalisation des dynamiques en parallèle; il interdit de déclarer conforme une transition non autorisée. Proposer une évolution normative une fois les espaces, opérateurs, preuves et oracles déterminés.

## 4. Appartenance et réutilisation

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Identité d'individu/rôle, représentations et enveloppe composite; raccord des états, acquisitions et conditions scientifiques. Réutiliser shared, ne pas créer un type C++ par formule. |
| 02 Runtime | Préparation/refus des opérations, contexte, activités, gestion des effets externes. Trajectoire scientifique dans domaine/opérateur approprié, pas dans scheduler. |
| 03 Python | Façade de constitution et consultation, composition des fonctions et modèles fournis, exposition d'observations, sans seconde science. Le modèle ou entraînement PyTorch/JAX reste externe. |
| 04 Data | Références et ownership des ressources, espaces et représentations compatibles, conversion déclarée. État scientifique distinct de paramètres du modèle. |
| 05 Conformance | Tests des 10 contracts et oracles indépendants, cardinalité/ordre du parent, refus, comparaison de réalisations finies et convergence. |
| 06 Performance | Mesurer coût des produits, éviter matérialisation tensorielle et copie de modèles, appels et historique. |
| 07 Build | Même moteur/packaging; backends facultatifs si prouvés nécessaires. |
| 08 DX | Exemples de trajectoires et changement de modèle sans changement automatique d'identité, distinction apprentissage classique/acquis TL. |

Réutilisations candidates : primitives partagées de références, collections et provenance; C++ standard et types Python usuels; algèbre numérique NumPy/SciPy ou backend du développeur; [torch.func](https://docs.pytorch.org/docs/stable/func.api.html) pour produits Jacobien-vecteur et transformations de fonctions compatibles; [solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) uniquement pour ODE bien définie. Une adaptation à JAX/TensorFlow est envisageable selon capacités disponibles. Ni moteur différentiel universel ni dépendance obligatoire à PyTorch. Les méthodes de continual learning, d'apprentissage informé et de différentiation peuvent soutenir des activités sans définir les acquis TL.

Dépendances de design à reprendre : individu, Maître, Communauté, objets, relations, évaluation-régulation, mémoire, temps, contexte, identité, Pratique, Expérience vécue, cohorte et relais.

## 5. Cas à éprouver

Deux Disciples partageant un modèle; changement de ressource sans perte d'identité; potentiel représenté par sous-espaces finis et erreur de projection; composition de fonctions avec dimensions incompatibles; conservation exacte d'une enveloppe et refus de transition; dynamique discrète testée sur un cas analytique connu; relation à un Maître symboliquement non résolue. Examiner séparément les preuves de changement de représentation, de modification informatique et de transformation TL. Aucun test réalisé. Les acceptances seront examinées individuellement à la qualification des travaux.
