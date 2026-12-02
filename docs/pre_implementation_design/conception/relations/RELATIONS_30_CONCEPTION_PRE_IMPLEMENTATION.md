# Relations TL — conception pré-implémentation transversale des 30 relations

**Statut :** conception produit préparatoire, non normative — 1er décembre 2026.  
**Périmètre :** les six relations Entité–Entité, les 24 relations Entité–Objet, leur représentation commune et leur fonctionnement dans un système TL.  
**Livraison :** décisions d'architecture à confronter aux contrats et au code au moment de l'implémentation ; aucune opération scientifique ni test de conformité exécuté par cette étude.

## 1. Autorité et objectif

La théorie reste définie par *Tradition Learning - main.pdf* et par le manuscrit développé *TraditionLearning.pdf*, notamment ``2.11–2.13, 3.11, 3.12 et 3.13.4–3.13.5. Les [mathématiques des Relations](../../../../maths/15-relations/relations.md), les mathématiques des entités et objets, les registres et les handoffs de `tllib-specs` conservent leur autorité. Les études [Entités](../entities/README.md), [Objets](../objects/README.md), [structures collectives](../structures/README.md), [constitution](../CONSTITUTION_ET_FRONTIERES.md) et [parcours D0](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md) sont réutilisées, non réécrites.

L'objectif est de déterminer où résident les instances et leurs informations, comment les relations apparaissent et évoluent, et comment les opérations utilisent plusieurs relations sans duplication ni effet scientifique inventé. Ce document ne définit **aucune nouvelle entité, aucun neuvième objet, aucune équation, aucun seuil ni opérateur TL**.

## 2. Catalogue scientifique et instances : deux niveaux distincts

Le catalogue théorique comprend **30 types de relations**.

**Six types Entité–Entité :** Maître–Disciple ; Maître–plusieurs Disciples ; Maître–Maître ; Disciple–Disciple ; Maître–Communauté ; Disciple–Communauté.

**Vingt-quatre types Entité–Objet :**

| Objet | Relation du Maître | Relation du Disciple | Relation de la Communauté |
|---|---|---|---|
| Message | M–Message | D–Message | C–Message |
| Principes | M–Principes | D–Principes | C–Principes |
| Valeurs | M–Valeurs | D–Valeurs | C–Valeurs |
| Vertus | M–Vertus | D–Vertus | C–Vertus |
| Capacités | M–Capacités | D–Capacités | C–Capacités |
| Compétences | M–Compétences | D–Compétences | C–Compétences |
| Pratique | M–Pratique | D–Pratique | C–Pratique |
| Expérience vécue | M–Expérience vécue | D–Expérience vécue | C–Expérience vécue |

Le manuscrit donne des compositions et fonctions propres à ces relations : **un type partagé n'implique ni anatomie scientifique uniforme ni calcul uniforme**. Le modèle général des relations Communauté–Objet admet des adaptations propres à chaque objet. La relation Maître–plusieurs Disciples possède une composition collective spécifique : elle n'est ni la somme des relations M–D individuelles, ni une Cohorte automatiquement constituée.

Un système réel peut contenir de nombreuses **instances** d'un même type, et certaines relations peuvent demeurer inconnues, non documentées ou scientifiquement non qualifiées. Une instance ne doit pas être confondue avec un identifiant de fonctionnalité `TLC-FC`.

## 3. Formation, existence et évolution des relations

La vie relationnelle ne commence pas à l'appel d'un algorithme d'apprentissage.

- **Avant la qualification :** individus, Communautés, candidatures, objets, ressources et observations peuvent déjà exister. Une association déclarée entre M0 et D0 n'atteste pas automatiquement leur relation scientifique Maître–Disciple.
- **Constitution scientifique :** les conditions propres à la relation doivent être examinées selon les sources et contrats applicables. L'Initiation et les décisions correspondantes ne se déduisent ni d'un identifiant ni d'une mise à jour de modèle.
- **Continuité :** la même relation peut intervenir à plusieurs reprises et évoluer avec le Guidage, les acquisitions, les évaluations et la régulation. Elle n'est pas recréée à chaque intervention.
- **Évolution du réseau :** nouvelles relations, départs, changements de rôle, collaborations, Maîtres-relais, Cohortes, filiations et branches sont possibles sans synchronisation imposée.
- **Limites :** refus, interruption, observation insuffisante ou reconnaissance manquante restent représentables ; ils ne sont pas convertis en états scientifiques normatifs inventés.

Une relation M0–D0 ne devient pas M0–D1 par simple substitution de référence. En revanche, la composition d'une relation collective peut évoluer si ses conditions le permettent, avec conservation de l'histoire pertinente.

## 4. Répartition de l'information : propriétaire logique et références

| Information | Responsable logique | À conserver dans la relation |
|---|---|---|
| Constitution, Mission, Problème | Système TL | Contexte et références pertinentes |
| Identités, rôles, caractérisations, parcours | Entités / acteurs contextualisés | Références des participants et de leurs rôles dans ce rapport |
| Contenus et composantes scientifiques | Chacun des huit objets | Référence à l'instance concernée et composantes **propres à la relation** |
| Rapport scientifique entre participants / objets | Instance relationnelle | Identité de suivi, type, composition spécifique et continuité |
| Intervention, Pratique réalisée, action observée | Activité ou opération concernée | Référence à l'activité, sans copier celle-ci |
| Observations, décisions, résultats, justifications | Preuves et résultats reliés à leur provenance | Références aux preuves pertinentes |
| Datasets, algorithmes, modèles, environnements | Ressources de l'application ou du système selon le cas | Références aux ressources mobilisées, sans en absorber l'état |
| Mémoire, filiation, intégration et Tradition | Mécanismes TL et structures scientifiques concernés | Références aux transmissions et évolutions établies |

Il s'agit de **responsabilités de conception**, pas de nouvelles catégories fondamentales, de tables obligatoires ou de champs à injecter dans les contrats TLC-FC.

En particulier, l'historique informatique d'une activité n'est pas l'objet **Expérience vécue**. Une modification de modèle n'est ni une transformation du Disciple ni la formation d'une Tradition. Les modèles produits peuvent contribuer à résoudre le Problème sans devenir la Tradition.

## 5. Source de vérité des instances : périmètre par système TL

**Décision de conception R-01.** Chaque système TL dispose d'une responsabilité logique de gestion de **ses instances et références** : Mission/Problème associés, rôles participants, objets disponibles, relations, opérations suivies, preuves, structures collectives et liens de continuation.

Cette responsabilité n'implique **ni propriété exclusive** des individus et Communautés préexistants, ni duplication des ressources ou Traditions réutilisées. Une même identité d'acteur peut participer à plusieurs systèmes TL avec des rôles et relations contextualisés. Une application peut contenir plusieurs systèmes TL ; `tllib` n'a pas à gérer toute l'application.

**Décision R-02.** Pour une instance relationnelle dans un système, maintenir **une représentation de référence**, accessible depuis les participants, objets et structures collectives par des références ou vues dérivées, plutôt que des copies autonomes contradictoires.

Une instance relationnelle doit pouvoir distinguer :

1. une **identité de suivi**, indépendante du type théorique et du `FeatureId` ;
2. le **type parmi les 30** ;
3. les **participants ou objets concernés**, avec cardinalités et rôles applicables ;
4. son **contexte** de système et de participation ;
5. la **représentation de ses composantes scientifiques spécifiques**, lorsqu'elles sont disponibles et autorisées ;
6. les **références aux observations, opérations et décisions** qui fondent ses évolutions.

Cette liste décrit une capacité informatique ; elle ne prescrit pas six champs publics ni une forme scientifique identique aux 30 relations.

La **vue en graphe** est utile pour la navigation, les filiations et certains examens collectifs, mais elle ne constitue pas nécessairement la source unique de vérité. Les relations collectives doivent pouvoir garder leur identité propre, sans obliger à créer une base de graphes ou un moteur d'hypergraphes.

## 6. Une activité, plusieurs relations : coordination sans propagation automatique

**Décision R-03.** Une activité de référence peut mobiliser **plusieurs relations**, mais sa provenance n'est enregistrée qu'une fois lorsqu'elle est commune. Chaque effet scientifique conserve son contrat, ses conditions et ses preuves propres.

Déroulement informatique conceptuel, **non phase TL supplémentaire** :

1. Résoudre les références des participants, objets, relations et ressources nécessaires à l'activité.
2. Identifier le ou les **contrats TLC-FC réellement applicables**, leur snapshot, leurs opérandes, conditions et capacités exigées.
3. Exécuter les opérations autorisées par le moteur C++20 et le runtime, avec providers explicites lorsque requis ; conserver les cas `structural_only` ou non résolus sans fausse exécution.
4. Distinguer activité effectuée, résultat informatique externe, observation, conclusion scientifique et modification autorisée.
5. Préparer uniquement les modifications locales appuyées par les résultats et conditions applicables ; rattacher chaque effet à ses instances concernées.
6. Conserver une provenance permettant de reconstruire l'enchaînement des faits sans attribuer un effet à toutes les relations voisines.

L'intervention reçue par D0 peut concerner M0–D0, M0–Pratique et D0–Pratique ; elle ne produit pas automatiquement une évolution des trois. Il n'existe **aucune règle générale de propagation analogue à la rétropropagation** qui puisse remplacer les opérateurs TL définis par la théorie.

Un résultat peut être utilisable comme preuve dans plusieurs examens, sans devenir plusieurs preuves indépendantes et sans garantir leur conclusion.

**Interventions transversales.** Un Disciple expérimenté peut proposer un contenu ou une Pratique à un Disciple d'une autre Cohorte ou Génération sans devenir son Maître. Réutiliser les références d'acteurs, activités et ressources ; le contenu peut être une fonction ou une expression. Une appartenance inconnue n'interdit pas l'exploitation locale d'une contribution accessible sous conditions. Qualifier les relations et l'autorité seulement lorsque leurs conditions sont établies. Voir [Communauté, §5.4](../entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md). Aucun nouvel élément du catalogue des trente relations.

## 7. Cohérence locale, concurrence et effets externes

**Décision R-04 — cohérence locale.** Lorsque plusieurs modifications **internes au même système TL** constituent un résultat indivisible, les vérifier avant de les rendre visibles et les publier de façon cohérente. Une mise à jour partielle ne doit pas présenter une opération complète comme réussie. Cette atomicité est une exigence de conception du stockage/gestionnaire, **pas une propriété déjà fournie par le runtime actuel**.

**Décision R-05 — concurrence.** Permettre des activités simultanées sur des instances indépendantes ; détecter ou prévenir les modifications incompatibles d'une même instance ou de ressources mutables partagées. Un contrôle de version d'instance ou mécanisme équivalent relève de la technique, pas d'une mesure scientifique de maturation. Pas de verrou global imposé à tous les Disciples.

**Décision R-06 — frontières externes.** Une transaction locale n'annule pas un entraînement, un fichier modifié ou un effet chez un provider. En cas d'issue externe indéterminée, conserver les références nécessaires à la réconciliation ; ne pas répéter aveuglément une activité potentiellement déjà réalisée. Le runtime courant prévoit notamment le diagnostic `OUTCOME_INDETERMINATE` après certains appels externes interrompus.

L'implémentation devra choisir explicitement où réside la persistance et quels moyens fournissent ces garanties (mémoire, stockage de l'application, adaptateur). **Aucune base de données, aucun event sourcing, aucune transaction distribuée ni aucun ordonnanceur global ne sont prescrits ici.**

## 8. Cas concret : trois Disciples, une Mission ouverte

**Mission illustrative :** rechercher des moyens d'estimer les prix des parcelles de la population `P` de Lubumbashi. Une source contient 1 000 observations ; elle n'est pas `P`. Le Maître M0 peut ignorer la solution finale.

- **D0 :** unité d'apprentissage utilisant, par exemple, une Pratique de régression affine avec descente de gradient ;
- **D1 :** unité d'apprentissage utilisant une Pratique de résolution par moindres carrés ;
- **D2 :** unité d'apprentissage utilisant une Pratique de régression robuste.

Ces Pratiques peuvent être définies, adaptées, exécutées et évaluées distinctement. La régression affine désigne une famille de modèles ; les moindres carrés sont une méthode possible d'estimation. **D0, D1 et D2 ne sont pas trois modèles par définition** : une unité d'apprentissage peut exploiter plusieurs modèles et plusieurs unités peuvent partager une ressource.

M0 peut mobiliser un Message, un Principe de monotonie contextualisé, des Pratiques et d'autres objets pour guider chaque Disciple. Les relations pertinentes existent ou se qualifient selon leurs conditions, indépendamment d'un `fit()`. Les niveaux de design **Initié, Apprenti et Accompli** décrivent la caractérisation du Disciple, sans remplacer les sept phases scientifiques ni constituer un mécanisme automatique de promotion.

Une Cohorte peut se former selon sa propre définition ; un Disciple peut contribuer, être reconnu comme Maître-relais et transmettre à d'autres. Filiations, Générations et Cascades réutilisent les références des participants, relations et transmissions ; elles ne se déduisent pas d'un simple nombre d'itérations ou d'arêtes. Plusieurs modèles et contributions peuvent aider à atteindre une solution ; la **Tradition** reste l'héritage scientifique vivant, intégré, évolutif et transmissible.

## 9. Complétude : couverture théorique et fonctionnement effectif

Le théorème du manuscrit (`3.12) concerne la **complétude d'une architecture de transmission**, dont les 24 relations Entité–Objet doivent former des interactions documentées et fonctionnelles permettant la régénération. Il distingue les complétudes **horizontale, verticale et fonctionnelle**.

Ne pas confondre :

- le **catalogue** des 30 types, défini par la théorie ;
- la **connaissance partielle** des instances dans un système en cours de constitution ;
- l'**effectivité scientifique** des relations et cycles, qui demande des conditions et preuves appropriées.

L'absence d'une instance déclarée à l'initialisation ne démontre pas, seule, l'impossibilité d'une architecture relationnelle complète ; inversement, 24 cases renseignées ou un graphe connecté ne démontrent pas la complétude scientifique. Les exigences du théorème ne sont pas abaissées pour faciliter la constitution du système. Les situations de rupture, de relation faible ou de cycle interrompu ne sont diagnostiquées que par des mécanismes autorisés.

## 10. Raccordement aux fondations réelles de tllib

État vérifié dans `tllib/main` à la date de cette étude :

- `include/tllib/core/identity.hpp` : `FeatureId`, `DomainId`, versions et statuts ; **pas** les identifiants de M0/D0 ou de leurs relations.
- `include/tllib/shared/contracts.hpp` : `ScientificReference` pour les **sources scientifiques**, `ReferenceCollection`, `OpaqueValue`, `Traceability` et `DescriptorEnvelope` ; ne pas détourner `ScientificReference` en identifiant d'acteur vivant.
- `include/tllib/runtime/registry.hpp` : `Invocation`, handlers, registry, dispatch et contrôle des statuts `executable` / `conditionally_executable` / `structural_only`.
- `include/tllib/runtime/execution_context.hpp` et `include/tllib/providers/provider.hpp` : contexte explicite, concurrence/cancellation et providers qualifiés.
- [Contrat produit de tllib](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) et [Architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) : moteur scientifique C++20 unique, API C++ et Python, composition avant héritage profond, diagnostics structurés.

**Écart de produit à traiter :** ces fondations ne fournissent pas encore, dans les interfaces vérifiées, le gestionnaire des instances vivantes ni la publication atomique de modifications multirelationnelles. Les introduire seulement dans le périmètre nécessaire, sans second moteur, nouvelle sémantique ou duplication des contrats partagés.

Le [registre du domaine 15](../../../../registry/domain-progress/relations/domain-status.yaml) indique **cinq fonctionnalités en préparation**, avec réserves et sans contrats/IR générés pour ce domaine. Ce périmètre n'épuise pas les **30 types théoriques**. La correspondance `type de relation → fonctionnalité(s) TLC-FC` doit être recherchée dans les domaines concernés et leurs handoffs ; aucune correspondance 1:1 n'est présumée.

## 11. Vérifications à préparer avant acceptation du code (non exécutées)

| Cas ciblé | Attendu informatique / scientifique |
|---|---|
| Individu et Communauté préexistants | Réemploi de références sans nouvelle entité TL automatique |
| Un même acteur dans deux systèmes | Identité préservée ; rôles et relations contextualisés |
| Candidat non admis | Tentatives/observations conservées ; aucune admission fictive |
| Trois Disciples, trois Pratiques | Identités scientifiques indépendantes des algorithmes et modèles |
| Une Pratique réutilisée par plusieurs Disciples | Objet de référence conservé ; configurations et réalisations distinguées |
| M0–D0 et M0–plusieurs Disciples | Relations individuelle et collective distinctes ; aucune Cohorte implicite |
| Une intervention concernant trois relations | Une provenance commune ; effets qualifiés séparément |
| Contrat `structural_only` | Représentation possible ; aucune exécution scientifique déclarée |
| Modification locale multirelationnelle en échec | Aucune publication partielle prétendument réussie |
| Deux opérations concurrentes sur la même relation | Conflit détecté ou coordonné sans perte silencieuse |
| Effet externe indéterminé | Diagnostic et réconciliation ; aucune annulation fictive |
| Disciple devenu Maître-relais | Continuité d'identité et de filiation ; pas de Génération automatique |
| Graphe connecté ou 24 relations déclarées | Aucune conclusion automatique de complétude |
| API C++ / Python | Parité des comportements applicables au même moteur C++20 |

Ces tests n'ont pas été exécutés dans cette étude et ne remplacent pas les oracles de conformité des fonctionnalités scientifiques.

## 12. Décisions consolidées et questions restant au code

**Décisions R-01 à R-06 :** gestion logique par système TL ; une représentation de référence par instance relationnelle ; provenance commune pour les opérations multirelationnelles ; cohérence des modifications locales ; concurrence maîtrisée ; distinction entre effets locaux et externes. Elles constituent le **design de travail produit**, non de nouveaux contrats scientifiques.

**Questions techniques à trancher en examinant l'implémentation :**

1. Format minimal et durée de vie des **identifiants d'instances**, et règles de partage/référence entre systèmes TL.
2. Interface de lecture et de modification cohérente des relations, adaptée au stockage effectivement retenu.
3. Raccordement des types et de leur anatomie propre aux **handoffs TLC-FC disponibles**, sans forcer un schéma uniforme.
4. Garantie locale de publication, gestion des conflits et réconciliation externe sans élargir `tllib` à l'application complète.

**Conclusion :** le système de relations doit être un **réseau scientifique typé, évolutif et contextualisé**, fondé sur les 30 relations de la théorie. Sa gestion informatique partage les identités, références et preuves ; ses effets scientifiques restent régis par les contrats propres aux relations et aux opérations. La prochaine action n'est pas de réécrire la théorie, mais d'implémenter progressivement ces responsabilités sur les fondations réelles de `tllib` et de les tester.
