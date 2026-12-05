# 5.2 — Frontières, interfaces, dépendances de travail et vérification

[Chantier 5](README.md) · [Répartition des travaux](RESPONSABILITES_ET_TRAVAUX.md).

Les interfaces ci-dessous spécifient **qui fournit quoi à qui**, et les garanties à négocier avant une contribution. Elles ne figent ni noms de classes, signatures, formats de stockage, choix de modules, ABI ou graphe de compilation. Le chantier 6 en fera une architecture vérifiable. Les ADR et docs/v1 du produit priment jusqu'à révision explicite. La science normative reste du ressort de tllib-specs. Pas de nouvel orchestrateur.

## 1. Frontières et livrables inter-composants

| Frontière | Fournisseur responsable | Consommateur / contribution | Contrat fonctionnel transmis | Vérification |
|---|---|---|---|---|
| F01 — Instances, associations et révisions | C01 (RT01) | C02, C04, C03 | Références stables, portée, lecture/révision, modifications admissibles ; révisions natives raccordées sans confusion avec IDs contractuels | E01–E05 ; C01 teste invariants, C02 conflits et C04 alias |
| F02 — Valeurs, domaines et vues | C04 (RT14) pour représentation ; C01 (RT02) pour sens/domaine | C01/C02/C03 | Type/shape/layout/device si applicable, owner, mutabilité, durée de vie, conversion explicite ; C01 définit espace et conditions de calcul | E08/E14/E16 ; C04 rejets, C01 compatibilité scientifique |
| F03 — Calcul local | C01 (RT02–05/09) | C02, C03, C05, C06 | Entrées compatibles, opération/signature, résultat/erreur, domaine, précision/approximation ; aucune invocation externe obligatoire pour calcul pur | E09–E13/E27/E28 ; C01 tests natifs, C05 oracles, C06 mesures |
| F04 — Ressources et ports de capacités | C02 (RT10), C04 pour garanties des accès | C01, C03 | Identité du moyen, capacité réellement offerte, signature, version, disponibilité, contexte et réponse validée ; séparer lecture/écriture et provenance | E04/E15–E17/E19 ; absence de provider, sortie invalide, alias, lifetime |
| F05 — Conduite et contexte scientifique | C02 (RT11), C01 (RT06–07) pour occurrence/conditions | C01/C02/C03 | Demande contextualisée, conditions, moyens mobilisés et résultats attribués ; orchestration distincte de la qualification, pas d'état scientifique créé par dispatch | E05/E23/E24 ; conditions, tâches coexistantes, limites techniques |
| F06 — Modification locale | C01 (RT08), C02 pour coordination | C04, C05 | Proposition et révisions lues, décision/conditions applicables ; revalidation puis publication indivisible interne ou refus/réexamen ; ownership et garanties d'exception explicites | E17/E25/E33 ; conflit, effet partiel interdit, annulation et non-promotion |
| F07 — Effet externe et reprise | C02 (RT12) | C01, C04, C03, C05 | Résultat technique, issue indéterminée, observation d'effet et réconciliation ; décision scientifique C01, pas de retry aveugle | E19/E34 ; faux provider mutateur, inspection attribuable, compensation distincte |
| F08 — Observation et preuve | C01 (RT06–07), C05 pour référence d'oracle | C02, C03, C06 | Observation avec révision/protocole, portée, conclusion ou impossibilité ; C05 fournit cas/acceptance, C06 ne substitue pas mesure à preuve | E03/E13/E20/E26/E29/E30 ; provenance, preuve et réexamen |
| F09 — Isolation, dépendances, capture | C02 (RT13), C01 (RT16), C04 (RT15) | C03, C05, C06 | C01 sélectionne usages et dépendances, C02 coordonne capture/restitution, C04 encode états et références avec version, intégrité et limites ; aucune exécution en inspection | E18/E21/E34/E35 ; absence, conflit, interruption, incompatibilité, sécurité |
| F10 — API C++ et Python | C01 pour surface native, C03 (RT17) pour exposition Python | C02, C04, C08 | Symboles C++ et obligations observables, stubs, erreurs, ownership ; helper non normatif identifié ; pas de seconde science ni de dispatcher Python | Consommateur CMake, wheel installée, même acceptance et erreur, parité dans les tolérances autorisées |
| F11 — Conformité / révision normative | C05 (RT18–19) pour dossiers et preuve ; autorité tllib-specs pour adoption | C01–04, C06–08 | SHA verrouillé, IDs, acceptances, statut et preuves de tests ; révision explicite avant nouvelle conformité, diff de snapshot et migration | Tests specs, provenance, JUnit réussi, refus non prouvé ; variantes actuelles/candidates séparées |
| F12 — Performance et dépendances | C06 (RT20) mesure, C07 (RT21) intègre, C01 possède le calcul, C04 la représentation | C01–04, C05 | Charges et baseline, précision et mémoire, coûts/transferts, proposition de backend avec licence/version/ABI et preuves ; décision de politique revue | P01–P08 comme fixtures, workloads réels, non-régression, build offline et plateformes qualifiées |
| F13 — Distribution et usage | C07 (RT21) artefacts, C08 (RT22) documentation | Tous selon surface | Même commit et snapshot, package C++/wheel, limitations, exemples et guide de contribution ; résultat de test réellement exécuté | Artefacts installés, smoke, liens/exemples, rapport, revue et gate de release |

**Dépendance de travail ≠ dépendance de code.** Par exemple C05 fournit des oracles à C01 sans être importé dans le moteur ; C03 peut préparer tests/typing sur une interface stabilisée ; C06 peut proposer une optimisation et fournir une PR de calcul relue par C01, mais ne crée pas de calcul normatif parallèle. C07 peut qualifier packaging en parallèle sur une frontière stable. C08 peut documenter une API existante et préparer exemples sans attendre la totalité de TL. Les retours de tests vers conception sont normaux et ne sont pas des cycles de compilation.

## 2. Langages, chemins et discipline

- C++20 : moteur de référence, types et calculs, API C++ et runtime. Conserver les frontières `include/tllib/core/`, `include/tllib/shared/`, `include/tllib/runtime/`, `include/tllib/providers/`. Les chemins `include/tllib/domains/` et `src/domains/` sont des emplacements cibles cités par le guide actuel, **non un découpage de 36 modules imposé**. Les cibles réelles seront décidées au chantier 6. Le core ne dépend d'aucun domaine ni de Python.
- Python : API utilisateur, stubs `.pyi` et `py.typed`, helpers non normatifs, providers, tests, outillage scientifique. `bindings/python/`, `tests/python/`. Nouveau binding via nanobind (ADR-004), bridge CPython provider conservé. Exception typée avec code/feature/provenance ; pas de `Result` wrapper obligatoire pour utilisateur Python. Le GIL est relâché seulement pour code natif sûr sans accès à objet Python.
- Données : C04 définit les garanties techniques ; C01 le domaine et les règles scientifiques ; C02 la coordination. ArrayView non propriétaire dans sa portée actuelle, buffer et owner explicites. C04 et C03 vérifient durée de vie des vues ; aucun changement implicite de dtype/device/shape.
- Conformité : `specs.lock.json`, `conformance/`, `tools/specs_pipeline.py`, `tests/specs/` et tests natifs/Python pertinents. Outils Python et métadonnées générées, jamais dépendance du runtime ni génération de science. Le statut d'un descripteur sérialisable ne devient pas exécutable.
- Performance : C++20 et Python pour mesures, `benchmarks/` cible de travail ; C06 pilote #12. Les prototypes précédents ne valident pas le produit. Aucune tolérance ou seuil improvisé.
- Build : `CMakeLists.txt`, `cmake/`, `pyproject.toml`, `.github/workflows/` ; CMake >=3.27, C++20 strict, installation CMake sans Python, build offline. Pas de FetchContent implicite ni exposition de dépendance privée dans headers publics. Une nouvelle dépendance exige fiche complète selon DEPENDENCIES-BUILD-POLICY (besoin, propriétaire, pin/empreinte, licence, CVE, transitives, statut, coût, portabilité, retrait). C01/04/06 fournissent besoin/preuves, C07 intègre après décision de politique ; #253 déjà clôturé ne dispense pas de cette qualification.
- Documentation : README/CONTRIBUTING, docs, templates et exemples ; C08 pilote #10. Les états de support sont générés depuis les données de conformité. Exemples non normatifs clairement identifiés.

### Concurrence et publication

La politique existante interdit le partage concurrent d'objets mutables par défaut ; MR06 ne le modifie pas. C01 définit mutations internes indivisibles, révisions et conditions à revalider ; C02 spécifie et teste les opérations synchronisées, points sûrs, restrictions de réentrance et stratégie d'annulation ; C04 qualifie owner/alias réels, C03 GIL et exceptions. **Ne pas invoquer de callback provider sous verrou interne arbitraire.** Une condition externe non stabilisable nécessite examen de portée et réconciliation plutôt que fausse atomicité. Le prototype P08 porte sur une fixture triviale, pas sur des exceptions d'allocation, le partage mutable de tout le système, ni durabilité. Pas de thread safety générale, singleton scientifique mutable ou pool global. E17/E19/E25/E34 doivent couvrir cas de conflit, échec avant/après effet, visibilité, exception et reprise. C02 possède coordination/invocation ; C01 possède publication scientifique ; leurs frontières sont à expliciter avant implémentation.

## 3. Attribution des 35 familles de vérification

Un pilote d'épreuve coordonne le montage et s'assure que les variantes sont exécutées au bon niveau ; le propriétaire du changement fournit les tests. **C05 vérifie les acceptances normatives et la portée de la preuve quand elles s'appliquent, y compris si une autre responsabilité pilote la famille.** C07 exécute les contrôles réellement déclenchés et recueille preuves ; C03 ajoute parité des opérations publiques, non une duplication artificielle de tous les tests ; C08 valide exemples/commandes. Les 236 cas sources ne sont ni supprimés ni transformés en 35 seuls tests. Pour chaque famille, consulter la [matrice E et variantes](../02_primitives_communes/TRACABILITE_ET_EPREUVES.md#4-familles-d%C3%A9preuves--24).

| Famille source | Pilote | Contributions | Vérification principale |
|---|---|---|---|
| E01 — Identités, portées et égalités | C01 | C04, C03 | Identité/association ; collisions, espaces et égalités ; C++ natif |
| E02 — Associations, partage, évolution locale | C01 | C02, C04 | Associations et partage ; insertion/retrait, autres usages préservés |
| E03 — Révisions, provenance et reconnaissance située | C01 | C02, C04, C05 | Révisions/provenance ; anciennes références et autorité inchangées |
| E04 — Disponibilité, absence et population inconnue | C02 | C01, C03, C04, C05 | Absence et disponibilité ; erreurs techniques vs résultats scientifiques |
| E05 — Constitution et complément sans reconstruction | C01 | C02, C04, C03, C05, C08 | Constitution et complément ; fondation minimale, aucun reset |
| E06 — Autorité, admission, reconnaissance, filiation | C05 | C01, C02 | Conditions de reconnaissance et autorité ; oracle scientifique, C01 réalise les tests natifs |
| E07 — Frontière déclarative/exécutable et indépendance | C05 | C01, C02, C03, C04 | Statuts, refus structural_only et moyens indépendants ; acceptances |
| E08 — Compatibilité des représentations et relations | C04 | C01, C03, C05, C06 | Compatibilité de représentation ; conventions, shape, dimensions et conversions |
| E09 — Composition et ordre, calcul pur et effets | C01 | C02, C04, C05 | Composition et ordre ; RHS/effets distincts |
| E10 — Normes et réductions, domaines et singularités | C01 | C04, C05, C06 | Calculs, singularités et gardes ; oracles et précision |
| E11 — Graphes et spectres | C01 | C04, C05, C06 | Graphes/spectres ; triangle, chemins, conventions, non-convergence |
| E12 — Opérateurs historiques et conservation proportionnée | C01 | C02, C04, C05, C06 | Histoires/noyaux ; récurrence exacte de portée limitée, approximation |
| E13 — Propriétés, preuve et portée | C05 | C01, C02, C03 | Propriétés, preuve et portée ; non établi, hypothèses et garde |
| E14 — Sélection de données et protocole | C04 | C01, C02, C03, C05 | Sélection alignée, flux et partitions ; tests de provenance |
| E15 — Hétérogénéité et capacités offertes | C02 | C01, C03, C04, C05 | Hétérogénéité de capacité ; invocations, providers et absence |
| E16 — Interopérabilité, ownership et durée de vie | C04 | C02, C03, C06 | Ownership, lifetime, alias, buffers et copies ; tests natifs/Python |
| E17 — Accès concurrents aux ressources | C02 | C01, C04, C03 | Accès concurrents à une même ressource, pas de callback sous verrou |
| E18 — Simulation et isolation des continuations | C02 | C01, C04, C05, C06 | Isolation, simulation et continuations ; aucune mutation réelle implicite |
| E19 — Effets externes, annulation, reprise et réconciliation | C02 | C01, C03, C04, C05 | Annulation, effet externe, incertitude et réconciliation |
| E20 — Validité et réemploi | C01 | C02, C04, C05, C06 | Réemploi valide et invalidation ; aucune décision cachée |
| E21 — Exploitation et sélection de dépendances | C01 | C02, C04, C03, C05 | Dépendances par usage ; continuation/reprise/réutilisation distinctes |
| E22 — Frugalité et indépendance des supports | C06 | C01, C02, C03, C04, C05 | Mesures de copies/calcul/stockage/restitution avec garanties conservées |
| E23 — Occurrence, résultat technique et conclusion | C01 | C02, C03, C05 | Occurrences et conclusions ; livraison/réception/acquis séparés |
| E24 — Composition d'activités, poursuite locale | C02 | C01, C03, C05 | Composition locale, absence de travail admissible, filiation non synchronisée |
| E25 — Publication cohérente et réexamen avant effet | C01 | C02, C04, C05 | Revalidation et publication locale ; conflit, effets indivisibles |
| E26 — Contributions et agrégations contextualisées | C01 | C02, C05 | Contributions et agrégats ; poids, population, désaccords et acceptances |
| E27 — Recherche, reconstruction et faisabilité | C01 | C02, C05, C06 | Faisabilité/reconstruction ; non-unicité et limites de recherche |
| E28 — Dynamiques correctives et signes | C05 | C01, C06 | Dynamiques et signes ; contre-épreuves et séparation norme/candidat |
| E29 — Epreuves de robustesse et d'équité | C05 | C01, C02, C04, C06 | Robustesse/équité ; protocole, domaine fini, pas de généralisation |
| E30 — Seuils, identifiabilité, calibration | C05 | C01, C02, C06 | Seuils et calibration ; limites, identifiabilité et validation indépendante |
| E31 — Comparaison expérimentale et coût complet | C06 | C01, C02, C04, C05 | A/B/C, budget égal et qualité cible ; coût complet et protocole |
| E32 — Repères et conventions temporels | C01 | C02, C04, C05 | Temporalité ; repères, matrice brute, masse f |
| E33 — Réforme, continuité relative et reset | C01 | C02, C05 | Reset ; référence d'origine/courante, zéro, admissibilité sans acte |
| E34 — Capture et publication portable | C02 | C01, C04, C05, C07 | Capture/publication ; conflit, interruption et cohérence de reprise |
| E35 — Encodage, versions, sécurité | C04 | C01, C02, C03, C05, C07 | Encodage/version/sécurité ; rejet chemins, taille, code non fiable |

### Niveaux de preuve à produire (pas résultats obtenus)

| Niveau | Responsable de preuve | Preuve attendue et limite |
|---|---|---|
| Unitaire natif | Propriétaire du code C01/C02/C04 | Cas positifs/négatifs, oracles, limites, invariants, CTest ; précision selon contrat |
| Contrats et conformité | C05 avec propriétaire de l'opération | Snapshot SHA, contract/acceptance/traceability et contrats partagés ; preuve JUnit CTest réellement réussie et source de test, suivant ADR-007 ; aucun covered sur présence de code ou descripteur |
| Parité et installabilité | C03, C07, C01/C02/C04 selon surface | Installation de wheel, import, typing, erreurs, lifetime, comportement correspondant à C++ ; consommateur CMake externe ; mêmes cas lorsque surfaces communes |
| Intégration vivante | Principal MR, avec responsables RT | Parcours réels et cas négatifs, état/effets observés ; aucune qualification automatique ; maintien de l'incertitude ; restauration selon usage |
| Sécurité/compatibilité | C07 pour supply chain/artefacts ; C02/C04/C03 pour frontières modifiées, revue habilitée | Rejet des entrées invalides, formats/paths, ownership, versions et dépendances, tests négatifs, ASan/UBSan et autres outils pertinents ; signalement selon SECURITY.md |
| Performance/Low Data | C06 avec C05 et propriétaires | Baselines, répétitions, environnement, coût complet, protocole A/B/C, résultats et portée, pas de gain TL proclamé d'un microbenchmark |
| Usage / documentation | C08 avec C01/C03 | Exemples C++/Python réellement exécutés lorsque pertinents, limites, commandes et statuts exacts |

Les décisions RV nécessitant révision : les tests de contre-exemple et du modèle proposé sont des preuves de conception, pas des acceptances du snapshot actuel. C05 instruit la migration ; l'autorité normative adopte ou refuse ; le changement de lock est une PR distincte avec diff et revue selon ADR-007/009 et REVIEW-AND-MERGE. Conserver les anciennes erreurs et acceptances jusqu'à migration explicite.

## 4. Qualification du travail et réception d'une contribution

Avant de confier un travail : périmètre et dépendances satisfaites ou interface stabilisée ; responsable et contributeurs identifiés ; surface et moyen technique retenus ; SHA et IDs si science ; conditions/erreurs ; tests et preuves prévus ; pas de décision scientifique ou d'architecture laissée au contributeur. Le chantier 5 ne marque aucune issue ready. Un blocage se limite à la partie concernée ; les autres travaux avancent.

Pour chaque livraison future, le principal produit un lien vers tâche, commits/PR, preuves exécutées, limites, licences/DCO et relectures. Les composants associés valident les frontières modifiées ; C05 examine les TLC-FC consommées au SHA verrouillé ; C07 vérifie les contrôles effectivement déclenchés ; le mainteneur habilité décide de fusion selon REVIEW-AND-MERGE. Aucun quorum de revue ou protection GitHub présumé. Une PR documentaire peut n'avoir aucun job C++ et ne constitue pas une implémentation. Ne pas fermer un lot complet pour une brique commune livrée. Les critères V1 restent ceux de DEFINITION-OF-DONE au même commit/snapshot.

Matrice actuelle de qualification publiée : Linux Ubuntu 24.04 x86-64 GCC C++20/CPython 3.12, **Tier 1 fondations**, pas validation scientifique V1. Windows et macOS candidats non qualifiés ; GPU, PyPy, free-threaded et ABI stable non promis. Les choix CBLAS/OpenBLAS, LAPACK, Odeint, HiGHS ou DLPack restent conditionnels aux besoins et à qualification. Les essais précédents Linux CPU/Python 3.13 ne couvrent pas les plateformes ni la wheel 3.12. C07 gère l'élargissement avec preuves, non avec labels seuls.

## 5. Vérifications documentaires du chantier 5

Les 35 familles distinctes ont un pilote et des contributions ; les lignes E du chantier 2 contiennent 236 identifiants AFxx-Tyy distincts (contrôle automatique), tous conservés par référence. Les 41 PC, 7 MR, 15 RV et 22 RT sont rapprochés dans le document 5.1. Les liens d'interface F01–F13 décrivent responsabilités mutuelles ; aucun nouveau langage normatif, paquet ou cycle de code n'a été validé. Le nombre de preuves réelles ne sera déterminé qu'à partir des acceptances et parcours d'implémentation. Aucun build, test ou benchmark exécuté, aucun dépôt produit ni directive normative modifié.

## 6. Sortie vers le chantier 6

Le chantier 6 part des PC et modes du chantier 4, des RT et frontières F01–F13, des compositions MR01–07 et des épreuves E, et des contraintes de l'architecture existante. Déterminer modules/cibles/headers et dépendances réelles à partir de leur besoin, distinguer dépendances logiques, compile/link, runtime/provider, données et preuves. Les 8 composants de contribution ne deviennent pas 8 bibliothèques ; les 22 RT ne deviennent pas 22 modules ; les 41 PC ne deviennent pas 41 classes. Vérifier les parcours concrets et revenir sur une décision si l'intégration l'exige. Le chantier 7 réconciliera le programme et les issues/milestones sans créer d'administratif inutile.

## Complément — responsabilité de qualification des mécanismes existants

Dans F04/F10/F12 et les responsabilités C01–C08 déjà établies, C01 précise les règles TL conservées et la portée, C02 qualifie le chemin d'activité/provider, C03/C04 les interfaces, accès, représentations et ownership, C05 les acceptances/contre-épreuves, C06 le coût complet et C07 la dépendance distribuée si nécessaire, C08 l'exemple d'usage. Une ressource optionnelle ne devient pas une dépendance distribuée. La contribution doit identifier le mécanisme existant, sa frontière et le résidu à développer ; vérifier les garanties au niveau du mécanisme (pas seulement son calcul interne). Réutiliser les familles E et parcours V ; aucun composant, frontière ou test normatif supplémentaire n'est créé. Voir [comparatif](../03_qualification_reemploi/SOLUTIONS_ET_METHODES.md#complément--choix-des-mécanismes-complets).
