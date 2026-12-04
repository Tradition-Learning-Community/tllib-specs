# Lot 1.2 — Matrice de rapprochement, arbitrages et épreuves

[Étude principale](02_REPRESENTATIONS_MATHEMATIQUES_EXPRESSIONS_FONCTIONS_OPERATEURS.md). Les identifiants AF12 et AF12-T sont des repères de conception, pas de nouveaux contrats. Aucun test exécuté.

## 1. Entrées effectivement rouvertes

Fiches individuelles dans [etudes_appartenance_et_realisation](../../etudes_appartenance_et_realisation/README.md), version `4c9e2883f0361907c7dcb718dddbea45b3375784`. Les 55 fiches ci-dessous ont été récupérées ; lecture ciblée des tableaux de réalisation, dépendances et passages pertinents, non vérification exhaustive de toutes leurs références. Les deux fiches Capacité/Compétence ont été rouvertes pour approfondissement. Les README de méthode et la matrice 1.1 restent le cadre de continuité.

| Groupe | Fiches (chemin relatif à la racine des études, extension .md) | Rapprochement transmis |
|---|---|---|
| 01 | entities/MAITRE, DISCIPLE, COMMUNAUTE | Fibrés, espaces, projections, graphes, dynamique, feedback |
| 02 | objects/MESSAGE, PRINCIPE, VALEUR, VERTU, CAPACITE, COMPETENCE, PRATIQUE, EXPERIENCE_VECUE | Expressions, prédicats, ordres, actualisation, RHS, rappel |
| 03 | relations/RELATIONS_30 | Compositions hétérogènes, relations non réductibles à matrices, références d'opérations |
| 04 | structures/COHORTE, GENERATION, CASCADE | Profils, distances, spectres, agrégats, noyaux et graphes |
| 05 | evaluation_regulation/EVALUATION, REGULATION | Mesures, poids, feedback, RHS et corrections |
| 06 | robustesse_equite/ROBUSTESSE, EQUITE | Perturbations, graphes, distributions, comparaisons et contraintes |
| 07 | dimensions_complementaires/TEMPORALITE, MEMOIRE, CONTEXTE, CULTURE, IDENTITE, REFLEXIVITE, FINALITE | Métriques, opérateurs, histoires, prédicats, gradients, optimisation |
| 08 | tradition/DEVELOPPEMENT_TRANSFORMATIONS, CONTINUITE, EXPANSION, INSTITUTIONNALISATION, DERIVE_CORRECTION, FIDELITE | Transformation, graphes, compatibilité, sélection, propriété et preuve |
| 09 | cycle_transmission/INITIATION, IMPREGNATION, GUIDAGE, INCORPORATION, INTEGRATION, VALIDATION, AUTONOMISATION, PIPELINE_ET_TRANSMISSION_SECONDAIRE | Cosinus, réceptivité, convolution, agrégats, opérateurs et conditions |
| 10 | fondements_transversaux/HUIT_DIMENSIONS, INVARIANTS, DYNAMIQUES, THEOREMES | Calculs communs, hypothèses, propriétés et limites de simulation |
| 11 | low_data/NOYAU_GENERATIVITE_COMPRESSION, TRANSMISSION_REDONDANCE_BRUIT, APPRENTISSAGE_INFORME_ET_REEMPLOI, FRUGALITE_CALIBRATION_EXPERIMENTATION | Projection, reconstruction, recherche, filtrage, frugalité |
| 12 | etudes_transversales/ARTEFACTS_ET_LIVRE_SACRE, CADRE_PRATIQUE, RITES_ET_RITUELS, VOIES_MATURATION, MISSION_ET_CONSTITUTION, PARCOURS_SYSTEME_TL, INTERACTIONS_COMPOSITION_SIMULATION | Sélection, expressions, capacités de passage, produit fibré fini, composition, simulation |

Design rouvert directement : [Interactions/Composition/Simulation](../../conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), en particulier IC-01–05 ; [Principe individuel](../../conception/objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), représentation d'un seul tenant. Les lectures 1.1 sur R-01/R-02 restent valables. Aucun retour au PDF.

## 2. Vérification ciblée des contrats et registres

Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`. Les 14 contract.json ci-dessous ont été directement récupérés et leurs obligations, interdictions, conditions et étapes examinées. Préfixe TLC-FC ; lien de base [handoff/features](https://github.com/Tradition-Learning-Community/tllib-specs/tree/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/features). Les autres contrats sont connus via les fiches, non revérifiés individuellement.

| ID | Frontière vérifiée | Action candidate (pas une révision effectuée) |
|---|---|---|
| 16-COHORT-001 | 12 coordonnées ordonnées, contradiction dimensionnelle conservée | Conserver profil et contrôles, réviser composition incohérente |
| 16-COHORT-002 | Euclidienne + cosinus ; pas d'imputation, normalisation ou défaut à norme nulle | Mutualiser norme/dot et gardes ; conserver formule et obligations |
| 16-COHORT-004 | Pas de géométrie, de centres, de solveur ni de distance numérique | Adapter vers distance définie sur modèle concret, après révision ; conserver trace |
| 16-COHORT-007 | A carrée, degrés, D, L, spectre, lambda2 et distances fournies | Mutualiser calculs graphes, valider conventions, ne pas inventer distance |
| 05-DYNAMICS-004 | Signal/noyau opaques ; intégrale non évaluée ; aucune convergence | Déplacer part documentaire si utile ; concevoir exécution sur modèle défini distinctement |
| 23-MEMORY-004 | Exponentielle exacte ; normes définies ; pas de calibration | Conserver formule, réutiliser opérations numériques |
| 23-MEMORY-007 | m+1 coefficients et dérivées-convolutions fournis | Mutualiser réduction ; étudier dérivées/convolution calculables pour modèles définis |
| 08-PRINCIPLE-002 | AST fixe, 3 inconnus, aucun solveur | Mutualiser construction/trace ; séparer opération d'évolution disponible et réviser si utile |
| 12-COMPETENCIES-004 | 5 références ordonnées, Capacités documentaire non runtime, pas de trajectoire | Mutualiser validation ; ne pas bloquer les RHS indépendants |
| 13-PRACTICE-003 | 4 payloads ordonnés, sérialisation, pas de solveur | Mutualiser descripteurs et explorer termes compatibles avec Compétence |
| 20-ROBUSTNESS-023 | Produit de quantités spectrales finales ; interdit calcul eigen/graphes | Réviser frontière pour réemploi du calcul commun lorsque données et convention disponibles |
| 33-LOW-DATA-ARCHITECTURE-008 | J_sel, correction/isométrie manquants | Séparer sélection et reconstruction expérimentales de la minimalité non établie |
| 34-TRANSMISSION-LIFECYCLE-027 | Projections, vecteurs, normes fournis ; aucun epsilon par défaut | Réemployer calcul d'affinité, garder projections et conditions de source |
| 29-GENERATIONAL-PROPAGATION-020 | Ratio de densité, n>=2 | Conserver garde et formule, réutiliser réduction/comptage pertinent |

Registres directement examinés (même snapshot) :
- [algorithms/cohort/001](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/cohort/TLC-FC-16-COHORT-001/algorithm.yaml) et [004](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/cohort/TLC-FC-16-COHORT-004/algorithm.yaml) : validation structurelle et garde de non-exécution, pas de calcul de fibré ou géodésique.
- [algorithms/dynamics/004](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/dynamics/TLC-FC-05-DYNAMICS-004/algorithm.yaml) : signal, noyau, paramètres et deux objets distincts ; [math-contract](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-05-DYNAMICS-004/contract.yaml) : TLC-PA-...-001 est une hypothèse d'ingénierie provisoire, alternatives explicites de types concrets/évaluateur/lowering. C'est une frontière révisable.
- [algorithms/competencies/004](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/competencies/TLC-FC-12-COMPETENCIES-004/algorithm.yaml) : prérequis vides, Capacités documentaire, pas de calcul. [algorithms/robustness/023](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/robustness/TLC-FC-20-ROBUSTNESS-023/algorithm.yaml) : consomme quantités fournies ; pas de solveur eigen inventé.
- [math-contracts/cohort-004](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-16-COHORT-004/contract.yaml) : TLC-UR-COHORT-002/003/004 et géométrie absente. [math-contracts/low-data-008](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-33-LOW-DATA-ARCHITECTURE-008/contract.yaml) : TLC-UB-LDA-022–029 (objectif, compromis, méthode, existence/unicité, correction, métrique, preuve).
- [domain-preparation/capacities/dependency-audit.yaml](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/domain-preparation/capacities/dependency-audit.yaml) et contract-plans.yaml : préparation avec dépendances Relations/Valeurs/Vertus, symboles ZPD, Phi(F), V ; les identifiants de préparation CAP ne sont pas les IDs finaux CAPACITIES. Ne pas traiter une préparation comme un plan runtime normatif.

Produit `ee41bfcb73621f297c805ae0249d5fd5dc535204` : [ArrayView](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/core/array_view.hpp), [tests](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/tests/array_view_test.cpp), [providers](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/providers/provider.hpp), [shared](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/shared/contracts.hpp), [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARCHITECTURE.md). Lecture ciblée des interfaces, aucun build.

## 3. Alternatives et dépendances candidates

| Alternative | Arbitrage candidat |
|---|---|
| Classe native pour chaque espace, fibré, foncteur ou opérateur | Écarter comme principe ; spécialiser seulement lorsque des usages l'exigent |
| Tout convertir en tenseur dense | Écarter ; contenus symboliques, graphes, références et ressources externes légitimes |
| Tout déclarer opaque et exiger les valeurs finales | Écarter comme produit général ; conserver opacité là où elle est utile, calculer localement ce qui est défini |
| AST obligatoire pour chaque fonction ou propriété | Écarter ; référence, callable ou expression externe selon opérations |
| Moteur symbolique, géométrique, stochastique autonome par domaine | Non justifié ; qualifier mécanismes partagés et outils spécialisés optionnels |
| Un provider par opération scalaire | Non justifié ; distinguer calcul local, capacité extérieure et port d'invocation |
| Un seul cosinus pour tous les usages | Partager calcul si compatible ; conserver domaine, projections et conditions distinctes |
| Réutilisation d'un spectre pour tout graphe | Écarter ; révision, convention, précision et population doivent coïncider |
| Une récurrence pour toute mémoire | Écarter ; équivalence ou erreur de modèle à justifier |
| Contraintes TL toutes converties en pertes | Écarter ; conditions fortes, prédicats, optimisation, preuves et décisions diffèrent |
| Tout résoudre avant d'offrir une opération | Écarter ; sous-opérations définies indépendamment et révision ciblée |
| Réalisation simple qui dépasse le contrat actuel | Admettre comme proposition révisable testable, jamais déclarer conforme avant révision |

Dépendances de calcul à qualifier au chantier 2 : données/forme/espace → opérations scalaires et réductions → norme/dot/distance ; références/relations → vue graphe → degré/Laplacien → spectre ; fonction/noyau + histoire/temps → convolution/quadrature/récurrence ; domaine + expression/callable + dérivabilité → dérivée/gradient ; objectif + contraintes + domaine + opérations de recherche → optimisation ; sortie d'un calcul + conditions/provenance → examen TL. Ces flèches ne sont ni un graphe de compilation arrêté, ni une obligation de disponibilité universelle. Une valeur fournie et validée peut éviter le recalcul ; une dépendance documentaire ne devient pas dépendance technique.

## 4. Épreuves discriminantes à préparer

| Cas | Situation | Résultat attendu |
|---|---|---|
| AF12-T01 | Profil Cohorte de 12 coordonnées puis profil de 81 | 12 admises selon 001, 81 rejetées ; pas de produit tensoriel imposé |
| AF12-T02 | Deux profils identiques non nuls | Distance 0, cosinus 1 à tolérance numérique justifiée |
| AF12-T03 | Profil nul pour cosinus | Erreur selon contrat, aucun epsilon/default |
| AF12-T04 | Deux espaces de même dimension mais bases non correspondantes | Pas de comparaison sémantique sans passage défini |
| AF12-T05 | Produit de blocs vs produit tensoriel réel | Ne pas assimiler ; vérification des opérations exigées |
| AF12-T06 | Produit fibré fini avec projections explicites et paires incompatibles | Seulement paires de même image ; pas de propriété géométrique inférée |
| AF12-T07 | Relation non fonctionnelle d'un Principe | Possibilité de plusieurs résultats admissibles ; pas de choix forcé |
| AF12-T08 | Même propriété portée par expression ou callable compatible | Même observation dans le domaine testé ; pas de preuve générale inférée |
| AF12-T09 | Principe d'évolution 08-002 sans domaine ni état initial | AST conservé ; exécution de cette équation non autorisée |
| AF12-T10 | Témoin existentiel trouvé vs recherche incomplète sans résultat | Témoin distingué de l'absence établie et de l'attribution de Capacité |
| AF12-T11 | Composition f puis g avec sorties incompatibles | Refus ou conversion explicite justifiée ; pas de broadcasting |
| AF12-T12 | f et g non commutatives | Ordre de composition conservé |
| AF12-T13 | Opérateur d'activité avec effet et fonction pure identique en sortie | Pas de cache ou répétition automatique de l'acte |
| AF12-T14 | Somme de contributions de types hétérogènes | Pas d'addition sans espace compatible |
| AF12-T15 | Pondérations somme nulle ou ensemble vide | Garde pertinente, résultat non inventé |
| AF12-T16 | KL sur supports incompatibles, facteur nul | Respect du domaine et résultat/erreur spécifié, pas de clamp arbitraire |
| AF12-T17 | Graphe complet non orienté à 3 sommets poids 1 | Degrés 2, L de diagonale 2 et hors-diagonale -1, spectre 0,3,3 pour L non normalisé |
| AF12-T18 | Graphe déconnecté dans modèle symétrique défini | lambda2=0 pour L approprié ; aucune qualification globale inférée |
| AF12-T19 | Même graphe, Laplaciens normalisé et non normalisé | Résultats distingués, cache non interchangeable |
| AF12-T20 | Graphe modifié après calcul spectral | Pas de réemploi du résultat périmé |
| AF12-T21 | Densité de 3 arcs sur 3 sommets orientés sans boucle | 0,5 ; n<2 refusé selon 020 |
| AF12-T22 | Distance de profil disponible, géométrie typologique absente | Calcul 002 indépendant ; 004 non évalué sans révision/autorisation |
| AF12-T23 | Fenêtre historique complète vs partielle | Pas d'intégrale historique exacte revendiquée sur trace tronquée |
| AF12-T24 | Noyau exponentiel défini et échantillonnage compatible | Comparer récurrence candidate à référence quadrature, préciser erreur |
| AF12-T25 | Noyau adaptatif état/gradient | Pas de substitution par filtre stationnaire sans conditions |
| AF12-T26 | Même RHS de réceptivité candidat dans deux usages | Comparer signatures, coefficients et résultats ; qualification d'admission distincte |
| AF12-T27 | Calcul d'un RHS puis intégration | Résultats et erreurs séparés, aucun effet réel implicite |
| AF12-T28 | Descripteur Compétence 004 sans runtime Capacités | Validation structurelle indépendante ; pas de trajectoire annoncée |
| AF12-T29 | J_sel absent, objectif expérimental fourni séparément | Recherche limitée documentée ; pas de minimalité de noyau revendiquée |
| AF12-T30 | Optimisation avec plusieurs minimisateurs | Pas d'unicité ou de choix arbitrairement attribué à TL |
| AF12-T31 | Vue CPU stridée et représentation de rang supérieur | Garanties ArrayView actuelles respectées ; autre représentation adaptée, pas support général prétendu |
| AF12-T32 | Graphe creux et dense de même convention | Comparer résultats, mémoire et coût total incluant conversions |
| AF12-T33 | Suppression d'une copie de support vs suppression d'un support scientifique distinct | Optimisation technique séparée de l'épreuve de robustesse/fidélité |
| AF12-T34 | Deux valeurs égales mais révisions/contextes différents | Cache seulement si validité établie ; pas d'identité scientifique par valeur |

Les cas reprennent des oracles analytiques déjà proposés dans les fiches (notamment Cohorte et Génération) et les complètent par des discriminants de consolidation. Ils ne prétendent pas remplacer les acceptances actuelles ni créer des seuils scientifiques.

## 5. Décisions à instruire ensuite

AF12-01–07 : voir étude principale. Conserver les formules et gardes effectivement utiles ; mutualiser calculs et validation ; adapter représentations ; déplacer les obligations purement documentaires vers données/outillage lorsque la consultation n'exige pas une opération autonome ; réviser les frontières qui imposent inutilement des valeurs finales externes ; isoler les vraies questions de science. Aucun retrait définitif n'est décidé. Chantiers 2–4 : catalogue, alternatives et choix ; 1.3–1.6 : interfaces de ressources, effets, évaluation, histoires. Pas de dépendance externe nouvelle, pas de modification normative.
