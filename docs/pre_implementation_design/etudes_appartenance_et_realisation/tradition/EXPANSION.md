# Expansion — appartenance et réalisation

**Première passe critique, groupe 08 — 4 décembre 2026.** [Design A–B–C](../../conception/TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `9e1577b128a88714b2341d66be2b9c51e9e9ed8c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/30-expansion/expansion.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/expansion/catalog.json), 29 contract.json examinés par objectifs (interdictions également consultées pour EXPANSION-001–015); statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Les manuscrits ne sont pas relus directement dans cette passe. Les solutions sont candidates, les contre-exemples analytiques ne sont pas des tests exécutés. Pas de modification normative.

## 1. Fonctionnement à obtenir

Expansion = développement de transmissions et centres autonomes dans des contextes distincts, avec adaptation fidèle. Le graphe G_t de propagation (29) est réutilisé, pas redéfini. Un nœud d'expansion peut être transmetteur, communauté, lieu ou moment favorable; ce ne sont pas quatre nouvelles entités. Diffusion technique de fichiers et nombre de modèles ne mesurent pas en eux-mêmes l'expansion scientifique.

| Besoin | Solution candidate | Conditions |
|---|---|---|
| Nœuds et centres | Index et vues sur graphe de transmission, degré, centralité, relations et observations | Réutiliser 29 et graphes; centralité ne qualifie pas automatiquement un transmetteur |
| Densité et diffusion | Modèle spatial fini ou graphe de contextes, événements de propagation, RHS réaction-diffusion si pertinent | Coordonnées, mobilité, unités, conditions initiales et frontières à définir; pas de simulateur obligatoire |
| Traduction | Fonction de transformation fournie et vérification de propriétés du noyau | Réutiliser Message/Discours, Contexte, Culture, fidélité; pas de traduction automatique universelle |
| Adaptation de Pratique | Composer opérateurs et contraintes avec objectif défini, sélection ou optimisation sur candidats admissibles | Réutiliser Pratique, solveurs et providers de ressources; aucun texte/état optimal inventé |
| Compatibilité | Moyenne de maxima de similarités sur ensembles finis définis | Réutiliser comparateurs, projections, réductions; ensemble vide non défini |
| Polycentrisme | Somme des carrés de centralités normalisées, seuil fourni | Centralités compatibles non négatives et somme positive pour interprétation de concentration |
| Ecoles | Associations et vues de graphes, distances et comparaisons par paires | Un clustering peut proposer des groupes, ne reconnaît pas une Ecole scientifique |
| Résistance et réinterprétation | Fonctions de contexte et corrections, contrôle de propriétés | Ne pas confondre R résistance et R reproduction |

## 2. Modèles utiles et limites

Pour une grille spatiale définie, le Laplacien discret, la réaction gamma*rho*Phi-mu*rho et l'intégration d'un système fini permettent une approximation de l'équation de diffusion. Comparer à des solutions analytiques simples et vérifier positivité, stabilité, conservation appropriée et convergence selon maillage. Le modèle logistique avec résistance est différent du modèle de base; aucune assimilation. La vitesse 2 sqrt(D(gamma Phi-mu)) est une approximation de front sous conditions; le modèle linéaire seul ne garantit pas un front de propagation à vitesse constante. La quantité gamma Phi-mu doit être positive pour le critère source. Une simulation d'expansion de centres par événements et relations peut être plus utile qu'une PDE pour un système IA non spatial; elle n'est pas une réalisation exacte de cette PDE.

Exemple analytique de concentration : quatre centres avec c(v)=1 donnent H_cent=1/4, contre 1 pour un seul centre de poids non nul. Ces valeurs n'établissent pas la qualité scientifique ni le seuil de polycentrisme. Pour des centralités de graphe, réutiliser [NetworkX](https://networkx.org/documentation/stable/auto_examples/algorithms/index.html), Boost.Graph ou moyens de graphe déjà étudiés. La sélection d'une centralité et d'une communauté dépend du besoin et des propriétés du graphe; ne pas choisir un algorithme par défaut. Le nombre de centres et leur autonomie doivent rester consultables même sans métrique.

Q_trad peut être négatif (écart relatif 0,8 et pénalité contextuelle 0,5 donnent -0,3) et peut pénaliser une adaptation de forme fidèle. Distinguer distance de représentation, distance contextuelle et vérification du noyau. Si une adaptation doit préserver une propriété, examiner une contrainte explicite plutôt qu'une pénalisation qui pourrait accepter sa violation. Pour une Pratique paramétrée dans un espace fini compatible, utiliser [scipy.optimize.minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html) ou solveur existant avec contraintes. La distance noyau/contraintes n'est pas définie par d_C; une épreuve de faisabilité peut servir au besoin réel, à soumettre comme révision. Les conditions de diversification ne démontrent pas absence de schisme.

## 3. Contrats (TLC-FC-30-EXPANSION-)

| IDs | Statut | Travail |
|---|---|---|
| 001–003 | S | Nœuds, référence G_t, PDE brute |
| 004 | C | Moyenne Phi, N non nul |
| 005 | S | Population vide et régularité |
| 006–008 | C | Approximation front, égalité de projection, Q_trad brut |
| 009 | S | Réserve de plage |
| 010 | C | Conditions du transmetteur |
| 011 | S | Argmin adaptation |
| 012 | C | Faisabilité via distance fournie |
| 013 | S | PDE logistique |
| 014 | E | Somme de quatre résistances |
| 015–016 | S | Notations distinctes, relation PDE non construite |
| 017 | C | Moyenne de maxima chi |
| 018–019 | S | Gardes/provider et proportionnalité |
| 020–024 | C | Réinterprétation, contrôle de projection, H_cent, prédicat, d_E |
| 025 | S | Attribution d'écoles |
| 026 | C | Conditions de diversification |
| 027–029 | S | Seuils, absence de suffisance et frontières |

15 S/13 C/1 E. Les gardes, sommes, ratios et prédicats se mutualisent; les réserves ne nécessitent pas des services autonomes. Examiner les réalisations possibles à partir de propriétés concrètes et réviser les directives trop restrictives plutôt que demander tous les résultats calculés au développeur. 29 fixe dépendances scientifiques 04/24/29, pas 31, runtime vide; ne pas transformer ce graphe documentaire en dépendances de compilation.

## 4. Appartenance

01 Core/API : compositions et conditions TL d'expansion, traduction/adaptation et organisation des centres, mécanismes communs de références; 02 Runtime : activités de transmission/adaptation et effets, providers explicites; 03 Python : façades et composition, fonctions/solveurs externes, consultation; 04 Data : graphes, espaces, contextes, données spatiales si utiles, références et ressources; 05 Conformance : oracles de réductions, comparabilité, gardes et tests de fidélité/approximation; 06 Performance : graphes creux, agrégats et simulation ciblée, éviter calcul spatial inutile; 07 Build : réutiliser chaîne, dépendances graphes/solveurs facultatives; 08 DX : exemples de centres indépendants, traduction fidèle et limites. Dépendances de conception : relations, 29, Cascade, Contexte/Culture, Message, Pratique, ER, invariants/Fidélité. Cas futurs : N=0, radicande négatif, contexte non comparable, 4 centres, centralité totale nulle, projection préservée mais transformation non reconnue, écoles divergentes. Aucun test effectué.
