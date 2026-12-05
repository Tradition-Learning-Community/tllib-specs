# Réflexivité — appartenance et réalisation

**Première passe critique, groupe 07 — 4 décembre 2026.** [Design V-01 à V-10](../../conception/dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `aeffe413fe3e0ec57c2ec1d62fe70eda6977f53c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/27-reflexivity/reflexivity.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/reflexivity/catalog.json), 9 contrats lus (objectifs et interdictions; pour 22 et 23 également obligations), statuts vérifiés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`; code de référence des études précédentes `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Manuscrits non relus directement dans cette passe; les références théoriques aux §§3.18–3.21 proviennent du design. [Méthode R/E/A/Q](../README.md). Étude non normative : les réalisations, approximations et révisions proposées ne sont pas des API, équations scientifiques validées, ni des résultats expérimentaux. Aucun test effectué.

## 1. Fonctionnement à obtenir

Réflexivité = processus d'auto-observation, jugement et correction portant sur l'Identité. Distinguer l'état (X,R), l'observation, l'examen, la proposition corrective, l'intervention et l'effet constaté. Réutiliser ER, Identité et les activités; ne pas créer une méthode universelle self_reflect ni un agent LLM obligatoire. L'accès au gradient de dissonance est une possibilité mathématique dans un modèle approprié, non une preuve d'auto-observation scientifique.

## 2. Réalisation candidate

- Réutiliser les observations et représentations du sujet, identifier ce qui est réellement accessible et comparable; examiner la dissonance avec le même calcul que l'Identité.
- Proposer ou composer une correction autorisée selon la propriété recherchée, avec opérateur et conditions définis. Un gradient ou une règle de correction fournie peut être utilisé; pas de solveur dédié si une primitive suffit.
- Mobiliser l'intervention via ER et mécanismes d'activités; conserver l'état de référence, les résultats et effets distincts, les avis externes et leur provenance. La ressource du développeur peut fournir un optimiseur, une fonction de contrôle ou un modèle d'observation.
- Examiner la variation de dissonance, la préservation de continuité et congruence Valeurs–Pratiques, ainsi que le retour après perturbation. Un franchissement de seuil est un constat local; ne pas construire un cycle de crise universel.
- Lorsque les observations sont discrètes, mesurer un premier retour observé sur instants fournis; l'instant continu peut se situer entre eux. Une durée de retour finie sur un essai ne prouve pas une borne générale. Distinguer absence de retour observé et retour impossible.

## 3. Correction des signes : piste computationnelle défendable

002 écrit R'=R+alpha(R-X)+beta grad_R Phi avec alpha∈[0,1], beta>0; 003 utilise un gradient négatif; 005 reprend la dynamique sociale positive de IDENTITY-005. Prenons le cas scalaire X=0, R=1, Phi=R^2, alpha=0,2, beta=0,1. La formule 002 donne R'=1,4 et Phi'=1,96 au lieu de 1. Le sens annoncé de correction n'est donc pas assuré par la formule.

**Proposition à valider :** pour X fixe, Phi=(R-X)^2 et modèle euclidien fini, une mise à jour R'=R-alpha(R-X)-beta grad_R Phi donne e'=(1-alpha-2beta)e. Elle contracte la norme de l'écart si 0<alpha+2beta<2; avec les valeurs précédentes, R'=0,6, Phi'=0,36. Le modèle continu Rdot=-grad_R Phi seul donne e(t)=exp(-2t)e(0). Cette démonstration est limitée au modèle choisi; bruit, évolution de X, termes de gradient spatial et de vitesse, idéal et voisins peuvent changer le comportement. Si Phi contient des dérivées, le calcul de son gradient exige l'identification des variables indépendantes et de la variation considérée. Ne pas appliquer cette mise à jour à tout état identitaire ni qualifier un acquis par cette seule décroissance. Pour un objectif différentiable concret, réutiliser gradient/optimiseur disponible, et vérifier la décroissance et les contraintes de préservation avant application. Pour des états symboliques, une opération de révision et des propriétés de comparaison peuvent être plus adaptées.

Conserver les signes littéraux pour la conformité actuelle tant que les directives ne sont pas révisées. La réalisation cible devrait privilégier un mécanisme réellement correctif, plutôt qu'un calcul contradictoire accompagné d'un descripteur d'avertissement. La correction doit être instruite avec les chercheurs et testée. L'identité des deux RHS sociaux (26-005 et 27-005, même expression visible) est une forte candidate de mutualisation; comparer signatures, conditions et obligations avant fusion de code ou révision des contrats.

## 4. Contrats (TLC-FC-27-REFLEXIVITY-)

| ID | Statut | Travail |
|---|---|---|
| 001 | S | Réflexivité sur état identitaire, métacognition non construite |
| 002 | C | Opérateur littéral à signes positifs |
| 003 | C | RHS de correction par gradient négatif et termes fournis |
| 004 | C | Comparaison de dissonance au seuil fourni |
| 005 | C | RHS social littéral |
| 006 | C | Conditions de descente et écart sur preuves |
| 007 | C | Validation de preuve de temps de retour, pas résolution |
| 008–009 | S | Contraintes qualitatives et contradictions/cycle de crise |

3 S/6 C. La validation de conditions, l'activité de correction et le calcul de coût réutilisent les briques ER et Identité. Les descripteurs des contradictions ne doivent pas être l'objectif produit. Une mise à jour corrigée dans un modèle défini et un examen explicite des effets sont des travaux concrets à qualifier.

## 5. Appartenance et dépendances

01 : conditions et opérations scientifiques réflexives, partage Phi et RHS avec Identité; 02 : auto-examen et interventions via runtime/ER, autorisation, effets et reprise; 03 : composition des fonctions d'observation/correction et ressources classiques; 04 : accès états/observations/trajectoires, compatibilité et gradient; 05 : oracles analytiques, contre-exemples et tests de correction/préservation/attribution; 06 : coût des observations et gradients, éviter recalcul et boucles non bornées; 07 : outils existants optionnels; 08 : exemples de constat et révision distincts, limites de retour. Dépendances : Identité, ER, Temporalité, Contexte, Valeurs/Pratiques, acteurs et relations. Tests : signes, seuil exact, retour discret manquant, coût décroissant mais propriété perdue, correction externe échouée, observation de soi non disponible. Aucun test exécuté.
