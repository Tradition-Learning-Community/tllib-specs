# Communauté — appartenance et réalisation

**Statut :** première passe critique non normative; 4 décembre 2026.

Sources : [design C-D1–C-D21](../../conception/entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [mathématiques §2–8](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/02-community/community.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/community/catalog.json), huit contract.json et manifest.json. Existant : [synthèse](README.md).

## 1. Besoins du design

La Communauté est une entité collective scientifique; ni une collection de modèles ni un réseau seul. L'individu existe indépendamment du rôle, n'est pas une quatrième entité scientifique. Une communauté peut préexister à la Mission, être connue partiellement, ou par des propriétés collectives. Distinguer population de la Mission, population communautaire, cohorte de Disciples, instances temporaires (jury) ou stables (conseil), et relations effectives. Interventions entre générations sans filiation automatique; un avis n'est pas une décision et une reconnaissance n'est pas une validation automatique. Plusieurs rôles/ressources et branches peuvent coexister.

## 2. Déclinaison du huit-uplet

| Composante théorique | Réalisation candidate | Limites et besoins |
|---|---|---|
| A : espace d'acteurs, ensembles par rôles, structure hilbertienne d'affinité | Index d'acteurs et appartenances référencées, requêtes/vues ou sources externes; ensemble fini exact si population connue; vecteurs d'affinité ou produit scalaire fourni si réalisable. | Un produit scalaire doit être défini et satisfaire ses propriétés. Population inconnue ≠ vide. Ne pas faire du nombre de connexions un seuil d'admission. |
| R : réseau (V,E,W,Phi), adjacency et connectivité | Graphe référencé ou matrice creuse, vues fonctionnelles selon relations; utiliser Laplacien et solveur spectral adaptés. | Définir le sens des arêtes, fréquence, intensité, poids et normalisation. Un réseau observé partiellement n'établit pas la cohésion totale. |
| Vc : produit de Valeurs collectives | Composition des références aux Valeurs, noyau et projections, conditions de consensus. | Ne pas remplacer le collectif par la moyenne des Valeurs individuelles. La distance, les termes non explicités et l'échelle doivent être précisés. |
| N : narratif | Corpus, expressions, documents, fonctions ou autres ressources versionnées; liens et provenance. | Un fichier ou embedding ne définit pas à lui seul la continuité symbolique. |
| T : transmission | Références aux Pratiques, Messages, activités et opérateurs; composition sous conditions et suivi des résultats. | Une copie de poids n'est pas la transmission scientifique. |
| M : mémoire collective composite et dynamique | Relations entre traditions, rituels, narratif et composantes de la source; conservation et requêtes, états versionnés; éventuels opérateurs de reconstruction définis. | La mémoire scientifique n'est pas réductible à un journal d'événements. Le stockage ne garantit pas son invariant. |
| E : composante conservée | Référence formelle et résolution selon autorité; distinguer occurrences dans la source, dont E_exp. | Ne pas identifier arbitrairement E à un score d'expérience, à un champ informatique ou à la légitimité. |
| G : générateur d'identité collective | Fonction/référence opératoire sur acteurs, Valeurs et narratif avec état, temps et sorties compatibles; opérateurs définis si disponibles. | Continuité d'identifiant informatique ≠ préservation de l'identité collective. |

La légitimité L (§2.5) est une structure distincte, non une neuvième composante. Les fonctions de reconnaissance peuvent utiliser des agrégations classiques si poids, votes/évaluations, r(a) et population sont définis. Le choix d'une règle communautaire ne se confond pas avec RBAC logiciel. Les procédures de validation exigent des participants, critères, provenance et résultats identifiables.

### Déclinaisons concrètes de cohésion, mémoire et dynamiques

Pour un réseau **fini, complet, non orienté à poids non négatifs** avec convention de Laplacien établie, construire la matrice creuse, calculer lambda2(L) et comparer au seuil prescrit si disponible. Le calcul spectral est une opération générale, non un nouveau moteur TL. Pour un petit graphe, une décomposition dense peut suffire. Pour un grand graphe symétrique, un solveur itératif peut réduire le coût; vérifier résidu et multiplicité, taille minimale et composantes isolées. Si réseau orienté, la symétrisation change le problème : ne pas l'appliquer par défaut. C2 ajoute une contrainte de longueur des chemins; lambda2 seul ne la prouve pas. Les définitions du design (CC1–CC4) et les axiomes C1–C4 de la source ne doivent pas être fusionnés par numérotation.

Pour une population partiellement connue, représenter séparément les acteurs et arêtes observés, le périmètre de connaissance et les propriétés attestées. Une borne ou estimation globale n'est envisageable qu'avec hypothèses de couverture; le graphe observé peut servir à calculer un résultat local. Aucun zéro par défaut pour les arêtes inconnues. Les métriques d'entropie, information mutuelle, coût de transmission et courbure exigent des mesures/espaces définis. Le quotient spectral suppose dénominateur non nul; les cas singleton ou vide nécessitent traitement, pas un score fabriqué.

Les équations couplées sur A, R, Vc, N, identité comprennent bruit corrélé, opérateurs de transmission et gradients. Une population évolutive n'est pas spontanément un vecteur différentiable : examiner observables, représentations de mesures et transitions d'acteurs. Une dynamique numérique finie peut traiter une projection définie du collectif, avec modèle et conditions documentés. Une mise à jour discrète d'appartenance n'est pas une approximation validée de dA/dt sans lien mathématique. Les ruptures et sauts peuvent nécessiter un simulateur événementiel couplé à des solveurs; ne pas inventer les lois. Ces pistes restent pertinentes même si le contrat actuel refuse leur exécution.

## 3. Contrats réellement publiés

Préfixe TLC-FC-02-COMMUNITY-. Huit IDs (002 absent du catalogue, ne pas le créer). Tous structural_only.

| ID suffixe | Obligation actuelle |
|---|---|
| 001 | Admissibilité : variante historique, valeurs opaques et réserves exactes, describe/validate |
| 003 | Dynamique : description/validation, pas de choix de processus ou intégrateur |
| 004 | Équation : description sans inventer opérandes/dimensions |
| 005 | Invariants : préservation, pas d'évaluation |
| 006 | Invariant bloqué COMMUNITY-DECISION-001, 29 éléments non résolus, erreur COMMUNITY_ERR_UNRESOLVED_SCIENTIFIC_SEMANTICS |
| 007 | Métrique : représentation sans métrique/seuil inventé |
| 008 | Opérateur : dépendances Maître/Disciple symboliques et documentaires, aucune importation de comportement |
| 009 | Relation : description sans domaine/codomaine ou évaluation inventés |

Le 006 a statut scientifique external_provider_required mais exécution structural_only; brancher simplement un callback ne l'autorise pas. Les autres sont preserved_unresolved. Les huit opérations partagent la construction/validation de spécifications et les erreurs normatives, avec contenus et obligations propres. Examiner un traitement structurel générique paramétré par métadonnées plutôt que huit implémentations indépendantes; garantir les différences d'erreurs, de provenance et de variantes. L'exécution scientifique réelle doit devenir un travail explicite dès que le modèle computationnel, les opérandes et les conditions sont défendables. Il n'est pas nécessaire d'attendre la résolution de tous les invariants pour représenter des acteurs et soutenir des échanges locaux.

## 4. Appartenance et réalisation candidate

| Composant | Travail |
|---|---|
| 01 Core/API C++ | Identité/relations communes, vues communautaires, structures composites et descripteurs, conditions et opérations collectives propres à TL; pas un graphe universel assimilé à C. |
| 02 Runtime | Résolution des dépendances documentaires/exécutables, activités et interventions, compositions, résultats et refus, cohérence des effets; pas de validation collective inventée. |
| 03 Python | Consultation, configuration, intégration des sources et acteurs externes, composition d'activités locales, accès aux primitives communes. |
| 04 Data | Graphes, vues de populations, références vers corpus/ressources, données partielles, formes et mémoire; pas d'ownership global de tous les modèles. |
| 05 Conformance | Vérifier 8 contrats, variantes, refus et blocker exact; tests de graphe et mémoire sous hypothèses explicites, limites des estimations. |
| 06 Performance | Mesures d'accès aux relations, coût graphes creux, éviter copie de population et duplication des ressources. |
| 07 Build | Réutiliser CI/distribution, dépendance graphe/solveur seulement si besoin mesuré. |
| 08 DX | Exemples d'acteur préexistant, intervention intergénérationnelle sans filiation, communauté partiellement connue et distinction avis/décision. |

Bibliothèques candidates : collections standard pour index de petits systèmes; [SciPy csgraph](https://docs.scipy.org/doc/scipy/reference/sparse.csgraph.html), [laplacian](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csgraph.laplacian.html), [eigsh](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.eigsh.html) pour algorithmes généraux; une bibliothèque de graphe spécialisée seulement si nécessaire. Ne pas importer la logique de gouvernance ou de décision d'un framework multi-agent à la place de la science TL. Les dépendances externes et les ressources fournies par l'application restent distinctes.

Dépendances du design : individu, Maître, Disciple, relations et objets, cohorte, générations et branches, mémoire, Tradition, valeurs, contexte, évaluation-régulation, activités et cadre pratique. L'identité d'acteur doit survivre aux changements de rôle; les vues de population ne déterminent pas l'existence ou la qualification de la Communauté.

## 5. Cas et réserves

Comparer graphe fini complet vs observation partielle, chemin manquant vs inconnu, arêtes orientées vs symétriques; qualifier sans effacer les blockers; tester Conseil temporaire et rôle d'acteur indépendant, aide intergénérationnelle sans modification de filiation, ressources partagées et décisions contextualisées. Pour les nouvelles réalisations, tester des graphes analytiques connus et résidu spectral, erreur d'observation, trajectoires et conditions; pas de conclusion sur la Communauté totale à partir d'une métrique locale. Aucun test réalisé dans cette fiche; les acceptances seront relues individuellement en qualification.
