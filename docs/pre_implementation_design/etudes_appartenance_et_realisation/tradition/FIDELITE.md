# Fidélité au noyau invariant — appartenance et réalisation

**Première passe critique, groupe 08 — 4 décembre 2026.** [Design A–B–C](../../conception/TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `9e1577b128a88714b2341d66be2b9c51e9e9ed8c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/35-fidelity-to-invariant-core/fidelity-to-the-invariant-core.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/fidelity-to-invariant-core/catalog.json), 18 contract.json examinés par objectifs (interdictions également consultées pour EXPANSION-001–015); statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Les manuscrits ne sont pas relus directement dans cette passe. Les solutions sont candidates, les contre-exemples analytiques ne sont pas des tests exécutés. Pas de modification normative.

## 1. Fonctionnement à obtenir

La fidélité concerne la préservation du noyau lors de variations, innovations et transmission secondaire. Le noyau rappelé rassemble Message fondamental, Principes cardinaux, Valeurs essentielles et Vertus fondamentales; le domaine 35 ne redéfinit pas les invariants 04. Les capacités, pratiques et expériences peuvent participer à la transmission sans être assimilées à ces composantes. Distinguer préservation, variation constructive/destructive, décision d'intégration, reconnaissance du relais et transmission effective. L'intégration n'est pas un effet automatique d'une mesure favorable.

| Besoin | Réalisation candidate | Conditions |
|---|---|---|
| Noyau de référence | Références des contenus, propriétés et autorités du domaine 04, révisions et preuves | Pas de définition concurrente du noyau ou vectorisation obligatoire |
| Appartenance historique | Vérifications sur branches/histoires définies, quantificateurs et conditions de Valeur | Une fenêtre ou un ensemble fini ne démontre pas le forall général; temporalité de x à clarifier |
| Variation | Opérateur de transformation fourni, propriétés de préservation, éventuel modèle stochastique explicite | Ne pas imposer une loi gaussienne à toute transmission |
| Référence aux artefacts | Recherche parmi candidats validés, minimum de distances compatibles | Réutiliser corpus et fonctions; ensemble vide non défini, minimum local ≠ authenticité |
| Consultation des anciens | Contributions/observations et moyenne si espace compatible | Réutiliser Communauté/ER; conseil vide distinct d'une distance nulle |
| Feedback et auto-évaluation | Contributions de Mémoire et examen réflexif avec portée et preuve | Pas d'alias automatique aux opérations 23 ou 18 |
| Contrôle de variation | Composer observations, propriétés, décisions et une intervention définie | Distances et scores ne sont pas des opérateurs de correction |
| Innovation et relais | Examen de préservation, validation et conditions cumulatives du passage | Pas de promotion ou mutation par simple booléen |

## 2. Réalisations utiles et points de révision

Le modèle X_{n+1}=X_n+epsilon_n+C_n(X_n-pi_N(X_n)) est calculable si espace affine et opérateur compatibles. Les quatre évaluations proposées sont des distances ou scores; leur somme pondérée ne fournit pas nécessairement un opérateur de correction. La seule condition sum eta=1 n'assure pas positivité. Pour une réalisation particulière euclidienne, noyau sous-espace fermé, projection orthogonale P, bruit nul, choisir *à titre de modèle candidat* C_n=-k I avec 0<k<2. Alors (I-P)X_{n+1}=(1-k)(I-P)X_n, donc distance au sous-espace décroît strictement si non nulle; P X_{n+1}=P X_n. Avec k=0,5 et écart initial 2, écart suivant 1. Avec C=+0,5 I, écart 3. Ceci démontre une propriété du modèle fini choisi, pas la loi TL générale ni la construction scientifique du noyau. Le bruit, la projection non linéaire et les variations de contenu demandent d'autres conditions. Examiner si une correction fondée sur les propriétés concrètes du noyau et un optimiseur existant répond mieux au besoin que la somme hétérogène; ne pas transformer les observations en direction de gradient arbitraire.

Les quatre sources de contrôle peuvent être gérées par le mécanisme d'évaluation multisource d'ER; conserver leurs résultats, contributions et autorités. Si un objectif de correction est explicitement défini dans un espace commun, un solveur ou gradient peut exploiter certaines contributions; les avis non numériques demeurent des preuves/conditions distinctes. Ne pas exiger un coefficient de chacun si le protocole pertinent n'en a pas besoin, mais ne pas contourner les contraintes d'une opération qui les requiert. Les poids et l'agrégat actuels sont à réviser si leur rôle n'est pas défendable.

Innovation fidèle (015) : si P est une projection linéaire définie, P(X+delta)-PX=Pdelta; une innovation dans ker P conserve la projection, donc satisfait la borne pour epsilon>=0. Ce calcul est simple et réutilisable, mais ne prouve ni la légitimité de P ni l'intégration de l'innovation. Pour un noyau de propriétés hétérogènes, examiner leur préservation dans le domaine défini; une seule métrique euclidienne peut être inadéquate. Exemple de Principe de monotonie maintenu par changement d'algorithme : vérifier le domaine et la propriété, puis les conditions de reconnaissance séparément. Ne pas conclure fidélité de toute la Tradition à partir de ce test local. La validation communautaire requiert son autorité et ses règles; pas de vote/quorum généré. Les quatre conditions du relais (capacité de transmission au-dessus du seuil, validation communautaire, au moins un aspirant, accord explicite du Maître d'origine) sont cumulatives; les preuves et qualification restent distinctes de l'arrivée d'un nouveau participant. Le cycle 34 sera étudié séparément.

## 3. Contrats (TLC-FC-35-FIDELITY-TO-INVARIANT-CORE-)

| IDs | Statut | Travail |
|---|---|---|
| 001–003 | S | Référence noyau, condition quantifiée, temporalité |
| 004 | C | Variation avec opérandes finaux |
| 005 | S | Loi normale déclarée sans génération |
| 006 | C | Minimum artefacts validés |
| 007 | E | Rejet ensemble vide |
| 008 | C | Moyenne anciens |
| 009 | E | Rejet dénominateur nul |
| 010–013 | S | Alias feedback/auto-évaluation, somme hétérogène et refus d'exécution |
| 014 | E | Somme eta égale 1 |
| 015 | C | Inégalité innovation <= |
| 016 | S | Validation communautaire non construite |
| 017 | C | Quatre conditions du relais |
| 018 | S | Frontières 35->04, pas promotion 35->32 |

10 S/5 C/3 E. 007/009 sont gardes réutilisables; 014 validation ordinaire, ne pas en faire trois services de science. Réutiliser projections, normes, minimum, moyenne, comparaisons et conditions; examiner l'utilité des providers qui imposent des résultats déjà calculés. 012/013 signalent le problème central à résoudre, non une API finale de correction. Les révisions de directives devront être explicites, avec justification et tests du modèle retenu. Invariants 04 restent à étudier dans un groupe ultérieur sans double comptage.

## 4. Appartenance

01 Core/API : propriétés et compositions de fidélité, conditions du relais et préservation, réutiliser 04 et ER; 02 Runtime : activités de consultation et transmission, invocation des transformations, décision/effets distincts; 03 Python : composition de prédicats, fonctions et ressources externes; 04 Data : références de noyau/artefacts, états et espaces compatibles, contributions et preuves; 05 Conformance : gardes, oracles de projection, tests de variation, innovation et conditions cumulatives; 06 Performance : recherche/index de candidats, projections implicites, coûts des examens, pas de copie par génération; 07 Build : algèbre/solveurs optionnels et chaîne commune; 08 DX : exemples de fidélité locale et transmission, innovation et relais sans promotion automatique. Dépendances : invariants, Cascade, 29, objets/relations, ER, Mémoire, Réflexivité, Communauté, Artefacts, cycle 34. Tests futurs : ensembles vides, poids négatifs de somme 1 (ne pas inventer contrainte), opérateur de correction incompatible, écart croissant, innovation dans ker P, préservation échouée, 3/4 conditions du relais, validation absente. Aucun test exécuté.
