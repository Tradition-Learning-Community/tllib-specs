# Lot 1.6 — Matrice de rapprochement, arbitrages et épreuves

[Étude principale](06_ETATS_TEMPORALITE_MEMOIRE_PROVENANCE_EVOLUTION_CONTINUITE.md). AF16-T : épreuves de conception à préparer ; pas de nouveaux TLC-FC ni de tests exécutés.

## 1. Entrées rouvertes

55 fiches au commit `cf8590d237bdc6ea383ec112bb4a08c149989a18`, douze groupes ; lecture ciblée des passages pertinents, pas vérification intégrale de chacune de leurs références. Chemins relatifs à [etudes_appartenance_et_realisation](../../etudes_appartenance_et_realisation/README.md), extension .md.

| Groupe | Fiches | Besoin rapproché |
|---|---|---|
| 01 | entities/MAITRE, DISCIPLE, COMMUNAUTE | Identités et situations évolutives, mémoire collective |
| 02 | objects/MESSAGE, PRINCIPE, VALEUR, VERTU, CAPACITE, COMPETENCE, PRATIQUE, EXPERIENCE_VECUE | Révisions, manifestations, acquis, traces, supports et relations |
| 03 | relations/RELATIONS_30 | Continuité, activités et provenance commune |
| 04 | structures/COHORTE, GENERATION, CASCADE | Appartenances évolutives, filiations et vues de graphes |
| 05 | evaluation_regulation/EVALUATION, REGULATION | Observations contextualisées, réexamen, corrections et effets |
| 06 | robustesse_equite/ROBUSTESSE, EQUITE | Références de perturbation, trajectoires, récupération |
| 07 | dimensions_complementaires/TEMPORALITE, MEMOIRE, CONTEXTE, CULTURE, IDENTITE, REFLEXIVITE, FINALITE | Histoires, temps, noyaux, états, évolution des conditions et buts |
| 08 | tradition/CONTINUITE, DEVELOPPEMENT_TRANSFORMATIONS, EXPANSION, INSTITUTIONNALISATION, DERIVE_CORRECTION, FIDELITE | Portabilité, branches, corpus, réformes, préservation |
| 09 | cycle_transmission/INITIATION, IMPREGNATION, GUIDAGE, INCORPORATION, INTEGRATION, VALIDATION, AUTONOMISATION, PIPELINE_ET_TRANSMISSION_SECONDAIRE | Occurrences, mémoires, transitions, reconnaissance, continuité et filiation |
| 10 | fondements_transversaux/DYNAMIQUES, INVARIANTS, THEOREMES, HUIT_DIMENSIONS | Evolution, conservation, modèles, histoires |
| 11 | low_data/APPRENTISSAGE_INFORME_ET_REEMPLOI, NOYAU_GENERATIVITE_COMPRESSION, TRANSMISSION_REDONDANCE_BRUIT, FRUGALITE_CALIBRATION_EXPERIMENTATION | Capitalisation, reconstruction, réemploi, coût et garanties |
| 12 | etudes_transversales/ARTEFACTS_ET_LIVRE_SACRE, CADRE_PRATIQUE, INTERACTIONS_COMPOSITION_SIMULATION, MISSION_ET_CONSTITUTION, PARCOURS_SYSTEME_TL, RITES_ET_RITUELS, VOIES_MATURATION | Révisions et preuves, réutilisation, parcours et continuation |

Design directement rouvert : [Tradition A–B–C](../../conception/TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [Complément/exécution/continuité](../../conception/parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md), [Pratique/Expérience vécue](../../conception/objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [Artefacts/Livre sacré/corpus](../../conception/ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md). Les cinq documents principaux AF11–15 ont été rouverts ; les sources des études précédentes ne sont pas réputées relues individuellement ici. Aucun PDF relu.

## 2. Contrats et registres vérifiés

Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, [handoff/features](https://github.com/Tradition-Learning-Community/tllib-specs/tree/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/features), préfixe TLC-FC. 20 contract.json directement examinés par objectifs, exigences, interdictions et opérations ; pas de nouvelle lecture exhaustive des acceptances.

| ID | Frontière vérifiée | Orientation candidate |
|---|---|---|
| 14-LIVED-EXPERIENCE-001 | Descripteur immuable, round-trip, aucune interprétation | Réemploi validation documentaire ; distinction sauvegarde vivante |
| 14-LIVED-EXPERIENCE-004 | Consolidation non évaluée, pas de solveur/chronologie | Conservation structurelle ; étudier modèle concret séparément |
| 22-TEMPORALITY-002 | Matrice 4×4, alpha4*t3^3 exact, pas SPD | Calcul commun ; métrique valide distincte |
| 22-TEMPORALITY-004 | F_tau et terme héréditaire fourni, références Mémoire | Composer opérateurs compatibles, pas liaison automatique des signatures |
| 22-TEMPORALITY-008 | Ratio exponentiel × f, pas normalisation | Calcul partagé ; distinguer score et loi |
| 23-MEMORY-001 | Preuves C1, dérivée bornée, P>theta | Conditions et preuves communes, trace non assimilée |
| 23-MEMORY-002 | Intégrale sans mesure/espace construits | Modèle fini pondéré à définir ; révision explicite |
| 23-MEMORY-003 | Intégrale fournie + somme d'événements | Accès aux histoires, réduction, quadrature si définie après révision |
| 23-MEMORY-004 | Noyau exponentiel adaptatif exact | Réutiliser norme/exponentielle ; pas de filtre stationnaire substitué |
| 23-MEMORY-006 | F et deux termes historiques fournis | Composer calculs compatibles ; intégration distincte |
| 23-MEMORY-007 | m+1 coefficients et dérivées/convolutions fournies | Réduction et opérateurs historiques communs |
| 23-MEMORY-008 | Stabilité, hypothèses et réservations, refus certification | Vérifier hypothèses applicables ; garde et référence, pas moteur de preuve |
| 23-MEMORY-010 | Fonctionnelle brute, t>0, intégrale fournie | Conserver formule ; distinguer récupération/variation/préservation |
| 29-GENERATIONAL-PROPAGATION-020 | Densité et n>=2 | Vue de graphe appropriée, pas qualification |
| 35-FIDELITY-TO-INVARIANT-CORE-006 | Minimum de distances de candidats validés, pas de projection | Réemploi AF12/13/15 ; réviser frontière de calcul si possible |
| 34-TRANSMISSION-LIFECYCLE-036 | Insertion Disciple/G_t reconnu contradictoire | Reprendre arbitrage AF14-05, pas nouvelle filiation inventée |
| 32-DRIFT-AND-CORRECTION-014 | Trois comparaisons strictes, pas génération du candidat | Examen de référence d'origine, réutiliser propriétés |
| 32-DRIFT-AND-CORRECTION-015 | Continuité relative à projection courante, zéro gardé | Référence courante distincte ; réutiliser norme/ratio |
| 32-DRIFT-AND-CORRECTION-016 | Garde du dénominateur nul | Intégrer à l'opération si révision justifiée |
| 31-INSTITUTIONALIZATION-007 | Filtre Aut(w)>theta fourni | Réutiliser sélection/prédicat, pas reconnaissance par hash |

Six fichiers registry au même snapshot :
- [math-contract MEMORY-002](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-23-MEMORY-002/contract.yaml) : TLC-UR-MEMORY-001/002, mesure et codomaine non construits.
- [math-contract MEMORY-008](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-23-MEMORY-008/contract.yaml) : réservations 007/008, K versus K1/K2, constantes de liaison et existence/unicité non inférées.
- [algorithme MEMORY-004](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/memory/TLC-FC-23-MEMORY-004/algorithm.yaml) : temps absolu, norme d'écart d'état au carré, norme d'écart de gradient, exponentielle et alpha.
- [math-contract TEMPORALITY-004](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-22-TEMPORALITY-004/contract.yaml) : TLC-UR-TEMPORALITY-009, dépendances scientifiques 23-003/004, runtime vide, absence d'adaptateur entre signatures.
- [math-contract DRIFT-014](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-32-DRIFT-AND-CORRECTION-014/contract.yaml) : X_orig, comparaisons strictes, TLC-UR-DRIFT-013.
- [math-contract DRIFT-015](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-32-DRIFT-AND-CORRECTION-015/contract.yaml) : X courant, norme au dénominateur, même réservation 013 ; pas de clamp.

Les propositions de métrique temporelle, récurrence stationnaire et contre-épreuve de stabilité sont celles des fiches ; non substitutions normatives. Confirmer les acceptances applicables avant tout changement. Les exigences de capture et reprise proviennent du design et des besoins de produit, non d'un contrat d'archive déjà défini.

## 3. Produit et arbitrages

Neuf fichiers au commit [ee41bfcb](https://github.com/Tradition-Learning-Community/tllib/tree/ee41bfcb73621f297c805ae0249d5fd5dc535204) : include/tllib/core/identity.hpp, include/tllib/shared/contracts.hpp, include/tllib/runtime/execution_context.hpp, include/tllib/providers/provider.hpp, docs/adr/ADR-009-versioning-api-abi.md, docs/v1/ARCHITECTURE.md, docs/v1/PRODUCT-CONTRACT.md, tests/shared_contracts_test.cpp, tests/runtime_provider_test.cpp. Arbre du produit interrogé par chemins de persistance, checkpoint, sérialisation, identité/version/runtime. Réemploi des références, statuts, wire versionné, contextes et erreurs ; aucune restauration vivante constatée dans le périmètre. Aucun build ni test exécuté.

| Alternative | Jugement candidat |
|---|---|
| Un vecteur d'état global TL | Ecarter comme règle ; vues et états partiels compatibles |
| Une copie par révision/expérience/acteur | Ecarter comme principe ; préserver références et états natifs, isoler si nécessaire |
| Event sourcing intégral obligatoire | Non justifié ; conservation adaptée aux opérations |
| Un temps unique ou quatre horloges obligatoires | Ecarter ; repères et échelles selon usage |
| Mémoire = journal ou checkpoint | Ecarter ; influence opératoire et acquis distincts |
| Filtre stationnaire pour toute mémoire | Ecarter ; conditions d'équivalence ou erreur |
| Un moteur mnésique par domaine | Non justifié ; partager accès et calculs compatibles |
| Un seul graphe provenance/filiation/doctrine | Ecarter sémantiquement ; partager structures et parcours |
| Hash = identité, validation ou autorité | Ecarter ; intégrité et déduplication technique seulement |
| Nouvel état = rupture/nouvelle Tradition | Ecarter ; examen et conditions propres |
| Reset = restaurer sauvegarde | Ecarter ; intervention scientifique distincte |
| .tl contient tout par défaut | Ecarter ; dépendances utiles à l'exploitation |
| Format universel de modèles et callables | Ecarter ; adaptateurs et formats natifs |
| Consulter paquet déclenche exécution | Ecarter ; lecture/validation séparées des actions |
| Transaction distribuée sur toutes ressources | Non justifiée ; point cohérent local, limites externes explicites |
| Retry à la reprise après effet possible | Ecarter ; réconcilier selon garanties |
| Cache d'une ancienne conclusion courante | Ecarter ; validité et révision, historique préservé |
| Déduplication systématique des supports distincts | Ecarter ; examiner rôle scientifique et disponibilité |

## 4. Epreuves discriminantes à préparer

| Cas | Situation | Attendu |
|---|---|---|
| AF16-T01 | D0 change de ressource puis de rôle reconnu | Identité et acquis antérieurs conservés ; conditions examinées |
| AF16-T02 | Deux révisions de contenu égal, origines différentes | Egalité de bytes sans fusion d'identité/provenance |
| AF16-T03 | Etat d'un modèle partagé modifié | Usages concernés voient la révision pertinente ; pas d'états indépendants supposés |
| AF16-T04 | Observation de B@r1 après création de B@r2 | Portée historique conservée, pas de substitution |
| AF16-T05 | Lecture concurrente d'effets internes indivisibles | Vue cohérente ou conflit explicite |
| AF16-T06 | Horloge civile corrigée pendant un appel | Durée monotone et repère civil distincts |
| AF16-T07 | Evénements indépendants reçus dans un ordre différent | Pas de causalité inventée ni progression globale |
| AF16-T08 | Deux Disciples de générations distinctes travaillent simultanément | Filiation distincte du temps/epochs |
| AF16-T09 | Trace discrète sans modèle d'interpolation | Pas de propriété C1 ou dérivée certifiée |
| AF16-T10 | Matrice TEMPORALITY-002 avec t3=0 | Matrice brute conforme, aucune SPD affirmée |
| AF16-T11 | TEMPORALITY-008, f=0,5 | Masse totale 0,5 pour candidats complets compatibles ; pas de renormalisation |
| AF16-T12 | TEMPORALITY-004 avec références mais signatures non compatibles | Pas d'appel automatique à MEMORY-003/004 |
| AF16-T13 | MEMORY-001 avec preuve C1 absente | Pas d'admissibilité affirmée |
| AF16-T14 | MEMORY-002 sur histoires de codomaines incompatibles | Pas de moyenne ; mesure/espace à définir |
| AF16-T15 | MEMORY-003/007 avec opérandes compatibles | Sommes exactes ; réemploi des réductions AF12 |
| AF16-T16 | Récurrence stationnaire du modèle particulier vs quadrature | Comparer à solution analytique/interpolation définie ; erreur numérique mesurée |
| AF16-T17 | Noyau MEMORY-004 dépendant état/gradient | Ne pas substituer filtre stationnaire |
| AF16-T18 | Fenêtre tronquée sans borne de queue | Portée partielle ; pas d'intégrale totale exacte |
| AF16-T19 | Résumé suffisant pour une intégrale, pas pour un autre examen | Préserver ou signaler histoire nécessaire à cet autre usage |
| AF16-T20 | MEMORY-008 sans hypothèses complètes | Pas de certification ; contre-épreuve analytique de la fiche distincte |
| AF16-T21 | Trace de vitesse nulle dans MEMORY-010 | Résultat source selon opérandes, pas perte de mémoire inférée |
| AF16-T22 | Round-trip LIVED-EXPERIENCE-001/004 | Préservation descripteur, pas reprise d'un apprentissage |
| AF16-T23 | Modèle sans accès aux schèmes internes | Pas de schèmes inventés ni absence d'acquis déduite |
| AF16-T24 | A1@r1 validé, A1@r2 reformulé | Décision r1 non transférée automatiquement |
| AF16-T25 | A2 produit à partir d'A1 par autre auteur | Attribution et dérivation distinctes |
| AF16-T26 | Deux corpus se recouvrent | Contenu référencé partagé, reconnaissances propres |
| AF16-T27 | Disciple admis non transmetteur reconnu | Reprise AF14-T23 ; proposition de vue G_t après révision |
| AF16-T28 | Deux continuations indépendantes de S0 | Origine conservée, effets isolés selon besoins, pas de branche scientifique inférée |
| AF16-T29 | Retrait d'une association ou ressource | Autres usages et histoire non supprimés arbitrairement |
| AF16-T30 | DRIFT-014/015 origine=1, courant=2, candidat=1 | Distance à origine 0 ; C_cont=0,5 ; conditions distinctes |
| AF16-T31 | DRIFT-015/016 norme de référence nulle | ResetContinuityDenominatorZero, pas d'epsilon |
| AF16-T32 | Candidat de reset satisfait les prédicats | Pas d'intervention automatique, conditions/autorité AF14/15 |
| AF16-T33 | Export de seuls acquis pour nouveau système | Origines consultables, anciens acteurs non réactivés |
| AF16-T34 | Consultation historique avec modèle externe absent | Consultation possible si références/résultats suffisants ; pas d'exécution annoncée |
| AF16-T35 | Continuation d'un travail achevé sans ancien optimiseur | Possible si ressources réellement requises disponibles |
| AF16-T36 | Reprise exacte avec état optimiseur/aléa indispensable absent | Exactitude non annoncée |
| AF16-T37 | Paquet référencé avec dépendance indisponible | Dépendance manquante signalée, pas de promesse hors ligne |
| AF16-T38 | Parcours de dépendances avec alias et cycles | Terminaison et références préservées ; pas de copie universelle |
| AF16-T39 | Modification pendant capture | Cohérence vérifiée ou capture non déclarée valide |
| AF16-T40 | Echec externe après effet possible puis relance hôte | Issue conservée, réconciliation avant répétition |
| AF16-T41 | Interruption de publication d'un paquet | Pas de paquet incomplet présenté comme complet ; garanties du support testées |
| AF16-T42 | Version de format ou ressource incompatible | Erreur/limitation explicite ou migration autorisée, aucune requalification |
| AF16-T43 | Archive avec chemin de traversée, lien dangereux, volume excessif | Rejet/limitation avant extraction hors périmètre |
| AF16-T44 | Manifeste contenant une référence à un callable | Consultation sans exécution ni désérialisation de code |
| AF16-T45 | Même contenu stocké par références vs copies | Comparer coûts complets et restitution ; identité scientifique distincte |
| AF16-T46 | Cache valide puis modification d'une dépendance | Réévaluer validité sans effacer conclusion historique |
| AF16-T47 | Reprise de simulation et continuation réelle | Etats et effets distingués, aucune qualification implicite |
| AF16-T48 | Réduction de stockage supprime un support requis de transmission | Optimisation non validée sans préservation des garanties |

Les cas recoupent volontairement AF11–15 et les épreuves de première passe ; ce sont des entrées pour déduplication au chantier 2, pas 48 nouvelles obligations autonomes. Aucun oracle de test logiciel exécuté ici. Les cas de révision sont séparés de la conformité actuelle.

## 5. Clôture et passage au chantier 2

AF16-01–09 complètent AF11–15 : références d'états et révisions, temporalité, mobilisation historique, conservation proportionnée, provenance, évolution, sélection portable, capture/reprise et frugalité. Les six lots couvrent les angles fonctionnels du chantier 1. La consolidation du catalogue doit relier les décisions candidates aux usages des douze groupes, confronter granularités et dépendances, éliminer les doublons d'épreuves et distinguer science, calcul générique, ressource externe, conservation documentaire et choix techniques. Aucun nombre de primitives prédéterminé. Les anomalies et propositions de révision restent à instruire, non bloquantes pour les mécanismes indépendants. Les décisions définitives sont réservées aux chantiers 2–7 ; aucun code, contrat ou lock modifié.
