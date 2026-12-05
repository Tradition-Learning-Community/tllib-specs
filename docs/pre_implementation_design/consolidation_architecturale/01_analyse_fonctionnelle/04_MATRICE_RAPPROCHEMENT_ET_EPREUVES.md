# Lot 1.4 — Matrice de rapprochement et épreuves

[Étude principale](04_ACTIVITES_RELATIONS_INTERACTIONS_TRANSMISSION_COMPOSITIONS.md). AF14-T identifie des épreuves de conception, pas de nouveaux contrats ou tests exécutés.

## 1. Sources rouvertes

Version des études `065b851d65358ffde7be76b6317a81e22a53c001`. 48 fiches, 12 groupes, passages pertinents (lecture ciblée, non intégrale). Chemins relatifs à [etudes_appartenance_et_realisation](../../etudes_appartenance_et_realisation/README.md), extension .md.

| Groupe | Fiches | Rapprochement |
|---|---|---|
| 01 | entities/MAITRE, DISCIPLE, COMMUNAUTE | Initiatives, rôles, guidage, transmission, contributions |
| 02 | objects/MESSAGE, PRINCIPE, VALEUR, VERTU, CAPACITE, COMPETENCE, PRATIQUE, EXPERIENCE_VECUE | Contenus, propriété, opérateurs, actualisation, activités, acquis, observation |
| 03 | relations/RELATIONS_30 | 30 relations, R-03–06, provenance commune, effets distincts |
| 04 | structures/COHORTE, GENERATION, CASCADE | Collectifs, filiations, coordination, branches |
| 05 | evaluation_regulation/EVALUATION, REGULATION | Examen, diagnostic, intervention, réévaluation |
| 06 | robustesse_equite/ROBUSTESSE, EQUITE | Perturbations isolées, accès, reconnaissance, comparaison |
| 07 | dimensions_complementaires/CONTEXTE, REFLEXIVITE, MEMOIRE | Conditions, auto-examen, histoire et correction |
| 08 | tradition/CONTINUITE, DERIVE_CORRECTION, DEVELOPPEMENT_TRANSFORMATIONS, EXPANSION, FIDELITE, INSTITUTIONNALISATION | Continuité, propositions, réforme, transmission, reconnaissance |
| 09 | cycle_transmission/INITIATION, IMPREGNATION, GUIDAGE, INCORPORATION, INTEGRATION, VALIDATION, AUTONOMISATION, PIPELINE_ET_TRANSMISSION_SECONDAIRE | Parcours non synchronisés, opérations composées et relais |
| 10 | fondements_transversaux/DYNAMIQUES, INVARIANTS | Dynamique, conditions de préservation, résultats vs effets |
| 11 | low_data/APPRENTISSAGE_INFORME_ET_REEMPLOI, TRANSMISSION_REDONDANCE_BRUIT, FRUGALITE_CALIBRATION_EXPERIMENTATION | Travail évité, transmission, réemploi, concurrence et coût |
| 12 | etudes_transversales/ARTEFACTS_ET_LIVRE_SACRE, CADRE_PRATIQUE, INTERACTIONS_COMPOSITION_SIMULATION, MISSION_ET_CONSTITUTION, PARCOURS_SYSTEME_TL, RITES_ET_RITUELS, VOIES_MATURATION | Sollicitations, formes composables, contextes, exécution globale et simulation |

Design directement rouvert : [Relations R-01–06](../../conception/relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Complément/exécution/continuité](../../conception/parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md), [Interactions IC-09–15](../../conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Rites RR-24–38](../../conception/RITES_ET_RITUELS_CONCEPTION_PRE_IMPLEMENTATION.md), [Sept phases](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md). Méthode, README et conclusions AF11–13 rouvertes et réutilisées. Aucun PDF relu.

## 2. Contrats et registry vérifiés

12 handoffs contract.json, snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`. [Racine](https://github.com/Tradition-Learning-Community/tllib-specs/tree/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/features), préfixe TLC-FC.

| ID | Frontière constatée | Travail candidat |
|---|---|---|
| 15-RELATIONS-002 | Bundle de six identités source, cinq inconnus, aucune relation créée/évaluée | Validation documentaire commune ; mécanisme vivant distinct, réviser périmètre |
| 15-RELATIONS-004 | Trois blocs fonctionnels, 31 inconnus, pas d'opérateur exécutable | Réemploi de conservation ; compositions définies séparément |
| 34-TRANSMISSION-LIFECYCLE-004 | Transitions partielles, pas de mapping/reset inventé | Parcours local avec transitions définies ; pas d'automate complété arbitrairement |
| 34-TRANSMISSION-LIFECYCLE-034 | Signature T_init seulement | Composer moyens et conditions définis d'Initiation ; pas de rite universel |
| 34-TRANSMISSION-LIFECYCLE-036 | Contradiction insertion du Disciple / transmetteurs reconnus | Inscription distincte de qualification ; vue G_t reconnue ; révision requise |
| 34-TRANSMISSION-LIFECYCLE-061 | Quatre étapes feedback et intégrale conservées, non construites | Réemployer AF12/13, composer fonctions et activités effectivement définies |
| 34-TRANSMISSION-LIFECYCLE-064 | Inégalité sous hypothèse L existe | Examiner propriété si définie, pas de critère global de convergence |
| 34-TRANSMISSION-LIFECYCLE-097 | Sauts et dL/dt, plages et événements non définis | Mobilisation et effets qualifiés séparément ; pas de clamp/saut inventé |
| 34-TRANSMISSION-LIFECYCLE-109 | Bifurcations et irréversibilité non dérivées | Pas de détecteur ni transition irréversible automatique ; épreuves locales définies |
| 29-GENERATIONAL-PROPAGATION-020 | Densité et garde n>=2 | Réutiliser vue du graphe pertinent et calcul AF12, pas condition d'admission |
| 35-FIDELITY-TO-INVARIANT-CORE-017 | Quatre preuves cumulatives, conjonction, pas de workflow | Composer examen des preuves et décision habilitée ; pas de promotion automatique |
| 17-CASCADE-TRANSMISSION-036 | Signature Conseil C(t), pas de vote/quorum | Consultation via moyens disponibles, pas de protocole universel inventé |

Sept fichiers registry au même snapshot :
- [math-contract TRL-036](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-34-TRANSMISSION-LIFECYCLE-036/contract.yaml) et [algorithme](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/transmission-lifecycle/TLC-FC-34-TRANSMISSION-LIFECYCLE-036/algorithm.yaml) : TLC-UR-TRL-019/031, dépendance scientifique 29, runtime vide ; contradiction non résolue. Piste 1.4 n'est pas normative.
- [algorithme TRL-034](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/transmission-lifecycle/TLC-FC-34-TRANSMISSION-LIFECYCLE-034/algorithm.yaml) : stratégie ouverte, structural_only, signature, pas de procédure inventée.
- [math-contract FIDELITY-017](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-35-FIDELITY-TO-INVARIANT-CORE-017/contract.yaml) et [algorithme](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/fidelity-to-invariant-core/TLC-FC-35-FIDELITY-TO-INVARIANT-CORE-017/algorithm.yaml) : quatre évidences, erreur RelayEligibilityEvidenceUnavailable, TLC-UR-FIDELITY-009 ; aucune approbation inventée.
- [algorithme RELATIONS-002](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/relations/TLC-FC-15-RELATIONS-002/algorithm.yaml) : étapes déterministes de validation/copie de références et équations, garde de non-exécution, pas de relation vivante.
- [math-contract CASCADE-036](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-17-CASCADE-TRANSMISSION-036/contract.yaml) : signature seule, TLC-UR-CAS-020/058/059/060/066, aucune procédure de Conseil définie.

## 3. Produit et alternatives

Neuf fichiers au commit [ee41bfcb](https://github.com/Tradition-Learning-Community/tllib/tree/ee41bfcb73621f297c805ae0249d5fd5dc535204) :
- include/tllib/runtime/registry.hpp : handlers, dépendances acycliques au freeze, dispatch et erreurs.
- include/tllib/runtime/execution_context.hpp : Executor fourni, stop_token, deadline, options/correlation_id, after_external_call.
- include/tllib/providers/provider.hpp : appels validés, flags par capacité, exceptions converties.
- docs/adr/ADR-006-runtime-registry-providers-dispatch.md, docs/v1/NATIVE-RUNTIME-PROVIDERS.md, docs/v1/CONCURRENCY-PYTHON-API.md, docs/v1/PRODUCT-CONTRACT.md : moteur unique, synchronie, pas de pool caché, distinction rollback/issue indéterminée et responsabilité des effets.
- tests/runtime_provider_test.cpp, tests/python/test_provider_bridge.py : tests sources d'appels, erreurs, cancellation, pont Python ; pas de recette de système vivant.

| Alternative | Jugement candidat |
|---|---|
| Moteur d'activités par relation ou phase | Ecarter principe ; partager mobilisation et composition |
| Tout calcul doit créer une activité persistante | Ecarter ; granularité selon effet et suivi |
| Représenter tous les effets par une seule transition | Ecarter ; garder conditions distinctes et atomicité locale si nécessaire |
| Pipeline fixe sept phases, synchronisé par Cohorte | Ecarter ; parcours local et filiation distincts |
| DAG universel | Ecarter ; simple composition et boucles, DAG de prérequis si pertinent |
| Toute initiative déclenche directement l'effet | Ecarter ; examen et habilitation |
| Toute activité nécessite appel manuel développeur | Ecarter ; compositions/initiatives permises, continuation bornable |
| Transaction distribuée universelle | Non justifiée ; publication locale et réconciliation externe |
| Verrou global ou par feature seul | Non justifié ; portée des instances et alias de ressources |
| Retry automatique sur erreur externe | Ecarter ; garanties d'idempotence ou réconciliation |
| Simulation directement appliquée au système réel | Ecarter ; variantes isolées |
| Nouveau graphe scientifique pour corriger TRL-036 | Ecarter ; réutiliser associations et vues existantes, révision explicite |
| Une reconnaissance = un nouveau participant | Ecarter ; identité continue et nouvelles qualifications |
| Cache sur toutes activités | Ecarter ; résultats purs valides distincts des actes scientifiques |

Dépendances fonctionnelles : résolution AF11 + accès AF13 + opérateurs AF12 → mobilisation de capacités → résultats/observations → examen et décisions (1.5) → effets locaux ou externes → histoire/continuité (1.6). Les conditions peuvent intervenir à plusieurs points ; aucun ordre global obligatoire. Les dépendances techniques acycliques de handlers ne représentent pas les boucles d'interaction TL.

## 4. Epreuves discriminantes

| Cas | Situation | Attendu |
|---|---|---|
| AF14-T01 | Une activité M0/D0 implique cinq relations | Une provenance commune, effets propres, aucun entraînement quintuple |
| AF14-T02 | Même relation M–D avec deux interventions | Identité stable, interventions distinctes |
| AF14-T03 | M–plusieurs D et plusieurs liens M–D | Pas de fusion automatique ni décomposition perdant la composition |
| AF14-T04 | RELATIONS-002 avec demande d'évaluation | Refus selon contrat ; conservation documentaire indépendante |
| AF14-T05 | Une fonction de calcul pur appelée dans une activité | Pas d'activité persistante obligatoire par calcul |
| AF14-T06 | Procédure référencée dans un Message | Pas d'exécution automatique |
| AF14-T07 | Discours livré mais réception non observée | Livraison distincte de réception/acquisition |
| AF14-T08 | Pratique externe réussie, propriété non vérifiée | Résultat technique, aucune qualification implicite |
| AF14-T09 | Deux opérateurs de domaines incompatibles | Composition refusée ou passage explicite justifié |
| AF14-T10 | Deux interventions mutatrices non commutatives | Ordre préservé ; pas d'addition numérique automatique |
| AF14-T11 | Boucle locale de feedback | Possible sans cycle de dépendances techniques des handlers |
| AF14-T12 | TRL-064 sans L construit | Pas de convergence/arrêt inventés |
| AF14-T13 | Sollicitation d'un Disciple sans autorité requise | Examen ou refus, aucun effet scientifique automatique |
| AF14-T14 | Initiative et réaction automatique pour même admission | Un seul effet si conditions et identité de l'effet coïncident |
| AF14-T15 | Deux occurrences légitimes d'une Pratique | Pas de déduplication de l'acte par égalité des arguments |
| AF14-T16 | Exécution globale sur deux travaux indépendants | Possibilité de poursuivre sans appel manuel par participant |
| AF14-T17 | Aucune opération admissible dans un périmètre | Rendre compte des conditions manquantes, ne pas boucler à vide |
| AF14-T18 | Budget technique épuisé | Arrêt/limite technique distincte de fin scientifique |
| AF14-T19 | Echec d'épreuve avec transition de retour définie | Retour permis, aucune table des transitions inventée |
| AF14-T20 | D0 autonome mais D1 encore accompagné | Parcours distincts ; aucune synchronisation de Cohorte |
| AF14-T21 | TRL-034 seule, rite non défini | Signature conservée, pas de procédure créée |
| AF14-T22 | Rite répété avec résultat informatique réussi | Pas d'incorporation/ritualisation déduite de la répétition |
| AF14-T23 | Admission sans reconnaissance de transmetteur | Proposition de design : inscription distincte de G_t ; tester après révision TRL-036 |
| AF14-T24 | FIDELITY-017, quatre preuves vraies | Eligibilité vraie seulement, reconnaissance/effet à distinguer |
| AF14-T25 | Une preuve de FIDELITY-017 manque | Erreur prévue, pas de faux accord |
| AF14-T26 | Consultation d'un Conseil sans règle de vote | Réponses attribuées si moyen défini, aucun quorum inventé |
| AF14-T27 | Reconnaissance du relais sous conditions applicables | Identité et histoire préservées, liens nouveaux autorisés |
| AF14-T28 | Deux générations ou branches coexistent | Pas d'avancement de niveau global |
| AF14-T29 | Révision change entre observation et application | Réexamen des conditions pertinentes |
| AF14-T30 | Echec de publication d'effets internes indivisibles | Aucun succès partiel présenté comme complet |
| AF14-T31 | Deux activités touchent même modèle via capabilities distinctes | Coordination ou isolation selon AF13-06 |
| AF14-T32 | Echec d'un travail sans conflit avec autre travail | Le travail indépendant peut continuer |
| AF14-T33 | Cancellation avant callback | Aucun appel lancé |
| AF14-T34 | Cancellation ou exception après effet externe possible | Issue indéterminée, réconciliation avant retry |
| AF14-T35 | Sortie provider invalide après mutation | Erreur de sortie + besoin de réconciliation selon garanties, pas rollback fictif |
| AF14-T36 | Même correlation_id sur deux appels externes | Pas de garantie d'idempotence présumée |
| AF14-T37 | Compensation disponible après effet | Opération distincte, conditions et résultat examinés |
| AF14-T38 | Simulation de départ du Maître | Aucun départ réel publié |
| AF14-T39 | Deux variantes de simulation partagent un état mutable | Isolation des modifications et hypothèses, support immuable réutilisable |
| AF14-T40 | Calcul commun à plusieurs examens | Réemploi si mêmes entrées/révisions/conditions ; conclusions distinctes |
| AF14-T41 | Accès limité à une ressource pour D0 | D1 indépendant conserve son usage ; pas d'injustice déduite d'une seule mesure |
| AF14-T42 | Transmission réussie techniquement et contenu altéré | Préservation/fidélité examinée, pas de succès scientifique implicite |

Les épreuves AF14-T01–42 complètent les cas AF11–13 et les RR-T/VM de première passe ; ne pas dupliquer les tests techniques communs. Les oracles doivent être qualifiés aux chantiers suivants ; aucune nouvelle valeur scientifique ni seuil n'est imposé. Pas de test exécuté, pas de modification normative.

## 5. Arbitrages transmis

AF14-01–08 : réutiliser résolution, fonctions, ports et vues ; composer opérations, activités, transmission et Rites ; qualifier publication locale et coordination des ressources ; adapter/revoir les frontières structurelles peu utiles et la contradiction TRL-036 ; déplacer conservation documentaire lorsque justifié. Les activités et effets ne justifient pas 30 moteurs de relations, sept moteurs de phases, une pile de workflows ou un runtime de simulation indépendant. Lot 1.5 : observations, évaluations, décisions et régulation ; lot 1.6 : révisions, cohérence, continuité et reprise. Aucun contrat supprimé, choix final d'architecture aux chantiers 2–7.
