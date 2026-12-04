# Contexte — appartenance et réalisation

**Première passe critique, groupe 07 — 4 décembre 2026.** [Design V-01 à V-10](../../conception/dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `aeffe413fe3e0ec57c2ec1d62fe70eda6977f53c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/24-context/context.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/context/catalog.json), 12 contrats lus (objectifs et interdictions; pour 22 et 23 également obligations), statuts vérifiés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`; code de référence des études précédentes `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Manuscrits non relus directement dans cette passe; les références théoriques aux §§3.18–3.21 proviennent du design. [Méthode R/E/A/Q](../README.md). Étude non normative : les réalisations, approximations et révisions proposées ne sont pas des API, équations scientifiques validées, ni des résultats expérimentaux. Aucun test effectué.

## 1. Fonctionnement à obtenir

Le Contexte représente les conditions pertinentes d'une opération, d'une transmission ou d'une évolution TL. Ses cinq facteurs théoriques (culturel, social, institutionnel, matériel, symbolique) ne sont pas cinq colonnes obligatoires. Une représentation locale partielle peut être utile et opérable, sans prétendre constituer un élément complet de la variété. Distinguer variables du travail, environnement informatique, Mission et contexte scientifique. Réutiliser les mécanismes de références, propriétés, ressources, domaines et conditions identifiés précédemment; ne pas assimiler le contexte scientifique à ExecutionContext (contrôle d'exécution).

## 2. Réalisations candidates

| Besoin | Solution | Conditions |
|---|---|---|
| Contexte particulier | Valeur, tuple, ensemble, graphe, référence externe, fonction ou combinaison; portée et version | Aucun embedding ou type numérique obligatoire. |
| Application d'une condition | Prédicat/fonction sur données et contexte pertinent, avec domaine et preuve | Réutiliser Principe/Capacité/ER; contexte inconnu n'est pas faux. |
| Géométrie g_c | Assemblage tensoriel sur coordonnées fournies; matrice dans modèle fini | L'interaction non symétrisée ne doit pas être déclarée métrique. |
| Distance | Norme pondérée ou autre distance validée sur espace concret, géodésique seulement si utile et définie | Distance catégorielle et métrique numérique ne sont pas universellement comparables. |
| Couplage X,c et poids | RHS composés avec fonctions H,J,K; événements pour changements discrets | Réutiliser solveurs et états; pas de vectorisation de E_contexte inventée. |
| Sensibilité | Dérivées, Hessien et normes sur opérateur différentiable; tests de perturbation pour fonctions non différentiables | Un test de différence finie est une observation locale, pas le gradient universel. |
| Adaptation | Opérateur défini, cible contextuelle et conditions de préservation; interpolation si espace compatible | Utiliser outils du développeur; une cible optimale n'est pas connue par défaut. |
| Vitesse et crise | Produit de normes, comparaison à capacité définie et examen des conséquences | Ne pas inventer seuil ou déclencher état de crise universel. |

**Modèle simple à éprouver :** la Pratique de régression mobilise des conditions de collecte et une propriété sur le prix de parcelle, distinctes des variables superficielles du modèle. Une fonction peut choisir un moyen ou une configuration compatible avec les conditions disponibles. Le même Principe peut être examiné sous c0 et c1 sans imposer un espace vectoriel des quartiers ni changer la Mission. Une adaptation de ressource est distincte d'une adaptation fidèle de Tradition.

## 3. Révisions à instruire

- 002 : le tenseur contient dx_i⊗dx_j mais pas son transposé. Pour un modèle fini, on peut étudier une forme quadratique avec matrice symétrique dont les deux coefficients hors diagonale valent la moitié du coefficient croisé, ce qui préserve g(v,v) de l'expression brute. Cela ne préserve pas le tenseur bilinéaire complet et ne garantit pas SPD. Vérifier valeurs propres ou Cholesky dans le modèle choisi; ne pas corriger 002 silencieusement. Une métrique positive sur variables compatibles, ou une distance non différentielle explicitement fournie, peut suffire.
- 008 : la dérivée affichée de X* est celle obtenue en différentiant H(X*(c,t),c,t)=0 sous hypothèses de régularité et Jacobien inversible. La stricte convexité de J ne suffit pas à établir H=0 à son optimum. Si H est le gradient de J pour une optimisation intérieure différentiable et Hessien inversible, la relation devient défendable localement. Réutiliser un solveur linéaire plutôt que former explicitement l'inverse ([scipy.linalg.solve](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.solve.html)). Pour contraintes actives, étudier les conditions correspondantes; pas de dérivée automatique de l'argmin.
- 009 : si J est un coût positif minimisé, J(X)=4 et J(X*)=2 donnent 2, hors [0,1]. Si la mesure voulue est un score croissant de qualité, étudier une autre convention, par exemple le rapport inverse pour coûts strictement positifs, ou un écart de coût. Ce sont des propositions conditionnelles, pas une normalisation à appliquer dans le contrat actuel. Les zéros et coûts signés demandent un autre traitement.
- 007 : le terme grad_c X* est généralement une application linéaire/Jacobienne lorsque c est vectoriel. L'ajouter à un état requiert une contraction ou un argument de direction défini. Pour une réalisation finie, examiner une perturbation explicite du contexte comme direction et le produit Jacobien-vecteur correspondant; ne pas assimiler des formes incompatibles par broadcasting. Un simple opérateur d'adaptation fourni peut être préférable à cette formule si les propriétés utiles sont vérifiées.

## 4. Contrats (TLC-FC-24-CONTEXT-)

| IDs | Statut | Travail |
|---|---|---|
| 001 | S | Produit de cinq facteurs, géométrie non construite |
| 002 | E | Tenseur brut, sans symétrisation |
| 003 | S | Garde de vraie distance |
| 004 | E | RHS de w_i |
| 005–008 | C | Couplage, sensibilité, adaptation, dérivée optimale avec preuves |
| 009 | E | Ratio brut J/J* |
| 010–012 | C | Distance normalisée, vitesse d'adaptation, prédicat de crise |

2 S/7 C/3 E. Les trois calculs exécutables et les compositions conditionnelles utilisent des primitives ordinaires; l'enjeu est leur applicabilité. La gestion du contexte local ne nécessite aucun solveur géodésique préalable. Examiner révision des directives lorsque modèle concret plus simple et propriétés défendables. Ne pas doubler Culture.

## 5. Appartenance et dépendances

01 : représentation de conditions scientifiques et règles d'adaptation, composition et propriétés de préservation; 02 : résolution du contexte pertinent à l'activité, providers explicites, effets et réévaluation; 03 : fournir conditions, fonctions et ressources classiques, composition et consultation; 04 : structures mixtes, domaines et unités, compatibilité des espaces, vues et données partielles; 05 : oracles tensoriels, contre-exemples de ratio et géométrie, preuves de compatibilité; 06 : éviter calcul géométrique non requis, coûts de dérivées/solveurs et accès; 07 : outils optionnels; 08 : exemples de contexte local sans champs imposés. Dépendances : Mission, propriétés, objets, Culture, Identité, Temporalité, Robustesse, ER, Tradition et ressources. Cas : contexte symbolique, incomplet, changement de contexte sans changement de Mission, tenseur non SPD, coût nul, Jacobien singulier, forme incompatible.
