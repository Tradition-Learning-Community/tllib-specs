# Maître — appartenance et réalisation

**Statut :** étude critique de première passe, non normative; 4 décembre 2026.

Sources : [design M1–M9](../../conception/entities/MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [mathématiques §2–9](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/00-master/master.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/master/catalog.json), 16 contract.json et manifest.json du domaine. Existant commun : [synthèse](README.md).

## 1. Nature du travail

Maître = individu identifié, qualifié pour la maîtrise et le guidage, non modèle expert, dataset, algorithme ou solveur. M0 peut apprendre, recevoir des contributions et évoluer sans connaître la solution de la Mission. Distinguer identité d'acteur, rôle et relation dans un système, qualification R1–R4, cinq profils et hybrides, état scientifique, ressources techniques, interventions et filiation. Ni niveau logiciel ni rang fixe à créer.

## 2. Déclinaison de l'anatomie

Le septuplet théorique M = (K, nu, E, P, A, R, S) n'impose pas sept champs calculables ou sept classes natives. Les choix ci-dessous sont des **candidats**.

| Composante et structure de la source | Réalisation à étudier | Réutilisation / condition |
|---|---|---|
| K : fibré trivial E=B×F, projection sur B; F de Hilbert infini | R : conserver B, fibre et projection comme références typées. E : produit fini de connaissances explicites et données/fonctions tacites associées, projection sur la base exacte pour ce modèle. A : approximation par sous-espace fini de F, coefficients de base ou représentation paresseuse. | Collections et fonctions existantes; NumPy/Eigen si coordonnées; ne pas imposer un embedding. Choisir base, norme et projection selon la connaissance; vérifier reconstruction et perte, ou laisser la perte inconnue. Un lien vers des poids n'établit pas le fibré scientifique. |
| nu : complexe simplicial pondéré (V, Sigma) | E : ensembles de sommets et simplexes finis avec fermeture par faces, poids et références aux Valeurs. A : sous-complexe lorsque observation partielle, distinguer absent/inconnu. | Collections standard pour petits complexes; GUDHI SimplexTree si opérations topologiques justifient son coût; poids TL séparés d'une filtration GUDHI. Ne pas créer des simplexes à partir de cooccurrence sans règle. |
| E : exemplarité par divergence KL; R2 formule de distance normalisée | E : calcul de chaque expression distincte sur opérandes et distributions définis; A : distributions empiriques sur fenêtre explicite. | scipy.special.rel_entr, NumPy; réutiliser divergence et distance. Zéros, support incompatible, Dmax nul, choix des traits et distribution cible à traiter explicitement. Ne pas assimiler les deux formules ou borner artificiellement 1-KL à [0,1]. |
| P : famille d'opérateurs sur Disciple et contexte, optimisation de theta | E : fonctions/callbacks avec signatures, contexte, effets et composition; optimisation classique lorsque cible, perte et domaine sont fournis. | Réutiliser solveur/optimiseur et modèle du développeur. Une démonstration ou question peut être une fonction; son effet TL doit être qualifié séparément. Une mission ouverte n'exige pas de cible connue. |
| A : autorité, fonction sigmoïde de termes pondérés | E : composition numérique banale si f, g, h, poids et légitimité contextuelle sont déterminés. Q : modalités de reconnaissance non définies par un score ML. | Réutiliser opérateurs mathématiques; pas d'auto-légitimation ni de seuil arbitraire. |
| R : vecteur relationnel, norme L2, modulation pédagogique | E : vecteur nommé et norme si composantes et échelle explicites. A : estimateurs issus d'observations seulement si justifiés. | Algèbre linéaire standard. Ne pas déduire empathie/patience d'un délai réseau ni normaliser sans base. |
| S : centralité, prestige, profondeur de lignée | E : requêtes sur réseau et filiation définis; degré/intermédiarité selon choix source, somme des poids et distance si relation complète. | Graphes creux et algorithmes existants; ne pas calculer le prestige global sur un graphe partiel comme s'il était exhaustif. |

### Dynamique et conditions

R1 : dimension et entropie nécessitent espace, mesure et seuils; compter des fichiers ne suffit pas. R2 : alignement connaissance-valeurs-actions exige projections, observations et métriques. R3 : possibilité d'une transformation non nulle, distincte d'un appel réussi. R4 : reconnaissance contextualisée. Les axiomes et invariants (courbure, information mutuelle/coût, trou spectral), horizon, rupture et bornes de transmission restent des expressions et questions à traiter, non une collection de pertes ML.

Exemples de pistes : matrice creuse et solveur spectral pour lambda2(L) lorsque le graphe et la normalisation sont fixés; information mutuelle estimée sur variables et distribution spécifiées (biais/échantillonnage à mesurer); opérateurs de gradient et solveurs ODE pour une dynamique déterministe finie; laplacien combinatoire pour nu si simplexes, orientation, poids et conditions sont définis. Pour le fibré et les dynamiques stochastiques, projeter puis discrétiser uniquement avec lois, conditions initiales et bruit spécifiés; comparer convergence et invariants à une référence. L'intégrateur ODE seul ne traite pas le bruit de Wiener. Ne pas annuler des termes manquants. Les axiomes de stabilité/isomorphisme du complexe ne se démontrent pas en testant quelques perturbations; séparer test local et preuve générale.

**Questions utiles :** la divergence KL et la distance comportementale décrivent-elles deux niveaux d'exemplarité? Quelle topologie/distance pour Hausdorff? Comment typer les espaces des connaissances et des actions, et la comparaison du Maître au Disciple? Quels observables et constantes sont spécifiques à une Mission? Ce sont des travaux de formalisation/expérimentation ciblés, non des prétextes à empêcher toute constitution.

## 3. Contrats réellement publiés

Préfixe des identifiants : TLC-FC-00-MASTER-. Tous les 16 sont recensés ci-dessous, sans modifier leur statut. Pour chaque suffixe, lire handoff/features/TLC-FC-00-MASTER-xxx/contract.json et manifest.json au snapshot cité.

| Suffixes | Obligation observable actuelle | Besoin technique |
|---|---|---|
| 001,002 | Descripteurs des seuils empiriques et constantes théoriques | Collections exactes, provenance, statut; pas de valeurs déduites |
| 005,006,013 | Septuplet, définition conceptuelle, distinction expert | Déclaration immuable et références; pas de calcul ou de layout imposé |
| 015,016 | Valeurs/état symbolique et état composite | Descripteur; préservation exacte |
| 003,004 | Contraintes admissibles et réservées | Mode non résolu et évaluation opaque conditionnelle |
| 007,008,009 | Dynamiques admissibles/réservées et rupture | Même frontière de provider, aucune simulation inventée |
| 010,011,012,014 | Invariants, métriques, opérateurs, relation Maître–Disciple | Provider explicite, référence et résultat préservés; pas de mutation scientifique |

Bilan : 7 structural_only, 9 conditionally_executable; 003 et 007 ont external_provider_required, les autres conditionnels preserved_unresolved. Les contrats partagent identité, références, collections ordonnées, provenance, erreurs et enveloppes; ils laissent une liberté d'architecture interne. Le contrat 004 n'autorise pas à inventer les seuils, convertir les opérandes opaques en tenseurs ou muter un domaine. Le 005 ne prescrit pas le layout concret du Maître. Les obligations exactes des 16 restent distinctes, même si le traitement informatique est commun.

Une déclinaison mathématique proposée au §2 ne change pas ces restrictions. Examiner ultérieurement si un contrat opaque peut être rendu exécutable grâce à une définition complète et des oracles, au lieu de pérenniser un wrapper qui ne ferait que renvoyer une valeur externe. Documenter la différence entre provider d'une capacité mathématique et provider de la totalité du résultat scientifique : le second peut déplacer excessivement la responsabilité TL hors de tllib. Examiner contrat par contrat, sans conversion automatique.

## 4. Appartenance et dépendances candidates

- **Core/API C++ (01)** : composition scientifique Maître, identité d'acteur et de rôle (besoin design), structures et descripteurs; réutiliser les primitives exactes du shared. Un éventuel support natif des formes mathématiques communes ne signifie pas que chaque objet ait une classe native propre. Examiner un modèle de référence commun et une façade plutôt qu'une hiérarchie Maître/Expert.
- **Runtime (02)** : gates de 9 features, invocation des opérateurs et gestion des activités, contexte, résultats et erreurs. Réutiliser FeatureRegistry/ProviderRegistry; l'évaluation scientifique définie ne doit pas devenir une règle du dispatcher.
- **Python (03)** : composition des primitives, association de fonctions/modèles externes, accès et configuration; provider ou façade sans duplication de la science. Pas de binding par composante théorique si une interface commune suffit.
- **Data & Interop (04)** : représentation de coordonnées et références externes, contrats de domaine/codomaine, support numérique/graphes/structures symboliques, lifetime des ressources. Aucun tenseur GPU obligatoire déduit de ces 16 contrats.
- **Conformance (05)** : exactitude des descripteurs, conservation des inconnus et erreurs, tests positifs/négatifs de provider; pour nouvelles déclinaisons, oracles, invariants et limites d'approximation.
- **Performance (06)** : mesurer coût des copies, résolution, appel provider, calcul spectral, projection; ne pas optimiser un calcul non défini.
- **Build (07)** : réutiliser la chaîne existante; qualification optionnelle d'un backend si besoin, licence et taille de distribution.
- **DX (08)** : constitution, guidage, qualification distincte, exemple de Mission ouverte; montrer ressources externes et limites sans exposer toute l'anatomie au développeur.

Dépendances scientifiques de design : Individu/acteur (commun), Disciple, Communauté, Valeurs et autres objets, relations, contexte, mémoire, filiation, évaluation-régulation. Dépendances contractuelles : références exactes; ne pas convertir un lien scientifique documentaire en dépendance d'exécution. Candidats transversaux à reprendre : projections, collections composites, prédicats, fonctions/opérateurs, données, graphes, provenance, activités et état.

## 5. Tests et décisions ouvertes

Cas d'étude proposés : projection d'un produit fini; sous-espace de dimension croissante et erreur sur un signal connu; complexe fermé par faces vs complexe invalide; distributions identiques et incompatibles; même individu avec ressources changées; relation communautaire partielle; provider absent, invalide, résultat correct sans effet scientifique implicite. Examiner si une construction déclarative générée depuis les contrats réduit la duplication des sept descripteurs, sans importer handoff en runtime ni remplacer l'oracle indépendant par l'implémentation elle-même. Les tests acceptance doivent être relus lors de la qualification d'implémentation. Aucun test effectué ici.

Références externes candidates : [GUDHI SimplexTree](https://gudhi.inria.fr/python/latest/simplex_tree_ref.html), [SciPy rel_entr](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.rel_entr.html), [laplacian](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csgraph.laplacian.html), [eigsh](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.eigsh.html), [solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html). Documentation consultée, intégrations non testées.
