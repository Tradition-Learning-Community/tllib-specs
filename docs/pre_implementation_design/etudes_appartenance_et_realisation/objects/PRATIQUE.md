# Pratique — appartenance et réalisation

**Première passe, étude critique non normative — 4 décembre 2026.** Design au commit `444783fd54053494d44c5d18cb06eaf8cd319442`, handoff verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`. Sources : [étude de conception](../../conception/objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/13-practice/practice.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/practice/catalog.json), 10 fichiers contract.json examinés; statuts confrontés à l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode R/E/A/Q](../README.md) : représenter, réaliser exactement dans un modèle défini, approximer sous hypothèses, ou approfondir une question scientifique. Toutes les propositions sont candidates, pas des API ou dépendances arrêtées.

## 1. Travail à réaliser

Pratique : moyen d'apprentissage configurable, réutilisable, susceptible de transformer. Source : P:Cp×E×F -> Ca, exposition et feedback, opérateur non linéaire. Le design distingue définition, instance adaptée, réalisation effective et résultat. Configuration, algorithme, critère, mécanisme de modification, ressources/conditions sont des responsabilités candidates, non cinq attributs obligatoires. Les onze éléments IA classique ne deviennent pas onze champs ni onze objets TL. Distinguer Cadre pratique, exposition, conditions scientifiques et activité classique. Une Pratique peut mobiliser des processus non supervisés, interaction, exploration, apprentissage observationnel ou calcul direct, pas seulement une boucle d'epochs.

## 2. Réutilisation : ce qui vient de l'extérieur et ce qui appartient à TL

| Élément | Exemples externes | Rôle candidat de tllib |
|---|---|---|
| Configuration | paramètres d'estimateur, tailles, architecture, options de solveur | Référence/assemblage d'options et conditions par instance; pas schéma universel d'hyperparamètres. |
| Modèle/algorithme | Ridge/KMeans, torch.nn.RNN, Keras, fonction JAX, simulateur | Association et invocation du moyen fourni, sans réimplémenter l'algorithme ni identifier le modèle au Disciple. |
| Critère et modification | Loss, optimizer, règle update, solveur direct, méthode de clustering | Réutiliser mécanisme existant; le critère peut être incorporé à l'algorithme; ne pas imposer un optimizer. |
| Sources et feedback | datasets, itérateurs, observations, évaluations, interactions | Références et présentation, contexte, suivi des effets. |
| Guidage, composition TL | Principe, interventions, conditions, attribution, relation Cp/Ca | Règles et opérations propres à TL; vérifier conditions et qualifier résultats. |

Illustrations d'interopérabilité, **pas API décidée** : une définition de Pratique peut référencer la classe `sklearn.linear_model.Ridge`, sa configuration et des données. Une instance peut recevoir un estimateur déjà créé et l'activité mobilise fit/predict si autorisée. `sklearn.base.clone` permet de produire un estimateur non entraîné de même configuration; ne pas l'utiliser pour continuer un modèle appris. Plusieurs instances peuvent partager des ressources si leur durée de vie et leurs effets sont maîtrisés; pas de clone implicite. Une autre Pratique peut recevoir un RNN PyTorch et une fonction de training déjà écrite; appeler cette fonction plutôt que reconstruire le réseau et l'optimiseur. Une application TensorFlow peut garder GradientTape et ses optimizers; une fonction JAX peut renvoyer un nouvel état. Distinguer mutation externe, nouvel état retourné, échec et résultat indéterminé. Le framework du développeur n'est pas une dépendance obligatoire de tllib.

## 3. Déclinaison de la science

| Structure | Piste | Conditions |
|---|---|---|
| P:Cp×E×F -> Ca | R : signature; E : composition d'activités et opérateurs sous conditions, avec observation d'actualisation | Une invocation fit n'est pas l'opérateur scientifique complet; correspondance Cp/Ca et types d'exposition/feedback à établir. |
| Conditions de validité | E : prédicat sur contexte, temps et cadre défini; R si inexécutable | Ne pas inventer affinité, temps minimal ou adéquation du cadre. |
| Seuils, saturation et synergie | E : fonction non linéaire, composition et contraintes si définies | Ne pas dériver un scheduler ou choisir une loss de la seule présence d'une formule. |
| Dynamiques d'acquisition et consolidation | A : système fini ODE/SDE couplé; réutiliser solveur et AD | Les équations de §8/13 sont proches de Compétences §13.4; comparer symboles et conditions avant mutualisation. |
| Alignement avec autres objets | E : opérateur de composition spécifique TL si défini, qui peut mobiliser un mécanisme de contrainte classique | Réutiliser PINN/SciML ou optimisation sous contraintes si compatible; aucune addition arbitraire d'objets ni pertes systématiques. |
| Performance et mesure | E : mesures techniques fournies, observation et preuve scientifique distincte | Fréquence, précision, coût, efficacité, unités et fenêtres définies avant évaluation. |
| Pratique collective | E : activité partagée et coordination, opérateurs définis | Ni synchronisation des Disciples ni moyenne d'algorithmes par défaut. |

Cas déterministe illustratif : un développeur fournit une procédure d'apprentissage et un Principe monotone. Un moyen classique peut incorporer ce prédicat via contraintes ou architecture compatible; tllib doit préserver l'identité du Principe, le domaine, l'association de Pratique, les conditions de mobilisation et les preuves. Aucun « entraînement TL » constaté par la seule exécution. Distinguer moteur scientifique unique et mécanismes classiques externes. Les fonctions d'orchestration de haut niveau pourraient être écrites en Python en composant des primitives natives, sans dupliquer une classe Pratique C++ complète. Si les règles scientifiques d'une telle composition doivent être accessibles depuis C++, proposer une composition commune ou faire évoluer le contrat produit de façon argumentée.

## 4. Contrats

Préfixe TLC-FC-13-PRACTICE-. Dix structural_only.

| ID | Obligation |
|---|---|
| 001 | Candidat contrainte déclaratif |
| 003,004 | Quatre dynamiques chacune, ordre et décisions scientifiques exactes; pas de solveur |
| 005,006 | Quatre équations, puis deux bloquées (validité/coordination), non évaluées |
| 007,008 | Deux métriques, puis mesures quantitatives bloquées; pas de valeurs ou unités inventées |
| 009 | Une fonction de performance et trois opérateurs candidats, non invoqués |
| 010 | Opérateur agrégé singulier bloqué, ne pas le scinder ni exécuter |
| 012 | Relation de mesurabilité séparée, endpoints non résolus |

Les besoins de conception d'une Pratique utilisable dépassent la seule représentation des 10 packages. Il faut construire des mécanismes de gestion d'activités et d'interopérabilité là où ils sont autorisés, et instruire les définitions scientifiques nécessaires. Ne pas se limiter à créer des AST de fit; ne pas transformer le 010 en un ensemble d'opérations exécutables simplement parce qu'elles seraient pratiques. 

## 5. Appartenance candidate

01 : définition et identité de Pratique, conditions/relations et composition scientifique; descripteurs et opérateurs communs, pas noyaux ML dupliqués. 02 : protocole d'activité, contexte, invocation, annulation, gestion d'effets externes, résultats, reprise et compatibilité. 03 : façade naturelle pour ressources Python, appel de procédures fournies et adaptateurs, composition sans classe C++ systématiquement homonyme. 04 : transfert de données ou handles, types, formes, lifetime, configuration et références externes; zéro copie seulement si compatible. 05 : exactitude des contrats, refus d'exécution, tests d'intégration de ressources externes sans fausse actualisation. 06 : mesurer appels, copies et coûts, ne pas réécrire les kernels existants. 07 : dépendances facultatives par intégration et exemples de qualification; 08 : documentation permettant de garder les outils habituels, avec ou sans gradients.

Références candidates vérifiées : [sklearn.clone](https://scikit-learn.org/stable/modules/generated/sklearn.base.clone.html), [boucles TensorFlow](https://www.tensorflow.org/guide/basic_training_loops), [torch.func](https://docs.pytorch.org/docs/stable/func.api.html), [solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html). Dépendances de design : acteurs, Capacité/Compétence, autres objets, activités, cadre, ressources, contexte, observation, ER, expérience. Cas à éprouver : estimateur fourni, procédure externe de training, deux instances adaptées, changement de ressource, effet externe interrompu, sortie sans preuve TL, absence de provider. 

Aucun test logiciel ou scientifique exécuté, aucune dépendance choisie, aucune modification des contrats. Les acceptances détaillées et la sélection finale des bibliothèques seront examinées lors de la qualification; les questions ouvertes n'interdisent pas les travaux indépendants.
