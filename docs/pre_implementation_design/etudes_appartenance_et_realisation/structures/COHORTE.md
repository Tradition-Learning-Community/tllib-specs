# Cohorte — appartenance et réalisation

**Première passe critique, groupe 04 — 4 décembre 2026.** Design au commit `5f164e22cb71c192a01cad082f652ed55f3c6e9e`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Sources : [design](../../conception/structures/COHORTE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/16-cohort/cohort.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/cohort/catalog.json), 17 contract.json (objectifs de toutes les opérations, lecture ciblée des contraintes) et statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode](../README.md), [entités](../entities/README.md), [objets](../objects/README.md), [relations](../relations/RELATIONS_30.md). Les manuscrits ne sont pas relus intégralement dans cette passe; les références théoriques sont celles des études de conception et des fichiers mathématiques examinés. Les propositions sont à valider, non des modifications des contrats.

## 1. Fonctionnement à obtenir

Une Cohorte organise un collectif de Disciples et ses relations d'apprentissage entre pairs. Ni quatrième entité, ni batch de données, ni génération, ni ensemble automatique des Disciples d'un Maître. Permettre les arrivées, départs, chevauchements, liens à plusieurs Maîtres et activités communes sans progression synchronisée. Un groupe candidat peut exister informatiquement avant qualification complète. Réutiliser le gestionnaire d'identités, participations et relations du groupe précédent; ne pas recopier les états des Disciples.

Le quintuplet (D,R,circle,sim,G) est un guide de fonctions et de représentations. D = membres référencés; R = liens d'apprentissage entre pairs; circle = collaboration; sim = équivalence; G = graphe pondéré avec V=D. Une vue de graphe peut être produite à la demande, à partir des relations pertinentes et de poids dont la provenance est connue. Ni R ni sim ne sont automatiquement les arêtes de G.

## 2. Réalisations computationnelles candidates

| Besoin | Réalisation simple et utile | Conditions / réutilisation |
|---|---|---|
| Profil de douze traits | Tableau de 12 scalaires ordonnés ou vue d'une représentation existante; quatre groupes de trois coordonnées | Le produit tensoriel écrit dans maths donnerait 81 dimensions. Pour le produit, préférer la représentation de 12 coordonnées explicitement demandée par 001, sans calcul tensoriel. Proposer de remplacer la directive contradictoire par un produit cartésien de quatre triplets (ou somme directe avec bases appropriées) après revue scientifique. |
| Six archétypes et hybrides | Matrice 6×12 de centres fournis, combinaison convexe par produit matrice-vecteur | Pas six classes de Disciples ni classification forcée. Si centres et métrique définis, estimer les coefficients par moindres carrés contraints au simplexe; vérifier identifiabilité, résidu, stabilité, pas d'interprétation automatique des traits. |
| Distance euclidienne/cosinus | Normes, produit scalaire, réduction sur 12 coordonnées | Réutiliser math standard, Eigen/NumPy si présents; aucun moteur de géométrie nécessaire. Norme nulle: cosinus non défini. |
| Distance typologique | Pour six types fixes, table symétrique de distances fournie si validée; chemin minimal sur géométrie discrète justifiée ou géodésique d'un modèle fini défini | Une table arbitraire, distance euclidienne ou softmax n'est pas la géodésique source. Une approximation peut être retenue avec domaine et erreur mesurés. |
| R, sim, collaboration | Associations typées, partition locale ou relation d'équivalence explicitée, opérateur/callback de collaboration | Union-find uniquement si l'équivalence est réellement celle des classes et les modifications compatibles; affinité non transitive n'est pas une équivalence. La loi circle : D×D -> D exige un résultat qui représente bien un Disciple, non un nouveau modèle automatiquement. Si le besoin réel est une activité collaborative avec résultats multiples, instruire une interface d'activité plus adéquate et la révision du contrat de fermeture; pas de réduction associative arbitraire. |
| Graphe G et topologie | Liste d'adjacence, index de relations ou matrice creuse dérivée; degrés, Laplacien, chemins et valeurs propres | Réutiliser SciPy/Boost.Graph si utiles; distinguer poids d'intensité et coût de chemin. Pour un graphe non orienté, symétrique, poids non négatifs et n>=2, lambda2>0 correspond à connexité; ne pas imposer ce résultat aux graphes orientés sans convention. |
| Diversité et cohésion | Entropie, moyenne/espérance fournie, ratio spectral et produit scalaire | 005/008 évaluent des termes fournis. Respecter conventions zéro, populations, dénominateurs et bornes. Le passage de profils hybrides aux proportions est à définir. |
| Dérive des traits et proportions | Vecteurs de 12 et 6 coordonnées, matrices de taux, fonctions RHS | 009/011 calculent le RHS, pas une intégration. Pour simulation, réutiliser intégrateur existant avec coefficients et conditions. |
| Intelligence, synergie, émergence | Sommes pondérées, produits et comparaisons; fonctions d'évaluation composées | Les opérandes scientifiques doivent être caractérisés; une moyenne de scores ML ne les fournit pas par défaut. |
| Robustesse, efficacité, santé | Gradient/Hessien si fonction différentiable, optimisation sur domaine défini; sigmoïde stable, produit Hadamard et alertes | Réutiliser AD et algèbre; pas de différentiation de propriétés non numériques. Santé n'est pas un score normalisé. |

### 2.1 Choix de modèle, stabilité et coût

La formule de cohésion contient 1/|D| : à proportions et ratio spectral constants, elle diminue avec le nombre de membres. Ne pas supprimer ce facteur silencieusement; comparer sa pertinence sur petites et grandes Cohortes avant d'en faire un seuil produit. La condition 014 de strictes inégalités est différente de l'intervalle de 008 et des alertes 017; préserver les frontières.

Pour les six proportions, la somme des RHS de 011 n'est pas identiquement nulle sans contraintes sur les taux. Une intégration peut donc quitter le simplexe. Ne pas clipper/renormaliser chaque étape pour prétendre résoudre l'équation; instruire des taux conservatifs, ou distinguer un modèle de nombres d'individus et la normalisation des proportions. Vérifier positivité et conservation sur un exemple. La Fokker–Planck à 12 dimensions ne justifie pas une grille dense (coût exponentiel). Une simulation de particules d'une SDE explicitement compatible, ou un modèle réduit, peut être plus économique; préciser diffusion, conditions aux limites, régularité, taille d'échantillon et observables comparées. Ne pas inventer un bruit ou déclarer convergence à partir d'une trajectoire.

Exemple analytique proposé (pas test exécuté) : trois membres, graphe complet non orienté à poids 1, profils distincts mais fournis. L a diagonale 2 et hors diagonale -1, spectre (0,3,3). Si p=(1/3,1/3,1/3,0,0,0), la cohésion source vaut 2/9; ce calcul n'établit ni synergie ni qualité de la Cohorte. Un graphe déconnecté de même population donne lambda2=0. Réutiliser ces oracles simples pour les primitives et les tests de composition, pas pour calibrer des seuils.

## 3. Contrats et travaux réellement utiles

Préfixe TLC-FC-16-COHORT-. Statuts vérifiés dans l'index.

| ID | Statut | Travail et orientation |
|---|---|---|
| 001 | S | Profil de 12 coordonnées, ordre et domaine réservé; validateur commun |
| 002 | E | Distance euclidienne et cosinus; norme/dot réutilisés |
| 003 | C | Six vecteurs et coefficients non négatifs de somme 1; combinaison convexe |
| 004 | S | Distance géodésique et géométrie manquante; étudier modèle fini ou table validée plutôt qu'un descripteur sans usage |
| 005 | C | Entropie + coefficient × distance typologique attendue fournie |
| 006 | S | Quintuplet, graph vertex set = D; gestion d'instances au-delà de la déclaration |
| 007 | C | Degrés ligne, D, L, signe lambda2 et diamètre des distances fournies; aucune construction de distance présumée |
| 008 | C | Cohésion par opérandes spectraux et typologiques, intervalle fourni |
| 009 | E | Dérive alpha(mu_M-t)+beta(E_pairs-t) |
| 010 | S | Fokker–Planck, stationnarité, potentiel et réserves; étudier un simulateur approprié séparément |
| 011 | E | Six RHS de proportions; pas d'intégrateur imposé |
| 012 | C | Spectre Jacobien à parties réelles négatives, connexité et diversité dans zone |
| 013 | C | Intelligence et synergie à partir de termes fournis |
| 014 | C | Conjonction des trois strictes conditions d'émergence |
| 015 | S | Robustesse, domaine de perturbation et dérivées à préciser |
| 016 | C | Sigmoïde de formation de liens, efficacité affine et Hadamard |
| 017 | C | Produit de santé et quatre alertes; aucune normalisation |

S=structural_only, E=executable, C=conditionally_executable. 17 IDs, 5 S/3 E/9 C. Il serait peu économique de créer 17 moteurs. Réutiliser primitives de validation, normes, opérations vectorielles/matricielles, graphes, agrégats et comparaisons. La science propre à TL réside dans les compositions, profils, relations, conditions et interprétations. La couche de qualification des opérandes ne doit pas se transformer en obligation pour le développeur de calculer lui-même toutes les métriques finales si tllib peut les obtenir des primitives disponibles. Proposer révision ciblée des contrats et des directives redondantes ou excessivement opaques après étude des besoins. Les opérations scientifiques sans définition complète n'empêchent pas de construire les relations et activités disponibles.

## 4. Appartenance aux huit composants et dépendances

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Composition scientifique de la Cohorte, identité, membres et propriétés; calculs et règles TL; mécanismes communs plutôt que classes natives pour chaque archétype. |
| 02 Runtime | Activités collectives et indépendantes, invocation de collaboration/properties/providers, conditions et résultats. |
| 03 Python | Façade de constitution/évolution, profils fournis, intégration des méthodes classiques de projection/estimation et activités. Une composition Python est possible si la science de référence reste unique et accessible aux deux API. |
| 04 Data | Tableaux 12/6, matrices, graphes, partitions, vues, accès aux ressources et observations; interop sans copies inutiles. |
| 05 Conformance | Oracles de distance, combinaison convexe, Laplacien, RHS et alertes; invariants, test des membres et propriétés de cohésion et simulation. |
| 06 Performance | Mesure du coût d'adjacence dense/creuse, projections et simulations; pas d'accélérateur pour un vecteur 12 sans mesure. |
| 07 Build | Chaîne existante; optionnalité d'Eigen/Boost/SciPy ou outils de simulation selon besoins; pas de framework ML obligatoire. |
| 08 DX | Constitution progressive, cohortes chevauchantes, activités non synchronisées et métriques interprétables. |

Dépendances candidates : identités d'acteurs et de rôle, références d'instance, relations entre pairs, fonctions et opérateurs, états et preuves, Mission/activités, Maître et Communauté, contexte, ER, temps. Éviter d'attendre un moteur de géométrie ou simulateur complet pour organiser une Cohorte. Cas proposés : profil 11/13, vecteur nul, proportions hybrides, collaboration non associative, graphe V != D, singleton, seuils aux bornes, départ sans effacement, chevauchement, métrique partiellement connue. Aucun test exécuté ni choix de bibliothèque définitif.
