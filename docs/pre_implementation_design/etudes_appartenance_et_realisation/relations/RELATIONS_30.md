# Les 30 relations TL — étude d'appartenance et de réalisation

**Première passe, groupe 03 — 4 décembre 2026.** Proposition critique de conception, non normative. Le but est un réseau relationnel vivant et utilisable, pas une collection de formules archivées. Aucun code, contrat normatif ou test exécuté par cette étude.

Sources : [design relations R-01–R-06](../../conception/relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `5857364315f6bb908bdf614cf17129a012873fb3`, [mathématiques du domaine 15](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/15-relations/relations.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/relations/catalog.json), cinq contrats, manifestes et leurs 43 acceptances; [études entities](../entities/README.md) et [objects](../objects/README.md). Manuscrit développé *TraditionLearning.pdf*, §3.13.4–3.13.7, pages imprimées 405–406, et extrait §3.12.6 consultés : les trente relations, les compositions propres, le modèle Communauté–Objet et les cycles de complétude y sont établis. Le fichier *Tradition Learning - main.pdf* n'a pas pu être relu par l'outil documentaire dans cette passe. Ne pas présenter les extraits du manuscrit développé comme une vérification exhaustive des deux manuscrits. Snapshot produit `ee41bfcb73621f297c805ae0249d5dc535204`, specs verrouillées `07439babd59c657354e3200ed24c55e2e3eeb72c`.

## 1. Ce qu'il faut effectivement construire

La relation est un rapport scientifique entre des participants ou objets contextualisés. Elle n'est pas simplement une flèche dans un dessin, une entrée de catalogue, une invocation TLC-FC ou un événement. Le produit doit permettre de retrouver les relations, les constituer, les faire évoluer, y mobiliser des opérations et conserver ce qui fonde les effets constatés.

Le catalogue comporte six relations Entité–Entité et vingt-quatre Entité–Objet. Les compositions sont différentes : 7 composantes pour M–D, 8 pour M–plusieurs D et les quatre autres relations entre entités; 7 à 9 pour les relations M–Objet, 8 à 9 pour D–Objet, modèle générique à 7 pour C–Objet avec adaptations. Une composition théorique ne prescrit ni autant de champs obligatoires, ni un vecteur homogène, ni autant de classes. Une relation peut mobiliser une fonction, une valeur numérique, une preuve, une collection, une expression ou une ressource, suivant les besoins.

Distinguer :
- type théorique, identité d'instance et identifiant du contrat;
- lien déclaré, relation scientifiquement qualifiée et activité réellement menée;
- relation durable, intervention particulière, effet autorisé et preuve;
- identité globale d'acteur, rôle dans un système, relation et ressource externe.
  
Les instances ne sont pas nécessairement toutes connues ou présentes à la constitution. Une association temporaire ou une contribution d'un pair ne crée pas une filiation. Les formes informatiques de représentation, d'indexation et d'exécution sont libres si elles préservent les significations et rendent le produit opérationnel.

## 2. Étude des trente types par familles

Les tableaux qui suivent distinguent les types du catalogue vérifié et des **usages computationnels candidats** tirés des études du design, des objets et des extraits du manuscrit. Ils ne sont pas une transcription intégrale des anatomies du manuscrit, ni des contrats exécutables nouveaux.

### 2.1 Six relations Entité–Entité

| Type | Besoin propre à la relation | Mise en œuvre envisageable |
|---|---|---|
| Maître–Disciple | Transmission, guidage, transformation, feedback, reconnaissance et continuité de la relation | Instance dyadique orientée par rôles, interventions et résultats référencés; fonctions et propriétés pertinentes, réutiliser Pratique et ER. |
| Maître–plusieurs Disciples | Enseignement commun/différencié, coordination, synergie, contributions collectives | Instance collective avec un Maître et plusieurs participations, identité distincte des dyades; opérateur collectif si nécessaire; pas de Cohorte implicite. |
| Maître–Maître | Lignage, échange, collaboration, différences et reconnaissance | Relation entre rôles contextualisés, activités partagées, historiques et filiations séparés; ne pas présumer symétrie. |
| Disciple–Disciple | Soutien, coopération, transmission entre pairs, apprentissage mutuel | Liens et activités individuels ou collectifs, ressources et preuves communes; pas de promotion automatique au rôle de Maître. |
| Maître–Communauté | Autorité, reconnaissance, régulation, contributions | Rôle, contexte communautaire, décisions et preuves, opérateurs de légitimité si définis. |
| Disciple–Communauté | Participation, reconnaissance, contribution, régulation | Appartenances, activités et décisions référencées, sans réduire la Communauté à une liste d'utilisateurs. |

Un acteur peut avoir des rôles différents à travers systèmes, contextes ou temps. Une clé constituée seulement des deux identifiants d'acteurs ne suffit donc pas à garantir l'identité d'une relation. Ne pas convertir une relation Maître–plusieurs D en une collection de M–D en perdant ses propriétés collectives. Un graphe simple est une vue, pas une anatomie de relation.

### 2.2 Vingt-quatre relations Entité–Objet

| Objet | Maître–Objet : travail candidat | Disciple–Objet : travail candidat | Communauté–Objet : travail candidat |
|---|---|---|---|
| Message | Origination, formulation, sélection, adaptation, conservation du noyau; référence aux Discours | Réception, interprétation, reformulation, observations de compréhension et transmission ultérieure | Validation/codification de formulations, conservation, transmission, adaptation et légitimation |
| Principe | Formuler et contextualiser une propriété, exemplifier, guider et examiner son emploi | Interpréter, mobiliser, adapter dans le domaine de validité, constater des effets et contributions | Examiner la portée et les preuves, conserver/réviser les formulations, transmettre |
| Valeur | Exemplarité, cultivation, traduction, arbitrage contextualisé | Appropriation, appréciation, orientation et intégration, manifestations dans activités | Reconnaissance, mémoire des orientations et décisions, gestion des tensions sous conditions |
| Vertu | Exemplarité, développement, stabilité, éducation et vigilance | Développement, manifestations contextuelles, persistance et attribution | Reconnaissance des manifestations, mémoire et correction autorisée |
| Capacité | Détection, stimulation, activation, protection, calibration et guidage | Exploration, mobilisation, développement et preuves de possibilité | Reconnaissance et soutien du potentiel, activités collectives, conservation |
| Compétence | Échafaudage, correction, décomposition/synthèse, épreuve et validation | Mobilisation de la maîtrise, manifestations, adaptation, évaluation et transmission | Validation et reconnaissance, corpus des compétences établies, régénération |
| Pratique | Définition, démonstration, adaptation, prescription, correction et transmission | Instance contextualisée, réalisation par ressources externes, observation et adaptation | Cadre, activités et pratiques collectives, reconnaissance et conservation des pratiques |
| Expérience vécue | Exposer, partager, transmettre des contenus d'expérience, accompagner l'intégration | Vivre les activités, acquérir/conserver des schèmes, examiner les manifestations et transmettre | Mémoire collective, reconnaissance et partage des acquis, préservation/régénération |

La colonne C–Objet reprend le modèle commun du manuscrit (validation, ritualisation, codification, mémoire, transmission, adaptation, légitimation) à spécialiser suivant l'objet. Ces usages peuvent mobiliser les **mêmes** mécanismes d'activité, de références, de propriété et d'évaluation, mais leur sens et leurs conditions sont spécifiques. Aucune activité de validation ou transmission ne doit être attachée automatiquement à toutes les relations voisines.

### 2.3 Déclinaison mathématique utile plutôt que reproduction littérale

Les cinq compositions détaillées dans maths/15-relations §2.6–6.5 suggèrent :
- M–Message : opérateurs de formulation, interprétation, adaptation, fidélité et reconnaissance. Une reformulation peut être une fonction fournie; pour un contenu muni d'une norme définie, le contrôle de conservation du noyau est une distance et une comparaison au seuil fourni. Pour contenus non comparables, utiliser une propriété de préservation explicitement définie; ne pas inventer une distance sémantique universelle.
- M–Vertu : habitus, forgeage, stabilité, rayonnement, contagion, transmission, éducation, garde, présence. Étudier observations temporelles, effets et propriétés de stabilité sur modèle défini; la convergence exponentielle de l'habitus peut être testée sur une réalisation paramétrique, mais ne crée pas une mesure universelle de Vertu.
- M–Valeur : héritage, exemplarité, cultivation, traduction, gardiennage, jugement, présence, stabilité. Fonctions, ordres, comparateurs, observations et décisions. La borne de transmission citée est calculable lorsque opérandes et constantes sont définis; son utilité comme critère logiciel doit être justifiée.
- M–Capacité : diagnostic, stimulation, activation, protection, jugement, épreuve, guidage, habituation. Réutiliser les propriétés et moyens mobilisables du groupe Capacité. La recherche d'une stimulation optimale peut exploiter un optimiseur existant lorsque croissance, surcharge et contraintes sont opérationnalisées; ce n'est pas un optimiseur propre à chaque relation.
- M–Compétence : formation, correction, transparence, validation, épreuve, jugement, décomposition, synthèse, légitimation. Composer tâches, manifestations et évaluations; une convergence vers une compétence du Maître demande espace et correspondance, elle ne présume pas que le Maître connaît la solution de la Mission.

**Décision à instruire :** un simple ensemble, tuple de références, intervalle, prédicat, fonction ou vecteur peut suffire à certaines composantes. Une approximation d'une structure continue (échantillonnage, projection finie ou modèle discret) peut être retenue si elle conserve les propriétés utiles au fonctionnement scientifique, avec limites et tests explicites. Les mathématiques de specs sont des directives de formalisation révisables; ne pas imposer un solveur ou un espace abstrait seulement pour reproduire sa notation. L'utilité d'une représentation se juge par les opérations qu'elle permet et leur comportement, pas par sa ressemblance syntaxique avec une équation. Ne pas déclarer une équivalence ou une preuve sans justification.

## 3. Proposition concrète de mécanisme commun

### 3.1 Représentation et accès

Point de départ à comparer, non API arrêtée :
- identité et type de relation; références de participants et objets contextualisées, rôles dans la relation et cardinalité;
- contenu propre à la relation, sous forme structurée, numérique, fonctionnelle, symbolique ou référence si utile;
- liens d'activités, observations et résultats; révisions et continuité;
- index de recherche par instance, type, participant, objet et système. Les vues depuis Maître/Disciple/Communauté sont dérivées de la référence commune, pas des copies maîtresses.

La structure informatique commune ne requiert pas une classe C++ et une classe Python par type. Étudier un mécanisme d'instances générique, une représentation des compositions par type et les opérations scientifiques qui les exploitent. Les spécialisations peuvent composer des primitives; les types ou méthodes spécifiques se justifient par un comportement distinct, non par le seul nom. Éviter l'héritage profond et le dictionnaire opaque universel qui déplace toutes les validations au runtime.

Trois représentations ordinaires suffisent à envisager la plupart des cas :
| Support | Avantage | Limite |
|---|---|---|
| Collection indexée de relations et participations | Identités et associations à plusieurs participants, consultation/mise à jour directe; std::vector, map/unordered_map ou collections Python | Index et cohérence des modifications à gérer; stockage et lifetime à décider |
| Multigraphe orienté dérivé | Navigation, relations parallèles, visualisation, parcours, détection de composantes | Une arête binaire ne représente pas automatiquement une relation collective; projection ou nœud de relation avec liens d'incidence explicites |
| Matrice d'incidence ou adjacency, dense/creuse | Analyse de réseau, algèbre, spectre, couverture et parcours numériques | Perte de sémantique si agrégation de relations parallèles, contraintes de tailles et d'ordre, projection non inversible sans métadonnées |

Par exemple, pour M0 et trois Disciples, une relation collective peut référencer les trois participations. Les trois relations individuelles, si présentes, ont leurs propres identifiants. Un nœud de relation dans une vue bipartite rend la cardinalité visible sans exiger un moteur d'hypergraphes. La vue peut être générée à la demande; ne pas stocker matrice dense et graphe et registre par défaut. Évaluer les requêtes utiles avant de choisir l'index.

Réutilisation vérifiée : [Boost.Graph adjacency_list](https://www.boost.org/latest/libs/graph/doc/html/graph/graph_classes/adjacency_list.html) propose propriétés et choix de conteneurs; les descripteurs techniques ne remplacent pas nos identités stables et certains choix invalident des descripteurs lors de mutations. [NetworkX MultiDiGraph](https://networkx.org/documentation/stable/reference/classes/multidigraph.html) permet plusieurs arêtes orientées et attributs; utile en consultation/expérimentation Python, pas automatiquement source de vérité scientifique. [SciPy csgraph](https://docs.scipy.org/doc/scipy/reference/sparse.csgraph.html) fournit composantes connexes, laplacien et plus courts chemins pour vues numériques compatibles. Ne pas réimplémenter ces algorithmes. Pour une relation collective, les attributs d'arête ne suffisent pas nécessairement. Les outils sont candidats, pas dépendances obligatoires. Les collections standard sont le premier terme de comparaison pour le noyau minimal; Boost, NetworkX, SciPy ne sont retenus que si besoin et coût établis.

### 3.2 Opérations réellement utiles

Constituer/associer une relation candidate, résoudre, consulter et filtrer les instances, modifier sous conditions, suivre les participations, rattacher une activité ou observation, qualifier l'effet et continuer. Il ne s'agit pas d'un CRUD public libre pour toutes les relations scientifiques. Les vérifications d'identité, cardinalité, type, propriété technique et compatibilité des références sont mutualisables. Les conditions et effets de science TL appartiennent aux opérations applicables. Un graphe traversable, une opération d'association technique et un effet de transmission sont trois résultats distincts.

R-03 : une activité peut toucher plusieurs relations. Exemple : M0 fournit un Principe et une Pratique à D0; le développeur mobilise un estimateur Ridge existant. Le même identifiant d'activité peut relier M–D, M–Principe, M–Pratique, D–Principe, D–Pratique, ainsi que d'autres relations réellement concernées. La ressource reste externe. Observer l'ajustement du modèle et examiner la propriété dans sa portée. Rattacher uniquement les effets constatés/validés aux relations concernées; aucune propagation automatique à la totalité du graphe. Ni copie de poids par relation, ni création d'une nouvelle relation à chaque fit.

R-04/R-05 : mettre en cohérence les modifications internes indivisibles et protéger les ressources partagées. Candidats : préparation d'une modification locale puis validation et publication atomique sous verrou limité; ou contrôle optimiste avec versions et publication conditionnelle. Comparer simplicité, contention, annulation et lifetime. Ni transaction distribuée ni verrou global de tout le système imposés. Les activités indépendantes peuvent continuer. R-06 : si un appel externe modifie le modèle puis s'interrompt, ne pas simuler une annulation de la ressource; conserver état de connaissance et réconcilier avant reprise/réessai. L'historique des activités peut être utile, mais ne constitue pas l'Expérience vécue.

### 3.3 Couverture et complétude

Construire une vue 3×8 des types Entité–Objet et une vue des 6 types Entité–Entité, sans rendre obligatoires 30 instances à la constitution. Distinguer type absent, lien déclaré, connaissances partielles, relation qualifiée et fonction exercée. Pour un ensemble de types connus effectivement opérationnels, la saturation de la vue 3×8 se calcule par comptage / 24 (définition de saturation §3.12 et §3.13.6), pas par nombre brut d'instances. Dans un périmètre partiel, afficher ce qui est observé et ce qui demeure inconnu; pas de taux scientifique conclu de la seule présence de références. La complétude horizontale, verticale et fonctionnelle requiert en outre les fonctions et cycles par objet (transmission, validation, régénération), leurs conditions et preuves. Une composante connexe ou 24 cellules déclarées n'est pas une preuve. Le diagnostic peut être conçu comme des requêtes et examens d'activités, pas comme un moteur universel de propagation.

## 4. Contrats : examiner leur utilité et leurs redondances

Les cinq features sont structural_only / preserved_unresolved; chacune demande BUILD-RELATIONS-xxx-RECORD, un record protégé, déterministe, sans évaluation. Les « participants » sont ici des identités TLC-SO de source, pas les participants vivants d'une relation.

| TLC-FC-15-RELATIONS- | Portée | Références source | Inconnus | Acceptances |
|---|---|---:|---:|---:|
| 002 | Bloc d'équations des cinq relations Maître–Objet | 6 | 5 | 8 |
| 003 | Tuple M–Message séparé provisoirement | 1 | 5 | 8 |
| 004 | Trois blocs de fonctions M–Message/Capacité/Valeur | 3 | 31 | 9 |
| 007 | Cinq objets relationnels nommés | 5 | 12 | 9 |
| 008 | Tuples M–Vertu et M–Valeur séparés provisoirement | 2 | 5 | 9 |

Les 43 acceptances lues se répartissent en huit familles communes : entrée valide, identité, références et ordre, conservation des données, refus d'évaluation, propriété inventée, déterminisme, propagation des inconnus. Trois tests supplémentaires : interdiction de fusion d'identités (004,008), inférence d'endpoints (007). Les erreurs exactes et priorités restent à vérifier au codage; aucun test exécuté. Les cardinalités sont celles des objets sources. Elles ne sont pas des arités de relations TL. Les décisions TLC-HR-0054, TLC-HR-0074, TLC-DUP-RELATIONS-002 et TLC-GCYCLE-DOMAIN-001 sont citées par les contrats; pas de résolution supposée.

**Constat critique :** ces cinq contrats ne constituent pas un service de relations vivantes. Ils ont presque le même comportement de construction/validation de record, ne couvrent que des fragments source concernant cinq relations du Maître et ne fournissent pas de constitution, recherche, activité ou évolution des trente types. Faire cinq classes et cinq implémentations indépendantes serait difficile à défendre. Si conservation nécessaire, réutiliser un mécanisme commun de descripteurs avec données de référence distinctes; comparer génération offline et validation commune. Si le mécanisme ne sert que l'archivage scientifique, examiner sa place dans l'outillage de spécifications plutôt que dans l'API publique d'utilisation. Conserver traçabilité et comportement tant que le contrat demeure en vigueur; proposer retrait, fusion technique ou remplacement de directives inutiles dans la prochaine consolidation. Ne pas faire d'une migration un faux succès scientifique. Aucune modification normative dans cette passe.

Raccord inter-domaines vérifié par lecture ciblée (non exhaustif) : MASTER-014 expose une évaluation M–D conditionnelle par provider; PRINCIPLE-010 est catalogue de relations et PRINCIPLE-011 association de contextes familiers; VIRTUES-014, CAPACITIES-018, COMPETENCIES-016 et PRACTICE-012 sont des descripteurs sans inférer les extrémités; COMMUNITY-008 conserve les références M/D documentaires. Ces opérations ne sont pas automatiquement les 30 relations du système. Faire émerger une couverture fonctionnelle, puis réconcilier les directives de programmation avec les contrats utiles; ne pas exiger 30 features supplémentaires simplement pour avoir un ID par type.

## 5. Répartition entre les huit composants

| Composant | Travaux candidats concrets |
|---|---|
| 01 Core C++20 & API C++ | Identité, participants, rôle, types, référence canonique et composition spécifique; opérations TL de relation, conditions, résultats et effets; réutiliser mécanismes communs de descripteurs. Étudier noyau commun de gestion d'instances (pas 30 classes natives), placements core/shared/domain respectés ou évolution justifiée. |
| 02 Runtime & Providers | Résolution de références d'activité, invocation des opérations et ressources externes, contrôles de capacités, contexte, préparation des effets et réconciliation; articuler gestionnaire local avec runtime sans attribuer toute la science ou tout le stockage au dispatcher. |
| 03 Python API & Bindings | Constitution et manipulation naturelle des relations, association de ressources et fonctions, vues/itérations/filtrage, orchestration de plusieurs relations et activités; façade commune possible plutôt que binding par type. |
| 04 Data & Interoperability | Représentations des références, participations et contenus, vues de graphes et matrices, projection explicite, mapping d'identités, accès aux données et ownership; échanges avec bibliothèques existantes. Ne pas attribuer par défaut toute gestion d'état/persistance à ce groupe. |
| 05 Scientific Conformance | Tests de gestion des instances et comportements scientifiques; 43 acceptances actuelles, séparées des tests de design; preuve de conservation des identités, des cardinalités, des effets et de la complétude; tests de concurrence et d'erreurs avec QA. |
| 06 Performance & Optimization | Comparer collections, index, listes d'adjacence, matrices creuses, coût des requêtes et mises à jour; mesures de contention, copies de données et appels externes, pas de kernel graphe avant mesure. |
| 07 Build, CI & Distribution | Chaîne unique existante; optionalité des outils de graphes/numériques; qualification C++/Python et compatibilité de dépendances. Pas de serveur de graphes obligatoire. |
| 08 Developer Experience & Documentation | Exemples d'association et d'intervention, relation collective vs dyade, intégration des estimateurs classiques, vues scientifiques et techniques, erreurs et conditions de reprise. |

Les [headers inspectés](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib) ne contiennent que build_info, core, generated, providers, runtime et shared, pas encore include/tllib/domains. Les primitives FeatureId, ScientificReference, DescriptorEnvelope, FeatureRegistry et ProviderRegistry étudiées dans entities sont des fondations réutilisables à examiner; elles ne fournissent pas un gestionnaire d'instances vivantes. Les dossiers de runtime contiennent registry.hpp et execution_context.hpp. Ne pas détourner une référence scientifique de catalogue pour désigner une relation vivante. La présence d'un mécanisme générique existant ne prouve pas sa pertinence; comparer et proposer simplification s'il n'apporte pas de valeur opérationnelle.

## 6. Dépendances candidates, cas de validation et suite

Besoins à rapprocher de entities et objects : identité d'individu/rôle/objet/ressource, gestion des instances et références, structures composites, propriétés et opérateurs, associations plusieurs-à-plusieurs, activités et preuves, état/version, contexte, mémoire/continuité, accès aux données, concurrence et qualification. Les Cohortes, filiations, générations et cascades peuvent utiliser des vues/relations communes sans être réduites à celles-ci. La constitution, consultation et exécution composent ces mécanismes, pas l'inverse. Les dépendances scientifiques ne sont pas toutes des dépendances de compilation. Une relation peut exister comme instance consultable avant disponibilité de tous ses opérateurs.

Cas à transformer en tests de produit : même acteur dans deux systèmes; plusieurs relations distinctes entre les mêmes participants; relation collective et dyades; requête de relations par objet; une Pratique réutilisée; modification de participant non autorisée; vue de graphe fidèle et matrice projetée non réversible; activité avec effets indépendants; conflit de versions; échec avant publication; effet externe indéterminé; présence des 24 types sans activité effective; croissance de réseau et conservation de filiation. Ces tests ne doivent pas être réduits aux tests de cinq descripteurs.

**Conclusion de première passe :** priorité à une gestion commune réellement opérationnelle des relations et aux opérations spécifiques qui leur donnent leur utilité. La possibilité de conserver des formules, descripteurs ou états opaques est secondaire lorsqu'elle ne sert pas une fonctionnalité. Une solution simple, une adaptation ou une bibliothèque existante peut remplacer une abstraction lourde; préciser comportement, preuves et périmètre de validité plutôt que reproduire littéralement la notation. La seconde passe décidera des interfaces, placements et dépendances communs, des éventuelles révisions des contrats et du découpage des issues. Aucune décision de langage par type, suppression de code, dépendance obligatoire ou modification normative n'est arrêtée.
