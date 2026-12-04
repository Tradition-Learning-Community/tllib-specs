# Lot 1.5 — Matrice de rapprochement, arbitrages et épreuves

[Étude principale](05_OBSERVATIONS_EVALUATION_REGULATION_PROPRIETES_OPTIMISATION.md). Repères AF15-T : épreuves à préparer, pas de nouveaux contrats ni tests exécutés.

## 1. Sources de première passe

42 fiches rouvertes au commit `cf2523be948b2fd23032e32dffbf222a7c8f1987` (12 groupes, lecture ciblée des passages utiles, pas audit intégral). Chemins relatifs à [etudes_appartenance_et_realisation](../../etudes_appartenance_et_realisation/README.md), extension .md.

| Groupe | Fiches | Rapprochements |
|---|---|---|
| 01 | entities/MAITRE, DISCIPLE, COMMUNAUTE | Conditions de maîtrise, observations, reconnaissance, collectifs |
| 02 | objects/PRINCIPE, VALEUR, VERTU, CAPACITE, COMPETENCE, PRATIQUE, EXPERIENCE_VECUE | Propriétés, ordres, témoins, manifestations, critères, traces |
| 03 | relations/RELATIONS_30 | Provenance, portée, preuves, contributions |
| 04 | structures/COHORTE, GENERATION, CASCADE | Agrégats, graphes, reconnaissance, conditions de filiation |
| 05 | evaluation_regulation/EVALUATION, REGULATION | Mesures, agrégation, diagnostic, intervention, réexamen |
| 06 | robustesse_equite/ROBUSTESSE, EQUITE | Perturbations, populations, contraintes, comparaisons |
| 07 | dimensions_complementaires/IDENTITE, REFLEXIVITE, FINALITE, CONTEXTE | Dissonance, correction, buts, sensibilité et portée |
| 08 | tradition/FIDELITE, DERIVE_CORRECTION, DEVELOPPEMENT_TRANSFORMATIONS | Préservation, dérive, correction, reconnaissance des contributions |
| 09 | cycle_transmission/INITIATION, GUIDAGE, INCORPORATION, INTEGRATION, VALIDATION, AUTONOMISATION | Admission, feedback, propriétés, légitimité, retrait d'assistance |
| 10 | fondements_transversaux/INVARIANTS, THEOREMES, DYNAMIQUES | Hypothèses, conditions, preuves, viabilité, correction |
| 11 | low_data/NOYAU_GENERATIVITE_COMPRESSION, APPRENTISSAGE_INFORME_ET_REEMPLOI, FRUGALITE_CALIBRATION_EXPERIMENTATION | Sélection, critères, sondes, coûts, calibration et comparaison |
| 12 | etudes_transversales/ARTEFACTS_ET_LIVRE_SACRE, VOIES_MATURATION, INTERACTIONS_COMPOSITION_SIMULATION, PARCOURS_SYSTEME_TL, MISSION_ET_CONSTITUTION | Reconnaissance, épreuve, scénarios, conditions et Mission ouverte |

Design rouvert : [ER](../../conception/evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Robustesse/Équité/Observabilité](../../conception/ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md), [Low Data/calibration](../../conception/FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Dimensions complémentaires](../../conception/dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md). Quatre documents principaux AF11–14 rouverts. Aucun PDF relu.

## 2. Contrats et registres contrôlés

Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, [handoff/features](https://github.com/Tradition-Learning-Community/tllib-specs/tree/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/features). Préfixe TLC-FC. 15 contract.json et 5 acceptance.json directement examinés.

| ID | Exigence/limite vérifiée | Orientation candidate |
|---|---|---|
| 18-EVALUATION-013 | Quatre sources, poids conformes, somme/produit/synergie | Mutualiser contributions, gardes et calculs, pas d'agrégation complète si source absente |
| 19-REGULATION-006 | Scalaire d'erreur et matrice séparés, compatibilité exigée | Conserver termes ; étudier objectif de consensus et correction concrète |
| 19-REGULATION-016 | Contradiction A négative, aucun certificat de convergence | Instruire signe correctif pour modèle défini, déplacer garde documentaire si justifié |
| 20-ROBUSTNESS-002 | Min/inf des perturbations satisfaisantes, pas de recherche | Epreuves concrètes sur domaine défini, révision de marge si besoin |
| 20-ROBUSTNESS-023 | Quantités spectrales finales, pas de graphe/eigen | Réemploi AF12-05, révision frontière |
| 21-FAIRNESS-004 | Réciproque exacte, dénominateur nul interdit | Calcul partagé, vérifier domaine/admissibilité avant effet |
| 21-FAIRNESS-005 | Objectif, trois bornes supérieures biais, deux inférieures performance/fidélité | Réutiliser solveur avec contraintes explicites après révision |
| 21-FAIRNESS-006 | Lagrangien brut valeur-minimum, convention duale non résolue | Instruire signe et convention, pas de KKT inféré |
| 21-FAIRNESS-017 | Strict >0.6, pas de calibration | Garder seuil exact et portée, pas de généralisation |
| 26-IDENTITY-005 | RHS avec signes source et providers | Mutualiser gradient/termes compatibles, pas de fusion automatique avec 27 |
| 27-REFLEXIVITY-003 | Gradient négatif, fluctuations/état idéal fournis, pas d'intégration | Réemploi propriété et opérateurs de correction définis |
| 34-TRANSMISSION-LIFECYCLE-091 | Evaluateurs non vides, poids, reconnaissance et lambda | Mutualiser agrégats, instruire double division relevée en première passe |
| 34-TRANSMISSION-LIFECYCLE-098 | Deux seuils simultanés M/L | Conjonction sans score de substitution |
| 35-FIDELITY-TO-INVARIANT-CORE-017 | Quatre preuves cumulatives explicites | Raccord aux examens et décisions, pas de promotion automatique |
| 33-LOW-DATA-ARCHITECTURE-008 | J_sel et correction/isométrie non construits | Recherche limitée sur modèle concret, aucune minimalité globale annoncée |

Acceptances relues : 18-013 (AT-001–003 : formule, communauté absente, poids invalides), 19-016 (AT-001–003 : signes, refus certificat, garde de non-correction), 21-004 (A01/A02 : dénominateur nul et formule), 34-091 et 34-098 (A01/A02 : préservation, absence de providers/règles non définies). Les épreuves de révision ne se substituent pas à ces acceptances.

Huit fichiers registry directement contrôlés, au même snapshot :
- [algorithme EVALUATION-013](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/evaluation/TLC-FC-18-EVALUATION-013/algorithm.yaml) : minimums de poids, poids Maître avant autonomie fournie, domaine de produit ; pas de projection/renormalisation.
- [algorithme REGULATION-006](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/regulation/TLC-FC-19-REGULATION-006/algorithm.yaml) : N>1, termes typés séparés, aucun broadcasting/gradient substitué.
- [math-contract REGULATION-016](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-19-REGULATION-016/contract.yaml) : TLC-UR-REGULATION-007, contradiction de signe et interdiction de certifier.
- [math-contract ROBUSTNESS-002](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-20-ROBUSTNESS-002/contract.yaml) : TLC-UR-ROBUSTNESS-001/005, norm/Perf/F_fid/domaines externes ; aucune procédure de recherche. Ne pas confondre définition spectrale.
- [math-contract FAIRNESS-006](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-21-FAIRNESS-006/contract.yaml) : TLC-UR-FAIRNESS-006, signe de mu/nu non imposé ; pas de KKT.
- [math-contract IDENTITY-005](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-26-IDENTITY-005/contract.yaml) : TLC-UR-IDENTITY-002/003, signes positifs conservés.
- [math-contract REFLEXIVITY-003](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/math-contracts/TLC-FC-27-REFLEXIVITY-003/contract.yaml) : gradient négatif, eta/R* externes, dépendances scientifiques 26-001/002, runtime vide ; réservations 003/007/008/013.
- [algorithme TRL-098](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/registry/algorithms/transmission-lifecycle/TLC-FC-34-TRANSMISSION-LIFECYCLE-098/algorithm.yaml) : provider explicite de prédicat final, deux seuils et pas de choix de valeurs.

TRL-094 est utilisé via la fiche Validation (pas de relecture individuelle de son contrat dans ce lot). La contre-épreuve 091/094 porte sur les formules rapportées dans cette fiche ; confirmer les deux formules, ranges et acceptances avant révision normative. De même les remarques sur Vertu, Finalité, Fidélité et Théorèmes reposent sur les études de première passe.

## 3. Produit et arbitrages

Sept fichiers du produit au commit [ee41bfcb](https://github.com/Tradition-Learning-Community/tllib/tree/ee41bfcb73621f297c805ae0249d5fd5dc535204) : include/tllib/core/result.hpp, include/tllib/shared/contracts.hpp, include/tllib/runtime/registry.hpp, docs/v1/SPECS-LOCK-AND-CONFORMANCE.md, docs/v1/SCIENTIFIC-DATA-TRACEABILITY.md, docs/v1/PRODUCT-CONTRACT.md, tests/shared_contracts_test.cpp. Réemploi valeur/erreur, référence, validation structurelle et provenance, statuts d'exécution ; pas de moteur vivant d'ER constaté dans ce périmètre. Handoff seul consommé par la chaîne verrouillée ; registry/maths utilisés pour l'étude, pas au runtime. Aucun build ou test exécuté.

| Alternative | Jugement candidat |
|---|---|
| Un système de scoring par domaine | Ecarter ; propriétés, observations et agrégats partagés |
| Tout convertir en score normalisé | Ecarter ; ordres partiels, prédicats, appréciations et preuves légitimes |
| Tout résultat technique est une preuve scientifique | Ecarter ; examen et portée distincts |
| Un booléen universel pour inconnu/faux/erreur | Ecarter ; distinguer les situations sans imposer une logique unique |
| Agrégation partielle présentée comme agrégat complet | Ecarter ; conserver résultats partiels explicitement |
| Corriger automatiquement les poids ou signes | Ecarter silencieusement ; révision documentée et contre-épreuves |
| Une note déclenche directement une intervention | Ecarter ; conditions, initiative, autorité et effets AF14 |
| Moteurs ER/Réflexivité/Dérive indépendants | Non justifiés ; composition de moyens communs, lois propres |
| Solveur ou loss TL universels | Ecarter ; objectif, domaine, contraintes et algorithmes selon besoin |
| Chaque contradiction doit devenir une fonction publique | Non justifié ; conserver garde utile, déplacer documentaire si pertinent |
| Un seuil de calibration pour tout contexte | Ecarter ; paramètres et preuves de portée |
| Comparer ML et TL uniquement | Insuffisant pour isoler apport TL par rapport à apprentissage informé/réemploi |
| Cache sur toute évaluation | Ecarter ; calcul valide distinct d'une décision ou nouvelle expérience |

Dépendances candidates : AF11 sujet/révision + AF13 observations + AF12 propriété/calcul → examen contextualisé ; sources/conditions → agrégation ou garde ; AF14 activité/autorité → intervention → effets et réexamen ; AF14 simulation isolée → comparateurs ; objectif/contraintes/capacité de calcul → candidat → faisabilité et décision. Histoire/validité et restitution à consolider en 1.6. Pas de cycle de compilation induit par une boucle ER.

## 4. Epreuves discriminantes à préparer

| Cas | Situation | Attendu |
|---|---|---|
| AF15-T01 | Même prédictions utilisées pour erreur et propriété | Une observation réutilisable, conclusions distinctes |
| AF15-T02 | Prédiction correcte sur un seul exemple | Pas de Compétence automatiquement reconnue |
| AF15-T03 | Observation d'une ancienne révision | Attribution historique ; pas de conclusion courante sans contrôle |
| AF15-T04 | Appréciation qualitative de deux sources | Conservation des deux, pas de moyenne imposée |
| AF15-T05 | Propriété fausse vs source indisponible vs erreur | Distinction, aucun booléen par défaut |
| AF15-T06 | Ordre partiel avec deux valeurs incomparables | Incomparabilité conservée |
| AF15-T07 | Témoin de Capacité trouvé dans un domaine admissible | Possibilité attestée dans cette portée, pas de maîtrise inférée |
| AF15-T08 | Recherche incomplète sans témoin | Pas de preuve d'impossibilité |
| AF15-T09 | Propriété universelle sur domaine fini exhaustif vs échantillon | Justifications différentes |
| AF15-T10 | Préfixe de trace sans violation d'obligation future | Pas de preuve globale de Vertu |
| AF15-T11 | Théorème avec hypothèse manquante | Aucune certification par simulation |
| AF15-T12 | EVALUATION-013 toutes sources et poids valides | Calcul des trois termes exacts ; oracle indépendant |
| AF15-T13 | E_community absente | CommunityEvaluationUnavailable ; autres contributions consultables |
| AF15-T14 | Poids invalides pour 18-013 | Erreur, pas de renormalisation/projection |
| AF15-T15 | Population vide de pairs ou évaluateurs | Aucun résultat moyen arbitraire |
| AF15-T16 | Deux juges contradictoires | Avis et provenance conservés |
| AF15-T17 | TRL-091/094, avis identiques 0,8, n=1/4, reconnaissance nulle | Oracle de première passe 0,8/0,2 ; comparer candidat sans double division après révision |
| AF15-T18 | M favorable mais L insuffisant | Validation finale non satisfaite selon 098, pas de score compensatoire |
| AF15-T19 | FIDELITY-017 sans accord Maître | Pas d'éligibilité vraie inventée ; absence explicite si preuve manquante |
| AF15-T20 | Score favorable mais autorité absente | Pas de reconnaissance publiée |
| AF15-T21 | Correction calculée, non appliquée | Ressource et état scientifique inchangés |
| AF15-T22 | Intervention externe échoue après effet possible | Réconciliation AF14 avant répétition |
| AF15-T23 | Etat modifié entre diagnostic et application | Réexamen des conditions |
| AF15-T24 | REGULATION-006 scalaire + matrice incompatibles | Termes séparés, erreur/ambiguïté ; pas de broadcast |
| AF15-T25 | REGULATION-016 e0=1, A=-1, cible fixe, autres termes nuls | Croissance exp(t) analytique ; certificat refusé |
| AF15-T26 | Même modèle avec A=+1 proposé | Décroissance exp(-t) analytique, test de révision non conformité actuelle |
| AF15-T27 | IDENTITY-005/REFLEXIVITY-003 gradient commun | Signes propres conservés ; partage seulement des calculs compatibles |
| AF15-T28 | Une valeur de perte diminue | Pas de convergence globale ni régulation TL efficace prouvée |
| AF15-T29 | Perturbation nulle satisfaisant ROBUSTNESS-002 | Infimum correspondant 0 ; pas de marge positive annoncée |
| AF15-T30 | Aucun échec sur perturbations échantillonnées | Garantie limitée au protocole, pas robustesse universelle |
| AF15-T31 | Même graphe et convention pour Cohorte/Robustesse | Réemploi calcul spectral AF12 après révision si nécessaire |
| AF15-T32 | Groupe absent des données d'Equité | Absence distincte de mesure nulle |
| AF15-T33 | Deux groupes avec même erreur, accès différent | Examen de participation distinct, pas d'équité conclue |
| AF15-T34 | Agrégat global favorable, propriété forte violée | Violation non masquée par agrégat |
| AF15-T35 | FAIRNESS-004 dénominateur nul | CorrectionDenominatorZero, pas d'epsilon |
| AF15-T36 | Correction numérique d'une catégorie non définie | Pas d'effet sans domaine compatible |
| AF15-T37 | FAIRNESS-005 candidat viole une borne inférieure | Inadmissible, pas de succès par relaxation cachée |
| AF15-T38 | FAIRNESS-006 valeur brute calculée | Pas de conclusion KKT/optimum |
| AF15-T39 | Plusieurs minimisateurs ou problème infaisable | Non-unicité/infaisabilité explicite, aucun choix scientifique inventé |
| AF15-T40 | J_sel absent, objectif expérimental défini | Recherche limitée possible, pas de noyau minimal certifié |
| AF15-T41 | FAIRNESS-017 exactement 0,6 puis valeur supérieure | Faux puis vrai pour le prédicat source strict |
| AF15-T42 | Observable dépend uniquement de a*b | Non-identifiabilité des deux paramètres à partir du seul produit |
| AF15-T43 | Seuil calibré sur données d'entraînement | Validation indépendante nécessaire ; portée documentée |
| AF15-T44 | Comparaison A/B/C, C dispose d'information supplémentaire | Facteur explicité, pas de gain TL isolé sans contrôle |
| AF15-T45 | Budget égal puis qualité cible égale | Comparaisons séparées ; coûts de constitution/transmission inclus |
| AF15-T46 | Mesure valide réutilisée puis contexte change | Réemploi initial possible, validité réexaminée après changement |
| AF15-T47 | Variante simulée avec correction réussie | Aucun effet sur système réel sans intervention autorisée |
| AF15-T48 | Optimisation réduit coût mais supprime preuve requise | Ne pas déclarer conformité ni reconnaissance |

Les oracles de 091/094, de signes et de marge sont analytiques issus des fiches et consolidés ici, non des tests logiciels exécutés. Les cas de révision sont explicitement séparés des acceptances en vigueur. Les cas AF15-T reprennent les besoins AF11–14 : dédupliquer les tests communs au chantier 2 plutôt que les multiplier.

## 5. Suite

AF15-01–08 : voir étude principale. Conserver opérations, propriétés, conditions et preuves utiles ; mutualiser observations/agrégations/interventions ; adapter protocoles et solveurs ; proposer révision de formulations contradictoires ou frontières artificielles ; déplacer descripteurs uniquement documentaires lorsque justifié. Aucune modification normative ni choix de dépendance arrêté. Lot 1.6 : validité temporelle, histoire, mémoire, restitution et continuité ; puis catalogue cumulatif du chantier 2.
