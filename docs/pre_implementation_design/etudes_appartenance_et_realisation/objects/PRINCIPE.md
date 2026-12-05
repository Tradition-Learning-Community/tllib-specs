# Principe — appartenance et réalisation

**Première passe, étude critique non normative — 4 décembre 2026.** Design au commit `444783fd54053494d44c5d18cb06eaf8cd319442`, handoff verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`. Sources : [étude de conception](../../conception/objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/08-principle/principle.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/principle/catalog.json), 10 fichiers contract.json examinés; statuts confrontés à l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode R/E/A/Q](../README.md) : représenter, réaliser exactement dans un modèle défini, approximer sous hypothèses, ou approfondir une question scientifique. Toutes les propositions sont candidates, pas des API ou dépendances arrêtées.

## 1. Travail à réaliser

La théorie définit P=(D_P,F_P,succ_P), domaine, essence et relation de guidage Discours–Message. Le design propose une expression individuelle contextualisée, non une saisie tripartite obligatoire. L'expression, son domaine, son éventuel support de calcul, son usage dans une Pratique et la relation scientifique de guidage doivent être distingués. Une formule vraie n'est pas la preuve qu'un Disciple a intégré un Principe.

## 2. Déclinaisons concrètes

| Besoin mathématique | Piste computationnelle | Réutilisation et condition |
|---|---|---|
| Expression, domaine, prédicat, quantificateur | R : conserver la structure syntaxique source exacte; E : expression symbolique ou fonction/predicat fourni et domaine défini | Collections/AST; SymPy ou SymEngine candidates pour manipulation symbolique, sans canonisation automatique du handoff. |
| Fonction et dérivée | E : évaluation d'une expression analytique ou différentiation automatique d'un modèle compatible; A : différences finies | Utiliser moteur du développeur. La dérivée numérique exige pas, régularité, erreur et domaine documentés. |
| Guidage D succ_P M | E : relation explicite sur contenus définis et conditions d'application; Q si interprétation non spécifiée | Réutiliser mécanismes relationnels et opérateurs; ne pas confondre avec la seule propriété de modèle. |
| Génération, analogie, composition | R : relations/formules; E : composition de prédicats et recherche de candidats dans espaces effectivement définis | Réutiliser contraintes et solveurs; compatibilité des domaines, types et similarité explicites. |
| Conformité et optimisation M* | E : optimisation classique si conformité, poids, candidats, objectif donnés | scipy.optimize, backend de l'application, aucune nouvelle perte universelle. |
| Evolution dP/dt, convergence de Gamma | A : dynamique finie ou itération si espaces et loi définis | Solveurs existants; résidus/erreurs, stabilité et convergence à examiner; une limite n'est pas une boucle obligatoire. |

**Cas parcelles.** Si le Principe fourni est ∂p/∂s > 0 sur un domaine, tenir fixes les autres variables. Pour p(s,z)=a s+g(z), la propriété est exactement a>0 sous cette hypothèse. Pour une fonction non linéaire différentiable, utiliser le gradient déjà disponible (torch.func, JAX ou TensorFlow); le contrôle sur des points échantillonnés ne démontre pas la propriété sur tout le domaine. Pour un arbre ou une rupture, une propriété d'ordre sur paires admissibles peut constituer une autre expression à justifier; ne pas substituer silencieusement l'ordre à la dérivée stricte. Si un problème linéaire est effectivement formulé, un solveur de contraintes tel que linprog peut traiter les inégalités non strictes; une marge positive pour simuler une stricte inégalité exige justification. Aucun prix exact ne découle de la monotonie.

Une contrainte PINN, une architecture monotone, un test de propriétés ou une optimisation contrainte sont des moyens possibles de mobiliser une propriété, pas le Principe TL ni son guidage complet. Ne pas réécrire la différentiation et les solveurs. Séparer la représentation formelle (ordre, symboles, provenance) d'une vue évaluable qui peut simplifier ou transformer l'expression sous conditions. L'utilisation d'un AST interne léger peut être préférable à un moteur symbolique complet pour le handoff, notamment pour empêcher simplification automatique; ce choix reste à comparer aux bibliothèques existantes. La même expression peut aussi être fournie directement comme callable externe, avec domaine et sémantique explicites, sans duplication d'une représentation textuelle.

## 3. Contrats

Préfixe TLC-FC-08-PRINCIPLE-. Dix structural_only. 009 absent du catalogue, ne pas l'inventer.

| ID | Obligation actuelle |
|---|---|
| 001 | Cinq nœuds symboliques de contraintes |
| 002 | AST dP/dt = E(P,D,t), ordre et trois inconnus exacts |
| 003 | Catalogue de quatre AST d'équations |
| 004 | Triplet ordonné immuable, pas d'interprétation de ses composants |
| 005 | Six nœuds invariants, lien documentaire à l'équation d'évolution |
| 006 | Deux exigences d'invariance non vérifiables, aucun checker |
| 007 | Quatre exigences métriques non calculables, aucun résultat numérique |
| 008 | Sept enregistrements d'opérateurs symboliques |
| 010 | Huit enregistrements relationnels, pas d'inférence d'extrémités |
| 011 | Association ordonnée et traçable d'un Principe avec contextes familiers fournis, doublons invalides |

La plupart sont des constructeurs, catalogues et descripteurs. Un traitement commun paramétré par des structures de données source peut éviter dix implémentations indépendantes. Les relations et opérations autorisées demeurent distinctes. Examiner pourquoi un AST est imposé pour certaines obligations; ne pas transformer cette exigence en modèle de toute la bibliothèque. La mise en œuvre de principes concrets comme la monotonie peut être étudiée maintenant; elle ne doit pas être publiée comme évaluation de 006/007 ou autre feature structurel sans évolution normative.

## 4. Appartenance candidate

- 01 : identité et rôle scientifique du Principe, référence de propriété, AST commun et composition TL. La représentation mathématique commune peut être native ou réutilisée; pas nécessairement une classe native Principe homonyme de chaque façade.
- 04 : représentation symbolique/numérique, typage des variables, domaine, adaptateurs et formes de données compatibles.
- 02 : appel d'un évaluateur, solveur ou provider explicite seulement quand autorisé; résultat et erreur de domaine; pas de sémantique de guidage dans le dispatcher.
- 03 : expression simple, callable et composition de mécanismes natifs; intégration avec les frameworks du développeur.
- 05 : AST exact, cardinalités, refus; pour réalisations concrètes, comparer dérivée analytique et numérique, cas hors domaine et propriété universelle vs test local.
- 06 : coût d'évaluation, compilation/mise en cache seulement si utile; 07 : dépendance symbolique optionnelle à justifier; 08 : exemples par paradigme sans imposer la régression comme norme.

Dépendances candidates : représentation d'expression, fonction, prédicat, comparaison, domaine, contexte, relation, Message/Discours, Pratique, activités du Maître et du Disciple. [torch.func](https://docs.pytorch.org/docs/stable/func.api.html) et [linprog](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) sont des moyens généraux consultés, non des solutions TL validées. Cas à éprouver : association multiple, ordre source conservé, propriété hors domaine, contrainte compatible/incompatible, distinction strict/non strict et découverte d'un contre-exemple. 

Aucun test logiciel ou scientifique exécuté, aucune dépendance choisie, aucune modification des contrats. Les acceptances détaillées et la sélection finale des bibliothèques seront examinées lors de la qualification; les questions ouvertes n'interdisent pas les travaux indépendants.
