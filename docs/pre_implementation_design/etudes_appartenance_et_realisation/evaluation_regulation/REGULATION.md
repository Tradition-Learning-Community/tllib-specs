# Régulation — appartenance et réalisation

**Première passe critique, groupe 05 — 4 décembre 2026.** [Design ER](../../conception/evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `1abcf1f8ea8898d3919198097f7ed9875b4d5523`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/19-regulation/regulation.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/regulation/catalog.json), 20 contrats contract.json lus (objectifs, obligations et interdictions), statuts contrôlés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Produit main vérifié au commit `ee41bfcb73621f297c805ae0249d5fd5dc535204`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`. Manuscrits non relus intégralement dans cette passe. [Méthode](../README.md) et études [entités](../entities/README.md), [objets](../objects/README.md), [relations](../relations/README.md), [structures](../structures/README.md). Les solutions ci-dessous sont des propositions computationnelles et de révision de directives, non des contrats nouveaux ou des tests réalisés.

## 1. Travail à obtenir

La régulation corrige, adapte et réconcilie. Elle exploite les informations issues de l'évaluation, les observations, les participants et les conditions scientifiques. Elle peut modifier une Pratique, un Guidage, un contenu ou une relation, agir sur une ressource externe, ou proposer une action sans la réaliser. Elle n'est ni un optimiseur ML, ni une mutation automatique à chaque mesure, ni un ordonnanceur universel. Réutiliser les activités et mécanismes de modifications cohérentes du groupe relations.

Les composantes R, D et F du système ER articulent correction/adaptation/réconciliation, diagnostic/intervention/ajustement et circulation du feedback. Ne pas créer trois moteurs ou trois workflows rigides. Les responsabilités peuvent être exécutées dans un même appel lorsque les conditions et autorisations sont satisfaites, mais demeurent distinctes. Le calcul d'un delta n'autorise pas une mutation; l'autorisation n'est pas une garantie d'effet.

## 2. Mécanisme opérationnel candidat

Observation et évaluation peuvent nourrir un diagnostic contextualisé. Une proposition de correction identifie les éléments concernés, l'opération ou moyen disponible, ses conditions et le résultat recherché. Une décision ou un mécanisme habilité peut autoriser l'activité; celle-ci produit des résultats et effets qui doivent être examinés ensuite. Les liens et provenance doivent rester accessibles, sans dupliquer l'état des acteurs ni les modèles. Pas d'obligation de traverser toutes ces responsabilités à chaque opération élémentaire; une décision et son exécution peuvent être composées selon le contrat applicable.

Exemple : un Disciple entraîne une régression avec un optimiseur externe, une observation montre une propriété de monotonie violée sur son domaine. La régulation peut conduire à changer le guidage, proposer une Pratique contrainte ou demander de nouvelles observations. Réutiliser l'optimiseur et les mécanismes de contraintes existants. Le choix de solution n'est pas déduit d'une formule de delta universelle. Une Pratique corrigée doit pouvoir être évaluée de nouveau. Distinguer l'effet sur la ressource, la relation scientifique et l'éventuel acquis du Disciple.

Réguler des ressources partagées peut affecter plusieurs activités. Réutiliser les mécanismes de références et de concurrence, préparer les changements locaux cohérents, vérifier les versions et conditions, ne pas bloquer les travaux indépendants. Si une fonction externe a modifié le modèle puis échoué, conserver le résultat indéterminé et réconcilier avant reprise; aucune transaction universelle ni rollback imaginaire. L'effet d'une correction n'est pas propagé automatiquement à toutes les relations. Le temps de réaction scientifique et le temps d'exécution machine restent distincts.

## 3. Déclinaisons computationnelles

| Besoin source | Réalisation candidate | Réutilisation et limites |
|---|---|---|
| Validité et réactivité | Prédicats sur éléments d'ER et comparaison du délai au seuil | Réutiliser conditions et mesures de temps; pas de délai universel, pas d'appel caché Evaluation. |
| Autocorrection collective, solutions | Collections de propositions, RHS vectoriel, moyenne pondérée et exponentielle | Les solutions hétérogènes ne sont pas forcément additionnables. Pour un espace commun fini défini, somme et comparaison sont simples; sinon examiner ensemble de solutions et activités de sélection/composition. |
| Feedback 360 | Relations de feedback adressées par participants; vues matricielles denses ou creuses si scores compatibles | Le F_ij source est une expression affine, non toute interaction. Pas besoin de matrice NxN matérialisée si interactions clairsemées et représentation justifiée. Absence d'observation ≠ score 0. |
| Delta de correction | Combinaison de différences d'états, poids softmax, écart à l'idéal et gradient collectif | Espace commun et N>1; réutiliser primitives et softmax stable. L'axe et la population de normalisation doivent être explicites; pas de normalisation additionnelle ni mutation implicite. |
| Adaptation W_f | Opération sur poids et critères de consensus si la loi et ses types sont définis | Le scalaire d'erreur et la matrice de relaxation de la source ne sont pas additionnables sans règle. Étudier une formulation de correction effective plutôt que conserver indéfiniment une expression inexécutable. |
| RHS X,F,R | Matrices/vecteurs et produits dans un modèle fini avec espaces compatibles, fonctions et perturbations fournies | Réutiliser algèbre, AD, opérateurs et solveurs; pas de broadcasting arbitraire. Un état X scientifique n'est pas automatiquement un vecteur de paramètres ML. |
| Adaptation de A | Produit extérieur, relaxation et combinaison matricielle | Les dimensions doivent être déclarées. Calcul du RHS et intégration/projection distincts; une matrice apprise n'est pas une règle de stabilité garantie. |
| Lyapunov et stabilité | Somme de carrés de normes, examen des dérivées et spectres quand modèle fourni | Une fonction positive ne suffit pas à établir décroissance. Réutiliser algèbre et solveurs, tester trajectoires, distinguer preuve de stabilité et simulation. |
| Résilience, bifurcations | Calcul de borne, comparaisons strictes, spectres et statistiques fournis ou calculables sur modèle défini | Ne pas confondre seuil satisfait et preuve de résilience. B_plus et B_minus conservent leur parenthésage; pas de changement automatique de rôle/branche. |
| Gouvernance et sauvegardes | Observations, conditions, instances et décisions, provenance et contrôle de portée | Pas de procédure d'autorité, rotation ou calendrier inventés à partir d'un texte de sauvegarde. |

### 3.1 Résoudre les problèmes utiles plutôt que figer les contradictions

**Signe de la dynamique X (016).** Pour cible fixe, sans autres termes, e=X-X_ideal donne e'=-Ae. Dans le cas scalaire A=-1, e'=e et e(t)=e(0)exp(t): divergence. Si la dynamique doit corriger l'écart, une réalisation candidate est A symétrique définie positive dans le terme A(X_ideal-X). Avec A=1 le même exemple donne e(t)=e(0)exp(-t). En dimension finie et cible fixe, une borne uniforme positive sur la partie symétrique donne une décroissance de la norme pour le système homogène. Ce n'est pas une preuve du système complet avec couplages et perturbations. Proposer explicitement cette correction de la directive ou un changement de convention équivalent avec preuve, après revue scientifique. Ne pas simplement coder A négative, ni inverser silencieusement le signe dans l'implémentation conforme actuelle. Des interventions discrètes justifiées peuvent fonctionner indépendamment de cette dynamique.

**Poids de feedback (006/007).** La somme d'un scalaire d'erreur quadratique et d'une matrice n'est pas typée. Pour une réalisation particulière où le feedback est une fonction affine de W_f, le consensus est fourni et les observations fixes, examiner la minimisation de l'erreur de consensus avec un optimiseur existant; gradient de la perte par rapport à W_f et mise à jour de même forme. Ce serait une proposition de loi différente, non un calcul de la formule actuelle. Comparer à une référence, contrôler signe, décroissance et effets. Si le besoin réel est simplement de sélectionner/réviser les sources de feedback, une règle explicite de comparaison des observations pourrait être plus adéquate qu'une dynamique matricielle continue. Pas de matrice identité ou broadcasting arbitraire.

**Normalisation du feedback (005).** Une softmax sur un seul scalaire donne 1, ce qui n'établit pas une distribution de poids entre pairs. Pour un cas où les poids sont destinés à représenter les contributions relatives des autres participants, étudier la softmax d'un vecteur des scores correspondants; préciser axe, masques et traitement du 1/(N-1) supplémentaire. Comparer les effets selon taille de population et scores. Le contrat actuel exige les valeurs fournies et le facteur, ne pas supprimer ce dernier; une autre convention peut être proposée si elle sert mieux le fonctionnement. Réutiliser [scipy.special.softmax](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.softmax.html) ou le backend externe, qui traite déjà les questions de normalisation et stabilité numérique. La bibliothèque n'en décide pas la population scientifique.

Pour des modèles temporels finis, utiliser fonctions RHS et solveurs disponibles (ODE ou SDE selon nature du bruit), avec conditions initiales et domaine, comparer trajectoires, convergence numérique et stabilité. Une simple correction discrète par activité peut être préférable à l'intégration continue pour un système TL vivant. Ne pas faire du simulateur le moteur obligatoire de la bibliothèque. Les approximations et les évolutions de directives doivent préserver les propriétés réellement nécessaires, avec oracles et limites. Un calcul de stabilité d'une représentation particulière ne garantit pas la convergence générale TL.

## 4. Contrats et regroupements possibles

Préfixe TLC-FC-19-REGULATION-. S=structural_only, C=conditionally_executable.

| IDs | Statut | Travail |
|---|---|---|
| 001 | C | Validité et délai de réaction |
| 002–003 | C | RHS autocorrection collective et agrégation des solutions |
| 004–005 | C | Entrée feedback et delta avec N>1, résultat sans mutation |
| 006 | C | RHS W_f avec preuve de compatibilité dimensionnelle, préserver les deux termes |
| 007 | S | Ambiguïté scalaire/matrice et signe |
| 008–011 | C | RHS X,F,R et A adaptative |
| 012 | S | Conditions et affirmation de convergence vers maîtrise |
| 013 | C | Borne de résilience et comparaison sous conditions |
| 014 | S | Convergence couplée et lacunes |
| 015 | C | Valeur candidate Lyapunov, pas preuve de décroissance |
| 016 | S | Contradiction du signe de A |
| 017–018 | C | Prédicats bifurcations, B_minus = spectre négatif AND (tension OU manque transparence) |
| 019–020 | S | Contraintes/risques/sauvegardes et limites générales |

14 C/6 S. Les 20 obligations n'exigent pas vingt classes ni vingt moteurs. Plusieurs partagent des validations de formes et domaines, calculs d'expressions, produits, réductions et gardes. Les 007/016/020 signalent des problèmes réels: étudier des corrections utiles et les soumettre à révision des directives plutôt que fabriquer des services de consultation des contradictions qui encombreraient l'API. Les affirmations de convergence doivent être traitées comme exigences/propriétés à vérifier dans le modèle défini, pas comme fonctions renvoyant un booléen de stabilité sans preuve. Les providers de normes/gradients/produits peuvent être remplacés par réutilisation de primitives quand les données et fonctions sont disponibles, sans inventer les opérandes scientifiques. 005 renvoie seulement delta et 006 exige compatibilité explicite avant combinaison: conserver ces frontières dans le produit conforme actuel.

## 5. Tests futurs

Oracles analytiques simples pour les RHS, somme affine, delta, Lyapunov et comparaisons strictes; N=1, formes incompatibles, norm/denominator invalides, gradient absent, feedback à partir d'observations partielles, signe A=±1, correction divergente, perturbation inconnue, décision sans autorisation, même ressource partagée et effets externes indéterminés. Tester que le calcul du delta ne modifie rien, qu'une intervention autorisée est traçable et que la réévaluation ne conclut pas automatiquement à une transformation. Pour une réalisation proposée de W_f, comparer gradient analytique et numérique et évolution de l'erreur sur données définies. Pour une softmax par population, tester invariance au décalage des scores, forme et normalisation sur l'axe explicite, sans modifier la formule de 005. Aucune de ces vérifications n'a été exécutée ici.

## 6. Appartenance candidate

| Composant | Travail |
|---|---|
| 01 Core/API C++ | Compositions et conditions scientifiques de régulation, propositions/résultats et règles d'effets, primitives communes; pas de moteur de contrôle général réinventé. |
| 02 Runtime | Invocations d'activités correctives, providers et contexte, annulation, coordination locale, résultat indéterminé et réconciliation; aucune mutation déclenchée par la seule valeur d'une mesure. |
| 03 Python | Composition d'activités et moyens externes, configuration des opérateurs et observation des effets, façades ergonomiques sans duplication scientifique. |
| 04 Data | Vues d'états, feedback, graphes et matrices, types/espaces, versions et ressources, interop AD/optimiseurs. |
| 05 Conformance | Tests des 20 contrats, contre-exemples mathématiques, preuves d'autorisation et comportement en concurrence, tests des réalisations candidates. |
| 06 Performance | Réutilisation calcul creux/algèbre, coût de feedback, mise à jour locale, différentiation et solveurs; éviter NxN inutile et réévaluations complètes. |
| 07 Build | Intégrer seulement dépendances justifiées, standard C++ et backends facultatifs; CI existante. |
| 08 DX | Exemples de correction concrète, décisions et réévaluation, distinction effet informatique/scientifique, limites et reprise. |

Candidats externes: [SciPy softmax](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.softmax.html), [scipy.optimize.minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html), NumPy/Eigen et AD/optimiseurs du développeur. Documentation des deux fonctions SciPy consultée, intégration non testée. Dépendances: Évaluation, objets, acteurs, relations, activités, état, temps/contexte, mémoire, instances communautaires, Cascade, robustesse, équité, fidélité et dérive. Aucune dépendance obligatoire décidée. 

## Complément — réemploi de mécanismes de correction et de contrôle

Ne pas réimplémenter une boucle de contrôle, un détecteur de changement ou un mécanisme d'adaptation d'un modèle s'ils sont déjà offerts par la ressource. Exemple : [River ADWIN](https://riverml.xyz/latest/api/drift/ADWIN/) détecte des changements statistiques sur une série ; il peut fournir une observation à la régulation (et non une décision de dérive de Tradition). Un solveur de contrôle/optimisation déjà fourni peut proposer ou appliquer une correction pour un modèle défini ; ses contraintes, état, convergence et effets doivent être attribués. Préférer une intervention explicite suivie d'un réexamen à un auto-retrain opaque. Le runtime unique, les décisions scientifiques, la publication locale et la réconciliation demeurent nécessaires. Tests PD04/07/10 : fausse alerte, changement de contexte légitime, correction sans effet ou effet indéterminé, modèle partagé, révision concurrente et refus scientifique même si l'optimiseur converge. Les arbitrages RV existants, notamment REGULATION-016, ne sont pas résolus par ces outils.
