# Communauté — conception pré-implémentation consolidée pour `tllib`

**Projet :** Tradition Learning Community — `tllib`  
**Date :** 30 novembre 2026  
**Statut :** étude de conception consolidée, non normative ; aucune modification des mathématiques, des contrats scientifiques ou du moteur  
**Périmètre :** nature et constitution de la Communauté, acteurs préexistants, caractéristiques, relations, populations partiellement connues, rôles, appartenances, cohortes, générations, branches, fonctionnement, mémoire, reconnaissance, représentation computationnelle et conformité.  
**Résultat :** décisions de conception et scénarios de tests **à réaliser** ; aucun apprentissage TL, calcul scientifique communautaire ni test de conformité n'est attesté par ce texte.

## 0. Autorité, existant et frontières

1. **Manuscrit principal :** *Tradition Learning - main.pdf*, chapitre 3, §§3.22–3.31 : fonctions, trois plans, conditions CC1–CC4, types de Communautés, anatomie, axiomes C1–C4, invariants, mathématiques, dynamiques, cycle de vie et interactions. Le manuscrit reste l'autorité théorique.
2. **Manuscrit développé :** *TraditionLearning.pdf*, §§1.22–1.31, et chapitres 15–17 pour Initiation, Imprégnation et Guidage.
3. **Mathématiques du dépôt :** [`maths/02-community/community.md`](../../../../maths/02-community/community.md). Les équations et leurs conditions conservent leur sens et leur autorité.
4. **Registre et contrats :** [état du domaine](../../../../registry/domain-progress/community/domain-status.yaml), [readiness](../../../../registry/domain-progress/community/readiness.yaml) et handoffs [COMMUNITY-001](../../../../handoff/features/TLC-FC-02-COMMUNITY-001/README.md), [003](../../../../handoff/features/TLC-FC-02-COMMUNITY-003/README.md), [004](../../../../handoff/features/TLC-FC-02-COMMUNITY-004/README.md), [005](../../../../handoff/features/TLC-FC-02-COMMUNITY-005/README.md), [006](../../../../handoff/features/TLC-FC-02-COMMUNITY-006/README.md), [007](../../../../handoff/features/TLC-FC-02-COMMUNITY-007/README.md), [008](../../../../handoff/features/TLC-FC-02-COMMUNITY-008/README.md) et [009](../../../../handoff/features/TLC-FC-02-COMMUNITY-009/README.md).
5. **Conception voisine :** [Maître individuel](MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Disciple individuel](DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [constitution et frontières](../CONSTITUTION_ET_FRONTIERES.md), [Mission et portée](../MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md), [Mission mathématique](../MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md), [six travaux immobiliers](../EXERCICES_PARCELLES_SIX_FAMILLES_11_ELEMENTS.md) et [huit objets](../objects/README.md).
6. **Produit à réutiliser :** dépôt [`tllib`](https://github.com/Tradition-Learning-Community/tllib) : `docs/v1/PRODUCT-CONTRACT.md`, `ARCHITECTURE.md`, `FOUNDATION-BEFORE-DOMAINS.md`, les headers C++ de `core`, `shared`, `runtime` et les tests correspondants.

**Règle de lecture :** « décision C » signifie **décision de conception de ce document**, distincte des axiomes scientifiques **C1–C4** et des conditions de constitution **CC1–CC4** du manuscrit. Aucune décision de design ne devient un nouveau théorème, seuil, opérateur ou objet TL.

## 1. Nature de l'entité et primauté des acteurs préexistants

### 1.1. Une entité collective, pas une collection de modèles

**Décision C-D1 — La Communauté est l'entité collective scientifique de TL.** Elle possède une réalité, des relations, des propriétés émergentes, une histoire, une mémoire, une capacité de régulation et une continuité propres. Elle ne se réduit ni à la somme des individus ni à une collection informatique.

Trois fonctions théoriques sont conservées :

| Fonction | Rôle dans TL | Ce qu'elle ne prouve pas seule |
| --- | --- | --- |
| **Structurale** | Milieu relationnel dans lequel peuvent se développer des relations Maître–Disciple et des transmissions | Un organigramme ne prouve pas la cohésion scientifique |
| **Validation** | Reconnaissance, légitimation et régulation selon les conditions communautaires | Un vote, un score ML ou une approbation déclarée ne prouvent pas la validation TL |
| **Continuité** | Mémoire, identité collective et persistance de la Tradition à travers les changements de participants | Un stockage persistant ne prouve pas la continuité scientifique |

La théorie distingue également trois plans : **ontologique** (existence et propriétés collectives), **fonctionnel** (régulation, coordination, différenciation des rôles) et **relationnel** (réseau d'interactions et liens intergénérationnels).

L'analogie d'une « école » est utile uniquement pour illustrer un parcours de Maître et de Disciples au sein d'un milieu plus large. **La Communauté n'est ni l'école seule ni seulement ce qui se trouve à l'extérieur de l'école.** Elle peut comprendre des participants au parcours TL et des membres qui n'y participent pas.

TL ne devient pas un cadre multi-agents : un Maître, un Disciple ou une Communauté n'est pas automatiquement un modèle IA, un agent autonome, un service, un processus ou un notebook. Une même ressource informatique peut soutenir plusieurs activités TL.

### 1.2. L'individu comme unité de suivi antérieure aux rôles

**Décision C-D2 — L'individu est une unité identifiable d'existence, de caractérisation et de participation dans la conception informatique, non une quatrième entité fondamentale TL.**

Les trois entités scientifiques restent **Maître, Disciple, Communauté**. « Individu » désigne ici l'acteur sous-jacent dont l'identité doit pouvoir se maintenir à travers les rôles, appartenances et apprentissages. Cette notion ne présuppose pas une personne humaine dans toute réalisation computationnelle de TL, ni l'identité d'un acteur avec un modèle IA.

Un acteur peut préexister à M0, à la Mission, à l'Initiation et même au système TL considéré. Il peut avoir une histoire, des acquis, des orientations, des convictions, des dispositions et des relations. Ces informations peuvent être inconnues ou partiellement connues.

| Réalité | Distinction |
| --- | --- |
| **Individu / acteur** | Identité et caractéristiques préexistantes, réutilisables |
| **Membre de C0** | Relation d'appartenance à une Communauté, sous les conditions applicables |
| **Candidat Disciple** | Individu considéré pour l'Initiation, sans admission automatique |
| **Disciple D0** | Unité scientifique d'apprentissage constituée selon les conditions TL |
| **Maître M0** | Unité scientifique de maîtrise et de guidage qualifiée selon ses conditions |
| **Ressource / modèle IA** | Moyen technique ou réalisation éventuelle, sans rôle scientifique attribué automatiquement |

Porter une Mission ne suffit pas à devenir Maître ; adhérer à une Mission ne suffit pas à devenir Disciple. La continuité d'un identifiant informatique ne démontre pas, à elle seule, l'invariant d'identité scientifique prévu par la théorie.

### 1.3. Caractéristiques initiales, orientations et archétypes

**Décision C-D3 — Des caractéristiques descriptives peuvent être connues avant l'attribution d'un rôle TL.**

Un acteur peut présenter des traits analytiques, intuitifs, pragmatiques, affectifs ou comportementaux ; il peut conserver certaines convictions, chercher à innover ou combiner les deux. **Conservateur de quoi ? Innovateur à l'égard de quoi ?** L'orientation dépend de son objet et de son contexte ; elle n'impose ni adhésion, ni résistance, ni comportement algorithmique.

La conception consolidée du Disciple distingue :
- niveau de design : **Initié, Apprenti, Accompli** ;
- orientation de design : **Innovateur, Conservateur, Hybride** ;
- archétype de design : **Analyste, Intuitif, Pragmatique, Émotif, Volontaire, Visionnaire**, avec des mélanges possibles.

Ces axes ne deviennent pas une taxonomie scientifique universelle des individus : les niveaux concernent le Disciple ; les orientations et traits préexistants restent des descriptions tant que leur qualification TL n'est pas établie. La théorie du Disciple conserve indépendamment ses **cinq types purs et hybrides**. Aucun mapping automatique entre ces catégories n'est décidé ici.

Une caractéristique communautaire n'est pas imputée à tous les membres. Une description psychologique, statistique ou sociale ne devient pas automatiquement une **Valeur, Vertu, Capacité ou Compétence** au sens scientifique de TL.

## 2. Constitution et composition de la Communauté

### 2.1. Le collectif peut préexister à la Mission

**Décision C-D4 — Distinguer l'existence du milieu collectif, sa représentation et sa qualification comme Communauté TL.**

Un collectif peut exister avant l'arrivée du Maître, avant la Mission qu'il porte et avant que des Disciples soient constitués. La Mission particulière de M0 n'est pas nécessairement la Mission de toute la population. Des membres peuvent soutenir M0, le contester, l'ignorer ou rejoindre une activité ultérieurement.

Cependant, **partager une langue, une région, un comportement ou une pratique ne suffit pas à prouver qu'un groupe satisfait les conditions scientifiques d'une Communauté TL**. Le collectif représenté et la qualification théorique restent distincts.

La théorie distingue des Communautés **de transmission, rituelles, d'apprentissage, épistémiques et hybrides**. Ce sont des types théoriques, non cinq classes C++ imposées ni cinq phases successives.

### 2.2. La population n'est pas un inventaire obligatoire

**Décision C-D5 — La population des acteurs peut être connue exhaustivement, partiellement ou principalement par des propriétés collectives.**

L'espace scientifique des acteurs est noté \(\mathcal A\). Un inventaire partiel représente **notre connaissance** de cet espace, et non une Communauté « incomplète » par nature. Une population non entièrement inventoriée n'est pas, pour cette raison, mathématiquement indénombrable.

**Représentation légère de la population et mobilisation à la demande.** Une Communauté dont la population connue ou estimée compte mille individus n'a pas à matérialiser mille instances d'acteurs. Une seule représentation de C0 peut conserver les caractéristiques collectives disponibles, la portée du décompte, les relations et les références pertinentes. Seuls les individus dont l'identité ou l'intervention devient utile sont résolus ou représentés individuellement ; les autres demeurent dans la population non énumérée. Cette économie de représentation est un choix informatique, non une réduction de l'espace scientifique \(\mathcal A\) aux seuls individus instanciés.

Distinguer quatre actes : **résoudre** un membre déjà identifié, **sélectionner** un membre ou un candidat selon les informations disponibles, **constituer une représentation individuelle** lorsqu'elle est nécessaire, et **retirer effectivement** un membre de C0. Les trois premiers ne diminuent pas le nombre de membres : un individu qui devient Disciple ou Maître peut rester dans sa Communauté. Seul un véritable départ modifie l'appartenance et, si le décompte était exact et actualisé, l'effectif correspondant. Un individu synthétique produit par une procédure externe explicite est un individu hypothétique, pas la découverte d'un membre réel inconnu ni une attribution automatique de traits collectifs.

Exemple conceptuel non normatif : `c0 = Communaute(population=1000)`, puis `i17 = c0.resoudre_individu(reference="i17")` ne crée pas 999 autres objets et laisse la population à 1000 ; une éventuelle Initiation de `i17` n'est pas une sortie de C0. Ces appels illustrent des responsabilités, **pas une API tllib déjà décidée**. Les traits partagés par C0 peuvent contraindre une sélection ou une génération hypothétique, mais ne déterminent pas automatiquement l'identité ou toutes les propriétés d'un individu.

La théorie prévoit notamment des membres selon engagement et fréquence de participation, des rôles communautaires et des sous-communautés. Ces qualifications ne doivent pas être décidées à partir de seuils inventés par `tllib`.

Un acteur peut :
- appartenir à une ou plusieurs Communautés ;
- participer à une activité sans appartenir à la Communauté d'accueil ;
- quitter une Communauté ou y revenir ;
- devenir candidat, Disciple, Maître-relais ou exercer plusieurs rôles selon les conditions et contextes scientifiques ;
- être reconnu ou non par des acteurs distincts, sans que cela implique la reconnaissance de toute la Communauté.

### 2.3. Population de la Mission et population communautaire

**Décision C-D6 — Ne pas confondre les populations.**

La Mission peut être représentée conceptuellement par \(\operatorname{Mission}=(E,P)\) dans les études de conception : \(P\) est la population des **unités ou situations visées**. Pour l'estimation immobilière, il peut s'agir de **parcelles** ; pour C0, la population est constituée **d'acteurs**. Un fichier de 10 000 parcelles ne représente donc pas 10 000 membres communautaires. Un même système TL peut relier plusieurs Communautés à une Mission, et une même Communauté peut prendre part à plusieurs Missions distinctes.

## 3. Anatomie mathématique conservée

### 3.1. Huit-uplet théorique

La théorie définit :

\[
\mathcal C=(\mathcal A,\mathcal R,\mathcal V_c,\mathcal N,\mathcal T,\mathcal M,\mathcal E,\mathcal G).
\]

**Décision C-D7 — Conserver l'intégralité de la structure scientifique, sans la remplacer par une liste ou un graphe.**

| Composante | Référence théorique et responsabilité de conception |
| --- | --- |
| \(\mathcal A\) — acteurs | Espace structuré des participants ; références d'acteurs et qualification des appartenances |
| \(\mathcal R\) — relations | Réseau d'interactions ; portée, poids et relations observées à distinguer du réseau théorique |
| \(\mathcal V_c\) — Valeurs collectives | Système collectif ; ne pas le réduire à la moyenne des Valeurs déclarées par les membres |
| \(\mathcal N\) — narratif | Espace de récits et de continuité symbolique dans la théorie ; pas un simple fichier texte |
| \(\mathcal T\) — transmission | Système/opérateurs de transmission théoriques ; ne pas assimiler à un appel réseau ou à une copie |
| \(\mathcal M\) — mémoire collective | Mémoire vivante et reconstructive ; distincte d'un historique brut ou d'un checkpoint |
| \(\mathcal E\) | Composante de l'anatomie complète à préserver selon sa source ; ne pas inventer sa structure de données ou ses opérandes |
| \(\mathcal G\) — identité collective | Générateur et dynamiques d'identité prévus par le manuscrit ; aucune fonction numérique par défaut |

L'anatomie de la Communauté **n'est pas** la liste des huit objets fondamentaux TL. Le système de légitimité \(\mathcal L\) figure par ailleurs dans le développement théorique de la Communauté ; il ne doit pas être traité comme un neuvième terme substitué arbitrairement au huit-uplet.

### 3.2. Le graphe, représentation relationnelle et non totalité

La source définit la composante relationnelle comme un graphe pondéré :

\[
\mathcal R=(V,E,W,\Phi),\qquad V=\mathcal A,\quad E\subseteq V\times V.
\]

Un graphe peut représenter certaines interactions, affinités, relations de soutien, d'enseignement, de contestation ou de validation selon les définitions et opérandes disponibles.

**Il ne remplace pas** les Valeurs collectives, la mémoire, la transmission, le système de légitimité ou les autres composantes de C0. Deux Communautés peuvent posséder un graphe de même forme et des caractéristiques collectives différentes.

Un graphe observé peut être un **sous-graphe partiel** du réseau théorique. Une arête non observée n'est pas automatiquement absente. L'absence d'une arête observée et la preuve de son inexistence sont deux informations différentes.

Aucun stockage obligatoire en base graphe, aucune matrice dense et aucune liste de nœuds exhaustive ne sont imposés à l'application. L'implémentation devra choisir les représentations nécessaires aux opérations effectivement autorisées.

### 3.3. Conditions, axiomes, invariants et temporalité

Le manuscrit pose **quatre conditions nécessaires de constitution**, distinctes des axiomes :

| Condition du manuscrit | Nature scientifique | Limite d'une observation partielle |
| --- | --- | --- |
| **CC1 — Cohésion minimale** | Connectivité algébrique du réseau relationnel, selon son seuil défini | Un sous-graphe connecté ne prouve pas la connectivité du réseau total |
| **CC2 — Normes et Valeurs partagées** | Noyau collectif et projections des acteurs sur les Valeurs communes | Quelques déclarations individuelles ne prouvent pas le noyau collectif requis |
| **CC3 — Capacité de transmission** | Opérateur de transmission avec les propriétés théoriques exigées | Un Message émis ou une Pratique réalisée ne démontre pas la conservation/transformation prescrite |
| **CC4 — Continuité intergénérationnelle** | Dynamique de préservation de l'identité collective à travers les changements | Une archive ou un seul instantané ne prouve pas la dynamique |

La source définit aussi les **axiomes C1–C4** (Valeurs partagées, connectivité, mémoire collective active, validation collective), les **invariants éthique, de transmission et relationnel**, les dynamiques temporelles, les crises et les cycles **fondation, consolidation, maturité, transformation/déclin, états dégénérés**.

Les constantes, mesures, seuils, domaines et conditions sont ceux de la théorie et des contrats applicables. Ce document **n'en fixe aucun nouveau** et ne prétend pas démontrer à nouveau les théorèmes du manuscrit.

## 4. Qualification sous connaissance partielle

### 4.1. Ce que signifie « qualifier »

**Décision C-D8 — Une structure déclarée n'est pas une Communauté TL scientifiquement qualifiée.**

La constitution logicielle peut représenter C0 et ses informations disponibles ; la qualification scientifique est une opération distincte, soumise aux conditions du manuscrit et à un contrat exécutable applicable.

Pour instruire une qualification, la conception prévoit de conserver :
- la **condition théorique visée** et sa référence ;
- les **opérandes connus**, leur provenance et les éventuels handles opaques ;
- la **portée** : acteur, sous-groupe, réseau observé, collectif entier ou portée non établie ;
- la **période ou contexte** de l'observation lorsque pertinent ;
- les **limites et éléments manquants**, sans les transformer en zéros ou en absences ;
- la **preuve ou l'évaluation scientifique**, uniquement si un contrat l'autorise.

Une condition peut, du point de vue de l'étude, être **établie**, **réfutée** ou **indéterminée** ; ces mots qualifient **la disponibilité des preuves**, pas trois nouveaux statuts normatifs de `tllib-specs`.

### 4.2. Contre-épreuves de qualification

| Fait disponible | Conclusion admissible | Conclusion non admissible |
| --- | --- | --- |
| Trois membres de C0 se connaissent | Certaines relations entre ces acteurs sont connues | Tout C0 est connecté |
| Un membre ne possède aucune relation **observée** | Les observations disponibles sont incomplètes | Ce membre est scientifiquement isolé |
| Deux membres partagent une Valeur déclarée | Cette convergence locale est rapportée | Tous les membres partagent cette Valeur au sens de CC2 |
| Une transmission réussit entre M0 et D0 | Une activité ou un résultat local est observé | CC3, l'invariant de transmission et la continuité de C0 sont prouvés |
| Un graphe complet, des opérandes et preuves valides sont fournis | La condition correspondante peut être examinée lorsqu'un contrat le permet | L'examen est autorisé si le feature reste `structural_only` |
| La cohésion réelle reste inconnue | Qualification scientifique non déterminée dans cette étude | C0 est inexistante ou nécessairement non conforme |

La représentation d'une population partiellement connue n'exige pas d'inventer un « score de représentativité ». L'application peut fournir des éléments de preuve de portée collective sans fournir la liste intégrale des membres, **si leur autorité et les opérations autorisées le permettent**. Cette possibilité de design n'établit aucune nouvelle méthode scientifique d'inférence.

### 4.3. Critère de sortie de la qualification

**Décision C-D9 — La preuve de conformité scientifique et le résultat de constitution structurelle ne peuvent pas être confondus.**

Une interface structurelle peut confirmer que le descripteur de C0, ses références et ses valeurs opaques sont bien formés. Elle **ne peut pas** confirmer que CC1–CC4 sont satisfaites si le handoff n'autorise pas leur évaluation. L'absence d'une preuve ou d'un provider compatible ne doit jamais entraîner une qualification positive par défaut.

## 5. Fonctionnement de C0 avec M0, D0 et les acteurs non Disciples

### 5.1. M0 et D0 restent des rôles scientifiques

**Décision C-D10 — Les rôles ne doivent pas être identifiés aux ressources.**

Le Maître est l'unité de maîtrise, de transmission et de guidage ; le Disciple est une unité d'apprentissage et de transformation. Leur exercice dans un système TL dépend des conditions correspondantes. Un acteur peut exercer ces rôles successivement et, lorsque les conditions le permettent, continuer à apprendre tout en transmettant.

La Communauté accueille les relations pertinentes, sans que tous ses membres deviennent automatiquement Disciples, Maîtres ou participants de la Mission. Les rôles communautaires généraux du manuscrit ne sont pas tous des entités scientifiques TL.

### 5.2. Initiation, Imprégnation et Guidage

**Décision C-D11 — Les caractéristiques et interactions préexistantes peuvent intervenir dans l'apprentissage sans effet scientifique automatique.**

- **Initiation :** discernement réciproque ; l'individu préexistant peut examiner le Maître et sa Mission, résister, questionner et choisir de ne pas s'engager. L'admission exige les conditions scientifiques applicables.
- **Imprégnation :** exposition à un cadre pratique et à des situations, observation, résonance sélective en fonction de l'histoire et des dispositions de D0 ; l'exposition ne prouve pas une acquisition.
- **Guidage :** interventions de M0, questionnements, corrections et feedback ; des membres de C0 non Disciples peuvent apporter des contre-exemples ou contributions. Une objection ou un message reçu ne prouve pas la transformation de D0.

La présence d'un acteur non Disciple ne crée pas une relation Maître–Disciple avec lui. L'observation d'une contribution ne présume pas sa reconnaissance communautaire ou son intégration à la Tradition.

### 5.3. Reconnaissance, conflit et continuité

**Décision C-D12 — Ne pas transformer la Communauté en validateur automatique.**

C0 peut soutenir, examiner, reconnaître ou contester des contributions et des rôles suivant ses procédures et conditions. Un vote majoritaire, une amélioration de l'erreur de prédiction ou une popularité ne constituent pas par défaut la légitimité scientifique du Maître ou la maturation du Disciple.

**Régulation collective et rôle du développeur.** Dans un apprentissage classique, le développeur choisit et ajuste souvent lui-même les expériences, modèles et paramètres. Dans TL, les moyens de coordination, d'examen, de soutien, de régulation et de reconnaissance peuvent être mobilisés au sein de C0, selon les conditions scientifiques et les capacités du système, sans callback manuel du développeur à chaque intervention. C0 n'est ni le développeur, ni une simple classe « administrateur », ni un ordonnanceur d'entraînement ; ses interventions peuvent mobiliser des fonctions, évaluations et ressources classiques sans que ces dernières deviennent automatiquement des opérations TL.

L'historique peut distinguer une contribution **proposée**, **examinée**, **reconnue** et **effectivement intégrée**, sans créer une chaîne d'états scientifiques obligatoires ni décider des règles de passage entre eux.

Les conflits internes, les départs, les ruptures, la fragmentation et les crises appartiennent aux dynamiques étudiées dans la théorie ; l'implémentation ne doit pas supprimer rétroactivement les identités ou observations lorsque C0 change.

**Conseil des anciens.** Le manuscrit développé (§22.4.4) prévoit notamment conseil, accompagnement du nouveau Maître et feedback ; les [mathématiques de la fidélité au noyau invariant](../../../../maths/35-fidelity-to-invariant-core/fidelity-to-the-invariant-core.md) distinguent consultation des anciens, référence aux Artefacts validés, retour communautaire et auto-évaluation. Le Conseil est une instance de la Communauté concernée, pas une quatrième entité ni une copie de C0. Rattacher les personnes/unités reconnues, la portée de leurs rôles, les consultations, avis, décisions et preuves aux identités et relations existantes. Sa composition peut évoluer ; la bibliothèque ne nomme pas automatiquement des anciens à partir de l'âge, de l'ancienneté d'un modèle ou d'un score. La consultation d'un ancien n'est pas à elle seule une validation communautaire ou un arbitrage autorisé. Conserver les avis divergents et les conditions propres aux opérations. Si le Conseil est absent ou vide, ne pas produire une valeur neutre fictive pour un calcul qui exige ses membres (la source signale le dénominateur nul). Pas de quorum ou de mode de vote inventé. Voir aussi [Cascade](../structures/CASCADE_TRANSMISSION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md) pour le rôle dans la filiation et la régulation des branches.

### 5.4. Interventions ponctuelles et instances communautaires — design computationnel

**Fondement.** Le manuscrit développé (§§1.24.1 et 1.24.3, pp. 84–85 imprimées) distingue rôles fonctionnels (Master, Senior Disciple, Junior Disciple, Novice, Elder, Administrator, Supporter), sous-communautés aux appartenances éventuellement chevauchantes et sous-graphes d'enseignement, de soutien et d'amitié. Les §§3.15.2 et 3.15.6 (pp. 418–421) distinguent le Conseil des anciens du système de régulation de la Cascade ; §20.3.1 (p. 664) distingue pairs, anciens, jury et assemblée ; §22.4.4 (p. 692) décrit conseil, accompagnement, feedback et ressources. Voir [domaine 02](../../../../maths/02-community/community.md) et [domaine 17](../../../../maths/17-cascade-transmission/cascade-transmission-system.md). Le design suivant concrétise ces possibilités sans redéfinir les rôles.

#### 5.4.1. Entraide et transmission transversale

**Décision C-D18 — Une intervention pédagogique n'impose pas une filiation.** D0, Disciple expérimenté de première génération, peut aider D4, Disciple de troisième génération formé par M2, dans un domaine qu'il maîtrise. D0 conserve son rôle ; D4 reste Disciple de M2. La réciproque est possible : la génération ne détermine pas une supériorité universelle. Le Conseil n'est pas un passage obligé pour un échange local. Le système doit permettre de faire circuler les acquis, et non seulement d'enregistrer des relations.

| Activité | Réalisation informatique candidate |
| --- | --- |
| Conseil sur une propriété | Expression mathématique ou référence vers un Principe contextualisé |
| Présentation de connaissances | Discours mobilisant les sources classiques, exemples ou résultats |
| Démonstration | Fonction, modèle ou opération observable |
| Orientation vers des observations | Sélection, vue ou itérateur sur une source existante |
| Proposition de méthode | Fonction, référence à une Pratique ou configuration exploitable |
| Contribution à un travail commun | Activité et accès autorisé aux ressources partagées |
| Consultation d'un ancien | Demande adressée à l'acteur et réponse contextualisée |
| Arbitrage ou reconnaissance institutionnelle | Instance, question, éléments examinés, décision et conditions applicables |

Une intervention n'exige pas huit objets renseignés ni un modèle par intervenant. Comme dans le [design du Principe](../objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), préférer le contenu effectivement exploitable à la transcription littérale de toute l'anatomie en champs obligatoires. Une fonction peut porter un moyen d'apprendre, une expression ou une proposition ; elle n'est pas automatiquement un Maître, un Disciple ou un opérateur scientifique.

#### 5.4.2. Composition informatique minimale

Le contenu (expression, fonction, données, résultat ou référence à une Pratique) est la partie opératoire. Une enveloppe légère rattache ce contenu à son usage ; elle n'est pas un objet scientifique supplémentaire.

| Responsabilité | Forme privilégiée |
| --- | --- |
| Auteur et destinataires | Références vers les acteurs connus ; rôle/appartenance seulement si établis |
| Sujet | Référence à l'activité, difficulté, Mission ou ressource pertinente |
| Contenu | Callable, expression ou référence vers un moyen existant |
| Contexte et provenance | Conditions d'utilisation, activité d'origine et versions nécessaires |
| Autorité éventuelle | Référence à une relation, décision ou instance compétente, seulement si nécessaire |
| Effets | Références aux réceptions, réalisations et observations effectivement disponibles |

Utiliser les fonctions Python/C++, les références de ressources et les activités existantes. Une interaction locale synchrone peut être un appel de fonction contextualisé ; un échange différé peut nécessiter un descripteur et des références persistantes. Le JSON, une structure C++, un dictionnaire ou un handle sont des formes de réalisation possibles, pas une définition scientifique. Pas de hiérarchie de classes obligatoire par type de conseil ni de bus distribué imposé.

#### 5.4.3. Exemple concret : D0 aide D4 sur les parcelles

Dans notre expérience synthétique, accès routier R et indice parasite P sont initialement confondus. D0 a découvert que les cas où R diffère de P peuvent contribuer à les distinguer. Il transmet une méthode de sélection, plutôt que d'entraîner un second modèle ou de donner toutes les réponses.

```python
def observations_discriminantes(observations):
    return observations[observations["route"] != observations["proxy"]]

# D4 reçoit cette fonction et dispose d'une table compatible.
candidats = observations_discriminantes(pool_accessible_a_D4)
# Il peut ensuite mobiliser les candidats dans une Pratique,
# en utilisant les labels et les moyens d'apprentissage disponibles.
```

Cet exemple Python ordinaire (non exécuté ici) illustre une proposition effectivement exploitable. Les colonnes et observations doivent être accessibles ; les labels ne sont pas créés par la sélection. D4 peut comparer les résultats, compléter la sélection, réexaminer le conseil ou ne pas l'utiliser. La méthode est contextualisée et ne garantit ni causalité ni gain. D0 peut contribuer directement à un calcul partagé si les droits et conditions le permettent.

Pseudocode d'interfaces candidates, **non API publiée** :

```text
conseil = proposer(D0, D4, contenu=ref(observations_discriminantes),
                  contexte=ref(investigation_route_proxy))
activite = D4.mobiliser(conseil, ressource=ref(pool_accessible))
realiser(activite, moyens_existants_de_D4)
```

Ce ne sont pas trois nouveaux opérateurs TL. Le premier rend le contenu accessible ; le deuxième le rattache à une activité ; le troisième mobilise les moyens classiques et les opérations TL applicables. L'auteur peut aussi présenter une expression de monotonie contextualisée, une démonstration ou une Pratique. Conseil, présentation, exécution et acquisition sont distincts. Une directive obligatoire ou une modification directe exige une autorité établie ; la compétence ne donne pas automatiquement un droit de mutation.

#### 5.4.4. Fonctionnement lorsque la Communauté est inconnue

**Décision C-D19 — Les activités locales ne dépendent pas d'un inventaire communautaire exhaustif.** Réutiliser C-D2, C-D4, C-D5 et C-D8. La Communauté peut être connue par ses propriétés, une référence externe, une partie de ses acteurs, ou ne pas être identifiée par le développeur. Ne confondre ni inconnu et vide, ni existence et qualification.

| Situation | Comportement |
| --- | --- |
| D0 et D4 connus, population de C0 inconnue | Échange et activité locale sous conditions ; pas de population fictive |
| Appartenance de D0 non établie | Provenance locale conservée ; ne pas attribuer son avis à C0 |
| Expert d'un autre système, sans rôle TL établi | Contribution exploitable sous conditions ; pas de rôle ou filiation fabriqué |
| Auteur inconnu | Source accessible utilisable si permise ; aucune autorité scientifique imputée |
| Opération requérant une instance qualifiée | Exiger les opérandes et preuves de la portée requise ; sinon conserver la frontière |

Des identités, appartenances et qualifications peuvent être renseignées ultérieurement. Une référence externe n'impose aucun service réseau. L'activité locale possible n'établit pas la constitution complète d'un système TL ni une exécution scientifique. Le design ne force pas le développeur à fabriquer un Conseil pour pouvoir commencer un apprentissage.

#### 5.4.5. Composition du Conseil et des instances

**Décision C-D20 — Représenter une instance par les acteurs concernés, son cadre d'exercice et les moyens d'intervention mobilisables.** Un Conseil stable, un jury temporaire, une assemblée ou un sous-groupe de soutien/spécialisation peuvent être représentés à partir des mêmes identités d'acteurs. Les exemples de groupes de soutien ne deviennent pas des types scientifiques normatifs ; une Cohorte garde ses conditions propres.

La forme technique privilégiée est une référence d'instance avec une collection ou vue des acteurs concernés (ensemble, requête ou référence externe), leurs rôles disponibles, la portée d'exercice, les références de légitimité et les fonctions/activités accessibles. Les appartenances peuvent se chevaucher et évoluer ; aucun modèle dupliqué. Une collection partiellement accessible n'autorise pas un calcul qui exige sa totalité. La composition historique, contemporaine et émergente du Conseil (§20.3.1) peut être portée par des références ou vues lorsqu'elle est caractérisée, sans imposer trois comités disjoints ni trois champs obligatoires.

Exemple de réalisation : une fonction de consultation peut solliciter des membres pertinents pour une question donnée, recueillir et restituer leurs avis avec leur provenance. Un conseil individuel peut se réaliser sans convoquer le collectif. Une instance de soutien peut proposer des moyens de formation sans valider quoi que ce soit. Pour une décision formelle, utiliser le mécanisme applicable et ses conditions, sans remplacer la légitimité par le nombre de membres. L'adressage direct est suffisant au premier cas ; une recherche par compétences ou contenus connus pourra réutiliser les index et références existants, sans score universel ni communication tous-à-tous. Pas de convocation à chaque lot ou itération.

#### 5.4.6. Autorité et raccordement aux opérations

**Décision C-D21 — L'instance est distincte des opérations qu'elle exerce.** Un conseil individuel, une proposition, une directive autorisée et une décision engageant le collectif ne sont pas équivalents. Une intervention peut mobiliser les relations Disciple–Disciple, Maître–Maître, Disciple–Communauté, Maître–Communauté ou rester une contribution d'acteur dont le rôle n'est pas qualifié. Une activité peut mobiliser plusieurs relations avec une provenance commune. Les fonctions de soutien, formation et consultation peuvent fonctionner sans ER ; les évaluations peuvent aussi éclairer des décisions, puis des régulations autorisées. Une consultation ne crée pas automatiquement une validation, une reconnaissance ou une transformation.

Le feature `TLC-FC-17-CASCADE-TRANSMISSION-036` (Elders-council signature no-procedure guard) est `structural_only`, `partially_defined`. Les échanges et la représentation de l'instance sont réalisables techniquement sans déclarer ce feature exécuté. La signature et les conditions scientifiques demeurent celles des sources. Une procédure fournie par le développeur ou externe peut être référencée, mais sa présence ne prouve pas sa légitimité ni ne rend le feature exécutable. Les consultations du domaine 35 et validations du domaine 34 conservent leurs exigences propres. Aucun résultat neutre de Conseil vide, calcul universel de légitimité ou vote automatique inventé.

**Raccord produit.** Une seule source d'identité, de relations et de suivi des activités ; moteur scientifique C++20 et providers explicites. Les callables et ressources classiques sont des moyens d'exécution, pas un second moteur. Les règles de concurrence et d'accès aux ressources mutables s'appliquent aux contributions directes ; les conditions et la provenance de chaque opération scientifique restent nécessaires. La validation des Artefacts et leur intégration au corpus reconnu sont raccordées dans [Artefacts, Livre sacré et corpus validé](../ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md) ; les décisions portent sur les productions et révisions effectivement examinées, sans procédure de validation inventée.

**Raccord Cadre pratique.** Le [Cadre pratique — conception pré-implémentation](../CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md) peut accueillir plusieurs Cohortes et générations, servir de point d'accès aux participants et productions, et conserver la provenance de leurs travaux. Une association à un CP n'établit pas l'appartenance communautaire, la filiation, la maîtrise ou l'autorité d'une instance. Plusieurs cadres peuvent se recouvrir.

## 6. Cohortes, générations, branches et traversées communautaires

### 6.1. Scénario de filiation

**Décision C-D13 — Le système TL peut évoluer par filiations parallèles, sans progression synchronisée.**

Scénario conceptuel :

1. Un Maître M0 initie, sous les conditions requises, **D1, D2, D3**.
2. Une cohorte peut regrouper ces Disciples ; elle n'est ni une quatrième entité fondamentale ni synonyme de génération.
3. D1 devient ultérieurement **Maître-relais**, si les conditions scientifiques de maîtrise sont établies.
4. D1 accompagne **D4 à D9**, soit six nouveaux Disciples, éventuellement dans une autre Communauté C1.
5. D4 et D5 deviennent éventuellement Maîtres à leur tour ; chacun peut développer une nouvelle branche.
6. D2 et D3 poursuivent leurs propres activités ; les branches peuvent coexister, se croiser et contribuer à une même Mission.

La génération désigne **la filiation de transmission**, pas une vague d'entraînement simultané, ni un niveau de maturité. Les cohortes regroupent des Disciples selon leur propre constitution, indépendamment de cette filiation.

Un même acteur peut être rattaché à plusieurs appartenances et plusieurs systèmes TL. Changer de Communauté ne doit pas nécessairement effacer ses rôles, ses acquis, son historique ni sa filiation. Une relation extérieure à C0 peut être établie sans appartenance à C0.

### 6.2. Ce qui est partagé et ce qui ne l'est pas

Les acteurs, références et certaines ressources peuvent être **réutilisés**, sans dupliquer l'identité à chaque apprentissage. En revanche :
- réutiliser un acteur n'est pas transférer automatiquement sa qualification scientifique d'un système à un autre ;
- réutiliser une Communauté ne lui impose pas toutes les Missions rencontrées ;
- partager un modèle ou un fichier ne fusionne pas les Maîtres, les Disciples ou leurs contributions ;
- une ressource peut être modifiée sans que chaque participant soit scientifiquement transformé ;
- les branches ne sont pas nécessairement des copies exactes d'une même transmission.

**Trois situations restent distinctes :** héritage interne intergénérationnel, réutilisation d'une Tradition par un développeur, continuation d'un système TL existant.

## 7. Les huit objets et la Tradition

**Décision C-D14 — Les huit objets conservent leur nature scientifique à chaque relation de transmission.**

Les objets fondamentaux sont **Message, Principes, Valeurs, Vertus, Capacités, Compétences, Pratique et Expérience vécue**.

| Objet TL | Observation possible dans les relations communautaires | Frontière |
| --- | --- | --- |
| Message | Contenu transmis ou révélé au cours du parcours | Ne pas le confondre avec Discours, chaîne de texte ou schèmes |
| Principes | Connaissances structurantes examinées et mobilisées | Un résultat numérique ne prouve pas leur intégration |
| Valeurs | Orientations acquises ou partagées selon les conditions TL | Une préférence ou une moyenne sociale ne suffit pas |
| Vertus | Manifestations durables possibles à examiner | Une réaction ponctuelle ne prouve pas une Vertu |
| Capacités | Potentiels et possibilités d'action | Ne pas assimiler à une ressource CPU/GPU ou un simple hyperparamètre |
| Compétences | Acquis et manifestations de maîtrise | Ne pas assimiler à une seule métrique de performance |
| Pratique | Activités et conditions d'apprentissage | Ne pas assimiler automatiquement à `fit()`, `loss` ou SGD |
| Expérience vécue | Intégration de ce qui a été vécu et appris | Ne pas assimiler à l'historique brut, aux poids ou aux checkpoints |

Le **schème** est un terme de travail pour un contenu représentationnel interne acquis ou modifié, non un neuvième objet TL ; il peut être distribué ou non isolable.

La transmission ne copie pas automatiquement huit attributs d'un Maître vers son Disciple. Les Disciples peuvent découvrir et proposer ; les contributions peuvent être examinées ou reprises par les générations ultérieures. La **Tradition** reste un héritage vivant, intégré, évolutif et transmissible, distinct des modèles, poids et artefacts.

## 8. Contre-épreuves mathématiques : parcelles immobilières

### 8.1. La Mission est différente de C0

Dans l'étude de Mission, \(\operatorname{Mission}=(E,P)\), où \(P\) est une population de parcelles dans le cas immobilier. C0 peut être une Communauté d'acteurs disposant de pratiques et d'observations immobilières. Les deux populations ne sont pas interchangeables.

La base `parcelles.csv` de **10 000 observations** dans les six travaux IA est **fictive** et sert de Source d'apprentissage, pas d'inventaire communautaire.

### 8.2. Régression affine et Principe conditionnel

L'exercice préparatoire considère une fonction affine :

\[
f(x)=ax+b,
\]

avec un Principe illustratif de monotonie sous conditions comparables. Dans l'étude P1, lorsque les autres caractéristiques sont maintenues fixes, l'augmentation de superficie ne doit pas, à elle seule, faire diminuer le prix prédit :

\[
S_2\geq S_1\Longrightarrow \hat y(S_2,z)\geq\hat y(S_1,z)
\]

pour les \(S_1,S_2,z\) admissibles. Pour le cas affine \(f(x)=2x+1\), la dérivée vaut \(2>0\). Cela ne constitue ni une règle universelle du marché immobilier ni une équation nouvelle de TL.

Supposons qu'un membre non Disciple de C0 signale une grande parcelle moins chère qu'une petite. La comparaison peut dépendre de l'accès, de la localisation et d'autres variables non constantes. M0 et D0 peuvent examiner le contre-exemple sans déclarer le Principe faux ou vrai par simple autorité.

**Ce que C0 apporte :** un acteur connu, une intervention contextualisée et une provenance. **Ce qu'on ne peut pas conclure :** une préférence de toute la Communauté, une validation collective, une intégration effective chez D0 ou la réussite de la Mission.

### 8.3. Conservation justifiée et révision justifiée

Les études de Valeurs emploient deux contre-épreuves :
- **P4 :** observations \((1,3),(2,5),(3,7),(4,9),(5,50)\), la dernière supposée aberrante pour la relation sous-jacente \(2x+1\) ;
- **P5 :** changement réel de régime, \(f(x)=2\) si \(x<5\), sinon \(8\).

Des acteurs de C0 peuvent défendre la conservation d'un acquis ou demander sa révision. Ni la typologie « conservateur » ni la typologie « innovateur » ne donnent automatiquement raison à l'un d'eux ; l'appréciation dépend des phénomènes et des conditions.

Les orientations Val4 et Val5 dans le document sur les Valeurs sont des **hypothèses analytiques candidates**, pas des Valeurs scientifiquement attribuées par cette situation.

### 8.4. Plusieurs travaux et une ou plusieurs Communautés

Les six travaux préparatoires (régression, classification, clustering, génération, représentation, décision) utilisent éventuellement la même population de parcelles, mais ne représentent pas six Communautés ni nécessairement six Missions. C0 et C1 peuvent apporter des observations provenant de contextes différents, sans être constituées automatiquement par le découpage du dataset.

Une amélioration de `MAE`, `RMSE`, d'une classification ou d'une décision signifie un résultat informatique pour le protocole considéré, **pas une preuve de maturation TL ni de reconnaissance communautaire**.

## 9. Représentation computationnelle et continuité

### 9.1. Responsabilités minimales proposées, non API publique

**Décision C-D15 — Représenter une entité composite en réutilisant les fondations existantes.**

| Responsabilité | Contenu conceptuel | Limite |
| --- | --- | --- |
| Référence de Communauté | Identité de C0 et contexte de représentation | Pas un `FeatureId` |
| Référence d'acteur | Identité réutilisable d'un participant | Pas une identité de poids, modèle ou checkpoint |
| Caractéristiques | Informations individuelles ou collectives disponibles, portée et provenance | Pas une attribution automatique de Valeur/Vertu/type TL |
| Appartenance | Relation acteur–Communauté, éventuellement évolutive | Pas une preuve automatique des axiomes de C0 |
| Rôles scientifiques | Liaisons aux rôles Maître/Disciple dans un système précis | Pas une qualification par le seul label |
| Réseau observé | Relations connues, contexte, provenances et inconnues explicites | Pas le graphe théorique complet par défaut |
| Cohortes/filiations | Regroupements de Disciples et relations de transmission | Pas un rang global ni une synchronisation |
| Références scientifiques | Composantes, contrats, traces et valeurs opaques | Ne pas ouvrir une sémantique scientifique réservée |
| Mémoire/contributions | Références d'activités, propositions, reconnaissances éventuelles | Historique applicatif \(\neq\) mémoire collective scientifique |
| Qualification | Conditions et preuves disponibles | Structure valide \(\neq\) Communauté scientifiquement admissible |

Le développeur peut déjà posséder des identifiants, données et référentiels d'acteurs. `tllib` doit pouvoir **référencer** ces ressources plutôt que reconstruire toute l'application ; la stratégie d'identité et de résolution des références reste à établir par l'architecture commune du produit.

### 9.2. Illustration de constitution, non schéma normatif

```yaml
# Exemple applicatif de représentation initiale.
# Ce YAML n'est ni une API tllib ni le payload d'un TLC-FC.
community_ref: C0
actor_refs_known: [u17, u24]
population_exhaustively_known: false
observations:
  - actor_ref: u24
    kind: contribution_observed
    context_ref: parcelles-exercice
    scope: individual
    scientific_effect: not_asserted
memberships:
  - actor_ref: u17
    community_ref: C0
    basis: application_reference
tl_participations:
  - actor_ref: u17
    system_ref: TL-A
    disciple_role_ref: D0
    admission_scientifically_established: not_asserted
scientific_qualification:
  status_in_this_exercise: undetermined
  # Pas un statut canonique publié par tllib-specs.
```

Les champs sont **pédagogiques**, non imposés à `TLC-FC-02-COMMUNITY-001` ou aux autres handoffs. `basis`, `scope` et `undetermined` ne constituent pas des conditions ou états scientifiques normatifs. Aucun champ n'autorise l'exécution d'une fonction de reconnaissance, d'admissibilité ou de transformation.

### 9.3. Intégration avec `tllib` réel

**Décision C-D16 — Pas de nouveau moteur et pas de redéfinition des contrats partagés.**

Points vérifiés dans le dépôt produit :
- `include/tllib/core/identity.hpp` fournit `FeatureId`, `DomainId`, `Fingerprint`, versions et statuts. **`FeatureId` identifie une fonctionnalité TLC-FC, pas l'acteur, D0 ou C0.**
- `include/tllib/shared/contracts.hpp` expose notamment `ScientificReference`, `ReferenceCollection`, `OpaqueValue`, `UnresolvedItem`, `StructuredError` et `Traceability`. Le choix `set` pour une collection de références n'est pas la définition de la Communauté.
- `include/tllib/runtime/registry.hpp` gère les features, statuts, providers explicites et refus d'exécuter les features `structural_only` ; `ExecutionContext` gère annulation, deadline, executor et corrélation.
- Les interfaces **C++ et Python** doivent accéder au **même moteur scientifique C++20**, sans second moteur scientifique Python.
- Le snapshot des spécifications est verrouillé ; le runtime ne dépend pas des fichiers sources de `tllib-specs`.

L'architecture commune choisira les identifiants publics, conventions d'ownership, vues, persistance et bindings. Cette étude **n'impose pas** de `Community` public, `ActorRegistry`, base graphe, ORM ou API `community.qualify()` en dehors des contrats et décisions produit approuvés.

## 10. Exécution et conformité : état contractuel exact

### 10.1. Les huit features actuels

Selon les manifests et `registry/domain-progress/community/domain-status.yaml` :

| Feature TLC-FC | Périmètre du handoff | Statut d'exécution |
| --- | --- | --- |
| `02-COMMUNITY-001` | Contrainte d'admissibilité | `structural_only` |
| `02-COMMUNITY-003` | Dynamiques communautaires | `structural_only` |
| `02-COMMUNITY-004` | Équations | `structural_only` |
| `02-COMMUNITY-005` | Invariants | `structural_only` |
| `02-COMMUNITY-006` | Invariant localement bloqué | `structural_only` |
| `02-COMMUNITY-007` | Métriques | `structural_only` |
| `02-COMMUNITY-008` | Opérateurs | `structural_only` |
| `02-COMMUNITY-009` | Relations | `structural_only` |

L'état publié comprend **57 objets source, 56 relations, 29 éléments non résolus, huit features, huit contrats et huit IR validés**, avec la qualification **`complete_to_ir_with_reservations`** ; **`ready_for_implementation_planning: false`** et **`ready_for_code_generation: false`**.

Les handoffs autorisent des opérations **structurelles** de description/validation de spécification, de préservation des références et des valeurs opaques et des erreurs déterministes. Ils **n'autorisent pas** l'évaluation scientifique des graphes, seuils, dynamiques, invariants, métriques ou relations communautaires.

### 10.2. Refus d'exécution, sans succès partiel fictif

**Décision C-D17 — Respecter les modes et erreurs exacts des handoffs.**

- `COMMUNITY-001` refuse `request_scientific_execution` par `COMMUNITY_ERR_UNSUPPORTED_EXECUTION_REQUEST`.
- `COMMUNITY-009` interdit d'inférer domaine, codomaine, type, dimension et méthode d'évaluation ; ses valeurs de relations restent opaques.
- `COMMUNITY-006` conserve **`COMMUNITY-DECISION-001`**, son objet source, les 29 éléments non résolus et l'erreur contractuelle **`COMMUNITY_ERR_UNRESOLVED_SCIENTIFIC_SEMANTICS`** en cas d'exécution scientifique demandée. La présence d'un provider ne remplace pas la définition scientifique absente.
- `COMMUNITY-008` reste `structural_only`, même si une dépendance de symbole amont est déclarée satisfaite dans le registre.

Le `FeatureRegistry::dispatch()` existant renvoie une erreur `STRUCTURAL_ONLY` lorsqu'une fonctionnalité non exécutable est invoquée comme opération scientifique. La surface d'accès aux **descriptions structurelles** doit donc être conçue conformément au handoff, **sans contourner le registre pour simuler le calcul scientifique**. Le transport et l'adaptation des erreurs contractuelles doivent être vérifiés dans le lot produit.

La finalisation documentaire d'un handoff ne constitue pas une qualification d'exécution scientifique.

## 11. Matrice de tests à préparer — aucun test exécuté

Les scénarios ci-dessous sont des **critères de conception**. Les tests de conformité des handoffs doivent reprendre leurs `acceptance.json` exacts.

| ID | Scénario | Vérification attendue | Niveau |
| --- | --- | --- | --- |
| C-T01 | Collectif avant la Mission | Identité et informations préexistantes conservées | Structure |
| C-T02 | Deux Communautés, un même acteur | Référence d'acteur réutilisée sans duplication forcée | Structure |
| C-T03 | Une Communauté, plusieurs systèmes TL | Continuité de C0, Missions indépendantes | Structure |
| C-T04 | Membres partiellement connus | Absences d'inventaire non converties en absences de membres | Structure |
| C-T05 | Relation non observée | Pas de déduction automatique d'inexistence | Frontière |
| C-T06 | Sous-graphe observé connecté | Aucune preuve automatique de CC1 global | Frontière |
| C-T07 | Deux Valeurs individuelles convergentes | Aucune preuve automatique de CC2 global | Frontière |
| C-T08 | Émission d'un Message | Aucune transmission ou maturation scientifique attribuée automatiquement | Frontière |
| C-T09 | Trace historique présente | Aucune preuve automatique de CC4 ou de mémoire active | Frontière |
| C-T10 | Éléments scientifiques manquants | Qualification non affirmée | Frontière |
| C-T11 | Caractéristique collective déclarée | Pas d'imputation systématique à chaque membre | Structure |
| C-T12 | Acteur conservateur avant Initiation | Orientation descriptive conservée ; pas de typologie D0 automatique | Structure |
| C-T13 | Candidat non admis | Même identité, absence de rôle Disciple établi | Frontière |
| C-T14 | D0 et M0 utilisent le même modèle | Acteurs/rôles scientifiques non fusionnés | Structure |
| C-T15 | D0 devient M1 après qualification | Filiation et identité conservées ; aucune promotion par score ML | Frontière |
| C-T16 | M1 quitte C0 pour C1 | Appartenances historisées ; ancien parcours préservé | Structure |
| C-T17 | M0 initie D1–D3, D1 initie D4–D9 | Branches et cohortes sans synchronisation de générations | Structure |
| C-T18 | Contributions de membres non Disciples | Provenance conservée ; pas de reconnaissance automatique | Frontière |
| C-T19 | P1 immobilier contesté | Observation individuelle, non opinion communautaire généralisée | Contre-épreuve |
| C-T20 | P4 observation aberrante / P5 rupture | Pas d'attribution mécanique de Valeur, Vertu ou type | Contre-épreuve |
| C-T21 | Handoff COMMUNITY-001 valide | Description/validation structurelles, sources et 29 réserves préservées | Acceptance 001 |
| C-T22 | Exécution scientifique demandée à 001 | `COMMUNITY_ERR_UNSUPPORTED_EXECUTION_REQUEST`, aucun résultat partiel | Acceptance 001 |
| C-T23 | COMMUNITY-006 avec blocker | `COMMUNITY-DECISION-001` visible et conservé | Acceptance 006 |
| C-T24 | COMMUNITY-006 exécuté illicitement | `COMMUNITY_ERR_UNRESOLVED_SCIENTIFIC_SEMANTICS`, aucun résultat scientifique | Acceptance 006 |
| C-T25 | COMMUNITY-009 avec relation opaque | Domaines/opérandes non inférés, handles inchangés | Acceptance 009 |
| C-T26 | Contrats 003–009 | Ordre, provenance, erreurs et tests `acceptance.json` selon chaque feature | Conformité |
| C-T27 | Même opération exposée en C++ et Python | Même statut d'exécution, erreur contractuelle et provenance | Produit |
| C-T28 | Changement de modèle final | Ni Communauté nouvelle, ni Tradition, ni transformation TL inventées | Frontière |
| C-T29 | Départ de plusieurs membres | Pas de suppression rétrospective des identités et contributions | Structure |
| C-T30 | Plusieurs cohortes dans C0 | Aucune assimilation automatique cohorte = Communauté | Structure |
| C-T31 | D0 conseille D4 d'une autre génération | Contenu exploitable sans nouvelle filiation ; rôles préservés | Structure/activité |
| C-T32 | Conseil porté par une fonction de sélection | Ressource classique réutilisée ; exécution distincte d'acquisition | Produit |
| C-T33 | Population ou appartenance inconnue | Activité locale possible sous conditions ; aucune qualification inventée | Frontière |
| C-T34 | Auteur externe ou non identifié | Source exploitable sous conditions, provenance limitée, pas d'autorité fictive | Frontière |
| C-T35 | Instances partageant des acteurs | Références communes, portées distinctes, aucun modèle dupliqué | Structure |
| C-T36 | Conseil, directive et arbitrage | Effets distincts ; modification seulement autorisée | Frontière |
| C-T37 | Conseil vide ou exécution de 17-036 demandée | Pas de résultat scientifique fictif | Conformité |
| C-T38 | Avis contradictoires ou contenu inapplicable | Contributions conservées, réexamen possible | Activité |
| C-T39 | Activités indépendantes, conseil partagé | Pas de synchronisation globale ou recalcul imposé | Produit |

**Règle d'acceptation :** un test de structure ne prouve ni la validité scientifique de CC1–CC4 ni les fonctions de reconnaissance, transmission ou mémoire. L'exécution scientifique ne sera revendiquée que pour des features et des contrats l'autorisant effectivement.

## 12. Décisions stabilisées, réserves et suite produit

### 12.1. Décisions de conception retenues

- **C-D1 à C-D3 :** C0 est une entité collective, l'individu est une référence d'acteur préexistante et réutilisable, les caractéristiques antérieures restent distinctes des classifications scientifiques de D0.
- **C-D4 à C-D6 :** collectif préexistant, appartenance évolutive, population observable partiellement et distinction nette entre population de C0 et Portée de la Mission.
- **C-D7 à C-D9 :** huit-uplet et graphe relationnel conservés ; qualification scientifiquement distincte de la constitution structurelle, preuve de portée appropriée obligatoire.
- **C-D10 à C-D14 :** rôles et interactions non passives, membres non Disciples, cohortes, générations, branches, huit objets et Tradition sans équivalence à des modèles ou agents IA.
- **C-D15 à C-D17 :** responsabilités informatiques réutilisables, moteur C++20 unique, huit handoffs structurels et refus d'exécution conforme.
- **C-D18 à C-D21 :** interventions transversales exploitables sans filiation automatique ; fonctionnement local sous connaissance partielle ; instances composées par références et moyens mobilisables ; séparation entre conseil, autorité et opérations (§5.4).

### 12.2. Réserves scientifiques précises, non résolues dans le design

1. **Qualification de population partiellement observable :** aucune règle générale de passage d'observations locales aux conditions CC1–CC4 n'est inventée. Une preuve collective valide reste nécessaire.
2. **Calcul effectif des grandeurs communautaires :** mesures, domaines, topologies, seuils et opérations dont la sémantique exécutable n'est pas fermée par les contrats ne sont pas implémentés par intuition.
3. **COMMUNITY-DECISION-001 :** blocker de `COMMUNITY-006` à conserver jusqu'à une décision scientifique autorisée, sans le « résoudre » dans `tllib`.
4. **Rôles et identité trans-systèmes :** le contrat logiciel de référence, de résolution, de portée et de continuité des acteurs doit être établi dans les fondations communes. Les qualifications TL doivent rester attachées à leur contexte.
5. **Valeurs collectives et archétypes individuels :** aucune déduction automatique de caractéristiques individuelles depuis C0 ou de C0 depuis un échantillon n'est approuvée.
6. **Sémantique de mémoire, légitimité et reconnaissance :** une trace ou un vote n'est pas automatiquement un opérande scientifiquement admissible.

Ces réserves n'obligent pas à refaire la théorie et **ne bloquent pas la consolidation de conception** ; elles limitent les opérations susceptibles d'être déclarées exécutables.

### 12.3. Ordre de travail dans `tllib`

1. **Conception :** clôturer cette étude comme document non normatif, au même niveau documentaire que Maître et Disciple.
2. **Fondations communes :** vérifier les contrats de référence, valeur opaque, traçabilité, identité produit, statuts et accès aux descriptions structurelles ; réutiliser le code réel.
3. **Premier lot Communauté :** implémenter uniquement les comportements structurels autorisés par les handoffs sélectionnés, selon les portes d'entrée du runtime et leurs `acceptance.json`.
4. **Conformité :** exécuter les tests C++ et Python pertinents, y compris refus d'exécution, sérialisation déterministe et préservation des 29 réserves.
5. **Scientificité exécutable :** ne la programmer que pour des contrats devenus effectivement exécutables/conditionnellement exécutables avec leurs opérandes et providers autorisés. Remonter une contradiction normative précise sans retoucher arbitrairement `tllib-specs`.

**Bilan :** la conception individuelle de la Communauté est **consolidée avec réserves explicites**. Aucun fichier source de `tllib`, aucune théorie ni aucun contrat n'est modifié par cette étude. Elle ne démontre ni le fonctionnement scientifique de C0 ni l'obtention d'un modèle IA final ; elle prépare leur représentation et les vérifications futures.
