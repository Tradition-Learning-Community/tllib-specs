# Surface publique C++ et Python, conventions et contrats d'accès

**Statut : lot 4 — orientations architecturales adoptées dans le référentiel de conception ; intégration produit à qualifier.** Base produit contrôlée : `ee41bfcb73621f297c805ae0249d5fd5dc535204` (main) ; snapshot scientifique verrouillé : `07439babd59c657354e3200ed24c55e2e3eeb72c`. Les orientations AI01–09 sont retenues dans implementation/ (voir ENGINE) ; l'harmonisation des ADR et du contrat produit est ultérieure, avant intégration des extensions concernées. Les fondations et décisions déjà acceptées restent applicables. Les noms nouveaux sont des propositions de réalisation, non des symboles disponibles ; aucune extension normative, ABI ou conformité n'est acquise par ce document.

AI01/03/04/05 ; F01–10/F13 selon surface, RT17, PD01/02/03/04/14. Une seule réalisation de référence C++20. Les fonctions publiques se justifient par une utilisation réelle et un contrat observable ; ni une méthode par PC ni un wrapper par TLC-FC obligatoires. Les API sont accessibles pour les cinq responsabilités développeur, pas cinq phases. Voir [OPERATIONS](../system/OPERATIONS.md), [ENGINE](../architecture/ENGINE.md) et [CONTRACTS](CONTRACTS.md).

## 1. Surface existante

| C++ | Python actuel | Conservation |
|---|---|---|
| core::FeatureId, DomainId, ExecutionStatus | FeatureId, DomainId, ExecutionStatus, parse_execution_status | Identifiants, valeurs et erreurs exactes ; ne pas les assimiler aux identités de situation. |
| core::Result<T>, Error | TllibError et sous-classes | Valeur typée en succès, erreur structurée en exception attendue. Mapping centralisé. |
| core::ArrayView | inspect_buffer → BufferInfo | Inspection CPU du buffer dans l'appel ; pas de view persistante ni API tenseur. |
| providers::ProviderRegistration, ProviderRequest, ProviderResponse, ProviderRegistry | objets typés et ProviderRegistry.invoke | Port bytes, validations et injection explicites ; pas d'enregistrement automatique. |
| runtime::CancellationSource, ExecutionContext | CancellationSource ; timeout_ms / cancellation sur invoke | Contexte et annulation coopérative ; absence de préemption. |
| runtime::FeatureRegistry, FeatureHandler, ProviderAccess | Pas de façade Python de dispatch scientifique général dans __init__.pyi examiné | Conserver moteur natif ; n'exposer que surfaces utiles, pas de reproduction du registry en Python. |

Au commit contrôlé, `bindings/python/tllib/__init__.pyi` et `__init__.py` n'exposent ni System, ni constitute, ni inspect/apply/execute/capture/restore d'un système. Le package 0.1.0 et wheel native ciblent CPython 3.12 (`>=3.12,<3.13`), même si le bridge CMake optionnel cherche Python3 >=3.9. Ne pas en déduire une matrice de support 3.9–3.13. Les preuves des fondations et du spike nanobind sont dans les ADR/CI, pas un résultat de parité scientifique V1.

## 2. Surface candidate de première réalisation (AI04)

Première façade proposée dans `include/tllib/system.hpp`, définitions privées dans src/system et state. POO par composition, pas de base de classes pour chaque objet scientifique. Les noms ci-dessous stabilisent le découpage de travail **candidat** pour la revue ; les champs détaillés, ownership final et signatures C++ exactes doivent être adoptés sur les cas de T-B/T-G et tests avant exposition stable. Ne pas introduire un DSL universel ou des dictionnaires d'état opaque.

| Opération C++ candidate | Python candidat | Entrée minimale selon usage | Contrat de résultat |
|---|---|---|---|
| `tllib::constitute(spec, resources, context)` | `tllib.constitute(spec, resources, context=...)` | Mission/Problème et formulation, mode de constitution, choix d'organisation, ressources/capacités/conditions fournies. | Situation possédée et rapport, ou erreur de constitution indispensable ; structure possible sans opération exécutable. |
| `system.inspect(query)` | `system.inspect(query)` | Portée globale/ciblée, sujet/référence, courant ou historique, profondeur utile. | Vue possédée ou emprunt explicitement garanti, références/provenance, disponibilité/limites ; aucun effet implicite. |
| `system.apply(change, context)` | `system.apply(change, context=...)` | Proposition d'évolution, références et révisions attendues, conditions/habilitation applicables, ressources explicites. | Résultat de complément et révisions/effets autorisés ; refus/conflit explicite, aucun reset implicite. |
| `system.execute(request, context)` | `system.execute(request, context=...)` | Demande globale, orientée travail ou ciblée ; contexte/conditions et liaison de moyens. | Occurrence(s), observations et résultats attribués, conclusions/effets dans leur portée, indisponibilités et incertitudes conservées. |
| `system.capture(use, options, context)` | `system.capture(use, options=..., context=...)` | Usage parmi les quatre, racines/portée, moyens de capture et conditions. | Point cohérent/projection portable ou limitations ; pas de promesse de reprise exacte. |
| `tllib::restore(capture, resources, use, context)` | `tllib.restore(capture, resources, use, context=...)` | Capture/manifeste vérifié, usage, dépendances explicites, conditions. | Système continué/réemploi ou vue conforme à l'usage, preuves et limites ; aucune exécution implicite à lecture. |

La restitution de lecture peut ne produire qu'une inspection : ne pas forcer un System complet pour un usage de consultation. Le réemploi d'une Tradition dans un nouveau système requiert les conditions de constitution et sélection de contenus ; la continuation conserve les identités. `restore` ne signifie pas reset scientifique. Les options de capture et moyens ne sont pas un format de sérialisation défini. Les wrappers ne fournissent pas de valeurs scientifiques par défaut (seules configurations produit proposées, telles que candidats Apôtres, explicites et ajustables). Une demande non exécutable n'est pas un résultat scientifique réussi. Ne pas imposer fit/predict/forward/reward/batch à toutes les familles.

### Objets publics minimaux et propriété

| Donnée de surface candidate | Propriété et contenu logique |
|---|---|
| System | Owner RAII de la situation native ; identité de système, non copie de tous les contenus. Déplacement explicite, copie non implicite ; PImpl candidat pour maintenir headers privés. |
| Référence vivante / révision | Value type invariant-safe, portée de système et clé/type, révision si requise. Distinct de FeatureId/DomainId et handle externe. Représenter l'absence/obsolescence par résultat/limite appropriée, pas référence pendante. |
| Spec de constitution, Query, Change, Request | Types d'entrée adaptés au besoin ; formulation, associations, moyens et conditions ; pas de dictionnaire universel, pas de champs scientifiques obligatoires inventés. |
| Ressource et liaison | Référence + capacité + configuration et owner/lease ; métadonnées accessibles ; port fourni explicitement. Pas de PyObject en API C++ cœur. |
| Rapports/vues | Valeurs ou snapshots/projections possédés par défaut ; données volumineuses référencées ou vues si lifetime/owner établi. Conditions, provenance, révisions, limites et effets attribués ; pas d'exposition libre d'un state mutable. |
| Capture / usage | Sélection relative à inspection, continuation, reprise exacte ou réemploi ; données/références et dépendances compatibles. Les usages sont des responsabilités d'API, pas de nouveaux états scientifiques. |

Le type `Result<T>` actuel interdit référence et void et expose uniquement `const T* value_if() const` / `const Error* error_if() const`. **Écart concret à traiter pour une valeur move-only :** même si on peut construire Result avec un objet déplacé, l'appelant ne peut pas en extraire un owner unique par l'API actuelle. Pour T-G, compléter Result de manière additive par un accès/transfert de valeur rvalue sûr (signature exacte revue C01/C03 ; pas de second type de résultat, pas de const_cast ni partage imposé seulement pour contourner cette limitation). Tester résultat possédé, transfert unique, erreur inchangée, absence de double destruction et bindings. Tant que cette frontière n'est pas adoptée, ne pas promettre Result<System> transférable. Ne pas figer de type Unit/Result<void> incompatible avec le code existant.

Proposer une signature C++ de travail à la revue, par exemple `core::Result<ConstitutionResult> constitute(const ConstitutionSpec&, const ResourceBindings&, const runtime::ExecutionContext&)`, où le résultat porte la situation et les limites applicables ; `System` move-only avec destructeur hors ligne si PImpl. Les noms ConstitutionResult/ConstitutionSpec/ResourceBindings sont **indicatifs**. Les rapports d'inspection et d'exécution distinguent résultat technique et conclusion scientifique ; des limites partielles ne sont permises que dans les conditions du contrat applicable. Ne jamais forcer une valeur par défaut pour satisfaire un constructeur. Le choix des signatures de méthodes et types exacts est une décision de fondation, pas une liberté laissée à chaque contributeur.

## 3. Erreurs, résultats et compatibilité

Réutiliser `core::Error` : code, message, feature_id optionnel, provenance optionnelle, context map, stable_code optionnel. Le code actuel n'autorise pas de retour par référence/void dans Result ; conserver ce contrat ou l'étendre explicitement. Erreurs attendues via Result, exceptions réservées aux défaillances exceptionnelles/programming failures. Les descripteurs utilisent StructuredError quand exigé par contrat. Une propriété non établie n'est pas une erreur de validation ; un Result réussi ne certifie pas la science. Préserver les codes normatifs exacts et l'atomicité/partiel autorisés.

| Type / cas | Traduction Python |
|---|---|
| Value object invariant-safe, référence stable | Objet typé, champs immuables si approprié, identité et égalité native. |
| Result<T> réussi | Valeur Python/native équivalente, pas de wrapper Result obligatoire. |
| Erreur attendue | TllibError avec code, category, feature_id, specs_provenance, context ; sous-classe selon mapping central existant. |
| Demande d'exécution scientifique structural_only / indisponible / provider requis | Erreur stable conforme ; aucun None, zéro ou conclusion fictive. L'inspection et la préservation autorisées restent distinctes de cette demande d'exécution. |
| Optionnel | None uniquement pour optional explicite ; unresolved préservé. |
| ArrayView, buffer ou ressource native | Accès compatible, owner/lifetime et mutabilité établis ; copie explicite ou refus, jamais conversion silencieuse. |

Les exceptions existantes sont ValidationError, FeatureUnavailableError, ProviderRequiredError, ProviderExecutionError, IncompatibleSpecsError, CancelledError et IndeterminateOutcomeError. Préserver catégorie et stable_code ; ne pas extraire un code du texte d'erreur. Un diagnostic de sortie invalide après effet possible ne suffit pas à autoriser retry (F07). Le rapport d'activité doit pouvoir conserver l'incertitude et l'erreur exacte. Ne pas y exposer secrets ou exceptions Python arbitraires.

SemVer produit et version de contrat/snapshot séparées. ADR-009 : aucune ABI C++ universelle en 0.x, dépréciations et migrations documentées. Un format portable n'est pas une version d'API ou ABI. Aucune garantie future abi3/free-threaded/sous-interpréteurs ou plateforme additionnelle sans preuves. Le lock ne change pas lors d'une extension d'API purement technique.

## 4. Python : un seul moteur, deux adaptations compatibles (AI01/05)

Conserver `tllib._native` (bridge provider/buffer CPython déjà présent). Nanobind accepté par ADR-004 pour nouvelles surfaces C++ ; ne pas mélanger les deux binders dans un module sans gate d'intégration. Premier montage à qualifier : module natif interne supplémentaire lié à `tllib::tllib`, nom privé candidat `_system_native`, façade publique `tllib` unique ; le bridge actuel reste le point d'adaptation de providers. Ne pas lier deux copies actives d'un même moteur scientifique mutable. Le C++ pur ne dépend pas de Python. Les conversions natives, la propriété et les erreurs sont centralisées, pas par domaine.

### Raccord critique entre registres/owners CPython et nouvelle façade

Le bridge observé construit un `ProviderRegistry` possédé dans une PyCapsule privée et un CancellationSource dans une autre ; `tllib.ProviderRegistry._handle` et `CancellationSource._source` servent à leurs appels actuels. L'invocation Python existante traverse le registre C++ et utilise des callbacks/validateurs possédés. Aucune API native publique de prêt vers un System n'existe à ce jour. Il faut qualifier cette jonction avant d'exposer un System utilisant des providers Python.

Proposition technique à la revue C02/C03/C04 : conserver un owner de configuration gelée et le bridge CPython comme seul adaptateur de callbacks ; fournir un accès interne contrôlé au même registre et au contexte/token, avec vérification de type/version interne et owner retenu pendant l'usage. Une option de réalisation est un petit adaptateur privé de partage d'ownership entre les modules natifs du même build ; le nom de capsule et le transfert exact restent à qualifier, pas d'ABI plugin. Ne pas simplement passer un pointeur converti depuis un entier Python, extraire une capsule étrangère non vérifiée, réinscrire tous les callbacks dans un deuxième registre ou donner au core une référence PyObject. Si partage d'un objet à travers deux modules statiques se révèle non sûr, qualifier une frontière native commune du même build, sans changer le moteur scientifique ni retirer le bridge sans non-régression. Les ressources et registres reçus doivent rester vivants pendant le travail et la destruction doit respecter l'interpréteur. Les erreurs des deux modules doivent produire les **mêmes classes publiques** TllibError (mapping central, pas une hiérarchie concurrente).

Port actuel Python :
```python
# Signature du callback existant, non nouvelle API.
ProviderCallback = Callable[[str, str, bytes, str, str], tuple[str, bytes]]
# feature_id, operation_id, payload, correlation_id, specs_fingerprint
# Retour : output_contract, payload
```
Les deux validateurs reçoivent bytes et renvoient exactement bool ; l'invocation publique utilise `ProviderRegistry.invoke(request, cancellation=..., timeout_ms=...)`. Garder les erreurs natives, l'identité du provider et contrats. L'exception de callback est traitée sans traverser l'ABI, incertitude préservée ; pas de fuite de texte d'exception. Un helper Python de préparation n'implémente ni dispatch ni équations. Le callback reste in-process, ne pas annoncer isolation de code non fiable.

### GIL, lifetime et stubs

Conserver le relâchement du GIL du bridge sur traversée native et sa reprise dans callbacks/validateurs ; ne relâcher le GIL dans les nouveaux bindings que sur chemins natifs prouvés sûrs sans objet Python. Ne jamais invoquer un callback depuis destructeur ou sous verrou d'état. Le GIL n'est pas une protection des ressources partagées entre systèmes. Test d'ownership de callback/registre et resource owner : références faibles, fin de durée, destruction, annulation avant et après appel, réentrance, effet mutateur et erreur de réponse. Un objet System Python ne doit pas survivre à un owner emprunté non retenu. Vérifier qu'un token de cancellation est celui de l'appel, non une copie indépendante.

Classes PascalCase, fonctions/méthodes/paramètres snake_case, constantes UPPER_SNAKE_CASE ; exports explicites, pas d'enregistrement lors d'import, annotations/stubs .pyi + py.typed, documentation de lifetime, support et provenance. La roue doit contenir les extensions et stubs, sans exposer les noms privés comme API. Le pyproject actuel utilise scikit-build-core et inclut CMake/cmake/include/bindings dans sdist.include ; ajouter les **sources src/** réellement nécessaires au sdist et qualifier les dépendances du binder dans la chaîne existante. Ne pas supposer que l'installation editable, la wheel ou le consommateur C++ fonctionnera après l'ajout sans test.

## 5. Première tranche de surfaces et parité

| Tranche du programme | Contribution API et condition de réception |
|---|---|
| T-B / PD01 | Cible installée et nouvelle surface native réellement utile, sans casser core. Pas de System vide annoncé. |
| T-C / PD06 | COHORT-002 et EVALUATION-016 : fonctions natives typées, gardes et résultats du package, API utile indépendamment du System ; mêmes oracles et erreurs en Python si exposées. |
| T-D / PD07 | FAIRNESS-017 et ROBUSTNESS-034, comparaison stricte du seuil exact, même résultat/erreur des deux surfaces ; pas de qualification générale. |
| T-E / PD03/07 | MASTER-003 : provider explicite et validations exactes, références/ordre et opacité, pas d'oracle ajouté ; accès via le port conservé. |
| T-G / PD02/03 | Constitution, consultation, complément et rapport minimal, identité stable, moyens explicites, résultats non qualifiés automatiquement. Tester owner/transfert Result, liaison de la ressource et de la configuration ; puis bindings sans science Python. |
| PD04/08–12 | Extension progressive de la façade aux comportements effectivement livrés, effets et capture ; aucune exposition factice de tous les PC. |

Le manifeste `tests/parity/manifest.json` actuel trace identités/statuts et symboles C++/Python. Étendre le même mécanisme pour les surfaces scientifiques réellement publiques : commit/snapshot, correspondance de symbole, package/acceptance, entrée, sortie/oracle, erreur, condition et propriétaire ; comparer représentations selon contrat, pas bit-à-bit sans exigence. Tester également absence de provider et statut structurel, non-conversion, owner, conflits et incertitude. Consommer le package natif installé et la wheel installée (pas seulement import depuis source), exécuter un exemple commun et les cas négatifs. Parité n'exige pas un test Python de chaque PC interne, ni deux implémentations d'une opération. Chaque nouvelle exposition doit être traçable ou déclarée helper non normatif.

## 6. Décisions d'intégration à adopter avant l'exposition

AI01 target/export ; AI03 type System, identité/révision/owner et extension Result pour transfert ; AI04 signatures nécessaires par tranche et rapport partiel conforme ; AI05 partage de configuration/bridge et éventuelle variante de port typé à contrôles communs ; AI06 stratégie de commit, réconciliation et erreurs ; AI07 qualification des vues persistantes ou extensions ; AI08 représentation portable et restitution. Ces choix relèvent des mainteneurs/ADR et ne redéfinissent aucun contrat scientifique. Les parties déjà fixées (C++20, Result/Error, nanobind + bridge, registres, ArrayView, conventions et parité) sont réutilisées. Les gates G6-1/2/3/4/5 et les acceptances de chaque surface, non ce document, autorisent la livraison. Aucun symbole candidat n'est ajouté au code produit dans le lot 4.

## Contribution Python et C++ avant intégration

Pour une tranche publique, C01/C02/C03 valident ensemble le contrat de surface : signature C++, surface Python correspondante, types, résultat, mapping des erreurs, durée de vie, mutabilité, copies/transferts et effets. Les stubs .pyi et les tests de façade peuvent être préparés contre cette définition ; les tests peuvent utiliser un double limité de la frontière native, placé exclusivement sous tests ou prototypes. Les doubles ne doivent contenir ni équations TL ni état scientifique de production, ne sont pas empaquetés dans la wheel et ne remplacent jamais le moteur si celui-ci manque. Une importation sans moteur ne doit pas donner une fausse disponibilité scientifique.

C01 réalise et teste le moteur et le consommateur C++ sans attendre Python ; C03 prépare les conversions, stubs, erreurs et scénarios sur le contrat commun. Les bindings natifs exigent les déclarations compatibles ; l'intégration exige la cible compilée et la jonction d'ownership réelles. Le cas move-only de Result et le partage du ProviderRegistry/token CPython sont des travaux communs C01/C02/C03 à définir et qualifier avant System exposé, et non à résoudre dans chaque domaine. Une interface de test peut être gelée avant cette preuve sans autoriser la fusion d'une fonctionnalité intégrée.

**Surface de démarrage :** conserver les opérations publiques existantes et n'exposer que les réalisations utiles de T-A/C/D/E et T-G. Les calculs locaux peuvent être testés indépendamment ; l'exposition Python de leur comportement exige la correspondance native exacte, pas une réécriture. Pour T-G, le propriétaire natif unique et les vues/rapports constituent la source de vérité ; ne pas créer une classe Master/Disciple/Tradition Python autonome qui simule un System. Les noms proposés dans la section 2 restent à geler par tranche ; pas de signature publique fictivement disponible. Le contrôle des activités (bornes, arrêt, suspension si supportée, reprise) relève du contexte d'exécution et de la continuité ; les six appels candidats ne constituent pas une liste fermée d'API ni une promesse de suspension d'un appel bloquant. C03 peut contribuer au tooling et aux tests même si aucune nouvelle surface native n'est encore prête.

## Sources et autorité

- [ARCHITECTURE_CIBLE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/ARCHITECTURE_CIBLE.md)
- [FRONTIERES_INTERFACES_ET_TESTS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/FRONTIERES_INTERFACES_ET_TESTS.md)
- [RESPONSABILITES_ET_TRAVAUX.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/RESPONSABILITES_ET_TRAVAUX.md)
- [01_CONSTITUTION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/parcours_systeme_tl/01_CONSTITUTION.md)
- [02_CONSULTATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/parcours_systeme_tl/02_CONSULTATION.md)
- [03_COMPLEMENT_EXECUTION_CONTINUITE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md)
- [PLAN_LIVRAISONS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/07_programme_developpement/PLAN_LIVRAISONS.md)

Produit examiné au commit épinglé :

- [include/tllib/core/result.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/core/result.hpp)
- [include/tllib/runtime/registry.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/registry.hpp)
- [include/tllib/providers/provider.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/providers/provider.hpp)
- [include/tllib/runtime/execution_context.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/execution_context.hpp)
- [bindings/python/native/provider_bridge.cpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/bindings/python/native/provider_bridge.cpp)
- [bindings/python/tllib/__init__.py](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/bindings/python/tllib/__init__.py)
- [bindings/python/tllib/__init__.pyi](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/bindings/python/tllib/__init__.pyi)
- [tests/parity/manifest.json](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/tests/parity/manifest.json)
- [pyproject.toml](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/pyproject.toml)
- [docs/adr/ADR-003-cpp-api-object-model.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/adr/ADR-003-cpp-api-object-model.md)
- [docs/adr/ADR-004-python-bindings.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/adr/ADR-004-python-bindings.md)
- [docs/adr/ADR-009-versioning-api-abi.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/adr/ADR-009-versioning-api-abi.md)
- [docs/v1/PYTHON-PUBLIC-API-CONTRACT.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PYTHON-PUBLIC-API-CONTRACT.md)
- [docs/v1/PYTHON-PROVIDER-BRIDGE.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PYTHON-PROVIDER-BRIDGE.md)
- [docs/v1/CONCURRENCY-PYTHON-API.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/CONCURRENCY-PYTHON-API.md)
