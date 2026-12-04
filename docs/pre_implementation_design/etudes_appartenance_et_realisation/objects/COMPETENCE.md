# Compétence — appartenance et réalisation

**Première passe, étude critique non normative — 4 décembre 2026.** Design au commit `444783fd54053494d44c5d18cb06eaf8cd319442`, handoff verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`. Sources : [étude de conception](../../conception/objects/COMPETENCE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/12-competencies/competencies.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/competencies/catalog.json), 13 fichiers contract.json examinés; statuts confrontés à l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode R/E/A/Q](../README.md) : représenter, réaliser exactement dans un modèle défini, approximer sous hypothèses, ou approfondir une question scientifique. Toutes les propositions sont candidates, pas des API ou dépendances arrêtées.

## 1. Travail à réaliser

Compétence : maîtrise opératoire actualisée et intégrée, du faire. La source décrit Ca par cinq composantes (technique, cognitive, sociale, adaptative, métacognitive), un produit dans R^m, et des opérations d'actualisation, transfert, intégration. Le design C-A caractérise une manifestation via Phi_c(B_{D,omega}, omega) sur une transformation effectivement mobilisée; cette notation ne constitue pas une nouvelle loi. Une réussite ou un score n'est pas une Compétence reconnue. Une même propriété peut servir à examiner possibilité (Capacité) et manifestation (Compétence), sans identité entre les objets. 

## 2. Déclinaison computationnelle

| Besoin | Réalisation candidate | Condition |
|---|---|---|
| Produit de cinq composantes et somme directe du §13 | R : références; E : espace produit fini/blocs avec bases/lois explicites; vue orthogonale si axiomes satisfaits | La concaténation n'établit ni orthogonalité ni invariance; pas de cinq scores obligatoires. |
| Actualisation, transfert, intégration | E : fonctions composables typées avec contexte et effets, réutiliser opérations générales | Pour Cp->Ca, préciser correspondance et métrique; ne pas identifier les espaces ambiants. |
| Submersion riemannienne pi et métrique g_a | E : dans modèle lisse fini défini, carte, Jacobienne, rang et compatibilité métrique sur espaces horizontaux; A : discrétisation/évaluation locale | Une projection quelconque n'est pas une submersion riemannienne; examiner terme de courbure et compatibilité identitaire. Les vérifications locales ne démontrent pas une propriété globale. |
| Manifestation de Phi_c | E : protocole d'observation d'une opération réalisée, prédicat/comparaison sur résultats et portée | Réutiliser mécanisme commun de propriété, ne pas transformer une manifestation ponctuelle en maîtrise. |
| Mesures, reconnaissance, seuils | E : calcul des métriques classiques effectivement définies; preuves de validation et contexte | Distinguer métrique fournie (accuracy, résidu) de mesure TL non définie; pas d'échelle 0–100 universelle. |
| Dynamiques de développement, couplage Cp,Ca,V | E : RHS composé; A : intégration ODE/SDE si états, coefficients, fonctions, bruits définis | Les mêmes équations apparaissent dans Pratique; signal de mutualisation, pas droit de fusionner les obligations. |
| Contextualisation et covariance | E : restriction d'un opérateur sur domaine compatible, statistiques si variables définies | Contrat 016 endpoints non résolus; même nom de variable ne prouve pas identité. |

**Exemple C4 du design.** Pour O' contenant l'observation perturbée (5,50), les calculs analytiques présentés dans la conception donnent à x=6, 44,2 pour moindres carrés et 13 pour Theil–Sen, égal à la référence 2x+1. Réutiliser sklearn ou autre estimateur; le test de cette valeur est une manifestation locale, non preuve de robustesse partout ni preuve que le Disciple possède la maîtrise intégrée. Examiner aussi de vraies ruptures, cas hors domaine, attribution au Disciple et changement de ressources. Distinguer choix par le développeur, mobilisation par D et effet observé. Un protocole peut évaluer une propriété précise sans inventer un seuil scientifique.

La borne de transfert de §13.2 peut être étudiée sur un ensemble défini de contextes et une métrique explicitée; comparer variations et borne si constantes connues, sinon conserver résultats locaux sans prétention universelle. La convergence en probabilité des rapports de mesures nécessite mesures comparables et hypothèses; un taux d'accuracy ne se substitue pas à mu(Ca)/mu(Cp). 

## 3. Contrats

Préfixe TLC-FC-12-COMPETENCIES-. 13 structural_only.

| IDs | Obligation actuelle |
|---|---|
| 001,002 | Contraintes locales bloquées et maîtrise provisoire, sans argmax/progression |
| 004,005 | Cinq dynamiques admissibles avec dépendance Capacités non réconciliée; dynamiques bloquées mentorat/motivation/feedback |
| 006,007 | Neuf transformations et dépendance Capacités; validité/coordination bloquées |
| 008 | Quatre axiomes de même nom distincts; pas de fusion/alias |
| 009,010,011 | Descripteurs métriques admissibles, quantitatifs bloqués, qualitatifs/collectifs/structurels |
| 012 | Descripteur d'opérateur technique/fonctionnel, pas de callable inféré |
| 013 | Définition et contextualisation sans exécuter ou reconnaître |
| 016 | Association de covariance déclarative, relations couvertes vides, endpoints inconnus |

Réutiliser les structures de descripteurs et l'assemblage commun sans résoudre la dépendance Cp à partir de l'ordre des domaines. Les 004/006 ne demandent pas l'exécution de Capacités. Les 008/016 sont des contre-exemples à une déduplication par nom ou par intuition. Les questions de submersion, mesures, identification des espaces et opérateurs peuvent être traitées dans des cas concrets en parallèle.

## 4. Appartenance candidate

01 : identité et conditions de maîtrise, propriété et association de manifestations, composition scientifique et descripteurs; 04 : états/observations, espaces, références, matrices/Jacobiennes et interop avec modèles externes; 02 : activité, exécution conditionnelle d'un protocole et preuves, pas de reconnaissance automatique; 03 : interface pour spécifier propriété et portée, fournir modèle/observateur; 05 : tests des 13 contracts, refus, identités distinctes, oracles de propriété et contrôles de portée; 06 : coût des observations, différentiation et répétitions; 07 : dépendances optionnelles pour méthodes définies; 08 : exemples de manifestation et maîtrise distinctes, capacité potentielle vs compétence actualisée.

Dépendances : Capacité, individu/état, Pratique, Expérience vécue, propriété, signature, observations, contexte et relations/évaluation-régulation. Bibliothèques candidates : primitives standard, scipy.optimize, AD et estimateurs du développeur. À examiner avec Capacité : partager propriété, vérification, référence à moyens et preuves, ne pas fusionner attribution ni créer une superclasse de nature scientifique artificielle. Cas à éprouver : succès isolé, contexte différent, changement de modèle, opérateur réellement mobilisé, preuves incompatibles, quatre identités homonymes. 

Aucun test logiciel ou scientifique exécuté, aucune dépendance choisie, aucune modification des contrats. Les acceptances détaillées et la sélection finale des bibliothèques seront examinées lors de la qualification; les questions ouvertes n'interdisent pas les travaux indépendants.
