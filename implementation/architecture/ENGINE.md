# Architecture du moteur natif et organisation du code

Architecture de réalisation adoptée. Référence produit : `ee41bfcb73621f297c805ae0249d5fd5dc535204` ; [snapshot scientifique](../README.md#autorités). Les fondations et décisions produit existantes restent applicables. Harmoniser les ADR et le contrat produit avant d'intégrer les extensions concernées. Les signatures, l'ABI et la conformité doivent être établies dans tllib.

Les [fondations](../foundations/MODEL.md), [mécanismes](../mechanisms/ACTIVITIES.md) et [opérations](../system/OPERATIONS.md) définissent les comportements. [CONTRACTS](../interfaces/CONTRACTS.md) possède les frontières ; [API](../interfaces/API.md) fixe la surface proposée. Les huit composants décrivent les responsabilités humaines, non huit bibliothèques. Le graphe des zones organise les responsabilités et les dépendances, sans imposer treize cibles de compilation.

*Repères opérationnels : PD01/02/03/04/14/17. [Règles communes de réalisation](../README.md#règles-communes-de-réalisation). [Correspondances détaillées](../ORGANISATION.md#correspondances-de-réalisation).*

## 1. Existant à préserver, extensions à construire

| Élément | Constat au HEAD produit | Réalisation cible |
|---|---|---|
| Compilation et export | CMake 3.27, projet 0.1.0, `tllib_core` INTERFACE / `tllib::core`, headers installés, tllibTargets et tllibConfig ; consommateur externe core | Conserver ; ajouter une seule cible scientifique compilée et son consommateur installé. |
| Noyau générique | identity.hpp (FeatureId, DomainId, Version, Fingerprint, statuts), result.hpp, array_view.hpp | Réemployer et compléter au besoin ; ne pas substituer ces identifiants aux identités vivantes. |
| Contrats et métadonnées | shared/contracts.hpp, generated/feature_metadata.hpp, generated/specs et specs.lock.json | Préserver formats et snapshot ; outils de conformité hors runtime. |
| Exécution | ExecutionContext, CancellationSource, Executor, ProviderRegistry, FeatureRegistry, ProviderAccess, FeatureHandler, Invocation | Conserver le chemin unique ; étendre par ressources explicitement liées et composition native. |
| Python | `_native` CPython, façade `tllib`, stubs, py.typed, scikit-build-core ; nanobind accepté pour nouvelles surfaces | Conserver bridge, compléter liaison native via nanobind ; aucune duplication d'algorithmes ou registres. |
| Système vivant | Arbre main examiné : aucun src/system, src/detail/state, src/detail/numeric, src/detail/codec, src/runtime/resources ou system.hpp ; pas de cible scientifique compilée | Créer les zones nécessaires progressivement. Ne pas annoncer un System déjà disponible. |

Le verrou produit porte sur le commit scientifique et l'empreinte de catalogue, pas sur le présent référentiel de réalisation. Les outils hors runtime importent le snapshot, vérifient et génèrent des métadonnées déterministes. Le produit installé ne doit pas lire les sources de tllib-specs, appeler GitHub ni charger une règle scientifique depuis le réseau. Une obligation structurelle reste structurelle ; une métadonnée ne crée ni handler ni preuve d'acceptance.

## 2. Une cible principale C++20, deux surfaces

Premier montage de la cible native : ajouter une archive native STATIC avec PIC, nom de target interne candidat `tllib_native`, alias/export candidat `tllib::tllib`. Les sources sont ajoutées au fur et à mesure des tranches ; aucun target ni source vide par domaine. C++20 strict, extensions OFF, build/install interfaces distinctes. Exemple de raccord, à intégrer à CMake existant sans le réécrire :

```cmake
# Proposition, non code actuel et non build testé.
add_library(tllib_native STATIC <sources-effectivement-livrees>)
target_link_libraries(tllib_native PUBLIC tllib::core)
target_compile_features(tllib_native PUBLIC cxx_std_20)
set_target_properties(tllib_native PROPERTIES
  EXPORT_NAME tllib POSITION_INDEPENDENT_CODE ON CXX_EXTENSIONS OFF)
add_library(tllib::tllib ALIAS tllib_native)
install(TARGETS tllib_native EXPORT tllibTargets
        ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR})
# Le module nanobind futur lie tllib::tllib ; le bridge existant est conservé.
```

Le placeholder de sources ci-dessus n'est pas un CMake à copier. Installer les headers publics, garder privés ceux de src/. Conserver l'export `tllib::core` et ajouter la nouvelle cible au même export. Le fichier tllibConfig.cmake actuel inclut tllibTargets ; compléter par les `find_dependency` réellement requis si une archive statique référence des dépendances même PRIVATE (LINK_ONLY). Ne pas introduire Python/NumPy/nanobind dans le lien du consommateur C++. STATIC est le premier montage, pas une garantie d'ABI ni une interdiction future de SHARED ; une frontière de plugin stable serait une décision séparée. Aucun nouveau backend numérique nécessaire à la première tranche de construction native (T-B).

Réception du build et de la distribution (PD01, G6-1) : build C++ sans option Python et offline avec dépendances préinstallées, tests des fondations non régressés, install et projet externe qui lie core seul puis nouvelle façade avec find_package(tllib CONFIG REQUIRED), exécute un comportement livré ; inspecter dépendances d'édition de liens, aucune Python. P09 a fourni une fixture indépendante avec résultats PASS sur ces principes et la résolution de deux cibles de ressources/effets ; ce n'est ni le montage produit ni un TLC-FC validé. BUILD précise la procédure et les garanties de distribution à partir des commandes et politiques existantes.

## 3. Treize zones et placement des primitives

| Zone | Chemin de réalisation | Responsabilité | PC à placement principal |
|---|---|---|---|
| core | `include/tllib/core/` | Types génériques, valeurs, erreurs, vues et signatures ; aucun domaine. | PC05, PC06, PC07, PC08, PC11 |
| shared | `include/tllib/shared/contracts.hpp` | Enveloppes, références et formats contractuels existants ; aucune science vivante. | Support transversal |
| generated | `include/tllib/generated/ ; generated/specs/` | Métadonnées du snapshot ; aucune génération de science. | Support transversal |
| context | `include/tllib/runtime/execution_context.hpp` | Contexte d'appel, cancellation, deadline, executor fourni. | Support transversal |
| providers | `include/tllib/providers/` | Port d'invocation, validation, identité et configuration gelée. | PC27 |
| registry | `include/tllib/runtime/registry.hpp` | Registration, preflight et dispatch normatifs uniques. | PC24 |
| numeric | `src/detail/numeric/` | Calculs purs et backends privés ; aucune connaissance des acteurs. | PC12, PC13, PC14, PC15, PC16, PC17, PC18, PC19, PC20, PC22 |
| state | `src/detail/state/` | Identités vivantes, références, associations, révisions, observations et commit technique. | PC01, PC02, PC03, PC04, PC21, PC28, PC30, PC38 |
| resources | `src/runtime/resources/` | Résolution explicite des moyens, accès, lifetime/owner et alias. | PC23, PC25, PC26 |
| domains | `src/domains/` | Règles scientifiques, opérations, examens, décisions et effets proposés. | PC09, PC10, PC29, PC32, PC34, PC36 |
| codec | `src/detail/codec/` | Encodage et décodage de projection ; aucune activation de ressource. | PC40 |
| system | `include/tllib/system.hpp ; src/system/` | Façade, composition, orchestration des conditions et effets, capture et restitution. | PC31, PC33, PC35, PC37, PC39, PC41 |
| bindings | `bindings/python/native/ ; bindings/python/tllib/` | Exposition et adaptation C++/Python ; pas de deuxième science. | Support transversal |

```text
include/tllib/
  core/ shared/ generated/ runtime/ providers/   # conserver
  system.hpp                                   # façade candidate
src/
  detail/state/   detail/numeric/   detail/codec/
  runtime/resources/
  domains/
  system/
bindings/python/
  native/   tllib/
generated/specs/   tests/   tools/   conformance/   benchmarks/   docs/
```

La zone domains n'exige pas 36 sous-dossiers ; séparer les comportements qui ont des invariants propres, mutualiser les calculs, représentations et gardes compatibles. Les 41 PC ne sont pas 41 symboles publics. Le dossier core ne recouvre pas le périmètre humain C01 (qui est aussi responsable de science dans domains, state et system). Le programme et les issues orientent le travail dans ces zones. Si l'arborescence officielle ancienne de docs/v1/ARCHITECTURE.md mentionne arrays/, domains/ publics ou bindings/src/, la mise en œuvre du découpage architectural doit harmoniser ces chemins avec l'arbre réel et le présent plan, sans déplacer arbitrairement les fondations déjà livrées.

## 4. Graphe de dépendances de compilation

Flèche = demandeur vers fournisseur, autorisation d'usage nécessaire et non obligation d'import pour chaque fichier.

| Zone | Dépendances directes autorisées |
|---|---|
| core | — |
| shared | core |
| generated | — |
| context | core |
| providers | core, context |
| registry | providers |
| numeric | core |
| state | core, shared |
| resources | core, providers, context |
| domains | core, shared, numeric, state |
| codec | core, shared, state |
| system | core, shared, generated, context, registry, resources, domains, state, codec |
| bindings | core, context, providers, system |

Ordre source (prérequis d'abord) : core → shared → generated → context → providers → registry → numeric → state → resources → domains → codec → system → bindings. 13 zones, 31 arcs, ordre topologique vérifié à partir du JSON source. Ne pas déduire de ce contrôle que les futurs includes compilent. Le graphe des includes constatés du produit dans l'étude (neuf headers + bridge CPython, dix arcs) est conservé ; ce constat est rapporté au commit produit de référence. Les six natures de dépendances sont distinctes : normative, logique PC, compilation/link, exécution, données et travail/preuve. Les 101 prérequis logiques PC ne sont pas des includes ; les cycles de feedback ou de références sont possibles sans cycle de compilation. Le cycle entre responsabilités des composants identifié dans l'étude d'architecture justifie précisément de ne pas isoler huit modules techniques.

### Raccords qui évitent les cycles

| Besoin | Producteur → consommateur et donnée traversant la frontière | Interdiction |
|---|---|---|
| État et ressource | state contient clé/référence de moyen ; system résout vers resources ; resources garde accès/owner | state n'inclut pas ProviderRegistry, PyObject ou un handle de backend possédé implicitement. |
| Graphe et histoire | state fournit sélection et révision ; domains choisit projection/convention ; numeric reçoit valeurs/vues et paramètres | numeric n'inclut pas Cohorte, Tradition, stockage, provider ou System. |
| Examen nécessitant un moyen externe | domains décrit le besoin/conditions et examine une observation fournie ; system résout et appelle via runtime/resources ; retour de données validées vers domains | domains n'importe pas system/resources/registry et n'exécute pas clandestinement un callback ; les moyens externes passent par la frontière applicable. |
| Effet scientifique et commit | domains propose effets selon conditions ; state valide invariants techniques et publie une modification indivisible ; system coordonne révisions et réexamen | state n'appelle pas domains ni le monde externe sous verrou ; publication technique ne décide pas d'autorité. |
| Capture et restitution | system sélectionne racines et coordonne captures ; state produit projection ; codec encode/décode ; system vérifie et résout explicitement | codec n'inclut pas system/resources et ne charge pas un provider ou un callable. |
| Calcul normatif et adapter | domains/numeric possèdent fonction native et conditions ; system raccorde handler unique et API ; registry contrôle le port | aucun accès public qui contourne une garde normative ou un provider obligatoire ; pas de dispatcher par domaine. |

Le premier chemin d'assemblage de system peut utiliser directement les calculs purs autorisés. Les entrées mathématiques déjà disponibles ne doivent pas être redemandées via un provider artificiel ; mais lorsqu'un package exige un provider ou des opérandes fournis, le chemin conserve cette frontière jusqu'à révision explicite. Pour les appels typés normatifs, factoriser les mêmes contrôles que le dispatch bytes existant, ne pas créer une seconde autorité. Les détails de F04/F05/F06/F07/F10 sont dans CONTRACTS/API.

Les prérequis PC qui traversent les zones se réalisent par les données et les garanties de frontière, non par des imports inverses. Par exemple PC09 vérifie la compatibilité scientifique avant PC12/PC22, PC21 fournit l'histoire sélectionnée à PC22 et PC38 conserve les dépendances/révisions techniques pour un réemploi examiné côté domains. PC34 propose l'effet selon les règles ; system coordonne les moyens et state publie les modifications internes. Les kernels et le stockage ne deviennent pas des autorités scientifiques. Les noms de types et l'implantation exacte restent à définir dans la tranche concernée.

## 5. Ownership, représentation et comportement interne

- System natif proposé : propriétaire de la situation et de ses associations, non des modèles hôte par défaut ; RAII, unique_ptr/PImpl candidat, value types immuables/invariant-safe. Les clés vivantes sont dans state, les identifiants contractuels restent dans core. Références de révision, collections/index locaux et vues dérivées ; aucune base, event sourcing, singleton, copie globale ou matrice universelle. Le modèle scientifique reste celui de MODEL et CONSTITUTION.
- Les ressources restent owner explicite natif/hôte, référence forte seulement si intrinsèquement nécessaire, emprunt borné à l'appel ou à l'owner garanti. Alias et synchronisation par ressource réelle y compris entre systèmes. L'identité scientifique n'est pas l'ownership. Aucun callback arbitraire sous verrou de situation. Première exécution synchrone, executor externe optionnel sans pool global.
- Préparer les effets internes et vérifier révisions/conditions au point d'application. Pour une condition scientifique calculable uniquement à l'extérieur, obtenir une observation/version stable ou refuser/réexaminer ; ne pas prétendre atomicité externe. Après effet possible et échec, conserver diagnostic et incertitude. Reprise ou compensation seulement sous garanties. Aucun verrou universel, rollback externe ou retry automatique.
- Numérique : PC08 ArrayView et std::span/array/vector ; préserver les conditions réelles du modèle, pas de tenseur propriétaire. Voir NUMERICS et RESOURCES ; extension de dtype/device/rank au besoin prouvé. Code générique ou backend privé, pas de headers propriétaires publics. Calculs et ressources hôte réemployés à la granularité utile, y compris mécanismes complets.
- Continuité PC39–41 : projection et sélection relatives à l'usage, supports natifs et références, manifeste versionné candidat, codec distinct de la coordination, contrôles de sécurité et compatibilité avant restitution. TLHC reste limité aux contrats partagés. Aucun format .tl, ABI, signature d'API ou schéma de base n'est imposé.

## 6. Dépendances et intégrations à qualifier

| Moyen | Situation/placement | Décision de réalisation et gate |
|---|---|---|
| C++20, RAII, containers, chrono, Result, ArrayView | core/shared et zones privées | Premier choix, tests réutilisés ; ne pas supposer coût négligeable. |
| CBLAS/OpenBLAS/LAPACK ; Eigen | numeric privé | Candidats pour opérations et charges définies, comparer avec standard ; résidus, conventions, coût total, pas de seuil de taille inventé. |
| Boost.Graph, outils sparse/spectra | numeric, projections domains | Besoin de parcours/spectre qualifié, coûts de conversions ; pas de graphe global scientifique imposé. |
| Boost.Odeint, SUNDIALS | numeric ou ressource | ODE non raide définie, SUNDIALS seulement besoin raide/DAE établi ; limites de modèles. |
| HiGHS, NLopt/Ceres, AD | numeric ou ressource | Selon classe de problème, objectif/contraintes, dérivabilité et preuve ; variantes non obligatoires. |
| nanobind | bindings | ADR-004 accepté pour nouvelles surfaces ; versions et intégration wheel à qualifier, ne pas remplacer le bridge. |
| NumPy/buffer ; DLPack | bindings/resources | Buffer actuel à conserver ; DLPack et GPU différés jusqu'au besoin et tests d'ownership, stream, device. |
| PyTorch, JAX, scikit-learn, SciPy, filtres/replay/index/environnements | ressources hôte ou outils d'expérience | Réutiliser mécanismes complets adaptés, pas de dépendance scientifique centrale ou de deuxième moteur. |
| Formats natifs, HDF5/Arrow/SQLite et archive | resources/codec ou hôte | Option selon usage ; aucune DB, format .tl ou dépendance obligatoire sans qualification. |

Toute dépendance redistribuée suit DEPENDENCIES-BUILD-POLICY et LICENSE-GATE : besoin concret, propriétaire, pin/empreinte, licence/SPDX et obligations, provenance/CVE/transitives, runtime vs build/test/optionnel, poids/portabilité, retrait, offline, ABI et preuve. Ne pas lier la BLAS privée d'une wheel ; ne pas introduire un framework pour un scalaire. Aucun nouveau backend n'est imposé. Les mesures P01–P09 sont des preuves de principe, non une qualification de produit.

## 7. Travaux transversaux, raccord et adoption

- **Identités, révisions et relations vivantes (C01)** [RT01] : Standard C++20 ; structures et index internes, API C++ utile. Réception source : Constituer, compléter et consulter des associations et révisions sans duplication d'identités ; E01–E06/E25.
- **Types, représentations scientifiques et composition pure (C01)** [RT02] : C++20 ; Result/Error, descripteurs, signatures, domaines et composition ; pas de DSL imposé. Réception source : Composition ordonnée, incompatibilité, absence et domaine ; E07–E10/E13/E32/E35.
- **Calculs élémentaires, mesures et agrégats (C01)** [RT03] : C++20 ; standard ou backend qualifié privé. Réception source : Oracles numériques, singularités, poids, précision et coûts ; E08/E10/E26/E30.
- **Vues de graphe et calcul spectral (C01)** [RT04] : C++20 ; adjacency/CSR/opérateur et backend spectral qualifié si nécessaire. Réception source : Conventions, spectre, résidu, déconnecté et non-convergence ; E11/E20.
- **Dérivation, intégration et calculs historiques (C01)** [RT05] : C++20 ; fonctions fournies, solveurs et récurrences compatibles. Réception source : Oracles analytiques, erreurs, hypothèses et signes ; E09/E12/E13/E28.
- **Histoires, occurrences, observations et réemploi (C01)** [RT06] : C++20 ; références versionnées et accès natifs. Réception source : Attribution, portée et invalidation correcte, historique préservé ; E03/E12/E20/E23.
- **Examens, règles de décision et qualifications (C01)** [RT07] : C++20 ; prédicats, témoins, preuves, conditions propres. Réception source : Admission distincte de reconnaissance, faux/non établi, seuils exacts ; E06/E13/E26/E29/E30.
- **Publication scientifique cohérente des effets (C01)** [RT08] : C++20 ; préparation et vérification locale avec runtime, commit des effets internes. Réception source : Revalidation, absence d'effet partiel, conflits et preuve d'effet ; E17/E25/E33, P08 seulement fixture.
- **Recherche et optimisation définies (C01)** [RT09] : C++20 ; énumération/analytique, solveur adapté via frontière explicite. Réception source : Faisabilité, non-unicité, contraintes, absence de modèle défini ; E27/E30.
- **Ressources, capacités et invocation (C02)** [RT10] : C++20 ; registry/providers existants, ports hôte et CPython. Réception source : Disponibilité, validation, refus provider, alias et résultats ; E04/E14–E17.
- **Sollicitation et conduite d'activités (C02)** [RT11] : C++20 ; ExecutionContext et Executor existants, appels simples. Réception source : Travaux indépendants, annulation, absence de tâche admissible ; E19/E23–E25.
- **Effets externes et réconciliation (C02)** [RT12] : C++20 ; port d'inspection/compensation explicitement fourni. Réception source : Incertitude conservée, pas de retry aveugle, attribution ; E19/E34.
- **Isolation, capture et restitution (C02)** [RT13] : C++20 ; coordination, ressources natives et adaptateurs. Réception source : Scénario isolé, capture cohérente, reprise limitée, échec explicite ; E18/E21/E34.
- **Représentations, ownership et échanges (C04)** [RT14] : C++20, buffer/CPython et nanobind ; DLPack si besoin qualifié. Réception source : Lifetime, alias, layout, mutabilité, GIL, copie explicite, tests négatifs ; E08/E16/E17/E22.
- **Encodage, versions et intégrité (C04)** [RT15] : C++20 et formats natifs ; TLHC dans sa portée ; format portable à décider. Réception source : Round-trip, incompatibilité, migration explicite, lecture sans exécution, sécurité ; E35.
- **Dépendances portables et périmètre scientifique (C01)** [RT16] : C++20 ; parcours de références, ensemble visité, usages distincts. Réception source : Alias/cycles, dépendances manquantes, portée de continuation/réutilisation ; E21/E34/E35.
- **Façade Python, bindings et parité (C03)** [RT17] : C++20/nanobind pour nouvelles surfaces ; conserver bridge ; Python helpers, stubs et typing. Réception source : API publique traçable, erreurs typées, lifetime, wheel installée et parité ; tests selon surfaces publiques, pas binding obligatoire par PC.
- **Conformité et acceptances reproductibles (C05)** [RT18] : Python tooling de conformance existant, tests C++/Python ; lock et métadonnées générées. Réception source : Chaque acceptance consommée reliée à preuve exécutée ; statut structural/executable exact ; rapports et gates ciblés.
- **Instruction des révisions RV01–15 (C05)** [RT19] : Dossiers dans tllib-specs, oracles et preuves de portée ; pas de science modifiée localement. Réception source : Proposition, contradiction, tests actuels/candidats, autorité de décision et migration séparées ; voir matrice RV.
- **Mesures, optimisation et qualification des backends (C06)** [RT20] : Bancs C++20/Python ; P01–P08 réutilisés dans leur portée ; #12. Réception source : Baseline reproductible, coût de calcul/copie/stockage, oracles inchangés, licences/portabilité avec C07.
- **Build, CI, dépendances, artefacts et release (C07)** [RT21] : CMake/CTest, workflows existants, scikit-build-core ; #11. Réception source : Build offline, consommateur CMake, wheel installée, gates déclenchés, versions/SBOM/licences, plateformes attestées.
- **Parcours développeur, exemples et documentation (C08)** [RT22] : Markdown, C++20/Python ; #10. Réception source : Constituer/consulter/compléter/exécuter/continuer ; exemples testés, limites et statuts exacts ; contribution autonome.

Les responsabilités techniques (RT) sont affectées aux composants ; PROGRAM organise les 18 périmètres et les 178 lots de développement. Les choix de fondation relèvent des mainteneurs, non d'une contribution de domaine. Les conditions de livraison, les oracles, les mesures et la documentation sont définis dans CONFORMANCE, EXPERIMENTATION, BUILD et USAGE. Toute modification de la cible doit maintenir le graphe, les deux consommateurs et les garanties F concernées.

Avant intégration des extensions : harmoniser les neuf orientations architecturales avec les documents/ADR produit concernés et stabiliser les interfaces nécessaires aux tranches, sans attendre toutes les primitives pour les calculs locaux et gardes (T-C/T-D). Un travail de fondation ou de préparation isolée peut avancer selon les règles produit ; un consommateur intégré exige les ports réels testés (PROGRAM). La cible native doit prouver l'export, la constitution doit prouver le premier système minimal, PD03/04 les liaisons explicites et effets, PD14 la surface native/Python commune. Les RV et contradictions normatives restent séparées. Le présent document n'affecte pas de nouvelles issues, ne migre pas le backlog et n'établit pas de build.

## Adoption des orientations architecturales et portée des décisions

Le présent choix de conception engage le référentiel de réalisation ; il ne modifie pas encore le contrat produit ni les ADR de tllib. Les principes ci-dessous sont retenus ; les noms de symboles, représentations physiques et extensions non éprouvées restent des choix à qualifier par tranche, non des interfaces déjà implémentées.

| AI | Orientation adoptée dans implementation/ | Qualification à conduire dans tllib |
|---|---|---|
| AI01 | Moteur C++20 unique, cible native compilée principale en complément du core INTERFACE ; deux API, aucun moteur Python parallèle. | T-B : montage initial STATIC PIC, export candidat tllib::tllib, consommateur installé sans Python ; revue ABI/packaging. |
| AI02 | Treize zones et 31 arcs existants ; PC communes placées une fois ; privé par défaut. | Vérifier includes, link et ownership au code réel ; synchroniser l'arborescence directrice. |
| AI03 | System possède sa situation, RAII, identité/rôle/révision distincts, supports individuels communs ; ressources avec owner explicite. | F01/T-G : types de valeur, transfert move-only de Result, PImpl si justifié. |
| AI04 | Cinq responsabilités utilisateur, surface commune C++/Python, six opérations indicatives. | Signatures, résultats, erreurs et ownership définis avant contribution consommatrice ; parité réelle avant exposition. |
| AI05 | Registry/ports existants, un seul moteur et adaptateur de callbacks ; capacité et liaison de ressource explicites. | Raccord de propriété CPython/nanobind, registre/token commun ; aucun passage de pointeur non vérifié. |
| AI06 | Effets locaux cohérents, pas de callback sous verrou, traitement explicite des effets externes et partage mutable non présumé sûr. | Test des conflits/révisions, exceptions, annulation, réconciliation et ownership. |
| AI07 | Réemploi des moyens standard/hôte, vues explicites, extension numérique mesurée. | Qualifier chaque backend, dtype/rang/device, licence, coût et exactitude ; aucune dépendance candidate imposée. |
| AI08 | Quatre usages de continuité distincts ; capture sélective et lecture sans exécution. | F09 : codec/version/format physique et preuve de restitution par usage ; pas de sérialisation universelle. |
| AI09 | Huit composants, 22 RT et 13 F conservés, responsables/fournisseurs et consommateurs identifiés. | Qualification des cartes, revue croisée et preuves ; aucune nouvelle organisation GitHub à ce stade. |

### Construction interne et disponibilité des interfaces

L'ordre topologique des 13 zones régit la compilation et le placement, pas l'ordre de toutes les contributions. Une primitive logique commune doit être définie avant la réalisation qui en dépend, mais une opération locale indépendante ne dépend pas de la constitution. Les 101 arcs logiques PC, 31 arcs de code et 25 arcs PD gardent leurs significations distinctes. Une interface validée peut être consommée en développement avec un double de test isolé ; sa réalisation et ses preuves sont obligatoires à l'intégration réelle. Voir [PROGRAM](../delivery/PROGRAM.md).

Les fonctions internes de validation, résolution, réduction et publication ne deviennent pas publiques par défaut. Un type privé de state n'est pas une dépendance de code de Python ; System et les vues/ports exposés transportent les garanties nécessaires. Un mainteneur doit arbitrer la visibilité et l'ownership au niveau commun avant un travail consommateur, sans faire d'une analogie scientifique une classe d'héritage obligatoire.

## Sources et autorité

- [ARCHITECTURE_CIBLE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/ARCHITECTURE_CIBLE.md)
- [DEPENDANCES.json](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/DEPENDANCES.json)
- [DEPENDANCES_TECHNIQUES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/DEPENDANCES_TECHNIQUES.md)
- [RESPONSABILITES_ET_TRAVAUX.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/RESPONSABILITES_ET_TRAVAUX.md)
- [FRONTIERES_INTERFACES_ET_TESTS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/FRONTIERES_INTERFACES_ET_TESTS.md)
- [p09.txt](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/spikes/p09.txt)
- [run_p09.sh](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/spikes/run_p09.sh)
- [PROGRAMME.json](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/PROGRAMME.json)
- [PLAN_LIVRAISONS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/PLAN_LIVRAISONS.md)

Produit examiné au commit épinglé :

- [CMakeLists.txt](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/CMakeLists.txt)
- [cmake/tllibConfig.cmake.in](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/cmake/tllibConfig.cmake.in)
- [pyproject.toml](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/pyproject.toml)
- [specs.lock.json](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/specs.lock.json)
- [tests/consumer/CMakeLists.txt](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/tests/consumer/CMakeLists.txt)
- [docs/v1/ARCHITECTURE.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARCHITECTURE.md)
- [docs/v1/PRODUCT-CONTRACT.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PRODUCT-CONTRACT.md)
- [docs/v1/FOUNDATION-BEFORE-DOMAINS.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/FOUNDATION-BEFORE-DOMAINS.md)
- [docs/v1/DEPENDENCIES-BUILD-POLICY.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/DEPENDENCIES-BUILD-POLICY.md)
- [docs/adr/ADR-003-cpp-api-object-model.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/adr/ADR-003-cpp-api-object-model.md)
- [docs/adr/ADR-004-python-bindings.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/adr/ADR-004-python-bindings.md)
- [docs/adr/ADR-005-arrays-memory-interop.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/adr/ADR-005-arrays-memory-interop.md)
- [docs/adr/ADR-009-versioning-api-abi.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/adr/ADR-009-versioning-api-abi.md)
