# Guidage — appartenance et réalisation

**Groupe 09, première passe critique — 4 décembre 2026.** [Parcours D0](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), design au commit `c9690bcab14bf5baed6f01086c0aaa1c4459ce24`; [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/34-transmission-lifecycle/guidance-phase.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/transmission-lifecycle/catalog.json), contrats TLC-FC-34-TRANSMISSION-LIFECYCLE-053–067 (objectifs lus, statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json)). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Manuscrits non relus directement ici; références aux chapitres 14–22 issues du design. Les pistes de réalisation et contre-exemples ne modifient pas les directives en vigueur et ne sont pas des tests exécutés.

## Fonctionnement et réalisations

Le Maître mobilise des interventions explicites, implicites, progressives et initiatiques; démonstration, questionnement, correction, silence et feedback. Le Guidage n'est pas la Pratique ni un optimiseur. Réutiliser relations, activités, fonctions et ER. La Mission peut rester ouverte; X_target n'est pas automatiquement la solution connue du Maître.

| Besoin | Réalisation candidate |
|---|---|
| Opérateur pédagogique | Fonction ou composition d'activités avec domaine, contexte et effets; ressource externe possible mais conditions TL distinctes. |
| Choix contextuel | Sélection sur ensemble de moyens admissibles, ou optimisation si objectif et espace définis. |
| Modes | Référencer les interventions, leurs contributions, propriétés et résultats; combinaison numérique uniquement si sorties compatibles. |
| Séquences | Composition de fonctions typées et activités; la séquence source démonstration→questionnement→correction→silence est un cas, pas ordonnanceur permanent. |
| Feedback | Réutiliser observations, sources ER, historique et noyaux causaux, transformer par opérateur défini. |
| Boucles | Une activité peut produire une Pratique, un retour et un résultat; cycles locaux et simultanés, pas verrou global. |
| Convergence | Examiner condition de Lyapunov sur modèle défini; vérifier hypothèses et propriétés, ne pas déclarer preuve par simple baisse de loss. |

Si les interventions sont des fonctions de même espace vectoriel et alpha_i>=0, sum alpha_i=1, leur combinaison est convexe. Le seul unit-sum source ne suffit pas (p. ex. coefficients 2,-1,0,0). Si les interventions ont des effets externes ou des résultats hétérogènes, leur somme n'a pas de sens général; une sélection, alternance ou composition autorisée peut mieux répondre au besoin. Ne pas évaluer les quatre opérations avec effets puis additionner les résultats comme si elles étaient pures. Pour un choix dans un ensemble fini, évaluer un critère défini sur candidats admissibles et conserver preuve de comparaisons; pour fonctions différentiables, réutiliser AD/optimiseur de l'application. Pas d'argmin universel ni de création de X_target. Un guidage peut mobiliser une propriété ou contrainte sans connaître la solution. L'ordre de composition des quatre fonctions de feedback doit être explicité par leurs signatures; ne pas confondre notation mathématique et ordre métier. Les signes du questionnement et de l'incertitude exigent une fonction orientée; étudier une diminution effective d'un objectif défini, sans inventer une mesure universelle. Le noyau causal sur passé infini peut être tronqué si une borne d'erreur est défendue; réutiliser Mémoire et Temporalité. Un silence intentionnel est distinct d'une intervention non reçue.

## Couverture contractuelle

053–067 : 15 S, aucun C/E. 053–056 famille, argmin, méthode externe et RHS; 057–060 modes, réserve de convexité, séquence et signe; 061–065 feedback, trajectoire, cycle discret et Lyapunov; 066–067 changement de types et critères de fin. Aucun de ces statuts ne signifie que la démonstration ou une fonction de guidage concrète est impossible. Les directives doivent être complétées par des opérations utiles et des preuves, plutôt que 15 constructeurs de descripteurs. Les mécanismes de fonctions, références, activités, conditions, observation et correction sont déjà identifiés; le travail scientifique spécifique est leur mobilisation pour guider le Disciple et examiner la transformation.

Tests futurs : intervention sans réception, fonction incompatible, choix sans cible connue, coefficients négatifs, effet externe indéterminé, deux boucles indépendantes, baisse de perte sans effet TL, critère de Lyapunov absent, réorientation de guidage.
## Appartenance candidate et dépendances

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Opérateurs scientifiques et composition, conditions et propriétés de guidage; primitives communes. |
| 02 Runtime & Providers | Invocation d'interventions et feedback, résultats/effets, concurrence locale. |
| 03 Python API & Bindings | Façades et fonctions externes, composition de Pratiques et outils ML. |
| 04 Data & Interoperability | Signatures, domaines, observations, contextes et historiques. |
| 05 Scientific Conformance | Tests de composition et attribution, contre-exemples, limites de convergence. |
| 06 Performance & Optimization | Coût des appels et feedback, réemploi d'AD/solveurs, pas de calcul inutile. |
| 07 Build, CI & Distribution | Qualif des intégrations facultatives, chaîne unique. |
| 08 DX & Documentation | Exemples guidage sans solution connue, retour, silence et reprise. |

La répartition reste une hypothèse à confronter aux mécanismes communs et au code. Pas de classe C++/Python imposée par phase, pas de deuxième moteur scientifique, pas de dépendance arrêtée.
