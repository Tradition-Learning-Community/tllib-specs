# Frontières d'intégration et contrats techniques communs

**Statut : lot 4 — orientations architecturales adoptées dans le référentiel de conception ; intégration produit à qualifier.** Base produit contrôlée : `ee41bfcb73621f297c805ae0249d5fd5dc535204` (main) ; snapshot scientifique verrouillé : `07439babd59c657354e3200ed24c55e2e3eeb72c`. Les orientations AI01–09 sont retenues dans implementation/ (voir ENGINE) ; l'harmonisation des ADR et du contrat produit est ultérieure, avant intégration des extensions concernées. Les fondations et décisions déjà acceptées restent applicables. Les noms nouveaux sont des propositions de réalisation, non des symboles disponibles ; aucune extension normative, ABI ou conformité n'est acquise par ce document.

AI02/05/06/07/08/09, F01–13, RT01–22. Une frontière décrit données, garanties et effets entre responsabilités. Ce n'est ni une nouvelle obligation TLC-FC ni un module à créer. Les comportements de [MODEL](../foundations/MODEL.md), [RESOURCES](../foundations/RESOURCES.md), [ACTIVITIES](../mechanisms/ACTIVITIES.md), [EXAMINATION](../mechanisms/EXAMINATION.md), [TRADITION](../system/TRADITION.md) restent les définitions fonctionnelles. Le graphe d'[ENGINE](../architecture/ENGINE.md) fixe les directions de dépendance.

## 1. Treize frontières : travail, données, garanties et réception

Les propriétaires, consommateurs et épreuves sont repris du chantier 5. La colonne de réalisation précise le passage technique commun ; les signatures d'une opération normative restent celles de son package exact. Les chemins sont des zones, non des interfaces binaires de plugins.

### F01 — Instances, associations et révisions

**Principal :** C01 (RT01). **Consommateurs/contributions :** C02, C04, C03. **Zones :** state / system.

- Contrat source : Références stables, portée, lecture/révision, modifications admissibles ; révisions natives raccordées sans confusion avec IDs contractuels.
- Passage de données et garanties : Clé et portée, référence de révision, association et projection ; proposition d'ajout/retrait, version lue. Retour d'identité ou vue stable, limite de résolution ou conflit. Préserver cardinalité et autres usages. Les clés contractuelles ne sont pas des clés vivantes.
- Réalisation fonctionnelle : MODEL, CONSTITUTION.
- Réception : E01–E05 ; C01 teste invariants, C02 conflits et C04 alias.

### F02 — Valeurs, domaines et vues

**Principal :** C04 (RT14) pour représentation ; C01 (RT02) pour sens/domaine. **Consommateurs/contributions :** C01/C02/C03. **Zones :** core / domains / numeric / resources.

- Contrat source : Type/shape/layout/device si applicable, owner, mutabilité, durée de vie, conversion explicite ; C01 définit espace et conditions de calcul.
- Passage de données et garanties : Valeur/vue, type, shape, strides en octets, étendue, origine, accès, owner/lease, espace/base/unité si définis. Retour de vue validée ou incompatibilité explicite. Une vue compatible techniquement peut rester incomparable scientifiquement.
- Réalisation fonctionnelle : REPRESENTATIONS, RESOURCES.
- Réception : E08/E14/E16 ; C04 rejets, C01 compatibilité scientifique.

### F03 — Calcul local

**Principal :** C01 (RT02–05/09). **Consommateurs/contributions :** C02, C03, C05, C06. **Zones :** domains / numeric.

- Contrat source : Entrées compatibles, opération/signature, résultat/erreur, domaine, précision/approximation ; aucune invocation externe obligatoire pour calcul pur.
- Passage de données et garanties : Fonction pure sur entrées et paramètres définis → valeur ou Result/Error ; conditions, ordre, singularités, précision et approximation selon contrat. Pour une capacité externe, F04 au lieu d'un appel caché dans numeric.
- Réalisation fonctionnelle : NUMERICS, SEARCH, EXAMINATION.
- Réception : E09–E13/E27/E28 ; C01 tests natifs, C05 oracles, C06 mesures.

### F04 — Ressources et ports de capacités

**Principal :** C02 (RT10), C04 pour garanties des accès. **Consommateurs/contributions :** C01, C03. **Zones :** system / resources / registry / providers.

- Contrat source : Identité du moyen, capacité réellement offerte, signature, version, disponibilité, contexte et réponse validée ; séparer lecture/écriture et provenance.
- Passage de données et garanties : Liaison ressource + capacité + configuration, requête/contrats/version, contexte et owner. Retour de réponse validée ou diagnostic, avec effet à constater selon F07. Sélection explicite, pas de mutation du catalogue, pas de fallback.
- Réalisation fonctionnelle : RESOURCES, ACTIVITIES.
- Réception : E04/E15–E17/E19 ; absence de provider, sortie invalide, alias, lifetime.

### F05 — Conduite et contexte scientifique

**Principal :** C02 (RT11), C01 (RT06–07) pour occurrence/conditions. **Consommateurs/contributions :** C01/C02/C03. **Zones :** system / state / domains / context.

- Contrat source : Demande contextualisée, conditions, moyens mobilisés et résultats attribués ; orchestration distincte de la qualification, pas d'état scientifique créé par dispatch.
- Passage de données et garanties : Demande globale/orientée/ciblée et contexte ; résoudre occurrences, conditions et moyens ; résultat et observations attribués, limites. Pas de planificateur scientifique universel. Les travaux indépendants restent possibles.
- Réalisation fonctionnelle : ACTIVITIES, OPERATIONS.
- Réception : E05/E23/E24 ; conditions, tâches coexistantes, limites techniques.

### F06 — Modification locale

**Principal :** C01 (RT08), C02 pour coordination. **Consommateurs/contributions :** C04, C05. **Zones :** domains / state / system.

- Contrat source : Proposition et révisions lues, décision/conditions applicables ; revalidation puis publication indivisible interne ou refus/réexamen ; ownership et garanties d'exception explicites.
- Passage de données et garanties : Proposition d'effets internes, révisions pertinentes et conditions/autorité ; revalidation et commit indivisible ou refus/réexamen. Préparer allocations et résultats hors section critique si possible. Pas de callback sous verrou.
- Réalisation fonctionnelle : ACTIVITIES, EXAMINATION.
- Réception : E17/E25/E33 ; conflit, effet partiel interdit, annulation et non-promotion.

### F07 — Effet externe et reprise

**Principal :** C02 (RT12). **Consommateurs/contributions :** C01, C04, C03, C05. **Zones :** providers / system / resources / state.

- Contrat source : Résultat technique, issue indéterminée, observation d'effet et réconciliation ; décision scientifique C01, pas de retry aveugle.
- Passage de données et garanties : Diagnostic stable, occurrence/ressource et portée de l'effet possible ; conserver observations antérieures et incertitude. Inspection explicite, preuve d'effet/absence ou incertitude persistante ; compensation séparée. Aucun retry implicite.
- Réalisation fonctionnelle : ACTIVITIES, TRADITION.
- Réception : E19/E34 ; faux provider mutateur, inspection attribuable, compensation distincte.

### F08 — Observation et preuve

**Principal :** C01 (RT06–07), C05 pour référence d'oracle. **Consommateurs/contributions :** C02, C03, C06. **Zones :** state / domains.

- Contrat source : Observation avec révision/protocole, portée, conclusion ou impossibilité ; C05 fournit cas/acceptance, C06 ne substitue pas mesure à preuve.
- Passage de données et garanties : Observation, source/protocole/révision/sujet/population, propriété et preuve → conclusion de portée définie, absence d'établissement ou erreur. Cache de calcul valide ≠ cache de qualification. Un oracle n'est pas un score de référence arbitraire.
- Réalisation fonctionnelle : EXAMINATION, HISTORY.
- Réception : E03/E13/E20/E26/E29/E30 ; provenance, preuve et réexamen.

### F09 — Isolation, dépendances, capture

**Principal :** C02 (RT13), C01 (RT16), C04 (RT15). **Consommateurs/contributions :** C03, C05, C06. **Zones :** system / resources / state / codec.

- Contrat source : C01 sélectionne usages et dépendances, C02 coordonne capture/restitution, C04 encode états et références avec version, intégrité et limites ; aucune exécution en inspection.
- Passage de données et garanties : Usage et racines, projection, révisions, owner et états natifs → paquet/manifeste ou limites ; decode/validation avant résolution ; capture cohérente et restitution relative à usage. Pas d'activation implicite, pas de reprise exacte sans dépendances.
- Réalisation fonctionnelle : TRADITION.
- Réception : E18/E21/E34/E35 ; absence, conflit, interruption, incompatibilité, sécurité.

### F10 — API C++ et Python

**Principal :** C01 pour surface native, C03 (RT17) pour exposition Python. **Consommateurs/contributions :** C02, C04, C08. **Zones :** system / bindings.

- Contrat source : Symboles C++ et obligations observables, stubs, erreurs, ownership ; helper non normatif identifié ; pas de seconde science ni de dispatcher Python.
- Passage de données et garanties : Types natifs invariants, valeurs, Result/Error et owner → surface C++/Python traçable, mêmes obligations/diagnostics, types/stubs et copies explicites. Un helper n'implémente pas la science.
- Réalisation fonctionnelle : API.
- Réception : Consommateur CMake, wheel installée, même acceptance et erreur, parité dans les tolérances autorisées.

### F11 — Conformité / révision normative

**Principal :** C05 (RT18–19) pour dossiers et preuve ; autorité tllib-specs pour adoption. **Consommateurs/contributions :** C01–04, C06–08. **Zones :** tools / conformance / tests.

- Contrat source : SHA verrouillé, IDs, acceptances, statut et preuves de tests ; révision explicite avant nouvelle conformité, diff de snapshot et migration.
- Passage de données et garanties : SHA/empreinte/ID, statut et référence contractuelle, acceptance et preuve réellement exécutée → qualification traçable ; révision et migration explicites, pas d'acceptance de variante candidate à la place du snapshot.
- Réalisation fonctionnelle : REPRESENTATIONS, CONFORMANCE (lot 5).
- Réception : Tests specs, provenance, JUnit réussi, refus non prouvé ; variantes actuelles/candidates séparées.

### F12 — Performance et dépendances

**Principal :** C06 (RT20) mesure, C07 (RT21) intègre, C01 possède le calcul, C04 la représentation. **Consommateurs/contributions :** C01–04, C05. **Zones :** numeric / resources / tests / build.

- Contrat source : Charges et baseline, précision et mémoire, coûts/transferts, proposition de backend avec licence/version/ABI et preuves ; décision de politique revue.
- Passage de données et garanties : Charge, convention et oracle, baseline, temps, mémoire, transferts et proposition de backend → mesure et qualification licence/version/ABI ; une optimisation ne change ni ordre ni domaine sans garantie.
- Réalisation fonctionnelle : NUMERICS, SEARCH, EXPERIMENTATION (lot 5).
- Réception : P01–P08 comme fixtures, workloads réels, non-régression, build offline et plateformes qualifiées.

### F13 — Distribution et usage

**Principal :** C07 (RT21) artefacts, C08 (RT22) documentation. **Consommateurs/contributions :** Tous selon surface. **Zones :** CMake / packaging / docs / tests.

- Contrat source : Même commit et snapshot, package C++/wheel, limitations, exemples et guide de contribution ; résultat de test réellement exécuté.
- Passage de données et garanties : Même commit et snapshot, dépendances, artefacts natifs/wheel, smoke installés et exemples réels → livraison attestée, limites publiées ; pas de release à partir d'une seule fixture.
- Réalisation fonctionnelle : BUILD et USAGE (lot 5).
- Réception : Artefacts installés, smoke, liens/exemples, rapport, revue et gate de release.

Les frontières F précisent les responsabilités et garanties communes. Une signature ou représentation physique non encore adoptée n'est pas un contrat logiciel disponible : la fixer avec son fournisseur et ses consommateurs dans tllib avant intégration. Les frontières F sont les repères exacts de contribution ; les listes F mentionnées dans les spécifications des lots 2–3 orientent le travail sans élargir leur définition. Lorsque plusieurs frontières s'appliquent, l'issue précise chacune des garanties effectivement modifiées.

## 2. Port existant : API réelle et contrôles à conserver

Source de vérité technique : les headers actuels `runtime/registry.hpp`, `providers/provider.hpp`, `runtime/execution_context.hpp`. Le port existe sur C++ et le bridge Python ; aucun port de système vivant n'est encore implémenté.

| Type existant | Champs / contrat |
|---|---|
| CapabilityRequirement | id, version, input_contract, output_contract |
| ProviderDescriptor | capability, interface_version, provider_id, input_contract, output_contract, provenance, concurrent_safe (false par défaut) |
| ProviderRegistration | descriptor, shared_ptr<const Provider>, input_validator, output_validator |
| ProviderRequest | feature_id, capability, operation_id, input_contract, payload string, specs_fingerprint, correlation_id |
| ProviderResponse | output_contract, payload string |
| Invocation | feature_id, operation_id, payload string, correlation_id |
| FeatureImplementation | id, domain, package_version, specs_fingerprint, execution_status, provenance, operation_id, capabilities, dependencies, handler, validateurs, concurrent_safe, package_status, scientific_status |
| ExecutionContext | cancellation stop_token, deadline steady_clock optionnelle, executor partagé explicitement, options, correlation_id |
| Provider::invoke | Result<ProviderResponse> avec ProviderRequest et ExecutionContext const |
| FeatureHandler::execute | Result<string> avec Invocation, ProviderAccess et ExecutionContext |

La configuration des deux registres est construite puis gelée. Cette immutabilité du catalogue et de sa configuration ne fige ni les ressources ni les associations du système vivant. ProviderRegistry impose une inscription par CapabilityId, descriptor complet, implémentation possédée et deux validateurs. FeatureRegistry impose empreinte identique, provenance, opération, statuts fermés, identités uniques et cohérence des dépendances ; runnable exige handler et validateurs ; non-runnable interdit handler ; capabilities seulement pour conditionally_executable. freeze contrôle présence des dépendances et cycles. Il ne planifie ni n'exécute ces dépendances. Une obligation non implémentée n'est pas inscrite runnable pour compléter le catalogue ; inspection par métadonnées séparée.

### Chaîne existante de dispatch (à conserver, vérifiée dans le code)

1. Vérifier ExecutionContext avant mobilisation ; résoudre FeatureId inscrit, statut et operation_id ; contrôler chaque capacité requise (présence, version et contrats entrée/sortie).
2. Guard du slot si non concurrent-safe ; validation d'entrée ; nouveau contrôle du contexte.
3. Exécuter le handler déclaré avec ProviderAccess limité aux capacités déclarées. ProviderRegistry résout le slot, contrôle interface/contrat, contexte, concurrence, input_validator ; appelle Provider ; contrôle contexte après appel, résultat et output_validator.
4. Contrôler le contexte après handler ; propager erreur ou exiger `ProviderAccess.complete()` pour conditionnelle (chaque capacité déclarée invoquée avec succès) ; valider la sortie ; retourner résultat conforme. Le simple enregistrement d'une capability n'est pas sa mobilisation. La validation de statut et la liste exacte de capacités d'un contrat ne peuvent pas être élargies par la façade.
5. Une exception interceptée peut donner OUTCOME_INDETERMINATE. Les diagnostics exacts sont propagés selon le port ; pas de traduction arbitraire en vérité/fausseté scientifique.

Codes existants (non exhaustifs) : FEATURE_NOT_REGISTERED, STRUCTURAL_ONLY, FEATURE_UNSUPPORTED, UNSUPPORTED_OPERATION, INCOMPATIBLE_SPECS, PROVIDER_REQUIRED, PROVIDER_INCOMPATIBLE, UNDECLARED_CAPABILITY, PROVIDER_NOT_INVOKED, FEATURE_BUSY, PROVIDER_BUSY, INVALID_FEATURE_INPUT, INVALID_FEATURE_OUTPUT, INVALID_PROVIDER_INPUT, INVALID_PROVIDER_OUTPUT, CANCELLED, TIMEOUT, OUTCOME_INDETERMINATE. Respecter la distinction entre erreur de configuration, rejet avant appel et erreur après effet possible. Les codes scientifiques exacts des packages ne sont pas remplacés par cette liste.

### Adapter les opérations natives sans réimplémentation

Pour une opération normative, une seule fonction native avec entrée/sortie typées et règles scientifiques ; l'adaptateur existant bytes décode et valide la représentation prescrite, appelle le comportement, encode le résultat. Les auxiliaires de calcul pur sont directs. Si un appel typé est nécessaire pour éviter sérialisation/copie, factoriser preflight/guards/validation/capacités/erreurs dans le runtime existant avant de fournir une nouvelle surface ; mêmes contrôles et comportement, pas de second registry/dispatcher. Le port typé n'existe pas aujourd'hui. Ne pas transformer un payload string en JSON universel, ne pas injecter de nouveaux champs hors signature. std::string peut porter des octets NUL, Python bytes également ; ne pas tronquer au premier NUL. Un résultat de calcul intermédiaire non soumis à un package peut être exposé comme utilitaire identifié, non comme exécution d'une obligation sans ses gardes.

## 3. Ressources vivantes : liaison explicite à un port gelé (F04)

Une ressource peut offrir plusieurs capabilities ; deux ressources peuvent offrir la même. L'inventaire vivant de System n'est pas ProviderRegistry. Décrire la liaison par références de ressource, capability et configuration, interface et version, owner/lease, accès lecture/écriture et contexte utiles. Le propriétaire natif ou hôte garantit le lifetime ; l'identité du moyen et sa révision observable restent distinctes du slot provider. Les références que le contrat autorise sont transmises dans sa représentation exacte.

Deux chemins admissibles à qualifier, selon le contrat :
- même configuration gelée et provider explicitement capable de résoudre une référence de ressource que le package autorise ;
- sélectionner explicitement la configuration ProviderRegistry gelée appropriée à la ressource/activité puis la passer au dispatch existant. Ce n'est pas un deuxième type de registry et aucune configuration n'est mutée à chaque Disciple.

Si le contrat ne permet ni résolution ni configuration compatible, déclarer la limite et instruire la variante F04/F10/F11. Ne pas sélectionner le premier provider disponible, substituer une ressource, ajouter une référence cachée au payload, ni supposer qu'une capability ID désigne une instance mutable unique. Deux slots/provenances/répertoires Python différents peuvent partager le même modèle ; une garde par slot ne protège pas cet alias. Raccorder coordination par owner/adaptateur explicitement partagé, accès exclusif ou refus ; pas de copie arbitraire pour contourner le conflit.

Montage discriminant PD03/T-E : deux moyens A/B offrant la même interface et appelés alternativement par choix explicite ; A seul absent ou incompatible → refus sans toucher B ; garde de capacité et référence préservées ; réponse malformée et mutation potentielle traitées via F07 ; un contrôle de disponibilité n'invoque pas le moyen. MASTER-003 conserve exactement ordre des références et opacité selon package ; provider de fixture ≠ oracle de maîtrise.

## 4. Données et lifetime (F02, F04, F10)

`ArrayView::create` emprunte une span<const byte> de l'allocation complète, origine, dtype, shape et strides ; create_mutable reçoit span<byte>. CPU rang 1/2, int32 et float64 natifs ; vérifier produit des dimensions, décalages positif/négatif, alignement, étendue, indices, shape et strides. Les formes vides restent admises par cette structure dans ses conditions, ne pas en déduire l'admissibilité scientifique. Les vues stridées read-only avec étendue attestée sont possibles en C++ ; mutable contigu row/column, pas d'alias mutable stridé. Codes existants notamment UNSUPPORTED_DTYPE, INVALID_SHAPE, SHAPE_OVERFLOW, BUFFER_OUT_OF_RANGE, BUFFER_ALIGNMENT, BUFFER_ALIASING et READ_ONLY_BUFFER. Aucune allocation/retention d'owner dans ArrayView.

Ne jamais convertir implicitement dtype, ordre, unité, base, device ou forme ; une conversion explicitement choisie décrit coût et garanties. L'étendue physique d'une vue Python n'est pas son nbytes logique. Le bridge actuel tient le Py_buffer pendant l'appel et refuse non-contigu si étendue non attestée ; il expose BufferInfo, pas une vue persistante. Un retour ou une rétention pour usage ultérieur doit disposer d'un propriétaire/lease réellement garanti ; sinon valeur possédée ou refus/copie explicite. S'assurer qu'un owner ne meurt pas pendant callback/executor. Aucune dépendance Python dans core/state/numeric. Pour dtype/rang/device étendu ou DLPack, spécifier d'abord cas réel, protocoles owner/stream, synchronisation, limites et test ; extension conditionnelle, pas de transfert GPU→CPU caché.

## 5. Cohérence et effets : frontière de publication (F05–F08)

Le moteur n'offre pas de thread safety générale. Première réalisation : opérations synchrones ; un appelant peut fournir Executor, le runtime ne crée pas de threads implicitement. Les value objects réellement immuables peuvent être lus concurremment ; mutables non partagés par défaut. Les points synchronisés et réentrance autorisée doivent être documentés et testés par opération. Le token stop et la deadline steady_clock sont techniques, distincts du temps TL.

Protocole de réalisation proposé (pas machine à états scientifique) :
- Lire projection stable, références et révisions pertinentes ; préparer les changements et vérifier conditions définies hors verrou quand possible.
- Résoudre et mobiliser capacités externes explicitement, sans verrou d'état ; conserver occurrence, réponse/erreur et effets observables. Une condition non stabilisable est une limite, pas un commit atomique présumé.
- Revenir sur situation, réexaminer si révisions pertinentes ont changé, valider conditions/autorité et invariants ; publier les effets internes indivisibles seulement si admissibles. Préparer ce qui peut lever avant commit ; garantir l'absence de résultat partiel si le contrat l'exige. Les résultats indépendants ne sont pas détruits par le refus d'un effet.
- En cas d'issue indéterminée, conserver diagnostic stable et information d'incertitude attachée à la ressource/occurrence ; retrouver effet par une inspection fournie et attribuable. Compensation = nouvelle activité autorisée ; jamais simulation d'un rollback du monde extérieur.

| Moment/diagnostic | Effet sur le traitement |
|---|---|
| CANCELLED/TIMEOUT avant appel | Aucun effet de cet appel si absence d'invocation établie ; propager distinction. |
| INVALID_PROVIDER_INPUT / INVALID_FEATURE_INPUT avant handler ou provider | Pas d'exécution de l'opération refusée ; ne pas annuler les effets d'autres appels déjà survenus. |
| Réponse valide | Observer selon garanties ; une réponse ne prouve pas un effet ou une qualification. |
| OUTCOME_INDETERMINATE après appel / exception | Garder état à réconcilier ; pas de relance. |
| INVALID_PROVIDER_OUTPUT / INVALID_FEATURE_OUTPUT, erreur d'exécution après mobilisation | Code existant conservé ; l'effet externe reste potentiellement survenu. Composer un constat d'incertitude sans changer le code contractuel ; extension structurée de contexte/rapport d'activité à revoir. |
| Conflit de révision après invocation | Refus ou réexamen de l'effet interne ; aucune annulation automatique du moyen hôte. |

`after_external_call` est exécuté au retour et ne préempte pas le callback bloquant. Un correlation_id est une attribution, non une garantie d'idempotence. Les guards atomiques des registres ne constituent pas un verrou de tout le système. Si une opération ne peut offrir de point sûr dans sa section critique, documenter et appliquer la restriction de cancellation prévue par la politique produit. Les cas E17/E19/E25/E34 doivent réellement provoquer conflit, effet avant erreur, inspection, reprise et exception ; P08/P09 ne prouvent pas le comportement du futur commit interne.

## 6. Frontière portable et sécurité (F09/F13)

TRADITION définit PC39–41 et les quatre usages. Sélection et capture par system, résolution/états natifs via resources, projection versionnée state, codec passif. Le manifeste logique doit distinguer identités/versions, contenus/acquis représentés, relations/provenance, ressources/dépendances et conditions de reprise. Ne pas figer d'extension, schéma de manifeste ou format de modèle universels ; premier répertoire avec manifeste versionné et contenus natifs/références, à qualifier. Entrée non fiable : limites de taille/nombre, chemins, liens, intégrité, version, schéma, compatibilité et refus, aucune exécution ou désérialisation d'objets arbitraires au decode. Séparer disponibilité technique, acceptation normative et autorité scientifique. Le provider exécute in-process du code hôte de confiance ; il n'est pas un sandbox. Les droits d'accès et les secrets ne sont pas transférés dans les erreurs, manifestes ou logs. Tester captures interrompues, état mutable, manque, alias/cycles, réconciliation, versions et paths.

## 7. Qualification et limites

F11 garde le lock et la preuve de tests réels ; aucune modification de tllib-specs normative ni de lock dans ce lot. Les variantes de calcul et corrections RV demandent décision scientifique séparée. F12 qualifie backend au besoin, F13 relie C++ installé et wheel au même commit/snapshot. Les conditions de réception sont des travaux à effectuer ; un document de frontière ne marque aucun lot prêt si port/test manque. Les conditions précises de migration et livraison seront réconciliées au lot 5.

## Gel local des frontières et réalisation parallèle

Les treize F constituent les frontières uniques entre travaux. Leur définition doit précéder la consommation ; une définition gelée est un contrat logiciel vérifiable, pas la preuve d'un port déjà réalisé. Le fournisseur prépare la déclaration/type, exemples de valeurs et d'erreurs, invariants, ownership, portée, effets et tests génériques ; le consommateur utilise la même déclaration et non un modèle concurrent. C05 vérifie les obligations applicables et les mainteneurs valident la frontière. Les contrats normatifs exacts sont fournis par la carte préparée dans implementation/.

| Frontière / tranche | Définition minimale à rendre commune avant travail consommateur | Réception réelle |
|---|---|---|
| F01 / T-G | Identité typée par catégorie et portée, référence, révision, porteur individuel/collectif et association contextualisée ; projections possédées ou prêt garanti, lecture sans effet ; proposition contextualisée, conflit/non-disponibilité selon contrats. | Un seul stockage logique de situation, pas de copies de participants ; E01–06 et V01. |
| F02–03 / T-C/T-D | Vues de données, domaines, formes et valeurs compatibles ; opérations locales typées, résultat ou erreur structurée ; pureté lorsque le contrat la requiert. | Oracles exacts et cas limites, sans System/provider obligatoire pour les calculs purs. |
| F04 / T-E/T-G | Référence de ressource, capacité et configuration explicites, owner/lease, contrôle d'entrée/sortie et contexte/token ; réutilisation du port existant. | Même registre et cancellation en intégration native/Python ; fixture non scientifique, absence de fallback. |
| F05–08 / PD04 | Occurrence, révisions lues, observations, propositions et garanties de publication ; conditions/effets distincts et incertitude externe. | Conflits, rejet sans modification partielle, no retry ; les décisions scientifiques ne sont pas simulées. |
| F09–10 / PD11/14 | Capture relative à l'usage, références et compatibilité, accès natif et mapping de types/erreurs, ownership et durée de vie. | Reprise réelle selon usage, parité du même moteur, pas d'ABI plugin implicite. |
| F11–13 / PD15–18 | Référence de carte, snapshot, acceptances et preuves ; protocole de mesure et artefacts installables/documentés. | JUnit et conformance du même commit/snapshot ; aucune attestation par fixture seule. |

Pour chaque frontière, préciser dans la carte les signatures exactes et les chemins approuvés, les tests indépendants et le test de raccord. Les doubles ne sont pas un nouveau port permanent : sous tests uniquement, conformes aux mêmes entrées, sorties et erreurs, aucun fallback de production. Une déclaration peut être gelée pour une tranche sans geler toute l'ABI 0.x ; toute modification requiert revue des fournisseurs et consommateurs et mise à jour commune des tests. Si la frontière n'est pas définie, préparer sa définition ou choisir un travail indépendant ; ne pas improviser une interface locale.

Les états de préparation, réalisation, intégration et preuve sont des conditions de travail explicites (PROGRAM), pas de nouveaux états scientifiques ni labels GitHub.

## Sources et autorité

- [FRONTIERES_INTERFACES_ET_TESTS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/FRONTIERES_INTERFACES_ET_TESTS.md)
- [RESPONSABILITES_ET_TRAVAUX.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/05_repartition_technique/RESPONSABILITES_ET_TRAVAUX.md)
- [ARCHITECTURE_CIBLE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/ARCHITECTURE_CIBLE.md)
- [DEPENDANCES.json](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/DEPENDANCES.json)
- [DEPENDANCES_TECHNIQUES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/DEPENDANCES_TECHNIQUES.md)
- [03_RESSOURCES_DONNEES_MODELES_ALGORITHMES_INTEROPERABILITE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/01_analyse_fonctionnelle/03_RESSOURCES_DONNEES_MODELES_ALGORITHMES_INTEROPERABILITE.md)
- [CONTINUITE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/tradition/CONTINUITE.md)
- [TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md)

Produit examiné au commit épinglé :

- [include/tllib/runtime/registry.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/registry.hpp)
- [include/tllib/providers/provider.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/providers/provider.hpp)
- [include/tllib/runtime/execution_context.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/execution_context.hpp)
- [include/tllib/core/array_view.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/core/array_view.hpp)
- [include/tllib/core/result.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/core/result.hpp)
- [bindings/python/native/provider_bridge.cpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/bindings/python/native/provider_bridge.cpp)
- [docs/adr/ADR-005-arrays-memory-interop.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/adr/ADR-005-arrays-memory-interop.md)
- [docs/adr/ADR-006-runtime-registry-providers-dispatch.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/adr/ADR-006-runtime-registry-providers-dispatch.md)
- [docs/v1/ARRAYS-NUMERICS-CONTRACT.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARRAYS-NUMERICS-CONTRACT.md)
- [docs/v1/CONCURRENCY-PYTHON-API.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/CONCURRENCY-PYTHON-API.md)
- [docs/v1/PYTHON-PROVIDER-BRIDGE.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PYTHON-PROVIDER-BRIDGE.md)
