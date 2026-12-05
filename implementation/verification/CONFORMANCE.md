# Conformité scientifique et réception
> Spécification de réalisation consolidée ; orientations de conception adoptées, interfaces et preuves produit à qualifier. Baselines : conception `f6a61247f18faafe2989f325b5c0ac1b42927754`, produit `ee41bfcb73621f297c805ae0249d5fd5dc535204`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`. Aucun test produit exécuté dans ce lot. Les contrats et acceptances du snapshot ont priorité ; les résultats historiques ne sont pas des preuves de réalisation.

## 1. Autorité et qualification

La bibliothèque ne tire ni formule ni état scientifique du seul inventaire. Le mainteneur et C05 vérifient le contrat, ses acceptances et les huit shared contracts applicables au snapshot avant de qualifier une carte ; ils fournissent les données exactes au contributeur dans le référentiel de réalisation. En cas de contradiction, instruire la réserve dans tllib-specs ; aucune réparation locale opportuniste. La science, la représentation et la réalisation restent distinctes. Voir [REPRESENTATIONS](../foundations/REPRESENTATIONS.md), [EXAMINATION](../mechanisms/EXAMINATION.md), [CONTRACTS](../interfaces/CONTRACTS.md).

| Mode normatif | Population | Réception exigée |
|---|---:|---|
| structural_only | 432 | Conservation exacte de l'identité, des références, des contraintes, des descripteurs opaques et de la provenance ; refus de prétendre calculer ou qualifier. |
| conditionally_executable | 237 | Conditions et moyens réellement satisfaits ; port explicite lorsqu'exigé ; erreurs et absence de mutation non autorisée ; preuve de l'opération exacte. |
| executable | 25 | Réalisation native exacte de la signature et du calcul/garde ; acceptances positives/négatives et preuve de domaine. |
| Total | 694 | Un rattachement par ID, aucune suppression par mutualisation. |

Les statuts de package (693 finalized, 1 pilot) ne valent pas réalisation. Statuts scientifiques : 137 partially_defined, 275 preserved_unresolved, 222 external_provider_required, 60 defined. Sur main produit au commit épinglé : 693 unimplemented, 1 blocked-by-spec, aucune preuve TLC-FC enregistrée. PR #286 ouverte, non fusionnée ; EXPANSION-014 reste bloquée (#231 des deux dépôts). La disponibilité technique d'un provider, une représentation fidèle, l'exécution d'une opération et la constatation d'un phénomène TL sont quatre choses différentes.

## 2. Raccordement sans second catalogue

La matrice source [RAPPROCHEMENT_CONTRATS.tsv](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/RAPPROCHEMENT_CONTRATS.tsv) est l'inventaire de réalisation, non un nouveau contrat. Filtrer par id ou lot, puis primary (PD), subfamily, context, route, pc_candidates, rv, guard_target ; préparer les données exactes à partir de contract_path et acceptance_path au SHA verrouillé selon la méthode ci-dessous. Les statuts, disposition et evidence viennent de la source et ne sont pas des promesses. Les empreintes et chemins des 694 lignes ont été confrontés au catalogue verrouillé et aux décisions produit ; 178 lots couvrent chaque ID une seule fois. 48 contract_blob dans la matrice source : ce champ ne prouve pas une relecture intégrale de 694 contrats. Le contrôle mécanique de population ne certifie aucune qualification individuelle.

| PD principal | Structural | Conditional | Executable | Spécification de réalisation |
|---|---:|---:|---:|---|
| PD05 | 432 | 14 | 0 | [foundations/REPRESENTATIONS.md](../foundations/REPRESENTATIONS.md) |
| PD06 | 0 | 26 | 7 | [foundations/NUMERICS.md](../foundations/NUMERICS.md) |
| PD07 | 0 | 61 | 9 | [mechanisms/EXAMINATION.md](../mechanisms/EXAMINATION.md) |
| PD08 | 0 | 20 | 0 | [system/TRANSMISSION.md](../system/TRANSMISSION.md) |
| PD09 | 0 | 42 | 2 | [system/COLLECTIVES.md](../system/COLLECTIVES.md) |
| PD10 | 0 | 41 | 7 | [mechanisms/HISTORY.md](../mechanisms/HISTORY.md) |
| PD11 | 0 | 12 | 0 | [system/TRADITION.md](../system/TRADITION.md) |
| PD12 | 0 | 21 | 0 | [mechanisms/SEARCH.md](../mechanisms/SEARCH.md) |

PD05 : 99 déclarations, 72 AST, 216 gardes, 30 claims et 29 composites, dont 14 obligations conditionnelles. Réutiliser types/validations internes, conserver chaque acceptance et identité. Ne pas inventer une classe par contrat. Les gardes rattachées ci-dessous ne sont pas supprimées ; vérifier l'équivalence exacte et le cas d'erreur.

| Garde | Cible candidate de mutualisation |
|---|---|
| TLC-FC-29-GENERATIONAL-PROPAGATION-010 | TLC-FC-29-GENERATIONAL-PROPAGATION-009 |
| TLC-FC-29-GENERATIONAL-PROPAGATION-011 | TLC-FC-29-GENERATIONAL-PROPAGATION-009 |
| TLC-FC-32-DRIFT-AND-CORRECTION-016 | TLC-FC-32-DRIFT-AND-CORRECTION-015 |
| TLC-FC-35-FIDELITY-TO-INVARIANT-CORE-007 | TLC-FC-35-FIDELITY-TO-INVARIANT-CORE-006 |
| TLC-FC-35-FIDELITY-TO-INVARIANT-CORE-009 | TLC-FC-35-FIDELITY-TO-INVARIANT-CORE-008 |

## 3. Épreuves communes et intégrées

Utiliser [EPREUVES.md](EPREUVES.md) pour les 236 cas détaillés ; la source de traçabilité reste [TRACABILITE_ET_EPREUVES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/02_primitives_communes/TRACABILITE_ET_EPREUVES.md) pour les identifiants et libellés complets des 236 cas AF, et [FRONTIERES_INTERFACES_ET_TESTS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/FRONTIERES_INTERFACES_ET_TESTS.md) pour les responsabilités et moyens de test. Le regroupement ci-dessous conserve l'effectif et les PC : **il n'est pas une liste d'acceptances normatives nouvelles**. Chaque cas applicable donne lieu à entrée/fixture, observation attendue, erreur ou invariant, commande et résultat ; les cas impossibles restent explicitement non prouvés. C05 contrôle, le propriétaire du code réalise le test.

| Épreuve | PC | Cas AF | Principal / appuis | Critère |
|---|---|---:|---|---|
| E01 — Identités, portées et égalités | PC01, PC02, PC03, PC04 | 6 | C01 / C04, C03 | Isoler espaces, relations et instances ; égalité de contenu n'efface ni identité ni origine. |
| E02 — Associations, partage, évolution locale | PC01, PC02, PC03, PC04, PC05, PC23, PC25, PC34 | 14 | C01 / C02, C04 | Partager le support ; préserver usages, rôles, cardinalité, autres appartenances et acquis. Ne pas confondre retrait et destruction. |
| E03 — Révisions, provenance et reconnaissance située | PC02, PC03, PC04, PC05, PC30, PC32, PC38 | 7 | C01 / C02, C04, C05 | Vue ancienne explicite ; pas de substitution rétroactive ni de validation transférée par égalité de contenu ; auteur et dérivation distincts. |
| E04 — Disponibilité, absence et population inconnue | PC02, PC06, PC23, PC24, PC29, PC30 | 6 | C02 / C01, C03, C04, C05 | Inconnu, indisponible, absence constatée et zéro distincts ; pas de suppression d'acquis ou d'agrégat fabriqué. |
| E05 — Constitution et complément sans reconstruction | PC01, PC02, PC04, PC23, PC24, PC28, PC29, PC31, PC32, PC34 | 5 | C01 / C02, C04, C03, C05, C08 | Fondation minimale conditionnelle, Mission/Problème non inventés, ajout de participants et ressources sans réinitialisation ni mutation du catalogue gelé ; environnement sans dataset obligatoire. |
| E06 — Autorité, admission, reconnaissance, filiation | PC01, PC04, PC29, PC30, PC31, PC32, PC34 | 13 | C05 / C01, C02 | Examen des preuves et de l'autorité, non promotion. Les quatre preuves FIDELITY-017 et les deux seuils TRL-098 gardent leurs oracles propres ; absence de vote inventé. Admission/G_t : candidat après révision TRL-036. |
| E07 — Frontière déclarative/exécutable et indépendance | PC06, PC10, PC11, PC24, PC27, PC29, PC33, PC40 | 9 | C05 / C01, C02, C03, C04 | Refuser l'exécution interdite actuelle, préserver les descripteurs ; opérations indépendantes disponibles ; 08-002, 16-004, 12-004, 12-012, MASTER-003, COMMUNITY-006, RELATIONS-002, TRL-034 gardent leurs gardes et acceptances. |
| E08 — Compatibilité des représentations et relations | PC04, PC05, PC08, PC09, PC10, PC13, PC14, PC29 | 10 | C04 / C01, C03, C05, C06 | Tester 12/81 coordonnées selon contrat, produit de blocs vs tensoriel, jointure fibrée finie, bases différentes, relation multivaluée et incompatibilités ; pas de moyenne/broadcast/conversion de catégorie arbitraire. |
| E09 — Composition et ordre, calcul pur et effets | PC09, PC11, PC12, PC19, PC20, PC22, PC28, PC33, PC34 | 8 | C01 / C02, C04, C05 | Compatibilité, ordre et signature ; comparer RHS réellement identiques, distinguer intégration et acte mutateur ; aucun appel MEMORY-003/004 depuis TEMPORALITY-004 sans raccord démontré. |
| E10 — Normes et réductions, domaines et singularités | PC06, PC13, PC14, PC15, PC16 | 6 | C01 / C04, C05, C06 | Oracles norme/cosinus, KL et somme/poids ; zéro, supports et dénominateur gardés. FAIRNESS-004 : erreur exacte du contrat, pas d'epsilon ; min/norme locaux si définis. |
| E11 — Graphes et spectres | PC05, PC08, PC09, PC13, PC14, PC17, PC18, PC38 | 6 | C01 / C04, C05, C06 | Graphe complet à 3 sommets : spectre 0,3,3 pour L source ; déconnecté et conventions distinctes, densité 0,5 du cas orienté, comparer creux/dense ; ROBUSTNESS-023 réemploi après révision. |
| E12 — Opérateurs historiques et conservation proportionnée | PC07, PC14, PC20, PC21, PC22 | 9 | C01 / C02, C04, C05, C06 | Oracles de réductions MEMORY-003/007, modèle stationnaire vs quadrature, noyau adaptatif non substituable ; portée des fenêtres/résumés et résultat de MEMORY-010 à vitesse nulle sans interprétation inventée. |
| E13 — Propriétés, preuve et portée | PC06, PC10, PC11, PC19, PC21, PC29, PC30, PC32 | 15 | C05 / C01, C02, C03 | Expression/callable, témoin, ordre partiel, hypothèses et quantification ; non établi distinct de réfuté ; pas de preuve de convergence, C1, Vertu ou invariant par score ou trace. Conserver gardes TRL-064 et MEMORY-001/008. |
| E14 — Sélection de données et protocole | PC05, PC09, PC23, PC25, PC30 | 3 | C04 / C01, C02, C03, C05 | Sélection alignée, flux non consommé tacitement, partitions indépendantes et coût de sélection. |
| E15 — Hétérogénéité et capacités offertes | PC10, PC11, PC23, PC24, PC27, PC29 | 4 | C02 / C01, C03, C04, C05 | Fit, solveur direct et modèles non inspectables mobilisables selon capacités ; réemploi de port compatible sans inventer poids, schèmes ou acquis. |
| E16 — Interopérabilité, ownership et durée de vie | PC08, PC09, PC25, PC26, PC27 | 6 | C04 / C02, C03, C06 | Cas ArrayView/buffer actuels : allocation, striding, refus Python non attesté et métadonnées sans vue persistante ; GIL/lifetime ; GPU/rang supérieur comme variante de conception, pas support déclaré. |
| E17 — Accès concurrents aux ressources | PC03, PC23, PC24, PC25, PC27, PC33, PC34 | 4 | C02 / C01, C04, C03 | Deux capacités aliasent le même modèle ; coordonner/isoler, pas de confiance dans verrou par capability seul ; révision visible. |
| E18 — Simulation et isolation des continuations | PC03, PC20, PC23, PC25, PC30, PC34, PC37, PC39 | 7 | C02 / C01, C04, C05, C06 | Variantes isolées, supports immuables partageables ; contrefactuel borné au modèle ; aucune suppression, qualification ou branche réelle publiée. |
| E19 — Effets externes, annulation, reprise et réconciliation | PC06, PC25, PC27, PC28, PC33, PC34, PC35, PC39 | 9 | C02 / C01, C03, C04, C05 | Annulation avant appel, exception/expiration/sortie invalide après effet possible ; conserver motifs distincts, absence de rollback ou retry tacite ; compensation et reprise sous conditions. |
| E20 — Validité et réemploi | PC03, PC09, PC18, PC23, PC30, PC38 | 6 | C01 / C02, C04, C05, C06 | Réutiliser seulement dépendances/révisions/conventions compatibles ; changement invalide le réemploi, pas la trace historique ; pas de décision cachée. |
| E21 — Exploitation et sélection de dépendances | PC02, PC03, PC04, PC05, PC23, PC39, PC40, PC41 | 10 | C01 / C02, C04, C03, C05 | Distinguer consultation, continuation, exactitude de reprise et réutilisation ; ancien optimiseur requis seulement selon activité ; gérer alias/cycles, dépendances manquantes et handles non portables. |
| E22 — Frugalité et indépendance des supports | PC01, PC04, PC05, PC08, PC17, PC23, PC25, PC26, PC30, PC37, PC38, PC39, PC41 | 7 | C06 / C01, C02, C03, C04, C05 | Comparer coût complet et résultats : copies, transferts, stockage, isolation et restitution ; ne pas supprimer un support/une preuve scientifique requise. |
| E23 — Occurrence, résultat technique et conclusion | PC04, PC11, PC28, PC29, PC30, PC32, PC33, PC34 | 10 | C01 / C02, C03, C05 | Une activité pour plusieurs relations ; répétitions légitimes ; Message non exécuté automatiquement ; livraison ≠ réception ≠ acquis ; observation commune, conclusions et effets propres. |
| E24 — Composition d'activités, poursuite locale | PC04, PC07, PC24, PC28, PC31, PC32, PC33 | 9 | C02 / C01, C03, C05 | Boucles locales, travaux indépendants, transition de retour définie, absence de travail admissible et limite technique ; pas de synchronisation de phases/générations. |
| E25 — Publication cohérente et réexamen avant effet | PC03, PC04, PC25, PC29, PC32, PC34 | 7 | C01 / C02, C04, C05 | Préconditions courantes, refus/réexamen en conflit, visibilité atomique locale si indivisible, aucun effet pour correction non appliquée, pas double publication du même effet. |
| E26 — Contributions et agrégations contextualisées | PC05, PC06, PC14, PC15, PC29, PC30, PC32 | 9 | C01 / C02, C05 | Sources complètes et poids valides pour EVALUATION-013, CommunityEvaluationUnavailable si manque ; FIDELITY-006 non vide ; appréciations qualitatives/désaccords ; contre-épreuve 091/094 distincte de l'acceptance. |
| E27 — Recherche, reconstruction et faisabilité | PC09, PC10, PC11, PC13, PC29, PC36 | 7 | C01 / C02, C05, C06 | Non-unicité/infaisabilité, contraintes fortes, reconstruction sans inverse général ; J_sel non construit ; FAIRNESS-005/006 : convention et révision avant exécution élargie, pas de KKT implicite. |
| E28 — Dynamiques correctives et signes | PC09, PC13, PC19, PC20, PC29, PC36 | 3 | C05 / C01, C06 | REGULATION-016 : e^t pour A=-1, e^-t pour candidat A=+1 ; ne pas certifier la convergence. Signes IDENTITY/REFLEXIVITY distincts ; épreuves de révision séparées. |
| E29 — Epreuves de robustesse et d'équité | PC15, PC16, PC17, PC29, PC30, PC37 | 3 | C05 / C01, C02, C04, C06 | ROBUSTNESS-002 : zéro si perturbation nulle satisfaisante ; échantillon non preuve globale ; même erreur et accès distincts n'établissent pas équité. Protocole et portée conservés. |
| E30 — Seuils, identifiabilité, calibration | PC06, PC10, PC14, PC16, PC29, PC30, PC36, PC38 | 3 | C05 / C01, C02, C06 | FAIRNESS-017 strict >0,6 ; a*b seul non identifiant pour a,b ; validation indépendante après calibration, pas de seuil inventé. |
| E31 — Comparaison expérimentale et coût complet | PC07, PC14, PC16, PC23, PC30, PC37 | 2 | C06 / C01, C02, C04, C05 | Contrastes A/B/C avec information initiale et coûts déclarés ; budget égal et qualité cible égale distincts ; pas d'avantage TL revendiqué sans expérience. |
| E32 — Repères et conventions temporels | PC07, PC08, PC09, PC13, PC14, PC16, PC29 | 4 | C01 / C02, C04, C05 | Temps monotone/civil et ordre partiel ; matrice TEMPORALITY-002 sans SPD ; TEMPORALITY-008 masse f=0,5, pas de normalisation cachée. |
| E33 — Réforme, continuité relative et reset | PC03, PC13, PC15, PC29, PC32, PC34 | 3 | C01 / C02, C05 | Origine=1, courant=2, candidat=1 : distance 0, continuité 0,5 ; dénominateur nul erreur source ; prédicats satisfaits ne déclenchent pas reset. |
| E34 — Capture et publication portable | PC03, PC25, PC34, PC35, PC39, PC40, PC41 | 2 | C02 / C01, C04, C05, C07 | Modification pendant capture, interruption de publication ; cohérence ou limitation explicite, pas de paquet incomplet annoncé complet. |
| E35 — Encodage, versions, sécurité | PC06, PC10, PC26, PC39, PC40, PC41 | 4 | C04 / C01, C02, C03, C05, C07 | Round-trip de descripteur LIVED-EXPERIENCE distinct de reprise ; incompatibilité/migration explicite ; traversée et volume/chemins dangereux refusés ; consultation sans exécution. |

Pour V01–07, appliquer [OPERATIONS](../system/OPERATIONS.md) et [PARCOURS_ET_VALIDATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/PARCOURS_ET_VALIDATION.md). Les épreuves intégrées ne remplacent pas les tests unitaires du contrat, et la couverture d'un parcours ne prouve pas la formation d'une Tradition. Contrôler notamment absence/mauvais provider, appels concurrents et alias, annulation, état incertain après effet externe, révisions, séparation des cohortes et des branches, capture incompatible ou incomplète, absence de preuve de qualification. Les 93 constats des simulations sont routés dans [EXPERIMENTATION](EXPERIMENTATION.md).

| Gate source | Conditions de réception | Pilote |
|---|---|---|
| G6-1 Build et distribution | Graphes réels, consommation CMake core et façade sans Python après install, config exportée résout dépendances, build offline | C07 + C01 |
| G6-2 Parité | Wheel CPython 3.12, nanobind et bridge, typing, erreurs, lifetime, mêmes cas observables | C03 + C01/02/04/05/07 |
| G6-3 Situation vivante | V01–03 natifs puis Python selon API ; conditions, révisions, observations et absence de moyens ; pas d'effet implicite | C01 + C02/04/05 |
| G6-4 Runtime et effets | Deux ressources via vrai port/config, alias, preflight unique, structural_only refusé, conflits, annulation, erreur avant/après effet, réconciliation | C02 + C01/04/05 |
| G6-5 Transmission et continuité | V04/V07, reconnaissance/filiation, compatibilité de capture/reprise, manque, sécurité de lecture | C01/C02 + C04/05/07 |
| G6-6 Coûts et numérique | Oracles et baselines P01–08 dans leur portée, charges réelles, copies/allocations/coût complet, non-régression | C06 + C01/04/05/07 |
| G6-7 Conformité et usage | Acceptances liées à JUnit réussi selon snapshot adopté, exemples vérifiés, quatre niveaux de justification distincts, V1 complète | C05/C08 + propriétaires/mainteneurs |

## 4. Réserves ciblées

[ARBITRAGES_CONTRACTUELS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/ARBITRAGES_CONTRACTUELS.md) conserve les questions, modèles et contre-épreuves. Les RV ne sont ni une modification du snapshot ni une condition bloquant l'ensemble des travaux. Le nombre ci-dessous est un repère de lignes de la matrice, non une liste exhaustive des contrats concernés.

| Réserve | Règle de traitement | Lignes explicitement routées |
|---|---|---:|
| RV01 — Géométrie et état : modèles concrets sans anatomie universelle | Modèles concrets et domaines : ne pas imposer une anatomie de vecteur universelle. | 2 |
| RV02 — Expressions, relations et propriétés utilisables | Opérations utilisables et signatures ; ne pas rendre exécutables des expressions seulement représentées. | 0 |
| RV03 — Conditions de constitution, admission et relais | Séparer constitution, admission et reconnaissance du relais ; preuves distinctes. | 2 |
| RV04 — Calculs localement constructibles : Cohorte, Robustesse, Fidélité | Calculs locaux exacts et conditions des profils, robustesse et fidélité ; pas de provider inventé. | 4 |
| RV05 — Agrégation et validation communautaire | Dénominateurs, portée de population, agrégation et validation communautaire. | 4 |
| RV06 — Régulation : signe et modèle correctif | REGULATION-016 : signe et modèle correctif ; pas d'inversion silencieuse. | 2 |
| RV07 — Robustesse : examiner défaillance et récupération | Défaillance, récupération, perturbations ; quatre aspects et huit facteurs restent distincts. | 1 |
| RV08 — Equité : optimisation faisable sans Lagrangien obligatoire | Contraintes d'équité, faisabilité, optimum ; Lagrangien non obligatoire. | 2 |
| RV09 — Temporalité : géométrie, scores et transitions | Matrice brute, métrique sous hypothèses, scores et transitions ; temps non universel. | 2 |
| RV10 — Mémoire : calcul d'histoires et conditions de stabilité | Histoire, noyau, paramètres et stabilité ; exemple stationnaire distinct du noyau adaptatif. | 5 |
| RV11 — Identité et Réflexivité : calcul partagé, équations distinctes | Calcul partagé sous domaines compatibles ; équations et réexamens distincts. | 2 |
| RV12 — Noyau Low Data et reconstruction | J_sel, noyau et reconstruction : ne pas inventer définition manquante. | 1 |
| RV13 — Dérive, réforme et reset | Dérive/réforme/reset : préserver portée et continuité ; pas d'oubli implicite. | 3 |
| RV14 — Expérience vécue et conservation utile | Expérience vécue et conservation utile, observabilité partielle ; pas de stockage exhaustif imposé. | 1 |
| RV15 — Expansion : préserver les deux sens de R | EXPANSION-014 : quatre résistances, entrées et deux sens de R ; pas de pondération arbitraire. | 1 |

RV15 : suivre tllib-specs#231 et tllib#231. Ne pas marquer #177 entier impossible si des obligations indépendantes sont réalisables ; ne pas masquer EXPANSION-014 par un résultat par défaut. Une adoption scientifique, un nouveau handoff certifié et la migration du lock précèdent tout changement du calcul. RV02 reste transversal.

## 5. Pipeline réel et preuve

Réutiliser tools/specs_pipeline.py, conformance/decisions.json, le lock, le catalogue généré, les tests CTest et la CI existante. Voir [SPECS-PIPELINE-IMPLEMENTATION.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/SPECS-PIPELINE-IMPLEMENTATION.md), [SPECS-LOCK-AND-CONFORMANCE.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/SPECS-LOCK-AND-CONFORMANCE.md), [COMPATIBILITY-IMPLEMENTATION.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/COMPATIBILITY-IMPLEMENTATION.md). Le responsable de préparation vérifie le contrat avant de qualifier la carte de réalisation ; aucune nouvelle table autoritative. Une décision covered/structural exige la preuve réelle de toutes les acceptances applicables : source du test, ID d'acceptance, nom CTest, résultat passé dans JUnit du même commit, provenance et snapshot. Les dispositions provider-required, blocked-by-spec, unimplemented, invalid non résolues empêchent la release complète. Une fixture de provider teste la frontière, ne certifie pas une connaissance inaccessible. Les scripts ne fournissent pas d'oracle scientifique absent.

Commandes à exécuter **dans tllib** au moment de la réalisation, après installation des prérequis (adapter chemins et options à l'aide de --help sur le commit effectivement utilisé) :

```sh
python3 tools/specs_pipeline.py generate --specs /chemin/tllib-specs
ctest --test-dir build/native --output-on-failure --output-junit build/native/ctest.xml
python3 tools/specs_pipeline.py report --specs /chemin/tllib-specs --test-results build/native/ctest.xml --output build/specs-report
```

Vérifier lock et hash des octets du catalogue, compatibilité de schema/package, intégrité et origine des artefacts selon les vérificateurs existants ; le calcul amont des empreintes package demeure autoritaire. Ne pas déclarer réussite à partir d'une validation de forme. Exécuter release-gate avec les options et preuves exigées par le script ; fournir la preuve des shared contracts, de tous les IDs, de l'installation native/Python et des autres critères de DEFINITION-OF-DONE au même commit/snapshot.

### Décision de réception d'une contribution

- Vérifier le périmètre avant ouverture/ready : obligations exactes, ports existants ou prérequis testés, erreurs, propriétaire et revue ; réserve normative pertinente explicitée.
- À la revue : vérifier les sources du test, JUnit réel, correspondance de chaque acceptance, cas négatifs, isolation et parité lorsque surface exposée. Examiner sécurité, compatibilité et changement de dépendances.
- Ne fermer que sur preuve revue et intégration ; une PR ouverte n'est pas du code sur main. Réconcilier les décisions et le rapport généré, jamais éditer les statuts pour franchir un gate.

## Dossier de preuve directement exploitable

[OBLIGATIONS.tsv](OBLIGATIONS.tsv) est une vue de travail des 694 lignes du rapprochement original (même identité, mode d'exécution, lot, PD, contexte, candidats PC, réserve, opération et empreinte de package). Elle ne remplace ni le catalogue normatif ni la matrice source complète. La trier/filtrer pour préparer une carte, jamais pour déduire une disponibilité scientifique. Le catalogue reste dynamique ; 694 est la population du snapshot, non une constante à coder dans le moteur.

Les 236 cas détaillés, avec leur situation et résultat attendu exacts, sont disponibles dans [EPREUVES.md](EPREUVES.md) ; le raccord avec les 35 familles E est conservé. C05 sélectionne les cas pertinents dans la carte, sans transformer les cas de conception en acceptances normatives. Les parcours V et les 93 constats conservent leurs rôles distincts.

[PREMIERES-OBLIGATIONS.json](PREMIERES-OBLIGATIONS.json) indexe la matérialisation initiale des obligations T-A/C/D/E/F et de COMMUNITY-006 (dépendance à examiner), ainsi que les huit contrats partagés. Les fichiers exacts de contrat, acceptance, manifest et traceability et les pièces oracle/math-contract pertinentes sont disponibles dans `donnees-initiales/`, un répertoire plat commun, sans dossier de réalisation par feature. Chaque fichier renvoie à son chemin et blob Git du snapshot immuable. Ne pas modifier ces copies à la main ; l'empreinte de leur blob doit rester égale à la source. Ce sont des données d'entrée du travail, pas un second catalogue normatif. T-F reste bloquée ; COMMUNITY-006 n'est pas déclarée réalisée.

**Préparation d'une carte hors de ce premier périmètre (mainteneur et C05).** Filtrer OBLIGATIONS par ID/lot/PD et retrouver les dépendances exactes ; utiliser l'exporteur et le validateur déjà présents au snapshot. Dans un checkout séparé, explicitement fixé à `07439babd59c657354e3200ed24c55e2e3eeb72c`, vérifier `git rev-parse HEAD`, puis exécuter depuis sa racine, par exemple :

```sh
python tools/handoff/export_bundle.py TLC-FC-16-COHORT-002 --check
python tools/handoff/export_bundle.py TLC-FC-16-COHORT-002 /chemin/nouveau/dossier
```

Le premier appel vérifie la résolution et les empreintes sans conserver de bundle ; le second extrait le bundle autonome dans un dossier nouveau. Les chemins sont à adapter ; ces commandes sont celles de l'outil existant, non des exécutions réalisées dans ce lot. Vérifier les dépendances de feature et conditions d'exécution qui ne sont pas couvertes par les seules dépendances partagées ; compléter les fixtures de source seulement lorsque les acceptances exactes ne suffisent pas à établir l'oracle (par exemple les fixtures désignées de MASTER-003). Ne jamais inventer une entrée, un seuil ou un résultat attendu. Conserver la provenance et le mapping de chaque assertion ; si une obligation reste insuffisamment définie, retenir la réserve et qualifier uniquement les travaux indépendants. Le mainteneur fournit à la carte, dans implementation/ ou comme données de travail directement jointes à sa section, les obligations, interfaces et preuves préparées ; le contributeur n'a pas à reconstruire un contrat à partir des sources amont. Ce mécanisme n'oblige pas à recopier tous les packages dans le dépôt. L'export mécanique n'est pas une revue sémantique.

**Réception distincte des travaux parallèles.** Un test de double de port ne prouve que l'interface consommée. Un test natif indépendant prouve le comportement qu'il couvre. L'intégration et la parité requièrent le moteur et les dépendances réels ; une acceptance scientifique requiert l'oracle et la preuve du même commit et snapshot. Le registre de conformité existant demeure l'unique preuve produit ; aucune validation par comptage des lignes extraites.

## Sources
- [RAPPROCHEMENT_CONTRATS.tsv](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/RAPPROCHEMENT_CONTRATS.tsv)
- [MIGRATION_LOTS.tsv](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/MIGRATION_LOTS.tsv)
- [PROGRAMME.json](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/PROGRAMME.json)
- [PLAN_LIVRAISONS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/PLAN_LIVRAISONS.md)
- [TRACABILITE_ET_EPREUVES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/02_primitives_communes/TRACABILITE_ET_EPREUVES.md)
- [FRONTIERES_INTERFACES_ET_TESTS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/FRONTIERES_INTERFACES_ET_TESTS.md)
- [ARBITRAGES_CONTRACTUELS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/ARBITRAGES_CONTRACTUELS.md)
- [PARCOURS_ET_VALIDATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/PARCOURS_ET_VALIDATION.md)
- [RECONCILIATION_CONTRATS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/RECONCILIATION_CONTRATS.md)
- [DEPENDANCES.json](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/DEPENDANCES.json)

### Raccord final : questions ouvertes et portée des preuves

Préserver l'interaction des objets dans les apprentissages simultanés/successifs, l'observabilité des relations, la distinction modification/exploitation de schèmes et transformation TL, les acquisitions/reconnaissances et critères de développement de Tradition comme questions à instruire selon contrat. Examiner contenu simplement décodable vs causalement mobilisé, permutations/rotations et architectures, persistance de traces et portée des sondes. Aucun détecteur universel, aucune mesure d'accuracy transformée en preuve de maturation.

Les dix contrats d'invariants et neuf de théorèmes demeurent à traiter selon mode et hypothèses exactes. Cas candidats : métrique absente, coût nul, singleton, convention de Laplacien, compensation de facteurs, poids non normalisés, intervalle aux bornes, invariant local/global ; hypothèse manquante, référence inconnue, preuve partielle, modèle stochastique, vitesse non réelle et ablation contrôlée. Tests de calcul/modèles et provenance d'un énoncé ne valent pas démonstration générale. Réutiliser propriétés, oracles et preuves existants ; pas de moteur général de preuve/assistant obligatoire. Un énoncé opaque ne s'exécute pas.

Les six matrices du chantier 1 conservent les 236 variantes AF11–AF16 : elles sont référencées intégralement comme données d'épreuves, non recopiées. La correspondance des identifiants avec E01–35 a été contrôlée ; leurs assertions exactes et les acceptances normatives doivent être ouvertes lors de la préparation des tests.
- [01_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/01_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md)
- [02_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/02_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md)
- [03_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/03_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md)
- [04_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/04_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md)
- [05_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/05_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md)
- [06_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/06_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md)

Sources de ce raccord ciblé : [QUESTIONS_OUVERTES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/QUESTIONS_OUVERTES.md) ; [INVARIANTS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/fondements_transversaux/INVARIANTS.md) ; [THEOREMES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/fondements_transversaux/THEOREMES.md).
