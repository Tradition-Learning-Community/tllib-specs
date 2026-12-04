# Identité — appartenance et réalisation

**Première passe critique, groupe 07 — 4 décembre 2026.** [Design V-01 à V-10](../../conception/dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `aeffe413fe3e0ec57c2ec1d62fe70eda6977f53c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/26-identity/identity.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/identity/catalog.json), 13 contrats lus (objectifs et interdictions; pour 22 et 23 également obligations), statuts vérifiés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`; code de référence des études précédentes `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Manuscrits non relus directement dans cette passe; les références théoriques aux §§3.18–3.21 proviennent du design. [Méthode R/E/A/Q](../README.md). Étude non normative : les réalisations, approximations et révisions proposées ne sont pas des API, équations scientifiques validées, ni des résultats expérimentaux. Aucun test effectué.

## 1. Fonctionnement à obtenir

L'Identité scientifique articule état objectif, représentation de soi et auto-observation; elle n'est pas l'identifiant logiciel d'un acteur, ni une version du modèle. La structure théorique TLS×TLS*×Meta(TLS) et l'isomorphisme annoncé vers cotangent/jet sont des guides de formalisation. Le couple pratique (X,R) permet d'étudier des manifestations dans un modèle défini, sans imposer un fibré de jets ni un état métacognitif caché. Réutiliser identités d'instance stables, états, propriétés, références d'observations, activités et relations sociales. Un modèle remplacé peut laisser l'identité d'instance inchangée; l'état scientifique doit être examiné séparément.

## 2. Réalisations candidates

| Besoin | Solution utile | Conditions |
|---|---|---|
| Etat objectif et représentation | Deux représentations référencées et explicites, fonctions d'observation et de comparaison | Pour R-X, espaces communs ou identification justifiée. Un covecteur n'est pas un vecteur par défaut. |
| Dissonance | Somme de carrés de normes et termes de gradient/vitesse | Dans R^n euclidien, calcul élémentaire; dans espace symbolique, étudier une propriété ou autre modèle défendable. Ne pas remplacer la formule sans révision. |
| Auto-observation | Observations et résultats attribués au sujet, appréciation ou représentation fournie | Ne pas simuler une conscience humaine. Une estimation d'accuracy n'est pas une identité. |
| Couplage social | Relations et voisinages, somme pondérée de différences, fonctions propres à l'acteur | Réutiliser graphes; même type numérique ne suffit pas à garantir comparabilité. |
| Evolution | Fonction de transition, activité discrète, ou RHS/solveur si modèle différentiable | Réutiliser Temporalité, ER et Réflexivité. |
| Cohérence/stabilité | Normes, ratios, intégrales, observations longitudinales et propriétés | Distinguer valeur brute, seuil, direction et preuve de stabilité. |
| Attracteurs et crise | Etats et observations sur trajectoires, conditions explicites | Un seuil franchi ne démontre pas bifurcation, ni existence de deux attracteurs. |

Exemple de modèle fini : une unité possède une représentation déclarée de sa capacité à résoudre certaines tâches et des observations obtenues sur ces tâches. Si les deux sont des vecteurs de grandeurs définies dans un même espace, comparer les écarts et leur évolution. Une telle observation peut contribuer à un examen d'Identité, mais les représentations choisies et leur portée doivent être établies; une comparaison de scores seule n'est pas une mesure scientifique universelle. L'outil de calcul peut être l'algèbre standard, NumPy/Eigen ou un backend déjà fourni. Les structures non numériques peuvent aussi être conservées et comparées par propriétés explicitement définies.

## 3. Révisions utiles

005 présente les signes +alpha(R-X) et +beta grad_R Phi. Dans le sous-modèle scalaire X fixe, Phi=(R-X)^2, G=0, sans voisinage/attraction, alpha,beta>0, on obtient e'=(alpha+2beta)e, donc divergence pour e(0)≠0. Le théorème de convergence 007 exige donc des hypothèses de compensation ou une convention corrective différente; une solution est étudiée dans [Réflexivité](REFLEXIVITE.md). Ce contre-exemple n'invalide pas chaque dynamique possible ni l'Identité comme concept. Ne pas conserver un moteur divergeant uniquement parce que l'équation figure dans les directives.

010 : avec X=R=0 à un instant et dérivées différentes de norme 2, C_id=1-2=-1, malgré la plage annoncée. Les deux termes vitesse et état exigent aussi unités compatibles. Etudier échelles et conditions ou une représentation séparée des écarts et variations; aucun clamp. La faible S_id de 011 peut caractériser la stabilité d'un écart constant non nul, donc ne prouve pas cohérence. 013 conserve le minimum orienté de robustesse contextuelle; ne pas l'inverser arbitrairement. Le temps de récupération nommé dans 012 doit être raccordé aux observations pertinentes, sans supposer qu'un premier retour transitoire établit une correction durable. Le franchissement du seuil ne crée pas des attracteurs.

## 4. Contrats (TLC-FC-26-IDENTITY-)

| ID | Statut | Travail |
|---|---|---|
| 001 | S | Espace et isomorphisme non construits |
| 002–003 | C | Coût et seuil strict fourni |
| 004–005 | C | RHS objectif et subjectif social, signes conservés |
| 006–007 | S | Familles d'attracteurs, convergence sans preuve |
| 008 | C | Inégalité contextuelle sur preuves |
| 009 | S | Bifurcation non certifiée |
| 010–011 | C | Cohérence brute et intégrale de stabilité |
| 012–013 | S | Indicateur de retour non construit et orientation contextuelle |

6 S/7 C/0 E. Les normes, gradients, intégrales et voisins peuvent être calculés avec des moyens communs lorsque les opérandes sont définis. Examiner la simplification des descripteurs de théorèmes et la révision des lois incompatibles avec le fonctionnement attendu. Le coût Phi et la dynamique subjective sont explicitement repris dans le domaine 27 : partager leur réalisation utile et leurs oracles, sans fusionner Identité et Réflexivité.

## 5. Appartenance et dépendances

01 : sémantique des états identitaires, propriétés et compositions TL, distincte des IDs; 02 : invocation des observations/évolutions et interventions autorisées, cohérence des versions; 03 : fournir représentations et fonctions, composition et consultation; 04 : espaces, identification de coordonnées, données de trajectoires, références de ressources; 05 : oracles et contre-exemples de signe/bornage, distinction état et ID; 06 : éviter recalcul de voisinage et dérivées inutiles; 07 : algèbre/solveurs optionnels; 08 : cas de changement de ressource, observations partielles, écart et correction. Dépendances : acteurs, objets, relations, Cohorte, Contexte, Temporalité, ER, Réflexivité, Tradition. Tests : X/R non comparables, X=R, vitesse non nulle, seuil atteint exactement, divergence scalaire, état changé sans qualification.
