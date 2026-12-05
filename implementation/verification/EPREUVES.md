# Épreuves détaillées de conception (AF11–AF16)

Vue locale des 236 cas sources, avec leur famille E01–35. Les lignes des six matrices sont reprises sans reformulation de la situation ni du résultat attendu ; seule la colonne Famille est ajoutée selon [TRACABILITE_ET_EPREUVES.md](../../docs/pre_implementation_design/consolidation_architecturale/02_primitives_communes/TRACABILITE_ET_EPREUVES.md) (blob `40ae450b5bd657310a1ac741847240849764980b`). Sources verrouillées pour cette extraction : `9f84b2817ac269cc14de621df20d4fdb6f738b37`. Ce document est un support de préparation des tests, non une nouvelle autorité scientifique, une liste d'acceptances normatives ou des résultats de tests exécutés. Les cas impliquant une révision normative restent des contre-épreuves de conception et ne rendent pas la révision applicable.

Sélectionner les cas pertinents dans la carte de contribution selon les PC/F/PD concernés (voir [CONFORMANCE](CONFORMANCE.md)). Les valeurs, entrées, résultats et erreurs normatifs exacts restent ceux du snapshot scientifique. C05 distingue une épreuve de support, une acceptance TLC-FC et une preuve intégrée ; aucune exécution fictive.

## Analyse fonctionnelle 1

Source : [01_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](../../docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/01_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) ; blob Git `6df6448aa0aa3ec0e306532bc0f089c6d21fb7b8` au commit `9f84b2817ac269cc14de621df20d4fdb6f738b37`.

| Cas | Situation | Résultat attendu | Famille |
|---|---|---|---|
| AF11-T01 | Deux systèmes S0 et S1 avec chacun un ID local D0 | Résolution dans le bon espace, pas de confusion ; forme exacte des clés à décider. | E01 |
| AF11-T02 | Même acteur identifié dans S0 et S1, rôles/qualifications différents | Identité partagée si établie, portées et preuves distinctes. | E01 |
| AF11-T03 | Deux Disciples utilisent une ressource B | Deux identités et attributions ; aucune copie obligatoire ni assimilation des acquis. | E02 |
| AF11-T04 | Remplacement d'une ressource B→B2 | Association modifiée ; ni nouveau Disciple ni transfert de maîtrise automatique. | E02 |
| AF11-T05 | Deux objets portent mêmes bytes/expression | Pas de fusion automatique ; partage de support possible. | E01 |
| AF11-T06 | Même contenu, plusieurs Discours | Références et contextes distincts, pas de duplication nécessaire du Message. | E02 |
| AF11-T07 | Un acteur candidat est refusé en Initiation puis revient | Identité et histoire pertinentes conservées, pas d'admission fictive. | E06 |
| AF11-T08 | D0 appartient à deux Cohortes, quitte l'une | Autre appartenance et identité préservées ; effets locaux sous conditions. | E02 |
| AF11-T09 | Relation M0–D0 vs M0–D1 ; relation collective évolutive | Nouvelle dyade distincte ; continuité de la collective selon ses conditions ; pas règle universelle de substitution. | E02 |
| AF11-T10 | Deux structures ayant exactement les mêmes membres | Identités/fonctions/conditions non assimilées. | E01 |
| AF11-T11 | Communauté partiellement connue et liste sans membres observés | Inconnu ≠ vide établi ; pas d'agrégat global non justifié. | E04 |
| AF11-T12 | Vue de membres puis modification de l'association | Vue reflète révision pertinente ou signale portée antérieure ; pas deuxième autorité. | E03 |
| AF11-T13 | Artefact reconnu dans corpus C1, référencé dans C2 | Contenu partageable, reconnaissance contextualisée et révision respectées. | E03 |
| AF11-T14 | Fondation générale M0/C0 et candidats sans données ni acquis complets, formulation fournie | Structure disponible si conditions de constitution réunies ; opérations manquantes explicitement distinguées. | E05 |
| AF11-T15 | Mission/Problème indispensables non fournis | Constitution à compléter, pas invention de formulation. | E05 |
| AF11-T16 | Ajout W2 et d'une ressource à S0 | Complément sans réinitialiser M0, D0 ou acquis existants. | E05 |
| AF11-T17 | Admission réussie, quatre conditions de relais non réunies | Pas d'attribution de Maître-relais ou de sommet reconnu de transmission par défaut. | E06 |
| AF11-T18 | 3 des 4 preuves 35-017 satisfaites | Pas de succès des conditions cumulatives, aucune preuve fabriquée. | E06 |
| AF11-T19 | Rupture d'une référence externe partagée | Indisponibilité explicite ; pas effacement du porteur ni résultat scientifique fictif. | E04 |
| AF11-T20 | Réutiliser une Tradition dans S1 puis continuer S0 | Distinguer réutilisation et continuation, préserver références et provenance pertinentes. | E21 |
| AF11-T21 | Simulation de perte d'un support ou acteur | Aucune suppression effective des instances vivantes ; résultats distincts. | E18 |
| AF11-T22 | Enregistrer deux relations du même type dans S0 | Identités distinctes même FeatureId, consultation sans écrasement. | E01 |
| AF11-T23 | Exécution d'une feature structural_only | Refus selon contrat actuel ; aucun succès de mutation scientifique. | E07 |
| AF11-T24 | Ajout d'un participant après gel du FeatureRegistry | Situation évolutive sans modifier arbitrairement catalogue d'implémentations. | E05 |
| AF11-T25 | Deux modifications indépendantes puis conflit sur une référence | Pas d'arrêt global imposé ; résultat indivisible publié de façon cohérente ou refus/réexamen. Étude 1.4/1.6. | E25 |
| AF11-T26 | Dédupliquer deux supports identiques sans fusionner leurs productions | Gain de stockage éventuel, provenance et effets distincts ; mesurer coût. | E22 |

## Analyse fonctionnelle 2

Source : [02_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](../../docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/02_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) ; blob Git `f15278b5c9fce8a5f5e139cad9aadfe3b5e53348` au commit `9f84b2817ac269cc14de621df20d4fdb6f738b37`.

| Cas | Situation | Résultat attendu | Famille |
|---|---|---|---|
| AF12-T01 | Profil Cohorte de 12 coordonnées puis profil de 81 | 12 admises selon 001, 81 rejetées ; pas de produit tensoriel imposé | E08 |
| AF12-T02 | Deux profils identiques non nuls | Distance 0, cosinus 1 à tolérance numérique justifiée | E10 |
| AF12-T03 | Profil nul pour cosinus | Erreur selon contrat, aucun epsilon/default | E10 |
| AF12-T04 | Deux espaces de même dimension mais bases non correspondantes | Pas de comparaison sémantique sans passage défini | E08 |
| AF12-T05 | Produit de blocs vs produit tensoriel réel | Ne pas assimiler ; vérification des opérations exigées | E08 |
| AF12-T06 | Produit fibré fini avec projections explicites et paires incompatibles | Seulement paires de même image ; pas de propriété géométrique inférée | E08 |
| AF12-T07 | Relation non fonctionnelle d'un Principe | Possibilité de plusieurs résultats admissibles ; pas de choix forcé | E08 |
| AF12-T08 | Même propriété portée par expression ou callable compatible | Même observation dans le domaine testé ; pas de preuve générale inférée | E13 |
| AF12-T09 | Principe d'évolution 08-002 sans domaine ni état initial | AST conservé ; exécution de cette équation non autorisée | E07 |
| AF12-T10 | Témoin existentiel trouvé vs recherche incomplète sans résultat | Témoin distingué de l'absence établie et de l'attribution de Capacité | E13 |
| AF12-T11 | Composition f puis g avec sorties incompatibles | Refus ou conversion explicite justifiée ; pas de broadcasting | E09 |
| AF12-T12 | f et g non commutatives | Ordre de composition conservé | E09 |
| AF12-T13 | Opérateur d'activité avec effet et fonction pure identique en sortie | Pas de cache ou répétition automatique de l'acte | E09 |
| AF12-T14 | Somme de contributions de types hétérogènes | Pas d'addition sans espace compatible | E08 |
| AF12-T15 | Pondérations somme nulle ou ensemble vide | Garde pertinente, résultat non inventé | E10 |
| AF12-T16 | KL sur supports incompatibles, facteur nul | Respect du domaine et résultat/erreur spécifié, pas de clamp arbitraire | E10 |
| AF12-T17 | Graphe complet non orienté à 3 sommets poids 1 | Degrés 2, L de diagonale 2 et hors-diagonale -1, spectre 0,3,3 pour L non normalisé | E11 |
| AF12-T18 | Graphe déconnecté dans modèle symétrique défini | lambda2=0 pour L approprié ; aucune qualification globale inférée | E11 |
| AF12-T19 | Même graphe, Laplaciens normalisé et non normalisé | Résultats distingués, cache non interchangeable | E11 |
| AF12-T20 | Graphe modifié après calcul spectral | Pas de réemploi du résultat périmé | E20 |
| AF12-T21 | Densité de 3 arcs sur 3 sommets orientés sans boucle | 0,5 ; n<2 refusé selon 020 | E11 |
| AF12-T22 | Distance de profil disponible, géométrie typologique absente | Calcul 002 indépendant ; 004 non évalué sans révision/autorisation | E07 |
| AF12-T23 | Fenêtre historique complète vs partielle | Pas d'intégrale historique exacte revendiquée sur trace tronquée | E12 |
| AF12-T24 | Noyau exponentiel défini et échantillonnage compatible | Comparer récurrence candidate à référence quadrature, préciser erreur | E12 |
| AF12-T25 | Noyau adaptatif état/gradient | Pas de substitution par filtre stationnaire sans conditions | E12 |
| AF12-T26 | Même RHS de réceptivité candidat dans deux usages | Comparer signatures, coefficients et résultats ; qualification d'admission distincte | E09 |
| AF12-T27 | Calcul d'un RHS puis intégration | Résultats et erreurs séparés, aucun effet réel implicite | E09 |
| AF12-T28 | Descripteur Compétence 004 sans runtime Capacités | Validation structurelle indépendante ; pas de trajectoire annoncée | E07 |
| AF12-T29 | J_sel absent, objectif expérimental fourni séparément | Recherche limitée documentée ; pas de minimalité de noyau revendiquée | E27 |
| AF12-T30 | Optimisation avec plusieurs minimisateurs | Pas d'unicité ou de choix arbitrairement attribué à TL | E27 |
| AF12-T31 | Vue CPU stridée et représentation de rang supérieur | Garanties ArrayView actuelles respectées ; autre représentation adaptée, pas support général prétendu | E16 |
| AF12-T32 | Graphe creux et dense de même convention | Comparer résultats, mémoire et coût total incluant conversions | E11 |
| AF12-T33 | Suppression d'une copie de support vs suppression d'un support scientifique distinct | Optimisation technique séparée de l'épreuve de robustesse/fidélité | E22 |
| AF12-T34 | Deux valeurs égales mais révisions/contextes différents | Cache seulement si validité établie ; pas d'identité scientifique par valeur | E20 |

## Analyse fonctionnelle 3

Source : [03_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](../../docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/03_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) ; blob Git `421fc2fc571c259f25a433d10bbe24fca8911d4c` au commit `9f84b2817ac269cc14de621df20d4fdb6f738b37`.

| Cas | Situation | Résultat attendu | Famille |
|---|---|---|---|
| AF13-T01 | D0 et D1 partagent dataset immuable B | Une référence/support réutilisable, deux usages contextualisés | E02 |
| AF13-T02 | Deux systèmes référencent le même modèle | Identité du moyen distincte des rôles et des autorisations | E02 |
| AF13-T03 | Remplacement de B par B2 dans une Pratique | Association révisée, autres usages et identité Disciple préservés | E02 |
| AF13-T04 | Retrait temporaire d'assistance de D0 | D1 conserve son accès ; pas de suppression physique de B | E02 |
| AF13-T05 | Ressource référencée devenue indisponible | Absence d'accès explicite, aucune suppression d'acquis | E04 |
| AF13-T06 | Ressource disponible mais incapable d'une opération | Pas d'invocation ni capacité scientifique attribuée | E04 |
| AF13-T07 | A1 sélection de lignes et cibles alignées | Alignement et provenance conservés | E14 |
| AF13-T08 | A1 et A2 ont même forme mais espaces incompatibles | Pas de concaténation sémantique automatique | E08 |
| AF13-T09 | Flux non rejouable consulté | Pas de consommation silencieuse pour obtenir des métadonnées | E14 |
| AF13-T10 | Groupe absent des observations d'Équité | Inconnu distinct d'effectif nul établi, aucun score inventé | E04 |
| AF13-T11 | Sélection active de données et validation | Séparation du protocole de sélection et des observations de validation ; coût compté | E14 |
| AF13-T12 | Estimateur fit et solveur direct sans optimizer | Les deux mobilisables si capacités adaptées, aucun optimizer factice | E15 |
| AF13-T13 | Environnement interactif sans dataset statique | Constitution et activité possibles si conditions disponibles | E05 |
| AF13-T14 | Modèle sans accès aux poids/activations | Opérations offertes utilisables ; pas de schèmes extraits fictivement | E15 |
| AF13-T15 | Function du contrat COMPETENCIES-012 seule | Descripteur non callable ; pas de signature inventée | E07 |
| AF13-T16 | MASTER-003 sans symbole Communauté ou provider | Erreur spécifique en mode évalué, préservation en mode structurel selon contrat | E07 |
| AF13-T17 | COMMUNITY-006 avec callback disponible | Blocage normatif inchangé ; autres opérations indépendantes possibles | E07 |
| AF13-T18 | Deux features consomment même capacité compatible | Réemploi explicite si conditions et contrat compatibles | E15 |
| AF13-T19 | Min ou norme définis sur données natives | Calcul local candidat, pas de provider externe artificiel | E10 |
| AF13-T20 | FIDELITY-006 sans candidat validé | Pas de valeur par défaut ni reconnaissance inventée | E26 |
| AF13-T21 | 18-013 avec source d'évaluation manquante | Pas de renormalisation cachée ni score fabriqué | E26 |
| AF13-T22 | Compression non injective avec reconstructeur défini | Ecart testé sur modèle, pas d'inverse général revendiqué | E27 |
| AF13-T23 | Contrefactuel fourni par expérience isolée | Portée et hypothèses conservées ; aucune modification du système réel | E18 |
| AF13-T24 | ArrayView C++ stridée lecture, allocation prouvée | Respect des garanties natives, pas d'ownership implicite | E16 |
| AF13-T25 | Slice Python non contigu non attesté | Refus selon frontière actuelle, copie explicite si choisie | E16 |
| AF13-T26 | Buffer propriétaire détruit après inspection | Métadonnées seulement, aucune vue persistante déréférencée | E16 |
| AF13-T27 | Tenseur GPU/rang supérieur | Opération dans backend si possible ; échange explicite ou capacité indisponible, pas de transfert caché | E16 |
| AF13-T28 | Callback Python retenu jusqu'à invocation | Référence forte et GIL corrects ; pas de passage de pointeur brut | E16 |
| AF13-T29 | Deux capabilities différentes modifient même modèle | Coordination/isolation au niveau de la ressource, pas de confiance dans le seul verrou de capability | E17 |
| AF13-T30 | Lecture et écriture concurrentes non garanties sûres | Refus, isolation ou coordination ; pas de data race acceptée | E17 |
| AF13-T31 | Entraînement externe modifie puis lève exception | Issue indéterminée, réconciliation avant nouvelle tentative | E19 |
| AF13-T32 | Annulation pendant callback bloquant | Pas de fausse préemption ni promesse de rollback | E19 |
| AF13-T33 | Réutilisation d'une valeur calculée avant modification de B | Révision et conditions vérifiées avant réemploi | E20 |
| AF13-T34 | Consultation d'une histoire sans fichier modèle disponible | Consultation possible avec traces suffisantes, reprise calcul non annoncée | E21 |
| AF13-T35 | Reprise d'un entraînement sans état optimiseur/aléa requis | Reprise exacte non revendiquée | E21 |
| AF13-T36 | Export contient handle local non portable | Dépendance externe explicite, pas de restitution fictive | E21 |
| AF13-T37 | Partage dataset vs clones indépendants nécessaires du modèle | Gains comptés séparément, isolation scientifique/technique préservée | E22 |
| AF13-T38 | Calcul local vs aller-retour device répété | Mesurer coût complet et équivalence du résultat, pas de gain déclaré sans essai | E22 |

## Analyse fonctionnelle 4

Source : [04_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](../../docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/04_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) ; blob Git `7082a0e280f25429a06da04cbb8fcb4d4d6954e2` au commit `9f84b2817ac269cc14de621df20d4fdb6f738b37`.

| Cas | Situation | Attendu | Famille |
|---|---|---|---|
| AF14-T01 | Une activité M0/D0 implique cinq relations | Une provenance commune, effets propres, aucun entraînement quintuple | E23 |
| AF14-T02 | Même relation M–D avec deux interventions | Identité stable, interventions distinctes | E02 |
| AF14-T03 | M–plusieurs D et plusieurs liens M–D | Pas de fusion automatique ni décomposition perdant la composition | E02 |
| AF14-T04 | RELATIONS-002 avec demande d'évaluation | Refus selon contrat ; conservation documentaire indépendante | E07 |
| AF14-T05 | Une fonction de calcul pur appelée dans une activité | Pas d'activité persistante obligatoire par calcul | E23 |
| AF14-T06 | Procédure référencée dans un Message | Pas d'exécution automatique | E23 |
| AF14-T07 | Discours livré mais réception non observée | Livraison distincte de réception/acquisition | E23 |
| AF14-T08 | Pratique externe réussie, propriété non vérifiée | Résultat technique, aucune qualification implicite | E23 |
| AF14-T09 | Deux opérateurs de domaines incompatibles | Composition refusée ou passage explicite justifié | E09 |
| AF14-T10 | Deux interventions mutatrices non commutatives | Ordre préservé ; pas d'addition numérique automatique | E09 |
| AF14-T11 | Boucle locale de feedback | Possible sans cycle de dépendances techniques des handlers | E24 |
| AF14-T12 | TRL-064 sans L construit | Pas de convergence/arrêt inventés | E13 |
| AF14-T13 | Sollicitation d'un Disciple sans autorité requise | Examen ou refus, aucun effet scientifique automatique | E06 |
| AF14-T14 | Initiative et réaction automatique pour même admission | Un seul effet si conditions et identité de l'effet coïncident | E25 |
| AF14-T15 | Deux occurrences légitimes d'une Pratique | Pas de déduplication de l'acte par égalité des arguments | E23 |
| AF14-T16 | Exécution globale sur deux travaux indépendants | Possibilité de poursuivre sans appel manuel par participant | E24 |
| AF14-T17 | Aucune opération admissible dans un périmètre | Rendre compte des conditions manquantes, ne pas boucler à vide | E24 |
| AF14-T18 | Budget technique épuisé | Arrêt/limite technique distincte de fin scientifique | E24 |
| AF14-T19 | Echec d'épreuve avec transition de retour définie | Retour permis, aucune table des transitions inventée | E24 |
| AF14-T20 | D0 autonome mais D1 encore accompagné | Parcours distincts ; aucune synchronisation de Cohorte | E24 |
| AF14-T21 | TRL-034 seule, rite non défini | Signature conservée, pas de procédure créée | E07 |
| AF14-T22 | Rite répété avec résultat informatique réussi | Pas d'incorporation/ritualisation déduite de la répétition | E23 |
| AF14-T23 | Admission sans reconnaissance de transmetteur | Proposition de design : inscription distincte de G_t ; tester après révision TRL-036 | E06 |
| AF14-T24 | FIDELITY-017, quatre preuves vraies | Eligibilité vraie seulement, reconnaissance/effet à distinguer | E06 |
| AF14-T25 | Une preuve de FIDELITY-017 manque | Erreur prévue, pas de faux accord | E06 |
| AF14-T26 | Consultation d'un Conseil sans règle de vote | Réponses attribuées si moyen défini, aucun quorum inventé | E06 |
| AF14-T27 | Reconnaissance du relais sous conditions applicables | Identité et histoire préservées, liens nouveaux autorisés | E06 |
| AF14-T28 | Deux générations ou branches coexistent | Pas d'avancement de niveau global | E24 |
| AF14-T29 | Révision change entre observation et application | Réexamen des conditions pertinentes | E25 |
| AF14-T30 | Echec de publication d'effets internes indivisibles | Aucun succès partiel présenté comme complet | E25 |
| AF14-T31 | Deux activités touchent même modèle via capabilities distinctes | Coordination ou isolation selon AF13-06 | E17 |
| AF14-T32 | Echec d'un travail sans conflit avec autre travail | Le travail indépendant peut continuer | E24 |
| AF14-T33 | Cancellation avant callback | Aucun appel lancé | E19 |
| AF14-T34 | Cancellation ou exception après effet externe possible | Issue indéterminée, réconciliation avant retry | E19 |
| AF14-T35 | Sortie provider invalide après mutation | Erreur de sortie + besoin de réconciliation selon garanties, pas rollback fictif | E19 |
| AF14-T36 | Même correlation_id sur deux appels externes | Pas de garantie d'idempotence présumée | E19 |
| AF14-T37 | Compensation disponible après effet | Opération distincte, conditions et résultat examinés | E19 |
| AF14-T38 | Simulation de départ du Maître | Aucun départ réel publié | E18 |
| AF14-T39 | Deux variantes de simulation partagent un état mutable | Isolation des modifications et hypothèses, support immuable réutilisable | E18 |
| AF14-T40 | Calcul commun à plusieurs examens | Réemploi si mêmes entrées/révisions/conditions ; conclusions distinctes | E20 |
| AF14-T41 | Accès limité à une ressource pour D0 | D1 indépendant conserve son usage ; pas d'injustice déduite d'une seule mesure | E02 |
| AF14-T42 | Transmission réussie techniquement et contenu altéré | Préservation/fidélité examinée, pas de succès scientifique implicite | E23 |

## Analyse fonctionnelle 5

Source : [05_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](../../docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/05_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) ; blob Git `14915ccb052ea6d56a68164498a71bdb16c02366` au commit `9f84b2817ac269cc14de621df20d4fdb6f738b37`.

| Cas | Situation | Attendu | Famille |
|---|---|---|---|
| AF15-T01 | Même prédictions utilisées pour erreur et propriété | Une observation réutilisable, conclusions distinctes | E23 |
| AF15-T02 | Prédiction correcte sur un seul exemple | Pas de Compétence automatiquement reconnue | E23 |
| AF15-T03 | Observation d'une ancienne révision | Attribution historique ; pas de conclusion courante sans contrôle | E03 |
| AF15-T04 | Appréciation qualitative de deux sources | Conservation des deux, pas de moyenne imposée | E26 |
| AF15-T05 | Propriété fausse vs source indisponible vs erreur | Distinction, aucun booléen par défaut | E13 |
| AF15-T06 | Ordre partiel avec deux valeurs incomparables | Incomparabilité conservée | E13 |
| AF15-T07 | Témoin de Capacité trouvé dans un domaine admissible | Possibilité attestée dans cette portée, pas de maîtrise inférée | E13 |
| AF15-T08 | Recherche incomplète sans témoin | Pas de preuve d'impossibilité | E13 |
| AF15-T09 | Propriété universelle sur domaine fini exhaustif vs échantillon | Justifications différentes | E13 |
| AF15-T10 | Préfixe de trace sans violation d'obligation future | Pas de preuve globale de Vertu | E13 |
| AF15-T11 | Théorème avec hypothèse manquante | Aucune certification par simulation | E13 |
| AF15-T12 | EVALUATION-013 toutes sources et poids valides | Calcul des trois termes exacts ; oracle indépendant | E26 |
| AF15-T13 | E_community absente | CommunityEvaluationUnavailable ; autres contributions consultables | E26 |
| AF15-T14 | Poids invalides pour 18-013 | Erreur, pas de renormalisation/projection | E26 |
| AF15-T15 | Population vide de pairs ou évaluateurs | Aucun résultat moyen arbitraire | E26 |
| AF15-T16 | Deux juges contradictoires | Avis et provenance conservés | E26 |
| AF15-T17 | TRL-091/094, avis identiques 0,8, n=1/4, reconnaissance nulle | Oracle de première passe 0,8/0,2 ; comparer candidat sans double division après révision | E26 |
| AF15-T18 | M favorable mais L insuffisant | Validation finale non satisfaite selon 098, pas de score compensatoire | E06 |
| AF15-T19 | FIDELITY-017 sans accord Maître | Pas d'éligibilité vraie inventée ; absence explicite si preuve manquante | E06 |
| AF15-T20 | Score favorable mais autorité absente | Pas de reconnaissance publiée | E06 |
| AF15-T21 | Correction calculée, non appliquée | Ressource et état scientifique inchangés | E25 |
| AF15-T22 | Intervention externe échoue après effet possible | Réconciliation AF14 avant répétition | E19 |
| AF15-T23 | Etat modifié entre diagnostic et application | Réexamen des conditions | E25 |
| AF15-T24 | REGULATION-006 scalaire + matrice incompatibles | Termes séparés, erreur/ambiguïté ; pas de broadcast | E08 |
| AF15-T25 | REGULATION-016 e0=1, A=-1, cible fixe, autres termes nuls | Croissance exp(t) analytique ; certificat refusé | E28 |
| AF15-T26 | Même modèle avec A=+1 proposé | Décroissance exp(-t) analytique, test de révision non conformité actuelle | E28 |
| AF15-T27 | IDENTITY-005/REFLEXIVITY-003 gradient commun | Signes propres conservés ; partage seulement des calculs compatibles | E28 |
| AF15-T28 | Une valeur de perte diminue | Pas de convergence globale ni régulation TL efficace prouvée | E13 |
| AF15-T29 | Perturbation nulle satisfaisant ROBUSTNESS-002 | Infimum correspondant 0 ; pas de marge positive annoncée | E29 |
| AF15-T30 | Aucun échec sur perturbations échantillonnées | Garantie limitée au protocole, pas robustesse universelle | E29 |
| AF15-T31 | Même graphe et convention pour Cohorte/Robustesse | Réemploi calcul spectral AF12 après révision si nécessaire | E11 |
| AF15-T32 | Groupe absent des données d'Equité | Absence distincte de mesure nulle | E04 |
| AF15-T33 | Deux groupes avec même erreur, accès différent | Examen de participation distinct, pas d'équité conclue | E29 |
| AF15-T34 | Agrégat global favorable, propriété forte violée | Violation non masquée par agrégat | E13 |
| AF15-T35 | FAIRNESS-004 dénominateur nul | CorrectionDenominatorZero, pas d'epsilon | E10 |
| AF15-T36 | Correction numérique d'une catégorie non définie | Pas d'effet sans domaine compatible | E08 |
| AF15-T37 | FAIRNESS-005 candidat viole une borne inférieure | Inadmissible, pas de succès par relaxation cachée | E27 |
| AF15-T38 | FAIRNESS-006 valeur brute calculée | Pas de conclusion KKT/optimum | E27 |
| AF15-T39 | Plusieurs minimisateurs ou problème infaisable | Non-unicité/infaisabilité explicite, aucun choix scientifique inventé | E27 |
| AF15-T40 | J_sel absent, objectif expérimental défini | Recherche limitée possible, pas de noyau minimal certifié | E27 |
| AF15-T41 | FAIRNESS-017 exactement 0,6 puis valeur supérieure | Faux puis vrai pour le prédicat source strict | E30 |
| AF15-T42 | Observable dépend uniquement de a*b | Non-identifiabilité des deux paramètres à partir du seul produit | E30 |
| AF15-T43 | Seuil calibré sur données d'entraînement | Validation indépendante nécessaire ; portée documentée | E30 |
| AF15-T44 | Comparaison A/B/C, C dispose d'information supplémentaire | Facteur explicité, pas de gain TL isolé sans contrôle | E31 |
| AF15-T45 | Budget égal puis qualité cible égale | Comparaisons séparées ; coûts de constitution/transmission inclus | E31 |
| AF15-T46 | Mesure valide réutilisée puis contexte change | Réemploi initial possible, validité réexaminée après changement | E20 |
| AF15-T47 | Variante simulée avec correction réussie | Aucun effet sur système réel sans intervention autorisée | E18 |
| AF15-T48 | Optimisation réduit coût mais supprime preuve requise | Ne pas déclarer conformité ni reconnaissance | E22 |

## Analyse fonctionnelle 6

Source : [06_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](../../docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/06_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) ; blob Git `9fb37f6e49d4bbe157d4e7a1dea739a346e9f6e3` au commit `9f84b2817ac269cc14de621df20d4fdb6f738b37`.

| Cas | Situation | Attendu | Famille |
|---|---|---|---|
| AF16-T01 | D0 change de ressource puis de rôle reconnu | Identité et acquis antérieurs conservés ; conditions examinées | E02 |
| AF16-T02 | Deux révisions de contenu égal, origines différentes | Egalité de bytes sans fusion d'identité/provenance | E01 |
| AF16-T03 | Etat d'un modèle partagé modifié | Usages concernés voient la révision pertinente ; pas d'états indépendants supposés | E17 |
| AF16-T04 | Observation de B@r1 après création de B@r2 | Portée historique conservée, pas de substitution | E03 |
| AF16-T05 | Lecture concurrente d'effets internes indivisibles | Vue cohérente ou conflit explicite | E25 |
| AF16-T06 | Horloge civile corrigée pendant un appel | Durée monotone et repère civil distincts | E32 |
| AF16-T07 | Evénements indépendants reçus dans un ordre différent | Pas de causalité inventée ni progression globale | E32 |
| AF16-T08 | Deux Disciples de générations distinctes travaillent simultanément | Filiation distincte du temps/epochs | E24 |
| AF16-T09 | Trace discrète sans modèle d'interpolation | Pas de propriété C1 ou dérivée certifiée | E13 |
| AF16-T10 | Matrice TEMPORALITY-002 avec t3=0 | Matrice brute conforme, aucune SPD affirmée | E32 |
| AF16-T11 | TEMPORALITY-008, f=0,5 | Masse totale 0,5 pour candidats complets compatibles ; pas de renormalisation | E32 |
| AF16-T12 | TEMPORALITY-004 avec références mais signatures non compatibles | Pas d'appel automatique à MEMORY-003/004 | E09 |
| AF16-T13 | MEMORY-001 avec preuve C1 absente | Pas d'admissibilité affirmée | E13 |
| AF16-T14 | MEMORY-002 sur histoires de codomaines incompatibles | Pas de moyenne ; mesure/espace à définir | E08 |
| AF16-T15 | MEMORY-003/007 avec opérandes compatibles | Sommes exactes ; réemploi des réductions AF12 | E12 |
| AF16-T16 | Récurrence stationnaire du modèle particulier vs quadrature | Comparer à solution analytique/interpolation définie ; erreur numérique mesurée | E12 |
| AF16-T17 | Noyau MEMORY-004 dépendant état/gradient | Ne pas substituer filtre stationnaire | E12 |
| AF16-T18 | Fenêtre tronquée sans borne de queue | Portée partielle ; pas d'intégrale totale exacte | E12 |
| AF16-T19 | Résumé suffisant pour une intégrale, pas pour un autre examen | Préserver ou signaler histoire nécessaire à cet autre usage | E12 |
| AF16-T20 | MEMORY-008 sans hypothèses complètes | Pas de certification ; contre-épreuve analytique de la fiche distincte | E13 |
| AF16-T21 | Trace de vitesse nulle dans MEMORY-010 | Résultat source selon opérandes, pas perte de mémoire inférée | E12 |
| AF16-T22 | Round-trip LIVED-EXPERIENCE-001/004 | Préservation descripteur, pas reprise d'un apprentissage | E35 |
| AF16-T23 | Modèle sans accès aux schèmes internes | Pas de schèmes inventés ni absence d'acquis déduite | E15 |
| AF16-T24 | A1@r1 validé, A1@r2 reformulé | Décision r1 non transférée automatiquement | E03 |
| AF16-T25 | A2 produit à partir d'A1 par autre auteur | Attribution et dérivation distinctes | E03 |
| AF16-T26 | Deux corpus se recouvrent | Contenu référencé partagé, reconnaissances propres | E03 |
| AF16-T27 | Disciple admis non transmetteur reconnu | Reprise AF14-T23 ; proposition de vue G_t après révision | E06 |
| AF16-T28 | Deux continuations indépendantes de S0 | Origine conservée, effets isolés selon besoins, pas de branche scientifique inférée | E18 |
| AF16-T29 | Retrait d'une association ou ressource | Autres usages et histoire non supprimés arbitrairement | E02 |
| AF16-T30 | DRIFT-014/015 origine=1, courant=2, candidat=1 | Distance à origine 0 ; C_cont=0,5 ; conditions distinctes | E33 |
| AF16-T31 | DRIFT-015/016 norme de référence nulle | ResetContinuityDenominatorZero, pas d'epsilon | E33 |
| AF16-T32 | Candidat de reset satisfait les prédicats | Pas d'intervention automatique, conditions/autorité AF14/15 | E33 |
| AF16-T33 | Export de seuls acquis pour nouveau système | Origines consultables, anciens acteurs non réactivés | E21 |
| AF16-T34 | Consultation historique avec modèle externe absent | Consultation possible si références/résultats suffisants ; pas d'exécution annoncée | E21 |
| AF16-T35 | Continuation d'un travail achevé sans ancien optimiseur | Possible si ressources réellement requises disponibles | E21 |
| AF16-T36 | Reprise exacte avec état optimiseur/aléa indispensable absent | Exactitude non annoncée | E21 |
| AF16-T37 | Paquet référencé avec dépendance indisponible | Dépendance manquante signalée, pas de promesse hors ligne | E21 |
| AF16-T38 | Parcours de dépendances avec alias et cycles | Terminaison et références préservées ; pas de copie universelle | E21 |
| AF16-T39 | Modification pendant capture | Cohérence vérifiée ou capture non déclarée valide | E34 |
| AF16-T40 | Echec externe après effet possible puis relance hôte | Issue conservée, réconciliation avant répétition | E19 |
| AF16-T41 | Interruption de publication d'un paquet | Pas de paquet incomplet présenté comme complet ; garanties du support testées | E34 |
| AF16-T42 | Version de format ou ressource incompatible | Erreur/limitation explicite ou migration autorisée, aucune requalification | E35 |
| AF16-T43 | Archive avec chemin de traversée, lien dangereux, volume excessif | Rejet/limitation avant extraction hors périmètre | E35 |
| AF16-T44 | Manifeste contenant une référence à un callable | Consultation sans exécution ni désérialisation de code | E35 |
| AF16-T45 | Même contenu stocké par références vs copies | Comparer coûts complets et restitution ; identité scientifique distincte | E22 |
| AF16-T46 | Cache valide puis modification d'une dépendance | Réévaluer validité sans effacer conclusion historique | E20 |
| AF16-T47 | Reprise de simulation et continuation réelle | Etats et effets distingués, aucune qualification implicite | E18 |
| AF16-T48 | Réduction de stockage supprime un support requis de transmission | Optimisation non validée sans préservation des garanties | E22 |
