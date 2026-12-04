# Valeur — appartenance et réalisation

**Première passe, étude critique non normative — 4 décembre 2026.** Design au commit `444783fd54053494d44c5d18cb06eaf8cd319442`, handoff verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`. Sources : [étude de conception](../../conception/objects/VALEUR_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/09-values/values.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/values/catalog.json), 14 fichiers contract.json examinés; statuts confrontés à l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode R/E/A/Q](../README.md) : représenter, réaliser exactement dans un modèle défini, approximer sous hypothèses, ou approfondir une question scientifique. Toutes les propositions sont candidates, pas des API ou dépendances arrêtées.

## 1. Travail à réaliser

Une Valeur est une orientation axiologique définissable indépendamment de son porteur. Le design privilégie une application évaluative nu_i : X_i -> L_i avec ordre preceq_i (éventuellement partiel). L'orientation, son expression, son attribution à une unité, sa transmission et ses effets sont distincts. Une fonction de perte, un reward, un critère ML, un poids ou un score n'est pas automatiquement une Valeur. Le décuplet théorique doit rester intelligible, sans imposer dix attributs d'entrée.

## 2. Déclinaison du décuplet

| Composante source | Réalisation candidate | Conditions et limites |
|---|---|---|
| P noyau fondamental | Référence au Principe/noyau normatif et expression | Identité et invariance à distinguer d'une égalité syntaxique. |
| H hiérarchie dynamique | Ordre explicite sur Valeurs; DAG pour un ordre partiel fini si arêtes définies et fermeture transitive cohérente | Incomparabilité ≠ égalité; pas de classement total forcé ni score agrégé. |
| W poids décisionnel | Fonction du contexte et du temps vers [0,1] | Représentation et contrôle de borne possibles, pas de poids par défaut. |
| O orientation existentielle | Vecteur unitaire dans un espace défini; expression ordonnée en tant que vue de travail | Coordonnées, métrique et correspondance axiologique à fournir. Normaliser un vecteur non nul n'établit pas son sens. |
| I intégration identitaire | Fonction sur acteur/temps et preuves associées | Ne pas inférer un degré d'intériorisation d'une performance. |
| T système de transmission | Famille d'opérateurs/canaux et relations | Réutiliser activités et fonctions; vérifier indépendance si définie, pas trois copies d'un même support comme preuve. |
| C cohérence systémique | Matrice carrée avec entrées [-1,1] : validation exacte pour valeurs comparables; graphes ou vues si représentation équivalente | Contrat 018; pas de catégories implicites, ni symétrie ou diagonale inventée. |
| E engagement | Fonction contexte/temps et observations | Pas de proxy de motivation universel. |
| A attracteur | Point fixe et dynamique spécifiés | Itération ou solveur si loi définie; attraction globale exige preuve, non simple arrêt. |
| M mécanisme motivationnel | Opérateur/état référencé, observable fourni | Aucun flux numérique inventé par analogie à l'humain. |

L'évaluation individuelle ordonnée peut être très simple (fonction à codomaine ordonné fourni) ou non numérique. E : comparaison d'éléments sur ordre partiel fini, avec résultat incomparable si le modèle le prévoit; A : estimation empirique d'une fonction contextuelle si observations et validation définies. Examiner l'effet de perturbations sur un ordre par des tests de stabilité locaux; les tests ne prouvent pas la métastabilité globale. La matrice de cohérence peut être examinée pour positivité définie lorsque la source et le modèle le justifient; forme carrée et bornes n'impliquent pas cette propriété. Préserver les conflits plutôt qu'inventer un arbitrage.

Le choix pondéré (argmax) et la minimisation collective de §10–11 deviennent des problèmes classiques d'optimisation lorsque utilités, poids, ensemble admissible, espace commun et régularisateur sont fournis. Les résoudre avec outils existants ne prouve pas l'intégration axiologique. Si les Valeurs ne partagent pas un espace vectoriel, la moyenne ou le produit scalaire ne sont pas définis par défaut. Les dynamiques W,I,O,H, motivation et synchronisation de §9–10 sont candidates à des modèles finis, ODE/SDE selon les termes réels, sous hypothèses, sans assimiler synchronisation à cohérence scientifique.

**Contre-épreuve du design :** conserver une structure face à un point aberrant (P4) et la réviser devant une vraie rupture (P5). Une méthode robuste imposée peut réussir P4 mais ne révèle pas une orientation intégrée. Étudier orientations et conflits dans des contextes variés et attribuer ce qui est effectivement imputable à l'unité.

## 3. Contrats et anomalie à examiner

Préfixe TLC-FC-09-VALUES-. 14 features classées conditionally_executable dans l'index généré; leurs opérations requises sont structurelles. Manifestes 001,006,013,018 vérifiés directement : cohérence du statut global, mais exécution scientifique interdite dans ces packages; un provider éventuel hors package ne suffit pas à l'autoriser. Ne pas les assimiler aux neuf évaluations opaques du Maître.

| ID | Obligation observable |
|---|---|
| 001 | AST des contraintes axiomatiques, ordre/provenance |
| 003,004,005 | Quatre équations de dynamique, trois différées distinctes, une expression séparée |
| 006 | Deux branches symboliques (décision et compréhension collective), pas de décision |
| 007 | AST de membership du domaine de validité sans décider membership |
| 008,009,010 | Préservation du Principe, perturbation/ordre relatif, cinq propriétés ordonnées |
| 011 | Catalogue de mesures opaques |
| 012 | Graphe des espaces, seulement les arêtes déclarées |
| 013 | Quatre rôles de descripteurs d'opérateurs, sans signature ni invocation |
| 014 | Pipeline symbolique mémoire avant intégration, sans exécuter |
| 018 | Validation de l'ordre entier positif, nombre de lignes/colonnes égal à cet ordre, chaque entrée dans [-1,1] inclus; provenance et réserves |

018 est un **travail exécutable de validation structurelle**, non une métrique scientifique de cohérence. Une matrice [[1,-1],[0,0.5]] satisfait les conditions de forme et intervalle (illustration, pas résultat de test d'acceptance). Une matrice rectangulaire ou un coefficient 1.1 ne les satisfait pas. Les cas de valeurs non comparables, NaN ou encodages numériques doivent être traités conformément aux entrées/erreurs normatives, pas normalisés. Ne pas imposer float64 si le contrat ne l'impose pas. Un validateur générique de forme et intervalle peut être réutilisé, mais les règles de catégorie et d'endpoint UNRES-M, UNRES-ENDPOINTS, UNRES-CATEGORIES, UNRES-OUTPUT demeurent non résolues.

**Question de révision ciblée :** pourquoi le statut conditionnel pour tous les packages alors que l'exécution scientifique est interdite? Examiner cohérence entre manifests, contract et runtime; séparer exécution du traitement structurel et autorisation du calcul scientifique. Pas de changement de statut par cette étude.

## 4. Appartenance candidate

01 : identité de Valeur, références et ordre/relations, conditions scientifiques et validations réutilisables; 04 : matrice, types ordonnés, représentations et données; 02 : composition d'opérations effectivement autorisées et providers explicites, sans arbitrage caché; 03 : expression/callable, ordre fourni, configuration et consultation. 05 : tests 018 (bornes, forme, provenance), ordre incomplet et refus des décisions; 06 : coût validation, matrices creuses si justifiées et calcul d'optimisation; 07 : outils numériques optionnels, pas de moteur décisionnel obligatoire; 08 : exemple de Valeur non numérique, pluralité et attribution distincte.

Dépendances candidates : Principe, expressions, fonctions, ordres partiels, comparateurs, collections, matrices/graphes, contraintes et optimisation, identité, contexte/temps, Pratique, mémoire, relations et évaluation. Réutiliser opérations standard, SciPy et moyens du développeur; ne pas créer un système axiologique général arbitraire. 

Aucun test logiciel ou scientifique exécuté, aucune dépendance choisie, aucune modification des contrats. Les acceptances détaillées et la sélection finale des bibliothèques seront examinées lors de la qualification; les questions ouvertes n'interdisent pas les travaux indépendants.
