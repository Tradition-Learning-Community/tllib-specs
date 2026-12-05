# 6.2 — Architecture cible intégrée

[Graphe](DEPENDANCES_TECHNIQUES.md) · [Parcours et validation](PARCOURS_ET_VALIDATION.md). Base : PC01–41, QR01–08, MR01–07, RV01–15, RT01–22, F01–13. Les décisions AI01–09 sont des choix de conception soumis à adoption des mainteneurs dans les ADR/documents produit ; noms et signatures indicatifs, pas API disponible. V1 reste intégrale selon le snapshot adopté.

## AI01 — Un moteur natif et deux API

Conserver `tllib::core` INTERFACE et ses usages existants. Ajouter **une cible native compilée principale**, nom candidat `tllib::tllib`, pour système vivant et opérations. C++20, STATIC comme premier montage avec PIC, compatible avec liaison dans extension Python ; réévaluer STATIC/SHARED selon distribution et ABI. Pas de DLL par domaine ou composant ; les zones internes partagent cette cible, autres targets seulement pour frontière réellement nécessaire. L'extension Python lie la même cible, nanobind pour les nouvelles surfaces, bridge CPython existant conservé. Aucun core Python parallèle.

```cmake
# Schéma cible, non CMake actuel.
add_library(tllib_native STATIC ...)
target_link_libraries(tllib_native PUBLIC tllib::core)
target_compile_features(tllib_native PUBLIC cxx_std_20)
set_target_properties(tllib_native PROPERTIES EXPORT_NAME tllib POSITION_INDEPENDENT_CODE ON CXX_EXTENSIONS OFF)
add_library(tllib::tllib ALIAS tllib_native)
# Export/install avec tllibTargets ; le binding lie tllib::tllib.
```

Consommateur externe : find_package(tllib CONFIG REQUIRED), lien tllib::tllib pour nouvelle façade et tllib::core pour fondations. Vérifier les deux après installation, sans Python pour C++. Toute dépendance liée doit être résolue dans config exportée, même PRIVATE d'une archive statique (LINK_ONLY/find_dependency selon CMake). Pas d'includes propriétaires de backend dans API publique. CMake >=3.27, offline, version/licence/ABI et plateformes réellement qualifiées. P09 éprouve ce montage en principe, non le produit.

## AI02 — Zones et placement des 41 PC

| Zone | PC principales | Emplacement | Responsabilité |
|---|---|---|---|
| core | PC05, PC06, PC07, PC08, PC11 | include/tllib/core/ — types génériques, valeurs, Result, ArrayView, signatures et chrono technique | Existant + adaptations légères ; aucune science de domaine ni Python. |
| shared | Support transversal | include/tllib/shared/contracts.hpp | Existant ; formats et références contractuels, TLHC dans sa portée. |
| generated | Support transversal | include/tllib/generated/ et generated/specs/ | Existant ; métadonnées versionnées, jamais exécution générée. |
| context | Support transversal | include/tllib/runtime/execution_context.hpp | Existant ; contexte par appel et executor explicite. |
| providers | PC27 | include/tllib/providers/ | Existant ; invocation explicite et registre gelé de configuration. |
| registry | PC24 | include/tllib/runtime/registry.hpp | Existant ; registre de fonctionnalités, preflight et dispatch uniques. |
| numeric | PC12, PC13, PC14, PC15, PC16, PC17, PC18, PC19, PC20, PC22 | src/detail/numeric/ ; headers privés | Nouveau regroupement interne, opérations pures standard/backend optionnel ; aucun état vivant. |
| state | PC01, PC02, PC03, PC04, PC21, PC28, PC30, PC38 | src/detail/state/ | Nouveau ; types vivants, vues, associations, révisions, publication interne technique. |
| resources | PC23, PC25, PC26 | src/runtime/resources/ | Extension du runtime ; accès, owner, alias, capacité/ressource explicites. |
| domains | PC09, PC10, PC29, PC32, PC34, PC36 | src/domains/ | Règles et opérations scientifiques, examens, décisions et effets proposés ; pas 36 bibliothèques. |
| codec | PC40 | src/detail/codec/ | Encodage d'une projection, manifeste et intégrité ; aucune invocation ou restauration implicite. |
| system | PC31, PC33, PC35, PC37, PC39, PC41 | include/tllib/system.hpp (candidat), src/system/ | Composition native et adaptation des features ; pas de deuxième registry/dispatch. |
| bindings | Support transversal | bindings/python/native/ et bindings/python/tllib/ | Extension nanobind et bridge CPython maintenu ; pas de science Python indépendante. |

Les PC peuvent composer des moyens dans plusieurs zones. PC01 : clés génériques en core si utiles, identités vivantes state ; PC09 : validation de représentation core/numeric et sens scientifique domains ; PC10 : descripteur TLHC dans shared, contenu référencé state, propriété examinée domains ; PC24 : capacités/registry existants et liaison resources/system ; PC34 : effet autorisé domains, commit technique state, coordination system/runtime ; PC35 : diagnostic port et réconciliation system ; PC39/41 : sélection/capture/assemblage system, projection state, codec et supports natifs. PC13–20/22 : calculs généraux privés, leur application scientifique dans domains.

Arborescence candidate :

```text
include/tllib/
  core/                 # générique, existant
  shared/               # contrats structurels, existant
  generated/            # métadonnées, existant
  runtime/              # context/registry, existant
  providers/            # port/registry, existant
  system.hpp            # nouvelle façade et types publics utiles
src/
  detail/state/         # instances, associations, révisions, observations
  detail/numeric/       # calculs et adaptations privées de backends
  detail/codec/         # projections sérialisables, intégrité
  runtime/resources/    # accès aux moyens et ownership
  domains/              # opérations scientifiques mutualisées
  system/               # composition, adaptation dispatch, continuité
bindings/python/native/ # bridge et nouveaux bindings
bindings/python/tllib/  # API, helpers non normatifs, stubs
tests/ tools/ conformance/ generated/specs/ benchmarks/ docs/
```

Pas 36 répertoires obligatoires dans domains, ni 41 classes ; organiser les opérations par invariants partagés. Pas de headers internes exportés, CAS, ORM, ndarray propriétaire ou stockage imposé. Respecter noms scientifiques et conventions C++/Python.

## AI03 — Système vivant et ownership

Une instance native (nom public proposé System) possède sa situation scientifique et références, RAII, unique_ptr/PImpl si utile, value types pour identités/révisions. Ressources natives restent chez l'hôte ou owner partagé explicitement. Aucun singleton scientifique mutable.

| Information | Source de vérité de réalisation | A distinguer |
|---|---|---|
| Catalogue/snapshot | Métadonnées générées et FeatureRegistry de configuration gelée | Instances vivantes, rôles ou acquis |
| Mission/Problème | Formulations fournies, E/P, déclarations et portées, références/révisions ; conséquences dérivées si calculables | Slogan, loss, solution connue |
| Maître, Disciple, Communauté | Instances distinctes, portées, contenus et relations disponibles | Modèles/algorithmes, composants de TLC |
| Message, Principes, Valeurs, Vertus, Capacités, Compétences, Pratique, Expérience vécue | Contenus et représentations propres, association contextualisée et histoire utile | Huit champs tous obligatoires, sept métadonnées, schème comme objet supplémentaire |
| Cohortes, générations, branches, cascades | Associations, filiation et vues composites, n-aires si nécessaires | Copies de Disciples, phase synchronisée, quatrième entité |
| Ressources/capacités techniques | Références state, accès/owner resources et port déclaré | Capacités TL et qualifications automatiques |
| Activités, observations et qualifications | Occurrences, preuves, révisions, attribution, conclusions propres | Correlation_id, score, réussite technique |
| Tradition et Artefacts/corpus | Héritage vivant, contenus reconnus, acquis et relations représentés dans leur portée | Fichier, hash, poids, checkpoint |

Collections standard/index locaux, relations par référence ; identité stable dans portée, révision historique non substituée par état courant. Types scientifiques concrets selon besoins, représentation partielle admise, pas dictionnaire universel indifférencié. Vues empruntées limitées à leur owner. Python ne reçoit pas de références natives fragiles. Pas de DB ou journal exhaustif obligatoire.

Constitution MR01 : six responsabilités non strictement séquentielles : Mission/Problème, ressources, rôles initiaux, Capacités, conditions, mise à disposition. Conserver M0/C0 de référence et configuration de candidats Apôtres AF11 (au moins un candidat pour fonctionnement, deux par défaut sauf choix explicite ; règle produit et non seuil TL). Ni admission implicite, ni anatomie complète, ni solution imposée. Fondation, réemploi d'une Tradition et continuation ne produisent pas les mêmes identités/effets. Une structure peut exister alors qu'une opération précise reste indisponible.

## AI04 — Façade développeur

Les noms sont indicatifs ; les cinq responsabilités ne sont pas cinq phases.

| Usage | C++ / Python indicatif | Contrat |
|---|---|---|
| Constituer | constitute(spec, resources, context) / tllib.constitute(...) | Formulations et moyens utiles, configuration des rôles, rapport et système possédé, limites explicites |
| Consulter | system.inspect(query) | Vues globales, ciblées, historiques ; absence/inconnu/inaccessible distincts ; aucune activité implicite |
| Compléter | system.apply(change, context) | Associations, participants, contenus/révisions et moyens sous conditions ; pas de reset global |
| Exécuter | system.execute(request, context) | Demande globale/orientée travail/ciblée ; mêmes activités, ressources et conditions ; résultats/effets attribués |
| Continuer | system.capture(use, ...), restore(...) | Inspection, continuation, reprise exacte si démontrable, réemploi d'héritage distinct ; dépendances et garanties explicites |

Une opération définie sur valeurs (ex. distance) peut être publique hors système si utile, même code scientifique. Pas d'API par PC/TLC-FC obligatoire, pas de fit/predict/loss imposés. Les symboles publics seront stabilisés par cas et acceptances, avec erreurs et parité. Ne pas demander de calculer toutes les valeurs intermédiaires au développeur lorsque la bibliothèque peut le faire.

## AI05 — Intégration au runtime réel, sans second moteur

- FeatureRegistry::Builder::add exige handler et validateurs pour runnable, interdit handler pour non-runnable ; capabilities seulement conditionally_executable. freeze exige dépendances enregistrées, acycliques. Une feature non livrée n'est pas inscrite runnable pour remplir le catalogue ; métadonnées consultables séparément.
- Invocation : feature_id, operation_id, payload string, correlation_id ; FeatureHandler::execute prend ProviderAccess/ExecutionContext et retourne Result<string>. ProviderAccess.complete exige chaque capacité déclarée invoquée pour succès conditionnel. Conserver gardes de statut, opération, version/contrats, disponibilité, concurrence, entrée/sortie. Une dépendance déclarée n'est ni scheduler ni preuve d'exécution.
- ProviderRegistry est gelé, une inscription par CapabilityId. ProviderRequest/Response utilisent payload string. Liaison explicite **ressource + capacité + configuration** dans System. Utiliser soit un provider déclaré sachant résoudre un handle explicitement fourni si le contrat le permet, soit une configuration ProviderRegistry gelée appropriée passée à dispatch. Pas de choix implicite par ordre, mutation à chaque Disciple, ni second registre de fonctionnalités. Si le contrat ne porte pas la référence de ressource, une variante d'interface doit être revue ; ne pas l'injecter clandestinement dans payload. Owner/alias distinct du slot capability.
- Une seule fonction scientifique native typée : l'adaptateur du port bytes décode/valide, appelle et encode selon contrat. Les auxiliaires purs s'appellent directement. Pour une entrée normative typée évitant copies/sérialisation, factoriser les contrôles communs dans le runtime existant, adapter les deux représentations au même chemin d'exécution. Variante typée/handles **non disponible aujourd'hui**, évolution à revoir F04/F10/F11. Pas de contournement du dispatch, std::any/JSON universel, ou provider imposé pour chaque scalaire. Une frontière normative qui exige un provider ne s'élargit qu'après révision.

La façade compose conditions, opérations, moyens, observations et effets selon le travail. Pas de pipeline obligatoire : consultation sans intervention, examen sur observation existante, calcul pur sans commit, activités indépendantes possibles. Les phases, interactions et boucles scientifiques restent des compositions conditionnées, non un second orchestrateur.

## AI06 — Effets et concurrence

Domains définit effets admissibles et règles ; state fournit lecture/commit interne invariant-safe ; system/runtime coordonne. Première réalisation synchrone : préparation hors verrou sur projection stable, validation au point d'application de toutes les révisions/conditions nécessaires, publication des effets internes indivisibles ou refus/réexamen. Garanties d'exception à démontrer. Une condition externe non stabilisable ne devient pas atomique par hypothèse. Aucun callback provider sous verrou d'état ; ne pas promettre thread safety générale, transaction distribuée ni rollback du monde externe. Partage mutable par défaut non sûr. Deux systèmes partageant même ressource mutable requièrent coordination par owner/adaptateur explicitement partagé ou accès exclusif/refus ; le guard de slot n'est pas suffisant. Pas de pool global.

Le code actuel retourne INVALID_PROVIDER_OUTPUT/INVALID_FEATURE_OUTPUT après invocation potentielle, et after_external_call signale OUTCOME_INDETERMINATE après timeout/annulation. **Un résultat malformé ne prouve pas l'absence d'effet.** Conserver diagnostic stable et incertitude liée à occurrence/ressource, via extension structurée ou composition explicitement revue ; aucun retry aveugle. Inspection et attribution suffisantes avant réconciliation ; compensation = nouvelle activité autorisée. P08/P09 sont fixtures de principe, pas preuves de l'atomicité réelle.

## AI07 — Numérique, interopérabilité et frugalité

Conserver ArrayView CPU rang 1/2 int32/float64, non owning, strides bytes, writable contigu/non aliasé, étendue prouvée ; span/array/vector pour petits cas. Buffer Python stridé : nbytes logique ne prouve pas étendue physique. Extensions dtype/rank/device, DLPack/stream seulement selon cas et qualification ; aucune copie ou transfert tacite. Représentations creuses/factorisées et vues ciblées si propriétés préservées. C++ pur sans Python.

Standard par défaut ; CBLAS/OpenBLAS-LAPACK piste native pour produits/décompositions définis, Eigen à comparer, Odeint ODE non raide, HiGHS LP/QP/MIP, AD analytique/fournie ou approximation justifiée. Aucun backend obligatoire, seuil de taille inventé ou lien à BLAS privé de wheel. Respecter D1/D2/#253 et révisions RV ; C06 mesure, C07 qualifie licence/version/ABI/packaging, C01 valide règles, C04 vues/owner. Réemploi valide seulement selon révisions, dépendances et conventions ; cache local si rentable, pas de cache de qualification. Conservation proportionnée, pas suppression de supports ou preuves pour un gain de stockage.

## AI08 — Continuité et représentation portable

Quatre usages distincts : inspection, continuation, reprise exacte d'activité, réemploi de Tradition. Sélection des racines/dépendances selon usage ; state expose projection ; system coordonne captures natives et contrôle révisions/effets en cours ; codec encode les données et références. Pas de sérialisation de pointeur/callable arbitraire/objet Python. Manifeste logique : identité/versions, contenus/acquis représentés, relations/provenance, ressources/dépendances, conditions de reprise. Premier support candidat : répertoire + manifeste + contenus natifs ou références externes, encodage/version à qualifier ; archive .tl optionnelle, validation intégrité, taille, chemins, compatibilité, migration. TLHC conserve sa portée contractuelle. Aucune exécution à la lecture. Une inspection réussie ne prouve pas la reprise ; continuation garde identités et révisions, pas qualification transférée tacitement à réemploi ; héritage intergénérationnel interne distinct. Restauration technique ≠ reset scientifique.

## AI09 — Raccordement au chantier 5

| RT | Zones | Frontières |
|---|---|---|
| RT01 | state/core/system | F01 |
| RT02 | core/shared/numeric/domains | F02/F03/F08 |
| RT03/04/05 | numeric/domains/state | F02/F03/F08/F12 |
| RT06/07 | state/domains | F01/F05/F08/F11 |
| RT08 | domains/state/system | F06/F07 |
| RT09 | domains/numeric/system | F03/F04/F08/F12 |
| RT10/11/12 | resources/providers/context/registry/system | F04/F05/F06/F07 |
| RT13 | system/resources/state/codec | F07/F09 |
| RT14 | core/resources/bindings | F02/F04/F10/F12 |
| RT15 | codec/shared | F09/F13 |
| RT16 | domains/system/state/resources | F09 |
| RT17 | bindings/system/API native | F10/F13 |
| RT18/19 | tools/conformance/tests, hors runtime | F11/F08 |
| RT20 | benchmarks/tests/numeric/resources selon optimisation | F12 |
| RT21 | CMake/CI/package | F12/F13 |
| RT22 | docs/exemples/APIs | F10/F13 |

Les 22 RT et 13 F restent des responsabilités/interfaces, pas des modules. Les 7 MR, 15 RV et E01–35 restent traçables aux études source. Préserver fondations clôturées, livrer première tranche verticale utilisable sur opérations définies (pas V1 partielle), enrichir ensuite les mécanismes et compositions ; pas d'attente de tout numeric/codec avant constitution minimale. Les parties indépendantes avancent ; structure/unresolved représentée et refus d'exécution actuel conservés, propositions de révision distinctes. Chantier 7 réconcilie chaque contrat, lots et issues ; adoption des choix AI et révisions en ADR/contrats avant mise en œuvre.

## Complément aux AI02/05/07/08 — mécanismes réemployés sans second moteur

Le [comparatif du chantier 3](../03_qualification_reemploi/SOLUTIONS_ET_METHODES.md#complément--choix-des-mécanismes-complets) affine l'architecture sans nouvelle zone : les ressources gardent leurs mécanismes complets (trainer, filtre, index, replay, solveur, environnement, évaluateur, checkpoint). resources/providers/context/registry fournissent accès et invocation explicites dans leur portée ; numeric ne duplique que les calculs locaux réellement nécessaires et autorisés, domains garde les significations et règles TL, state garde identités/révisions et observations, system compose activités et effets, codec encode les projections. Pour un mécanisme hôte produisant déjà des observations, référencer celles-ci lorsque les conditions de portée et provenance sont réunies, plutôt que le relancer. Aucun chargement implicite, sélection cachée ou fallback ; entrée/sortie/erreurs/effets du port qualifiés avant usage normatif. Maintenir C++ autonome, bindings sur moteur unique et dépendances optionnelles. L'architecture de mémoire d'un modèle n'est pas le state scientifique ; l'architecture multi-agent ou le trainer d'une Pratique ne remplace pas system. Les AI restent soumises à adoption, aucun changement du graphe des dépendances ni des responsabilités RT.
