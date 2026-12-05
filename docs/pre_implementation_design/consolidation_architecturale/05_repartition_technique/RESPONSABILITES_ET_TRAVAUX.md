# 5.1 — Attribution des responsabilités et travaux de réalisation

[Chantier 5](README.md) · [Frontières et vérification](FRONTIERES_INTERFACES_ET_TESTS.md).

Sources produit épinglées au [commit ee41bfcb](https://github.com/Tradition-Learning-Community/tllib/tree/ee41bfcb73621f297c805ae0249d5fd5dc535204) : [COMPONENTS-AND-CONTRIBUTION](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/COMPONENTS-AND-CONTRIBUTION.md), CONTRIBUTING.md, GOVERNANCE.md, docs/v1/{ISSUE-CLASSIFICATION,READINESS-AND-GOVERNANCE,FOUNDATION-BEFORE-DOMAINS,ARCHITECTURE,PYTHON-PUBLIC-API-CONTRACT,ARRAYS-NUMERICS-CONTRACT,CONCURRENCY-PYTHON-API,DEPENDENCIES-BUILD-POLICY,DEFINITION-OF-DONE,REVIEW-AND-MERGE,PLATFORMS-2027,ISSUE-PLAN}.md et ADR-001/007/008. Dix-huit documents distincts rouverts, lecture ciblée des passages applicables. Le chantier 4 au commit `5a6e4f8aa83316bcaa00e379b687cef8e65bbf07` est l'entrée principale avec catalogue PC et matrice E du chantier 2. HEAD des deux dépôts vérifié.

Les C01–C08 désignent les huit composants existants, pas des équipes nominativement constituées, des packages, namespaces ou dépôts. **Un responsable principal de réalisation par travail**, des contributions concrètes, des preuves et revues adaptées. Les responsables sont des rôles de contribution : la gouvernance désigne les personnes et mainteneurs habilités. Aucun assignee, label, CODEOWNER, droit d'accès ou nombre d'approbations modifié. Un responsable scientifique de réalisation n'est pas l'autorité normative. Les dispositions tllib-specs, le lock, les ADR et les règles de revue actuelles restent applicables.

## 1. Les huit responsabilités conservées

| Repère | Composant / label actuel | Langages et surfaces | Responsabilité | Preuves |
|---|---|---|---|---|
| C01 | Core C++20 & API C++ — `component:core` | C++20 | Types vivants, règles et opérations scientifiques, API C++ ; calcul natif et compositions. | tests natifs et acceptances ; consommateur C++ externe |
| C02 | Runtime & Providers — `component:runtime` | C++20 ; adaptateurs hôte selon ressource | Mobilisation, capacités, exécution, coordination, effets externes et reprise. | dispatch, erreurs, concurrence, annulation, reprise et providers |
| C03 | Python API & Bindings — `component:python` | C++20/nanobind et bridge CPython ; Python, .pyi | Façade du moteur, types, erreurs, ergonomie et parité ; helpers non normatifs. | wheel installée, typage, parité, exceptions et lifetime |
| C04 | Data & Interoperability — `component:interop` | C++20 ; CPython/nanobind ; Python pour tests | Vues, formats, échanges, ownership, adaptation de ressources ; sécurité des conversions. | shapes, strides, alias, copies, durée de vie, formats et rejets |
| C05 | Scientific Conformance — `component:conformance` | Python tooling ; C++20/Python tests | Traçabilité du snapshot, oracles et cas négatifs, dossiers de révision et preuve ; pas autorité normative autonome. | acceptances reliées à tests réellement réussis ; rapports reproductibles |
| C06 | Performance & Optimization — `component:performance` | C++20 et Python pour bancs de mesure | Mesure, profiling, optimisation des chemins critiques et frugalité, qualification numérique avec 01/04/07. | baselines, exactitude, mémoire, coûts complets, non-régression |
| C07 | Build, CI & Distribution — `component:build` | CMake, CTest, YAML, scripts Python/shell | Intégration de dépendances, toolchains, CI, packages, versions, licences, sécurité supply chain. | build offline, artefacts installés, provenance, plateformes attestées |
| C08 | DX & Documentation — `component:docs` | Markdown ; exemples C++20 et Python | Parcours, API docs, limites, contribution et exemples vérifiés. | exemples exécutés lorsque pertinents, liens/commandes, statuts issus des preuves |

C01 porte la science exécutable et le modèle d'objet natif ; C02 organise l'exécution et mobilise les capacités ; C03 expose le moteur unique. C04–C08 traversent ces couches conformément au guide du produit. C04 possède des travaux techniques d'interopérabilité, pas un second modèle scientifique. C05 valide la conformité et instruit les questions en amont, ne choisit pas seul une formule. C06 optimise sans changer les garanties. C07 intègre et qualifie les dépendances/artefacts. C08 rend les usages accessibles, sans inventer de fonctionnalités.

## 2. Matrice des 41 primitives

La colonne principale est la responsabilité de **réalisation**, non une allocation exclusive du code. Les contributions indiquées correspondent à des interfaces/travaux réels ; revue scientifique C05 si contrat touché, revue technique des surfaces et mainteneur habilité s'appliquent même si non répétés dans une ligne. C03 expose uniquement les surfaces publiques utiles et C08 documente les usages, pas 41 bindings ou 41 guides. Les modes du chantier 4 restent la référence.

| PC | Principal | Travail | Contributeurs | Résultat attendu / frontière |
|---|---|---|---|---|
| PC01 — Identité et portée (S) | C01 | RT01 | C04, C03 | Identités vivantes typées ; C04 raccorde clés/handles externes, C03 exposition des identités publiques. |
| PC02 — Référence et résolution (S/R) | C01 | RT01 | C02, C04 | Résolution interne sans effet ; C02 fournit accès externe explicite, C04 contrôle références de support. |
| PC03 — Révision et référence d'état (S) | C01 | RT01 | C02, C04 | Révisions de situation ; C02 coordonne lecture/écriture, C04 rattache versions natives. |
| PC04 — Association contextualisée (S/R) | C01 | RT01 | C02, C04 | Associations et sens scientifiques ; C02 sollicite changements, C04 aide index/vues sans changer cardinalité. |
| PC05 — Composition structurée, collection et vue (S/O) | C01 | RT02 | C04, C06 | Valeurs/compositions et sélections ; C04 adapte vues et layout, C06 mesure matérialisation. |
| PC06 — Résultat, disponibilité et erreur (S) | C01 | RT02 | C02, C03 | Result/Error existants ; C02 conserve incertitude/erreurs d'appel, C03 traduction publique typée. |
| PC07 — Repérage et ordre temporels (S/O) | C01 | RT02 | C02 | Repères et ordres scientifiques ; C02 chrono et échéances techniques. |
| PC08 — Représentation de valeur et support numérique (S) | C04 | RT14 | C01, C03, C06 | ArrayView et représentations natives ; C01 précise opérations et domaine, C03 adapte Python, C06 mesure copies. |
| PC09 — Compatibilité, domaine et passage (O/C) | C01 | RT02 | C04, C05 | Compatibilité scientifique ; C04 valide type/shape/layout et conversions, C05 vérifie conditions. |
| PC10 — Expression et descripteur de propriété (S) | C01 | RT02 | C04, C05 | Expressions/propriétés et domaine ; C04 représentation/encodage, C05 exactitude documentaire et portée. |
| PC11 — Contrat d'opération invocable (S/R) | C01 | RT02 | C02, C03 | Signature et garanties de fonction ; C02 port externe, C03 binding/callback sans second moteur. |
| PC12 — Composition de fonctions et opérateurs purs (O) | C01 | RT02 | C02 | Composition pure et ordre ; C02 distingue conduite des activités et invocation externe. |
| PC13 — Algèbre et transformations de représentations (O) | C01 | RT03 | C04, C06, C07 | Algèbre, gardes et opérations ; C04 représentation, C06 choix/mesures backend, C07 intégration conditionnelle. |
| PC14 — Réduction et agrégation (O) | C01 | RT03 | C05, C06 | Réductions définies ; C05 poids/ordre/vide, C06 accumulation/coût sans changer garanties. |
| PC15 — Norme, distance et similarité (O) | C01 | RT03 | C05, C06 | Normes/distances/similarités ; C05 domaines et singularités, C06 kernels et précision. |
| PC16 — Statistique, distributions et information (O) | C01 | RT03 | C05, C06 | Statistique/information ; C05 convention et portée, C06 coûts/estimations. |
| PC17 — Vue et calculs de graphe (S/O) | C01 | RT04 | C04, C06 | Vue de graphe depuis associations ; C04 supports CSR/implicites, C06 densité/coût. |
| PC18 — Calcul spectral (O) | C01 | RT04 | C04, C05, C06, C07 | Spectre selon convention ; C04 matrices, C05 oracles, C06 backend, C07 ABI/package. |
| PC19 — Dérivée, gradient et Jacobien (O) | C01 | RT05 | C02, C04, C05 | Dérivée et espace ; C02 mobilise AD fournie, C04 passage de représentation, C05 erreur et domaine. |
| PC20 — Intégration et évolution de modèle (O/R) | C01 | RT05 | C02, C05, C06, C07 | Intégration du modèle défini ; C02 solveur externe si besoin, C05 portée, C06 mesure, C07 dépendance. |
| PC21 — Accès à l'histoire et trajectoires (S/R) | C01 | RT06 | C02, C04 | Histoire située et complétude ; C02 accède aux sources, C04 vues/states natifs. |
| PC22 — Opérations sur histoires et noyaux (O) | C01 | RT05 | C04, C05, C06 | Noyaux et récurrences compatibles ; C04 historique accessible, C05 équivalence, C06 coût et mémoire. |
| PC23 — Accès aux ressources et sélection de données (R) | C02 | RT10 | C01, C04 | Inventaire et accès aux moyens ; C01 usages scientifiques, C04 sélection alignée et durée de vie. |
| PC24 — Capacités opératoires et disponibilité (S/R) | C02 | RT10 | C01, C03 | Registries et capacité opératoire ; C01 association scientifique, C03 provider Python. |
| PC25 — Durée de vie, droits d'accès et alias (C/R) | C04 | RT14 | C01, C02, C03 | Owner, droits techniques, alias ; C02 synchronisation des accès, C01 portée scientifique, C03 lifetime/GIL. |
| PC26 — Echange et adaptation de représentation (O/R) | C04 | RT14 | C02, C03, C06, C07 | Adaptation et échanges ; C02 invocation sûre, C03 buffers Python, C06 coût, C07 extension optionnelle. |
| PC27 — Invocation de capacité externe (R) | C02 | RT10 | C03, C04 | Invocation du port existant ; C03 pont CPython, C04 ownership et échanges, pas de callback sous verrou arbitraire. |
| PC28 — Occurrence d'activité et contexte (S/R) | C01 | RT06 | C02, C03 | Occurrence scientifique contextualisée ; C02 corrélation et conduite, C03 exposition publique pertinente. |
| PC29 — Examen de condition, propriété et preuve (O/R) | C01 | RT07 | C02, C05 | Examen et portée ; C02 moyens fournis, C05 oracles et refus de certification. |
| PC30 — Observation et contribution attribuées (S/R) | C01 | RT06 | C02, C04, C05 | Observation/contribution attribuée ; C02 collecte, C04 accès natif, C05 provenance/protocole. |
| PC31 — Sollicitation et orientation d'activité (R) | C02 | RT11 | C01, C03 | Sollicitation et mobilisation ; C01 conditions et autorité, C03 demandes côté API. |
| PC32 — Décision et qualification contextualisées (R) | C01 | RT07 | C02, C05 | Décision scientifique et qualification ; C02 sollicite puis applique l'acte permis, C05 conditions et preuves. |
| PC33 — Composition et conduite d'activités (R) | C02 | RT11 | C01, C03, C04 | Conduite locale et composition ; C01 lois/effets, C03 façade, C04 ressources et alias. |
| PC34 — Publication cohérente de modifications (R) | C01 | RT08 | C02, C04, C05 | Publication d'effets scientifiques ; C02 réalise coordination technique et points sûrs, C04 cohérence des supports, C05 non-promotion. |
| PC35 — Réconciliation des effets externes (R) | C02 | RT12 | C01, C04, C05 | Réconciliation externe ; C01 décide des effets scientifiques autorisés, C04 état natif, C05 preuve d'attribution. |
| PC36 — Recherche et optimisation contraintes (O/R) | C01 | RT09 | C02, C05, C06, C07 | Recherche définie et vérification de faisabilité ; C02 solveur externe, C05 contraintes, C06 coûts, C07 intégration. |
| PC37 — Isolation de situations et scénarios (R) | C02 | RT13 | C01, C04, C06 | Isolation des scénarios ; C01 limites scientifiques, C04 clone/support, C06 coût complet. |
| PC38 — Validité et réemploi de résultats (O/R) | C01 | RT06 | C02, C04, C06 | Validité/réemploi ; C02 disponibilité des moyens, C04 révisions natives, C06 mesure d'intérêt d'un cache. |
| PC39 — Capture et restitution d'état utile (R) | C02 | RT13 | C01, C04, C05 | Capture/restitution coordonnée ; C01 périmètre scientifique et continuité, C04 codecs/états, C05 preuves de reprise. |
| PC40 — Encodage, intégrité et compatibilité de versions (O/R) | C04 | RT15 | C01, C02, C03, C07 | Encodage/version/intégrité ; C01 contenu et règles de migration, C02 capture, C03 interfaces, C07 dépendances et sécurité. |
| PC41 — Sélection et vérification des dépendances portables (R) | C01 | RT16 | C02, C04 | Sélection des dépendances par usage ; C02 résout/capture, C04 encode/référence et vérifie compatibilité. |

## 3. Travaux identifiables et réutilisables

Les 22 repères RT constituent des **unités de responsabilité de conception**, pas un nouveau backlog, ni un nombre de PR, classes, modules ou lots de développement imposés. Chaque RT peut être réalisé en plusieurs livrables autonomes, ou intégré à un lot existant. Les RT01–16 couvrent chaque PC une seule fois en responsabilité principale. RT17–22 portent les surfaces transversales sans dupliquer les opérations scientifiques. L'absence de PC principal pour C03/C05/C06/C07/C08 ne signifie pas absence de travail : leur responsabilité première est leur livrable transversal. C01 ne peut pas valider seul les frontières Python, la preuve scientifique ou la release.

| Repère | Principal | PC de réalisation | Contributions | Travail | Moyens / surface | Livrable vérifiable |
|---|---|---|---|---|---|---|
| RT01 | C01 | PC01, PC02, PC03, PC04 | C02, C03, C04 | Identités, révisions et relations vivantes | Standard C++20 ; structures et index internes, API C++ utile. | Constituer, compléter et consulter des associations et révisions sans duplication d'identités ; E01–E06/E25. |
| RT02 | C01 | PC05, PC06, PC07, PC09, PC10, PC11, PC12 | C02, C03, C04, C05, C06 | Types, représentations scientifiques et composition pure | C++20 ; Result/Error, descripteurs, signatures, domaines et composition ; pas de DSL imposé. | Composition ordonnée, incompatibilité, absence et domaine ; E07–E10/E13/E32/E35. |
| RT03 | C01 | PC13, PC14, PC15, PC16 | C04, C05, C06, C07 | Calculs élémentaires, mesures et agrégats | C++20 ; standard ou backend qualifié privé. | Oracles numériques, singularités, poids, précision et coûts ; E08/E10/E26/E30. |
| RT04 | C01 | PC17, PC18 | C04, C05, C06, C07 | Vues de graphe et calcul spectral | C++20 ; adjacency/CSR/opérateur et backend spectral qualifié si nécessaire. | Conventions, spectre, résidu, déconnecté et non-convergence ; E11/E20. |
| RT05 | C01 | PC19, PC20, PC22 | C02, C04, C05, C06, C07 | Dérivation, intégration et calculs historiques | C++20 ; fonctions fournies, solveurs et récurrences compatibles. | Oracles analytiques, erreurs, hypothèses et signes ; E09/E12/E13/E28. |
| RT06 | C01 | PC21, PC28, PC30, PC38 | C02, C03, C04, C05, C06 | Histoires, occurrences, observations et réemploi | C++20 ; références versionnées et accès natifs. | Attribution, portée et invalidation correcte, historique préservé ; E03/E12/E20/E23. |
| RT07 | C01 | PC29, PC32 | C02, C05 | Examens, règles de décision et qualifications | C++20 ; prédicats, témoins, preuves, conditions propres. | Admission distincte de reconnaissance, faux/non établi, seuils exacts ; E06/E13/E26/E29/E30. |
| RT08 | C01 | PC34 | C02, C04, C05 | Publication scientifique cohérente des effets | C++20 ; préparation et vérification locale avec runtime, commit des effets internes. | Revalidation, absence d'effet partiel, conflits et preuve d'effet ; E17/E25/E33, P08 seulement fixture. |
| RT09 | C01 | PC36 | C02, C05, C06, C07 | Recherche et optimisation définies | C++20 ; énumération/analytique, solveur adapté via frontière explicite. | Faisabilité, non-unicité, contraintes, absence de modèle défini ; E27/E30. |
| RT10 | C02 | PC23, PC24, PC27 | C01, C03, C04 | Ressources, capacités et invocation | C++20 ; registry/providers existants, ports hôte et CPython. | Disponibilité, validation, refus provider, alias et résultats ; E04/E14–E17. |
| RT11 | C02 | PC31, PC33 | C01, C03, C04 | Sollicitation et conduite d'activités | C++20 ; ExecutionContext et Executor existants, appels simples. | Travaux indépendants, annulation, absence de tâche admissible ; E19/E23–E25. |
| RT12 | C02 | PC35 | C01, C04, C05 | Effets externes et réconciliation | C++20 ; port d'inspection/compensation explicitement fourni. | Incertitude conservée, pas de retry aveugle, attribution ; E19/E34. |
| RT13 | C02 | PC37, PC39 | C01, C04, C05, C06 | Isolation, capture et restitution | C++20 ; coordination, ressources natives et adaptateurs. | Scénario isolé, capture cohérente, reprise limitée, échec explicite ; E18/E21/E34. |
| RT14 | C04 | PC08, PC25, PC26 | C01, C02, C03, C06, C07 | Représentations, ownership et échanges | C++20, buffer/CPython et nanobind ; DLPack si besoin qualifié. | Lifetime, alias, layout, mutabilité, GIL, copie explicite, tests négatifs ; E08/E16/E17/E22. |
| RT15 | C04 | PC40 | C01, C02, C03, C07 | Encodage, versions et intégrité | C++20 et formats natifs ; TLHC dans sa portée ; format portable à décider. | Round-trip, incompatibilité, migration explicite, lecture sans exécution, sécurité ; E35. |
| RT16 | C01 | PC41 | C02, C04 | Dépendances portables et périmètre scientifique | C++20 ; parcours de références, ensemble visité, usages distincts. | Alias/cycles, dépendances manquantes, portée de continuation/réutilisation ; E21/E34/E35. |
| RT17 | C03 | Transversal | C01, C02, C04, C05, C07, C08 | Façade Python, bindings et parité | C++20/nanobind pour nouvelles surfaces ; conserver bridge ; Python helpers, stubs et typing. | API publique traçable, erreurs typées, lifetime, wheel installée et parité ; tests selon surfaces publiques, pas binding obligatoire par PC. |
| RT18 | C05 | Transversal | C01, C02, C03, C04, C07 | Conformité et acceptances reproductibles | Python tooling de conformance existant, tests C++/Python ; lock et métadonnées générées. | Chaque acceptance consommée reliée à preuve exécutée ; statut structural/executable exact ; rapports et gates ciblés. |
| RT19 | C05 | Transversal | C01, C02, C04, C06 | Instruction des révisions RV01–15 | Dossiers dans tllib-specs, oracles et preuves de portée ; pas de science modifiée localement. | Proposition, contradiction, tests actuels/candidats, autorité de décision et migration séparées ; voir matrice RV. |
| RT20 | C06 | Transversal | C01, C02, C03, C04, C05, C07 | Mesures, optimisation et qualification des backends | Bancs C++20/Python ; P01–P08 réutilisés dans leur portée ; #12. | Baseline reproductible, coût de calcul/copie/stockage, oracles inchangés, licences/portabilité avec C07. |
| RT21 | C07 | Transversal | C01, C02, C03, C04, C05, C06 | Build, CI, dépendances, artefacts et release | CMake/CTest, workflows existants, scikit-build-core ; #11. | Build offline, consommateur CMake, wheel installée, gates déclenchés, versions/SBOM/licences, plateformes attestées. |
| RT22 | C08 | Transversal | C01, C02, C03, C04, C05, C06, C07 | Parcours développeur, exemples et documentation | Markdown, C++20/Python ; #10. | Constituer/consulter/compléter/exécuter/continuer ; exemples testés, limites et statuts exacts ; contribution autonome. |

Pour les RT transversaux, le périmètre est établi par les PC et compositions réellement exposés ou modifiés : RT17 reçoit symboles C++ stables, erreurs et contrats de durée de vie ; RT18 reçoit acceptances du snapshot et tests effectivement exécutés ; RT19 reçoit RV et preuves de portée ; RT20 reçoit charges et invariants à préserver ; RT21 reçoit besoins de build et fiches de dépendance ; RT22 reçoit API réellement livrée et preuves. Il est possible de travailler sur une interface contractuellement stabilisée avant la réalisation complète (mocks clairement étiquetés, tests et documentation préparatoires), sans présenter une simulation comme support produit. L'ordre de réalisation et les vrais modules seront établis au chantier 6, puis réconciliés au chantier 7.

## 4. Répartition des compositions scientifiques MR01–07

Une composition possède un responsable de son intégration fonctionnelle, en plus des responsables des briques qu'elle utilise. Les références RT ci-dessous sont des contributions principales, non un ensemble de dépendances de compilation.

| Composition | Principal | Contributions | Travaux liés | Vérification intégrée |
|---|---|---|---|---|
| MR01 — Constitution et complément | C01 | C02, C03, C04, C05, C08 | RT01, RT02, RT07, RT08, RT10, RT17, RT18, RT22 | Constitution minimale, complément et vérification de disponibilité |
| MR02 — Travail et transmission | C02 | C01, C03, C04, C05, C08 | RT01, RT02, RT06, RT07, RT08, RT10, RT11, RT12, RT17, RT18, RT22 | Activité, transmission, observation et effets distincts |
| MR03 — Examen et intervention | C01 | C02, C04, C05, C06 | RT03, RT04, RT05, RT06, RT07, RT08, RT09, RT10, RT11, RT12, RT18, RT20 | Examen, décision, intervention, réexamen |
| MR04 — Mémoire, Tradition et filiation | C01 | C02, C04, C05, C08 | RT01, RT04, RT05, RT06, RT07, RT08, RT11, RT13, RT16, RT18, RT22 | Mémoire, acquis, reconnaissance et filiation |
| MR05 — Capture et réutilisation | C02 | C01, C03, C04, C05, C08 | RT01, RT06, RT12, RT13, RT14, RT15, RT16, RT17, RT18, RT22 | Capture, restitution, accès et sélection par usage |
| MR06 — Cohérence locale | C01 | C02, C04, C05 | RT01, RT07, RT08, RT10, RT11, RT14, RT18 | Effets internes, révisions et coordination locale |
| MR07 — Effets externes | C02 | C01, C04, C05 | RT06, RT08, RT10, RT11, RT12, RT13, RT18 | Issue indéterminée, inspection et réconciliation |

Constitution, Pratique, transmission, régulation, Mémoire et Tradition ne sont pas des tickets par mot scientifique. Les trois entités et huit objets conservent leur signification, conditions et opérations propres. Les interfaces développeur pour constituer, consulter, compléter, exécuter et continuer composent ces mêmes moyens ; pas cinq architectures d'usage.

## 5. Instruction des quinze arbitrages RV

C05 est responsable de la **constitution et traçabilité du dossier de révision** RT19. C01 est responsable technique de la formulation opérationnelle proposée, avec contributeurs selon frontière ; pour RV03 et RV13, C02 contribue à la publication et à la conduite, sans prendre la décision scientifique. L'autorité de validation est tllib-specs selon gouvernance, non le composant C05 ni un vote de composants. Les tests normatifs actuels et les tests candidats sont distincts. Une implémentation indépendante conforme peut avancer, sans attendre une révision qui ne la concerne pas.

| Dossier | Responsable technique | Contributeurs techniques | Travaux | Point à vérifier avec C05 |
|---|---|---|---|---|
| RV01 — Géométrie et état : modèles concrets sans anatomie universelle | C01 | C04, C06 | RT01, RT02, RT03, RT18, RT19 | Modèle 12 coordonnées vs 81 et représentation d'état ; conserver source actuelle jusqu'à revue. |
| RV02 — Expressions, relations et propriétés utilisables | C01 | C02, C04 | RT02, RT07, RT18, RT19 | Expressions/prédicats, relation multivaluée, quantification et portée. |
| RV03 — Conditions de constitution, admission et relais | C01 | C02 | RT01, RT07, RT08, RT11, RT18, RT19 | Admis ≠ transmetteur ; conditions cumulatives de relais. |
| RV04 — Calculs localement constructibles : Cohorte, Robustesse, Fidélité | C01 | C04, C06, C07 | RT03, RT04, RT07, RT18, RT19, RT20 | Calcul spectral/projection, frontières élargies, oracles distincts. |
| RV05 — Agrégation et validation communautaire | C01 | C02 | RT03, RT06, RT07, RT18, RT19 | Pondération, 1/n, quatre sources, seuils simultanés. |
| RV06 — Régulation : signe et modèle correctif | C01 | C02, C06 | RT03, RT05, RT07, RT09, RT18, RT19 | Signe de dynamique et compatibilité scalaire/matrice. |
| RV07 — Robustesse : examiner défaillance et récupération | C01 | C02, C06 | RT03, RT04, RT07, RT09, RT13, RT18, RT19, RT20 | Marge de défaillance dans domaine défini, pas garantie générale. |
| RV08 — Equité : optimisation faisable sans Lagrangien obligatoire | C01 | C02, C06, C07 | RT03, RT07, RT09, RT18, RT19, RT20 | Objectifs/contraintes et convention duale, faisabilité. |
| RV09 — Temporalité : géométrie, scores et transitions | C01 | C04 | RT02, RT03, RT05, RT07, RT18, RT19 | Matrice brute vs métrique, score vs probabilité. |
| RV10 — Mémoire : calcul d'histoires et conditions de stabilité | C01 | C02, C04, C06 | RT05, RT06, RT07, RT18, RT19, RT20 | Histoire et noyaux définis, limites de stabilité. |
| RV11 — Identité et Réflexivité : calcul partagé, équations distinctes | C01 | C02, C04 | RT02, RT05, RT07, RT18, RT19 | Dérivées et signes distincts, passage dual-primal. |
| RV12 — Noyau Low Data et reconstruction | C01 | C04, C06 | RT03, RT07, RT09, RT13, RT18, RT19, RT20 | Sélection et reconstruction conditionnées ; J_sel non inventé. |
| RV13 — Dérive, réforme et reset | C01 | C02, C04 | RT03, RT07, RT08, RT09, RT12, RT18, RT19 | Références origine/courante, garde zéro, effet non automatique. |
| RV14 — Expérience vécue et conservation utile | C01 | C02, C04 | RT02, RT05, RT06, RT07, RT13, RT15, RT18, RT19 | Expérience vécue, conservation et consolidation non inférée. |
| RV15 — Expansion : préserver les deux sens de R | C01 | C02 | RT03, RT18, RT19 | Somme des quatre résistances ; #231 à maintenir ciblé jusqu'à résolution normative vérifiée. |

RV15 ne clôt pas #231. Les références des contrats et registres demeurent celles du chantier 4. Les dossiers non ciblés et les 694 TLC-FC sont à réconcilier au chantier 7. Aucune modification du snapshot, de la science ou du statut des contrats.

## 6. Rattachement à l'organisation actuelle

Vérification ciblée des issues au 4 décembre 2026 : #10 documentation, #11 release, #12 performance et #52 epic V1 ouvertes ; #231 ouvert avec status:blocked et component:conformance ; #13 sécurité, #14 compatibilité, #253 choix numériques et #261 gouvernance clôturées. Les issues #10/11/12 sont des points d'ancrage pour RT22/21/20, sans changement de contenu ni état. #52 reste coordination générale. Ne pas rouvrir #13/14/253/261 par principe ; un changement réel de politique ou de dépendance exige un travail ciblé et revue. L'arbitrage #253 a établi le cadre, pas l'autorisation de préinstaller une pile numérique.

Les quatre issues ouvertes #10/#11/#12/#52 sont associées à M08, #231 à M06 dans les métadonnées lues. READINESS-AND-GOVERNANCE précise que les milestones GitHub ne sont pas obligatoires. L'endpoint de liste des milestones n'a pas pu être consulté (URL refusée par le connecteur) : pas de confirmation globale des huit jalons ni de leur couverture. La réconciliation des jalons, 36 domaines, 694 contrats et 178 lots reste au chantier 7. Respecter les labels actuels ; principal documenté n'est pas un label supplémentaire. Aucun marquage ready/blocked ou création d'issue en masse.

## 7. Contrôles effectués

| Composant | PC principales | RT principaux | Familles E pilotées |
|---|---:|---:|---:|
| C01 | 29 | 10 | 16 |
| C02 | 8 | 4 | 7 |
| C03 | 0 | 1 | 0 |
| C04 | 4 | 2 | 4 |
| C05 | 0 | 2 | 6 |
| C06 | 0 | 1 | 2 |
| C07 | 0 | 1 | 0 |
| C08 | 0 | 1 | 0 |
| Total | 41 | 22 | 35 |

Vérification automatique du rattachement : 41 PC distinctes, couverture unique dans les RT01–16, concordance du responsable de PC et de RT ; les 8 composants portent au moins un RT principal ; 7 compositions et 15 dossiers RV reliés, références de composants valides. Les 35 familles E sont traitées dans le document 5.2. Ces nombres ne mesurent ni les effectifs, ni la charge, ni l'avancement logiciel. Les unités peuvent être divisées/fusionnées si le chantier 6 l'établit, avec mise à jour de la traçabilité et sans multiplier les issues.

Aucun code, contrat, issue, milestone, label, règle de gouvernance ou dépendance modifié. Aucun test logiciel exécuté dans ce chantier d'attribution.
