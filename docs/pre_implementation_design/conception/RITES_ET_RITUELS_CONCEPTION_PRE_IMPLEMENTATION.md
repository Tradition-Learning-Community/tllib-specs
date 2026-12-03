# Rites et rituels — conception pré-implémentation pour tllib

**Statut :** conception générale pré-implémentation consolidée après discussion, **non normative** ; capacités scientifiques partielles, API détaillée, stockage et tests restent à implémenter/vérifier.  
**Date :** 3 décembre 2026.  
**Périmètre :** rites d'accueil, de passage, de validation, de transmission et d'investiture ; pratiques ritualisées, mémoire, rappel, fidélité, adaptation, reconnaissance, continuité et mise en œuvre computationnelle.  
**Produit :** `tllib` (moteur scientifique C++20 unique, API C++/Python, runtime et providers explicites).  
**Livraison :** conception du **fonctionnement computationnel**, mobilisation sollicitée ou issue des activités du système, outils prévus dans tllib, autonomie intergénérationnelle, raccords scientifiques, risques et scénarios préparatoires ; **aucune exécution scientifique TL constatée, aucune nouvelle équation ni nouveau contrat**.

## 1. Autorité, sources et continuité

Cette étude complète les trois derniers travaux ciblés : [Artefacts, Livre sacré et corpus validé](ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md) ; [Cadre pratique](CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md) ; et les précédents travaux de [Pratique et Expérience vécue](objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [Communauté](entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Évaluation–Régulation](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [sept phases](SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [mémoire et dimensions complémentaires](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md), [Tradition A–B–C](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md) et [ressources/low-data](FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md). **Ne pas les réécrire ni les réouvrir.**

Le manuscrit scientifique principal `Tradition Learning - main.pdf` pose les fonctions de la Communauté, de la Pratique, de la validation et de la transmission ; le manuscrit développé `TraditionLearning.pdf` précise notamment :

- **§10.1.2 (p. 542–543 imprimées)** : rituels comme soutiens de mémoire, fidélité, incorporation, identification, transmission, validation ; formes périodiques, de passage, réparation et commémoration ; adaptations sous conditions.
- **§12.1.3–12.1.4 (pp. 560–562)** : Pratique répétée, ritualisation, redondance et ancrages mémoriels en environnements peu dotés.
- **§15.5.3 (p. 594)** : rituels d'accueil en Initiation ; **§20.4.1–20.4.4 (pp. 666–667)** : rites de passage, légitimité, reconnaissance, typologie et opérateur de rite de validation.
- **§21.5.5 (p. 681)** : rituel de transmission ; **§22.2.2–22.2.3 (pp. 686–688)** : conditions et investiture du Maître-relais.
- Les sections connexes sur la Communauté, les Messages et Discours, les Principes, les Valeurs, la culture, la mémoire et l'institutionnalisation conservent leur portée scientifique propre.

Sur **`tllib-specs/main`**, les autorités mathématiques directement pertinentes sont : [Pratique, domaine 13](../../../maths/13-practice/practice.md), [Communauté, 02](../../../maths/02-community/community.md), [Cascade, 17](../../../maths/17-cascade-transmission/cascade-transmission-system.md), [Mémoire, 23](../../../maths/23-memory/memory.md), [Culture, 25](../../../maths/25-culture/culture.md), [Institutionnalisation, 31](../../../maths/31-institutionalization/institutionalization.md), [Faibles données, 33](../../../maths/33-low-data-architecture/architectural-principles-for-low-data-environments.md), [Initiation, 34](../../../maths/34-transmission-lifecycle/initiation-phase.md), [Validation, 34](../../../maths/34-transmission-lifecycle/validation-phase.md) et [Autonomisation, 34](../../../maths/34-transmission-lifecycle/empowerment-phase.md). Les handoffs TLC-FC, leurs statuts et leurs acceptance.json définissent les possibilités d'exécution ; **ce document n'y substitue pas une interprétation plus permissive**.


## 2. Décision directrice : donner un fonctionnement computationnel aux rites

**RR-21 — Primauté du produit utilisable.** Le design vise la constitution et le fonctionnement effectifs des systèmes TL, pas une nouvelle théorie des rites. Comme pour le [Principe individuel](objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), dont la représentation computationnelle peut mobiliser une expression mathématique directement exploitable au lieu d'imposer un formulaire correspondant au triplet théorique, il faut chercher **ce que le logiciel peut réellement faire** avec un rite. Une structure descriptive correcte mais inexploitable n'est pas suffisante ; inversement, une opération technique réussie ne démontre pas automatiquement une transformation scientifique. Les mathématiques et handoffs gardent leur autorité. Les procédures scientifiques non construites restent non exécutables, sans empêcher les autres capacités de fonctionner.

**RR-22 — Plusieurs vues informatiques d'une même réalité, pas plusieurs nouveaux objets TL.** La réponse à « un rite est-il objet, injonction, processus, fait ou produit ? » dépend de ce qui est manipulé :

| Vue informatique | Ce qui existe ou se passe | Responsabilité du produit |
| --- | --- | --- |
| **Forme disponible** | Un rite ou une forme ritualisée est déjà prévu, codifié, référencé ou configurable dans les limites du système | Résoudre une capacité/forme, ses ressources et ses conditions ; ne pas réduire son identité scientifique à un dictionnaire |
| **Sollicitation ou initiative** | Un participant, une opération de fonctionnement ou une application demande d'examiner sa réalisation | Acheminer la demande vers le même mécanisme, sans attribuer une autorité à l'initiateur |
| **Réalisation** | Des activités, interactions et opérations admissibles ont effectivement lieu | Exécuter ou mobiliser les mécanismes disponibles ; distinguer tentative, réalisation et preuve |
| **Effet établi** | Une reconnaissance, une relation, une contribution à la mémoire ou une transformation est effectivement produite par un mécanisme autorisé | Refléter l'effet et sa provenance, sans fabriquer de résultat |
| **Ritualisation** | Certaines Pratiques évoluent éventuellement vers une forme ritualisée | Réutiliser les mécanismes de Pratique et d'observation ; ne pas convertir automatiquement la fréquence en statut rituel |

Ces vues sont **des responsabilités informatiques**, pas cinq classes obligatoires, cinq entités nouvelles ou une définition scientifique concurrente. Un rite peut être disponible avant toute réalisation ; une occurrence peut exister sans effet reconnu ; un effet peut être établi par une opération distincte ; une forme ritualisée peut être réutilisée après avoir été constituée, sans répéter son histoire à chaque fois.

**RR-23 — Le rite n'est ni une commande ni une notification.** Une injonction ou une demande peut déclencher l'examen d'un rite, mais ne le constitue pas. Une suite d'actions, une interface de cérémonie, une modification de rôle, une signature, un message ou une tâche planifiée ne deviennent pas un rite par simple nomination. Le rite doit être relié à la fonction TL et aux conditions applicables. La présence d'une forme symbolique ne commande aucune modalité particulière (humain, texte, image, LLM, UI, vidéo).

**RR-24 — Le mécanisme informatique utile est prioritaire sur la fiche.** Pour chaque fonction rituelle envisagée, vérifier dans cet ordre : capacité scientifique mobilisable ; entrées/références réellement nécessaires ; initiative et autorité ; exécution permise ; résultats/effects réellement disponibles ; conservation minimale utile. La représentation, la traçabilité et les cas d'erreur servent ce fonctionnement. Éviter à la fois le simple catalogue descriptif et un workflow rituel inventant ses propres lois.

## 3. Les outils de tllib et la frontière avec l'intervention du développeur

**RR-25 — Les mécanismes sont développés dans tllib ; la Communauté n'a pas à programmer les opérateurs.** L'objectif produit est de fournir les fonctionnalités de rites, de Pratique, de reconnaissance, de transmission, de mémoire et de ritualisation effectivement implémentables selon les contrats. Les Maîtres, Disciples et Communauté peuvent les mobiliser au cours de leurs activités. Ils ne doivent pas être obligés d'écrire du C++, du Python ou une nouvelle procédure scientifique à chaque génération. Un catalogue informatique ou une capacité enregistrée ne signifie pas que *tous* les rites du manuscrit sont déjà exécutables : le statut de chaque TLC-FC demeure décisif.

| Acteur ou composant | Responsabilité | Ne signifie pas |
| --- | --- | --- |
| **Développeurs de tllib** | Réaliser les algorithmes et ports scientifiques autorisés, les validations et la conformité | Décider eux-mêmes des effets scientifiques absents des contrats |
| **Développeur utilisateur de tllib** | Constituer le système, formuler Mission et Problème, fournir ressources et Capacités, configurer les moyens disponibles | Devoir participer à chaque rite, Cohorte, transmission ou génération |
| **Maître, Disciple, Communauté** | Agir, solliciter, participer, évaluer, reconnaître et transmettre selon leurs conditions scientifiques | Modifier les registres de handlers ou créer librement de nouveaux algorithmes |
| **Moteur C++20 et runtime** | Résoudre les opérations enregistrées, valider les entrées/sorties, appliquer les garanties disponibles, gérer providers et diagnostics | Définir une autorité communautaire, lancer un ordonnanceur caché ou produire une science non inscrite |
| **Application hôte** | Fournir l'exécution, les ressources, appels, événements et éventuelle planification nécessaires au système TL | Se substituer au Maître, au Disciple ou à la Communauté par le seul fait qu'elle déclenche un appel |

**RR-26 — Composer l'existant plutôt que créer un RitualEngine.** Les rites se raccordent aux capacités déjà étudiées pour les Pratiques, Cadres pratiques, relations, Cohortes, Communauté, Évaluation–Régulation, mémoire, Artefacts, Livre sacré et transmission. Une séquence d'opérations peut être composée si les contrats autorisent cette composition. Aucun moteur de cérémonies, langage de scripts rituels, classe publique universelle Rite ou scheduler interne n'est requis par principe. Si une capacité rituelle scientifique propre est indispensable, elle doit être mise en œuvre comme fonctionnalité du **même moteur**, avec son handoff, son statut et ses préconditions.

**RR-27 — Réemploi et adaptation ne sont pas invention d'algorithmes.** Une forme disponible peut être utilisée dans des Cadres pratiques différents, avec des participants, contenus, ressources ou variantes autorisées. Le système peut construire des instances et des compositions **à partir des mécanismes prévus** ; cela ne lui donne pas le pouvoir d'enregistrer à chaud un nouvel opérateur scientifique non spécifié, de remplacer les providers, de déclarer une fidélité ou d'affirmer qu'une nouvelle Tradition est née. L'apparition d'une forme ritualisée au cours de l'apprentissage demeure possible si les moyens scientifiques pour la reconnaître sont présents, sans supposer qu'elle est forcément inventée ou codée par la Communauté.

**RR-28 — Aucune dépendance à une intervention manuelle répétée du développeur.** Après la constitution, le système peut accueillir de nouveaux Disciples, former de nouvelles Cohortes, reconnaître des Maîtres-relais, poursuivre des branches et traverser de nombreuses générations sans que le développeur soit rappelé pour chaque acte. L'autonomie de la continuité du **système** n'implique ni l'autonomie de chaque Disciple, ni l'absence d'un Maître, ni l'absence d'une application hôte ou de moyens externes. Un système TL peut rester inactif sans ressources ou appels d'exécution ; la bibliothèque ne promet pas une exécution autonome sans infrastructure.

## 4. Mobilisation : sollicitation et déclenchement par le fonctionnement

**RR-29 — Deux origines d'initiative, un seul mécanisme scientifique.**

| Voie | Exemple | Fonctionnement commun |
| --- | --- | --- |
| **Sollicitée** | Un Disciple demande une évaluation de passage ; un Maître propose un rite ; la Communauté sollicite une activité de rappel | L'initiative est transmise à la fonctionnalité ou à la composition pertinente, puis soumise aux mêmes conditions |
| **Déclenchée par le fonctionnement** | Une opération d'Évaluation–Régulation rend disponible un résultat pertinent ; une transmission ou une activité communautaire appelle l'examen du rite associé | La composition d'opérations existante ou l'application hôte provoque le même examen, sans intervention manuelle du développeur |

Les deux voies peuvent coexister dans le **même** système et même pour une transition particulière. Elles ne déterminent ni des seuils distincts, ni une autorité distincte, ni des effets distincts. Le déclenchement par le fonctionnement ne signifie pas que tout seuil vrai provoque immédiatement et obligatoirement tous les rites possibles.

**RR-30 — Séparer initiative, habilitation et effet.** À l'interface de la capacité concernée, distinguer au besoin : auteur de la demande ; participant(s) concernés ; Maître et Communauté selon les relations applicables ; condition scientifique évaluée ; mécanisme habilité à conclure ; activité ou résultat réellement produit. Un appel administratif, une permission technique ou un callback de l'application ne vaut pas validation communautaire. De même, un Disciple autonome dans certaines activités n'est pas automatiquement reconnu comme Maître-relais.

**RR-31 — Chemin conceptuel unique, non nouvelle API normative.** Pour chaque sollicitation ou occasion issue du fonctionnement :

1. Identifier l'activité concernée et les identités/références disponibles ; ne pas inventer de forme rituelle si aucune n'est pertinente.
2. Résoudre la fonctionnalité scientifique et son statut dans le registre **effectivement enregistré**, ainsi que les capacités de providers explicitement déclarées.
3. Contrôler les préconditions, les données et les autorités scientifiquement requises ; ne pas substituer un acteur technique à l'entité scientifique.
4. Si les conditions ne sont pas satisfaites ou si le contrat est structurel seulement, conserver le diagnostic approprié et **ne pas produire d'effet scientifique fictif**.
5. Si l'opération est permise, invoquer le même moteur, ses validateurs et providers, puis distinguer résultat effectif, information partielle, absence d'effet et issue indéterminée.
6. Raccorder uniquement les mutations scientifiquement autorisées, les relations, les références et les éventuelles contributions à la mémoire ; enregistrer les éléments réellement nécessaires à la poursuite du système.

Ce déroulement est une **analyse des responsabilités du logiciel**, non une succession scientifique universelle de six phases, un automate nouveau ou une API publique. Certaines opérations simples n'exigent pas toutes ces informations. Des contrôles scientifiques sont localisés dans leurs fonctionnalités, pas dupliqués dans un gestionnaire rituel parallèle.

**RR-32 — L'automatisation doit respecter le runtime réel.** Le runtime natif actuel est synchrone, sans threads, pool, singleton scientifique, réseau ni exécuteur démarré automatiquement. Son ExecutionContext reçoit un executor explicite lorsqu'il en faut un. Le déclenchement par le fonctionnement peut découler de la composition des opérations exécutées ou d'appels de l'application hôte ; il ne suppose pas un démon de surveillance, un ordonnanceur global, des événements magiques, ni un chargement automatique des handlers. Le registre des features/providers est construit explicitement puis gelé. Les nouveaux participants et occurrences peuvent évoluer **dans les structures scientifiques d'un système**, sans reconfigurer le registre des algorithmes en cours d'exécution.

### 4.1. Des conditions disponibles ne sont pas une autorisation universelle

**RR-33 — Ne pas déclencher par un seul signal.** Un seuil, un score de modèle, la fin d'une epoch, une périodicité, la présence d'un candidat ou la fin d'une Pratique ne suffisent pas, à eux seuls, à déclencher ou réussir un rite. La composition doit respecter les conditions de la fonctionnalité correspondante, le contexte et la reconnaissance applicable. Une sollicitation prématurée peut conduire à un refus explicite ; un événement pertinent peut conduire à un examen plutôt qu'à un rite exécuté.

**RR-34 — Plusieurs initiatives et plusieurs bénéficiaires.** Si sollicitation et réaction automatique convergent sur une même transition, elles ne doivent pas provoquer deux passages incompatibles ou deux reconnaissances fictives. Si deux Disciples satisfont des conditions différentes, leurs identités, états, relations et décisions restent distincts. Une opération partagée ne signifie pas qu'ils ont acquis les mêmes Compétences ou vécus la même Expérience. Les générations sont des filiations, non des promotions de Cohortes synchronisées.

### 4.2. Concurrence, interruptions et cohérence

**RR-35 — Réalisation technique fiable, sans promesse d'atomicité fictive.** Lorsqu'une opération touche plusieurs instances, ressources ou relations, déterminer avant codage quelles parties doivent évoluer de façon cohérente et quelles reprises sont sûres. Le runtime rejette certaines concurrences non déclarées sûres (FEATURE_BUSY, PROVIDER_BUSY) ; il ne fournit pas une transaction globale de tout système TL. Après callback potentiellement effectif, cancellation, expiration ou exception peuvent donner OUTCOME_INDETERMINATE. Pas de retry aveugle, pas de promotion anticipée, pas de duplication d'effets : une réconciliation avec l'état effectivement observable est requise. Les mécanismes d'identification et de corrélation des tentatives sont à préciser au niveau des instances, sans inventer un nouvel état scientifique.

## 5. Rite d'investiture, ritualisation et fonctionnement intergénérationnel

**RR-36 — Admissibilité, reconnaissance, investiture et transmission ne sont pas interchangeables.** Le manuscrit développé distingue au §22.2.2 les conditions cumulatives du passage d'un Disciple au transmetteur ; au §22.2.3, il précise que ce passage est **souvent** marqué par un rite d'investiture, qui officialise la transformation. Le rite n'est pas un facteur universel ajouté à l'indicateur cumulatif du §22.2.2. Toutefois, la phase d'autonomisation du domaine 34 associe explicitement la sortie vers la fonction de Maître à un rite de passage. Il serait donc faux de programmer aussi bien « toute reconnaissance exige une cérémonie » que « le rite est toujours facultatif et sans effet ». **Appliquer la condition propre à la fonctionnalité scientifique mobilisée** ; séparer la préparation, la validation, la forme rituelle lorsqu'elle intervient, la légitimité et la transmission effectivement établies. Un modèle cloné, un champ role modifié ou une cérémonie observée ne créent pas un Maître-relais.

**RR-37 — L'héritage d'un participant ne se remplace pas à la promotion.** Le Disciple reconnu comme Maître-relais conserve sa continuité scientifique et ses relations antérieures, dont la relation évolutive au Maître d'origine. De nouveaux liens de transmission peuvent se former selon les conditions de lignée. Plusieurs Maîtres, Cohortes, générations et branches coexistent. Le logiciel ne doit ni créer une nouvelle identité déconnectée, ni fusionner les histoires, ni imposer un calendrier générationnel global, ni exiger un nouveau développeur pour chaque Maître-relais.

**RR-38 — Ritualisation : faire fonctionner les Pratiques avant de certifier un résultat.** La Pratique est déjà conçue comme moyen d'apprentissage configurable et réalisable : algorithmes, critères, modification des acquis, ressources, cadre, conditions, observations. La ritualisation peut exploiter leur répétition, leur réemploi, leur mémoire et leurs transformations. On peut **réexécuter ou réutiliser** une forme sans savoir encore si une ritualisation au sens scientifique est démontrée. Le domaine 33 formalise une limite et ne prouve pas sa convergence dans toutes les situations : pas de détecteur universel après N répétitions, pas de promotion automatique d'une macro en rite. Une forme stabilisée, si elle est effectivement établie, peut être réutilisée par de nouveaux participants sans qu'ils répètent toute son histoire de constitution.

**RR-39 — La variation de contexte ne fabrique pas un nouvel algorithme.** Un même mécanisme peut être réalisé avec des Discours, Artefacts, contenus numériques, Cadres pratiques et participants différents, y compris dans plusieurs branches. Les éventuelles formes codifiées ou adaptées sont identifiables et versionnables selon les mécanismes d'instances existants ; le système ne les tient pas automatiquement pour scientifiquement équivalentes, fidèles ou divergentes. Une répétition de la procédure de constitution par un développeur, même dans cent systèmes, ne devient pas un rituel TL par elle-même.

**RR-40 — Le produit doit rendre les capacités partielles utilisables sans se faire passer pour un autre opérateur.** Une fonctionnalité rituellement pertinente peut être disponible comme **descripteur structurel**, **calcul conditionnel** ou **opération réellement implémentée**, selon son handoff et le registre courant. Par exemple, des éléments d'accueil, des évaluations et une décision peuvent être conservés par des capacités existantes alors que l'opérateur 34-034 ne sait pas construire la transformation initiatique ; une mémoire d'occurrence n'implique pas que l'opérateur 23 ou 34 a été calculé. Le succès d'un composant de workflow n'est pas la preuve du succès scientifique d'un autre composant. L'objectif est de faire fonctionner ce qui est autorisé, de façon utile et testable, plutôt que bloquer tout le système ou compléter les formules par invention.

## 6. Parcours opérationnels à éprouver

### 6.1. Constitution initiale par un développeur : ce n'est pas un rite par définition

Une application constitue TL0 avec une Mission, un Problème, un Maître M0, des Disciples initiaux, des ressources et Capacités. Le développeur peut recommencer pour TL1, TL2 ou cent systèmes. Il accomplit une responsabilité de constitution. **La répétition de ce travail n'est pas une ritualisation TL** ; une autorisation applicative de créer une instance n'est pas une reconnaissance communautaire. Des rites d'accueil pourront éventuellement se produire **dans** ces systèmes, selon leurs mécanismes propres.

### 6.2. Initiation sollicitée par un participant

D0 demande ou reçoit une proposition d'accueil ; M0 et C0 participent selon les relations pertinentes. Le système résout les moyens disponibles, les conditions et contenus éventuellement mobilisés. L'admission et l'accueil peuvent être traités par leurs opérations autorisées. Si la demande exige précisément le calcul de la transformation initiatique 34-034, l'exécution scientifique reste structurelle seulement. La demande, l'accueil observé, la décision et l'acquisition éventuelle ne sont pas confondus.

### 6.3. Rite de passage suscité par une évaluation

Une Évaluation–Régulation produit un résultat pertinent pour D1. La composition de fonctionnement ou l'application hôte appelle l'examen de la progression ; un Maître ou un Disciple aurait aussi pu le solliciter. L'examen des conditions conduit à une possibilité d'intervention de la Communauté. Le système ne déduit ni validation, ni autorité, ni rite exécuté de ce seul résultat numérique. Lorsqu'une transition est reconnue et les opérations correspondantes exécutables, les relations et la filiation pertinentes évoluent sans rupture de l'identité. Le saut de légitimité spécifié par 34-097 ne se calcule pas par défaut.

### 6.4. Vingt ou cent générations sans rappel du développeur

M0 forme plusieurs Disciples ; certains deviennent, dans les conditions admises, Maîtres-relais. Ils accompagnent d'autres Disciples, dans des Cohortes et branches coexistantes. Les rites et Pratiques ritualisées disponibles sont mobilisables par sollicitation ou par le fonctionnement au fil des générations. Le moteur conserve les identités, références et continuités sans reconstruire toute la constitution initiale à chaque relais. Les activités restent tributaires des ressources et appels d'exécution réellement fournis : cette autonomie **ne crée pas un scheduler auto-hébergé** ni une science qui fonctionnerait sans ressources.

### 6.5. Pratique répétée puis forme réutilisable

D1 et D2 réalisent des Pratiques avec des ressources communes et des retours distincts. La répétition et les observations sont exploitables ; une éventuelle ritualisation ne peut être déclarée que si les conditions scientifiques pertinentes sont établies. Une forme codifiée et disponible peut ensuite servir dans CP2 avec des participants différents sans reconstituer ses origines. Ne pas déduire une même transformation des Disciples, une fidélité garantie, un schème identique ou un nouveau rite de la simple réutilisation.

### 6.6. Rite, Artefact, corpus et environnement numérique

Une activité de rappel ou de transmission mobilise une sélection adressable du Livre sacré, un ou plusieurs Artefacts attribués et un Cadre pratique. Le contenu effectivement présenté peut servir de Discours ; les sélections et révisions sont résolues, les participants et origines restent identifiables. Le rituel n'est pas le corpus, le fichier, l'écran ou le provider utilisé. L'effet de mémoire, l'acquisition et la fidélité sont examinés par les opérations scientifiques applicables ; aucune modalité particulière (LLM, image, texte, geste simulé) n'est imposée.

### 6.7. Résultat incomplet et reprise sûre

Un participant sollicite une investiture pendant qu'un mécanisme de fonctionnement en déclenche l'examen. Une même transition ne doit pas être exécutée deux fois par inadvertance. Si un callback modifie une ressource externe puis expire, le runtime peut rapporter OUTCOME_INDETERMINATE. Le système ne doit pas convertir ce diagnostic en échec sans effet, ni réexécuter automatiquement le rite ; il doit réconcilier les faits observables avant toute nouvelle action. Si la fonctionnalité est structural_only, seule la représentation et les autres opérations indépendamment autorisées restent disponibles.

### 6.8. Critère de décision pour le codage

| Question posée à une fonctionnalité de rites/ritualisation | Décision de conception |
| --- | --- |
| Existe-t-il une opération déjà conforme et exécutable ? | La réutiliser ; ne pas créer une variante rituellement nommée |
| Le besoin est-il l'initiative, le contexte ou le raccord entre opérations ? | Employer composition/instances/relations et appel explicite, sous les mêmes contrats |
| La capacité existe-t-elle uniquement comme structure ? | Exposer sa portée, ses entrées et ses limites ; ne pas annoncer une réalisation scientifique |
| La représentation est-elle seulement documentaire ? | La rendre adressable et utile aux opérations ; ne pas la confondre avec l'exécution |
| Le comportement exige-t-il une nouvelle formule, un seuil, un pouvoir communautaire ou un provider inventé ? | Ne pas l'ajouter ; circonscrire la frontière contractuelle |
| Faut-il permettre une nouvelle génération ou forme réutilisée ? | Évoluer par instances/références existantes, sans exiger une nouvelle programmation scientifique |
| La réalisation provoque-t-elle des effets externes ou concurrents ? | Prévoir une cohérence et une reprise vérifiables, sans présumer des garanties absentes du runtime |


## 7. Nature des rites, rituels et ritualisation

**RR-01 — Trois fonctions à distinguer dans le design.**

| Notion présente dans les sources | Portée scientifique et fonction de conception | Contresens à éviter |
| --- | --- | --- |
| **Rite de passage/reconnaissance** | Acte situé, associé à une transition, à sa publicité communautaire, à une légitimité ou à une transmission, lorsque les conditions scientifiques s'appliquent | Simple modification de `status`, envoi d'une notification, cérémonie informatique supposée suffisante |
| **Rituel** | Forme d'activité symbolique et/ou codifiée qui porte une signification, une temporalité et des fonctions de mémoire, identité, transmission, fidélité ou validation selon son contexte | Boucle informatique, périodicité `cron`, entraînement `epoch`, checklist exécutée sans signification |
| **Ritualisation** | Stabilisation/codification progressive de Pratiques par répétition, interprétation et mémoire selon les sources, sans garantie universelle de convergence | Déduction automatique d'un rituel après N répétitions, mise en cache, compression ou `fit()` |

Les rites et rituels **ne sont ni une quatrième entité ni un neuvième objet fondamental de TL**. Ce sont des formes d'activité, de transmission et de reconnaissance à articuler avec les trois entités, les huit objets et les relations scientifiques déjà définies. Le rite de passage ne remplace pas la phase Validation, la reconnaissance et la légitimation prévues par les contrats.

**RR-02 — La forme symbolique n'impose pas une modalité humaine.** Les manuscrits donnent des exemples d'espaces, paroles, gestes, objets, insignes et rencontres ; leurs fonctions ne se réduisent ni au religieux ni à la cérémonie anthropomorphique. Dans un système informatique, une présentation de contenu, une manifestation observable, une action contextuelle, une transmission codifiée ou un acte communautaire référencé peut servir de **support ou de réalisation** de ces fonctions lorsque scientifiquement justifié. Ni interface graphique, ni langage naturel, ni agent LLM, ni « geste numérique » inventé ne sont obligatoires. Un message envoyé, une signature cryptographique, un événement logiciel ou un fichier ne devient pas un rite TL par nature.

**RR-03 — La signification est portée par les relations et conditions, non par le format.** Une forme rituelle n'est pas scientifiquement qualifiée par un nom (`initiation`, `investiture`) ou une suite de commandes. Sa fonction, les participants concernés, le Contexte, les contenus, l'autorité compétente, les réalisations effectives et leurs conséquences scientifiques doivent être examinés **seulement selon les sources applicables**. L'absence de preuve ou de moyen ne peut être compensée par une valeur par défaut.

## 8. Fonctions à couvrir sans nouveau moteur

**RR-04 — Réutiliser les familles décrites par le manuscrit.** Elles sont des **fonctions et exemples de source**, non un enum informatique clos, une procédure imposée ou une hiérarchie universelle.

| Fonction / occurrence | Articulation TL | Distinction indispensable |
| --- | --- | --- |
| Accueil et initiation | Entrée, relation Maître–Disciple et Communauté, engagements, première transmission | Invitation ou inscription informatique ≠ admission reconnue |
| Passage et validation | Examen communautaire, reconnaissance et mémoire de la décision | Examen favorable ≠ rite tenu ; rite déclaré ≠ validation obtenue |
| Transmission et investiture | Autonomisation, compétence à transmettre, autorisation, Maître-relais, filiation | Copie de modèle, promotion de rôle technique ≠ transformation scientifique |
| Régularité/entretien | Pratique, rappel, mémoire, identité, fidélité | Répétition numérique ≠ acquisition ou ritualisation démontrée |
| Réparation ou correction | Pratique, Évaluation–Régulation, traitement d'une divergence | Lancement d'un correctif ≠ correction de Tradition ou restauration de fidélité |
| Commémoration/rappel | Mémoire collective, références historiques, continuité | Archive ou sauvegarde ≠ mémoire scientifique intégrée |
| Formes contextualisées | Culture, Contexte, adaptations recevables, variantes/branches | Différence de protocole ≠ divergence scientifique ou schisme automatique |

Une même réalisation peut mobiliser plusieurs fonctions, plusieurs relations et objets ; enregistrer ses références communes une seule fois et qualifier séparément les effets réellement établis. Aucun passage par toutes ces fonctions n'est obligatoire à chaque apprentissage.

## 9. Une représentation computationnelle légère, explicite et évolutive

**RR-05 — Distinguer forme, occurrence, pièces et effets.** Ce sont quatre **responsabilités techniques** de représentation, pas quatre objets scientifiques supplémentaires :

1. **Forme identifiable** : référence d'une pratique ou d'un rite codifié lorsqu'elle existe, portée, contexte d'origine, versions, contenus et éléments symboliques **disponibles**, fonction éventuelle, relations et conditions applicables. Une forme peut être incomplète, locale, évolutive, ou simplement référencée.
2. **Occurrence située** : réalisation effectivement constatée ou tentative explicitement rapportée, instant/période, Cadre pratique, participants présents/représentés selon les faits, éléments effectivement mobilisés, contexte, source de l'observation. L'identification de l'occurrence n'en valide pas la portée scientifique.
3. **Pièces, contenus et preuves** : références aux Discours, Messages, Artefacts, sélections de corpus, travaux, observations, évaluations, validations, autorités et autres éléments, avec leurs révisions et dépendances. Ne pas imposer texte, vidéo, fichier, certificat ou extraction de schèmes internes.
4. **Conclusions et effets** : décisions scientifiquement autorisées, reconnaissance et limites, changements effectivement établis et références de mémoire. Les résultats partiels, divergents, non résolus ou inconnus restent distincts ; une intention ne devient pas un effet.

La **structure minimale d'information** doit permettre des références, une provenance et la distinction des trois faits suivants : *forme disponible*, *réalisation attestée*, *effet scientifiquement établi*. Elle ne doit pas exiger l'existence d'un rite au moment de la constitution de tout système TL ni une liste de champs exhaustifs avant toute activité.

**RR-06 — Identités et rattachements.** Un même rite peut être repris à différents moments, dans plusieurs Cadres pratiques et par des générations ou branches distinctes. Les occurrences sont distinctes ; des contenus et personnes peuvent être communs. L'enregistrement des participants et des contenus se fait par références vers les instances existantes, sans copies contradictoires. Le Cadre pratique n'est ni l'auteur du rite, ni l'autorité de validation ; la Communauté demeure l'entité scientifique concernée selon ses conditions.

**RR-07 — Versions et adaptation.** Une forme ritualisée peut être codifiée, adaptée au Contexte et évoluer. Distinguer une nouvelle version de forme, une nouvelle occurrence, une adaptation technique de représentation, une adaptation scientifiquement recevable et une réforme ou divergence de Tradition. Préserver l'historique, l'origine, les conditions de compatibilité et la portée des décisions. Une version adaptée n'hérite pas automatiquement de la fidélité démontrée pour une autre version. Le domaine 25 exige quatre catégories de preuves pour certains examens de fidélité culturelle ; ne pas inventer la métrique ou le rayon manquant.

## 10. Accueil, validation, transmission et investiture : séparer les actes

**RR-08 — Initiation : décrire sans exécuter un opérateur manquant.** La [source 34/Initiation](../../../maths/34-transmission-lifecycle/initiation-phase.md) écrit :

```math
\mathcal T_{\mathrm{init}}:\mathcal D\times\mathcal C\times\mathbb R^+ \longrightarrow\mathcal D'\times\mathcal M_{\mathrm{mem}}.
```

La [feature TLC-FC-34-TRANSMISSION-LIFECYCLE-034](../../../handoff/features/TLC-FC-34-TRANSMISSION-LIFECYCLE-034/README.md) conserve la signature, avec statut scientifique `defined` mais **exécution `structural_only`** : elle ne construit ni la procédure de rite, ni la nouvelle représentation du Disciple, ni l'encodage de mémoire. Une relation d'admission peut être établie par les opérations autorisées du parcours, mais **pas par une implémentation inventée** de cette feature.

Pour le design : permettre d'identifier le candidat, le Maître, la Communauté et les éléments connus d'accueil ; référencer contrat pédagogique, décisions pertinentes, observation de l'acte et mémoire lorsqu'elles existent. Ne pas affirmer que l'appel à une fonction d'accueil réalise la transformation mathématique ci-dessus.

**RR-09 — Validation : décision, rite et effets séparés.** Les manuscrits (§20.4) distinguent examen, décision communautaire, manifestation du rite et évolution de reconnaissance/légitimité. La [feature TLC-FC-34-TRANSMISSION-LIFECYCLE-097](../../../handoff/features/TLC-FC-34-TRANSMISSION-LIFECYCLE-097/README.md) est **`structural_only`, `preserved_unresolved`** : les tailles des sauts, la sémantique des événements et les conditions de stabilité sont insuffisamment établies.

Le gestionnaire d'instances peut référencer séparément candidature, évaluation, résultat de validation, occurrence rituelle et reconnaissance **dans la mesure où des mécanismes existants les autorisent**. Un rite absent ne doit pas être fabriqué ; un rite enregistré ne calcule pas de `Δr` ou `ΔL` arbitraire. Ne pas borner artificiellement la légitimité à `[0,1]`, ni attribuer un quorum, un seuil ou une décision implicites.

**RR-10 — Transmission et investiture : reconnaissance scientifique ≠ permission logicielle.** Les §§21.5.5 et 22.2–22.3 décrivent une préparation à transmettre, des conditions scientifiques et sociales, puis une investiture ou un rituel de transmission. Les relations avec le Maître d'origine et le graphe de lignée évoluent selon leurs règles ; une transmission ne se réduit pas à cloner un modèle ou à attribuer un rôle système.

Pour le produit, distinguer : résultat et preuve de maîtrise/transmission ; décision ou autorisation communautaire ; observation de l'investiture ; nouveau rôle scientifique effectivement reconnu ; référence de filiation et mémoire. **Ne jamais conclure à un Maître-relais par une simple occurrence rituelle, par un identifiant de rôle mis à jour ou par la présence d'un successeur potentiel.** Les conditions mathématiques correspondantes restent celles des sources ; aucune formule de promotion de remplacement n'est ajoutée.

## 11. Ritualisation, répétition, mémoire et faible volume de ressources

**RR-11 — Répétition et ritualisation ne sont pas synonymes.** La [Pratique, domaine 13](../../../maths/13-practice/practice.md) est située, intentionnelle et peut être répétée. Le domaine 33 pose une expression de limite de la répétition comme ritualisation, mais **précise expressément que des incréments de norme décroissante ne garantissent pas la convergence de la série**. Il serait faux de fournir une détection automatique « stabilisé après N passages » ou d'afficher une ritualisation aboutie au seul motif d'une diminution de perte ou d'une répétition identique de données.

La réalisation peut consigner la Pratique, sa réutilisation, les observations et transformations disponibles. Qualifier un effet mnésique ou de fidélité nécessite les opérandes et contrats correspondants ; répéter des époques de modèle, des inférences ou un script n'est pas un rite de TL.

**RR-12 — Mémoire : occurrences ponctuelles, pas effet automatique.** Le [domaine 23](../../../maths/23-memory/memory.md) représente les rites et commémorations parmi les événements ponctuels pouvant intervenir dans une mémoire héréditaire. Les mesures sur l'espace d'histoires, les poids et la représentation de `δ_ε` ne sont pas entièrement déterminés. Conserver un fait daté et ses références d'origine facilite la future mise en œuvre des opérations **qui seront effectivement autorisées**, mais ne calcule pas à lui seul une mémoire collective intégrée.

**RR-13 — Deux fonctionnalités conditionnelles du domaine 33, sans approximation implicite.**

| TLC-FC | Fonction et statut confirmé | Condition de conception |
| --- | --- | --- |
| [33-020](../../../handoff/features/TLC-FC-33-LOW-DATA-ARCHITECTURE-020/README.md) | Efficacité mnésique `μ_mem(T_rit)` ; **`conditionally_executable`**, `external_provider_required` | Projection, norme, facteur de participation, typage, dénominateur non nul et moyens exigés ; aucun epsilon ou fallback inventé |
| [33-030](../../../handoff/features/TLC-FC-33-LOW-DATA-ARCHITECTURE-030/README.md) | Filtrage rituel par convolution ; **`conditionally_executable`**, `external_provider_required` | Noyau K, intégration, domaine, causalité/normalisation/conditions aux limites seulement lorsqu'ils sont fournis par une source autorisée ; aucune convolution numérique présumée |

L'identité entre la limite de ritualisation et l'opérateur de filtrage, tous deux notés `T_rit` dans la source du domaine 33, **n'est pas démontrée** ; préserver des identifiants internes distincts et la notation originale dans la traçabilité. Le lien scientifique `33→04` demeure non résolu. Ne pas utiliser le seul nom « rituel » pour raccorder deux contrats ou sélectionner un provider.

**RR-14 — Ne pas ressusciter une métrique rejetée.** La [feature TLC-FC-32-DRIFT-AND-CORRECTION-017](../../../handoff/features/TLC-FC-32-DRIFT-AND-CORRECTION-017/README.md) garde l'exclusion d'une métrique mnésique historique au dénominateur identiquement nul `||X-X||`. Elle est **`structural_only`**. Ne pas la corriger, la régulariser ou la confondre avec la métrique conditionnelle distincte du domaine 33.

**RR-15 — Faibles ressources : rôle possible, non gain garanti.** Les fonctions de mémorisation, de rappel, de redondance, de pratique codifiée et de transmission entre générations peuvent contribuer à la continuité lorsque les observations ou supports sont rares. Les coûts de présentation, conservation, vérification, participation, adaptation et évaluation comptent également. Ni compactage informatique, ni réduction de données, ni relecture répétée d'un corpus ne sont automatiquement des bénéfices rituels ; aucune métrique de coût ne remplace une mesure scientifique TL.

## 12. Interfaces avec Artefacts, Livre sacré et Cadre pratique

**RR-16 — Artefacts et Discours.** Un rite peut mobiliser ou produire des contenus dans des formes numériques natives : arrays, séquences, graphes, traces, Artefacts attribués et contenus accessibles du Livre sacré. Un contenu peut être présenté comme Discours lors d'un rituel ; l'accès, la présentation, la réception, la compréhension et l'acquisition doivent rester distincts. Un fichier d'insigne ou une séquence numérique ne constitue pas automatiquement un Artefact attribué ou un rite scientifiquement reconnu.

**RR-17 — Livre sacré.** Le corpus validé peut fournir des contenus à un acte de rappel ou de transmission par sélection adressable de révisions, sans chargement intégral. L'inscription d'un rituel dans un corpus est une question distincte de la reconnaissance communautaire d'un **Artefact** et de la validité des occurrences du rituel. Ne pas confondre corpus accessible, contenu canonique, codification d'un rite et Tradition ; une branche peut employer des formes adaptées et des reconnaissances différentes selon les conditions autorisées.

**RR-18 — Cadre pratique.** Un rituel peut être réalisé dans un CP disponible, partagé et évolutif ; plusieurs rites ou occurrences peuvent se rapporter à plusieurs cadres si leurs contextes le justifient. Les ressources, participants, défis et conditions sont référencés, non dupliqués ; un CP peut servir d'accès ciblé aux occurrences et productions. Un CP n'est pas une Communauté, ne valide pas les rites et n'impose pas de rituel à ses participants.

**RR-19 — Culture, identité, temporalité, filiation.** Adapter les formes de rite à un milieu n'autorise ni la dissolution du noyau ni la certitude d'une fidélité globale. Le [contrat TLC-FC-25-CULTURE-007](../../../handoff/features/TLC-FC-25-CULTURE-007/README.md) est conditionnel et requiert quatre catégories de preuves, sans fournir de seuil scientifique universel de fidélité. Les occurrences peuvent contribuer aux références de mémoire et à la reconnaissance ; la Génération résulte d'une filiation établie, non d'une répétition chronologique ou d'une simple commémoration. Des Cohortes, Maîtres-relais et branches coexistent sans calendrier rituel global.

## 13. Architecture de produit : responsabilités à construire, pas une deuxième théorie

**RR-20 — Réutiliser les fondations réelles de tllib.** Les [README de tllib](https://github.com/Tradition-Learning-Community/tllib/blob/main/README.md), [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md), [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) et [runtime/providers](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/NATIVE-RUNTIME-PROVIDERS.md) prévoient un moteur scientifique C++20 unique, des identités, un dispatch et des providers explicites, des contrats de buffers, des erreurs structurées, une concurrence déclarée et un accès Python au même moteur. **Les 36 domaines scientifiques ne sont pas encore intégralement implémentés.** Aucun moteur rituel distinct, scheduler de cérémonies, base d'événements obligatoire ou interpréteur de scripts rituels n'est prescrit ici.

### 13.1. Responsabilités informationnelles minimales

| Responsabilité logicielle à raccorder à l'existant | Réalisation conceptuelle | Ce qui ne doit pas être revendiqué |
| --- | --- | --- |
| Référencer une forme ou une codification | Identité, version, portée et supports accessibles lorsque disponibles | Création d'un opérateur rituel scientifique complet |
| Constater une occurrence | Références aux participants, CP, temps, contenus, observations, origine | Rituel reconnu par le seul enregistrement |
| Accéder aux preuves | Sélections d'Artefacts/corpus, décisions, évaluations et provenance | Vérification scientifique automatique de toutes les preuves |
| Raccorder aux opérations autorisées | TLC-FC et conditions propres ; refus explicite des `structural_only` en calcul | Transfert du sens des contrats à une bibliothèque de workflow |
| Conserver les effets établis | Décision, reconnaissance, filiation ou mémoire avec preuve et portée | Mutation implicite de l'identité du Disciple ou de la Communauté |
| Continuer, importer, consulter | Identités/révisions/dépendances et portée de continuation | `.tl` = rite réalisé, mémoire scientifique ou Tradition |

Ces responsabilités peuvent être réalisées par les mécanismes communs d'instances, références, activités, preuves et portabilité déjà envisagés. **Aucune classe publique `Rite`, `RitualEngine`, `CeremonyManager` ou API nouvelle n'est décidée dans cette étude.** Les types exacts doivent dériver des besoins concrets des fonctionnalités et de l'architecture du produit.

### 13.2. L'appel réel d'une fonctionnalité reste régi par son handoff

Pour un TLC-FC `structural_only`, la bibliothèque peut représenter le descripteur et ses références, **mais ne doit pas présenter une procédure scientifique de rite comme exécutable**. Pour un TLC-FC `conditionally_executable`, vérifier les entrées, moyens externes et sorties exigés ; ne pas créer de provider par commodité. Une capacité technique qui enregistre une occurrence est distincte d'un handler de transformation TL.

Pour une activité impliquant des effets externes (fichiers, modèle partagé, callback, réseau), distinguer effet local, effet externe et issue indéterminée. Utiliser les garanties réellement disponibles du runtime ; son `OUTCOME_INDETERMINATE` après interruption externe interdit une relance aveugle. Les mutations locales conjointes qui doivent être cohérentes nécessiteront les garanties d'instances prévues par [R-04 à R-06](relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), **non encore garanties par le simple runtime actuel**.

### 13.3. Un exemple technique de raccord, non une API

```text
C0 possède une candidature D0 et des évaluations pertinentes.
Un acte de reconnaissance est présenté dans un CP donné :
  - référence de forme disponible ou absence de forme codifiée ;
  - occurrence observée, participants/contextes/temps ;
  - références vers les résultats autorisés du processus de Validation ;
  - décision ou reconnaissance seulement si effectivement établie ;
  - références de mémoire, de Discours et de contenus réellement mobilisés.

La demande « calculer le saut de légitimité par le rite » :
  -> TLC-FC-34-TRANSMISSION-LIFECYCLE-097 est structural_only ;
  -> aucun calcul de ΔL ni nouveau statut scientifique fictif.
```

L'exemple représente une possibilité d'enregistrement fidèle aux faits **sans prétendre exécuter l'opérateur non construit**. Une application peut choisir une présentation numérique différente : aucune simulation de geste, interface cérémonielle ou narration humaine n'est requise.

## 14. Exemples transversaux non normatifs

### 14.1. Entrée d'un Disciple D0

M0, C0 et un candidat D0 sont constitués selon les conditions du système. Des évaluations et éléments contractuels peuvent être disponibles. Le système peut consigner l'accueil, le Discours présenté et les participants d'une occurrence. **Cela ne convertit pas automatiquement un candidat en Disciple admis.** L'admission, les relations scientifiques et les effets de `T_init` dépendent des contrats applicables ; l'opérateur 34-034 reste structurel.

### 14.2. Rappel périodique d'un contenu dans un Cadre pratique

Une Communauté exploite un contenu validé et adressable de son Livre sacré, sous une forme récurrente dans CP1. Les références de corpus/révision, occurrences et participants peuvent être conservées. L'utilisation répétée de ce contenu peut être pertinente pour une Pratique et la mémoire ; elle **ne prouve ni transformation du Disciple, ni fidélité parfaite, ni efficacité mnésique calculée**. Les opérations 33-020 et 33-030 exigent leurs opérandes et moyens externes.

### 14.3. Passage à la transmission dans une autre génération

D1 démontre certains acquis et une capacité à enseigner ; des avis communautaires et un acte d'investiture peuvent exister. Le produit garde séparément les preuves, l'acte, l'autorisation reconnue, les relations transformées et la filiation. **Un modèle d'IA partagé, son fine-tuning, une distillation ou la mise à jour d'un rôle technique ne crée pas automatiquement un Maître-relais.** Plusieurs branches et transmissions peuvent coexister.

### 14.4. Une forme ritualisée adaptée par une autre Communauté

CP2 mobilise des supports numériques ou des modalités de présentation différentes de CP1. La forme d'origine, sa version adaptée, les contenus partagés et les conditions de reconnaissance sont identifiables. Une adaptation technique ne démontre ni conservation du noyau ni schisme ; les conditions du domaine Culture et les procédures scientifiques éventuelles s'appliquent séparément.

Ces exemples sont illustratifs de responsabilités du produit, non des réalisations ou réussites scientifiques observées.

## 15. Cas d'acceptation de design à préparer

Les cas `RR-Txx` sont des scénarios préparatoires et **ne remplacent pas les acceptance.json** des TLC-FC.

| ID | Situation | Comportement attendu |
| --- | --- | --- |
| RR-T01 | Constitution sans rite ni forme codifiée | Système possible si les autres conditions le permettent ; aucune instance fictive |
| RR-T02 | Simple entraînement répété ou planification `cron` | Aucune qualification automatique comme ritualisation ou rite |
| RR-T03 | Forme présente, aucune occurrence connue | Forme adressable ; pas de participation ou effet inventé |
| RR-T04 | Occurrence rapportée, source/provenance partielle | Faits connus conservés, inconnus explicites ; pas de reconnaissance induite |
| RR-T05 | Un rite mobilise trois relations et un Discours | Références communes sans duplication ; effets propres séparés |
| RR-T06 | Deux Communautés et deux versions d'une forme | Identités, contexte et décisions distincts ; aucune fusion ni schisme automatique |
| RR-T07 | Rite d'accueil, feature 34-034 demandée en exécution | Descripteur seulement ; aucune `D'` ni mémoire synthétique produite |
| RR-T08 | Validation puis occurrence rituelle | Décision, occurrence et effets distincts ; aucun saut chiffré 34-097 inventé |
| RR-T09 | Occurrence enregistrée sans validation communautaire | Absence de statut scientifique attribué par défaut |
| RR-T10 | Passage D1→Maître-relais, preuves manquantes | Pas de promotion scientifique par mutation de rôle applicatif |
| RR-T11 | Rappel de contenu validé du corpus | Résolution de la révision réellement utilisée, sans chargement global |
| RR-T12 | Une simple séquence de tokens utilisée comme rituel | Ne pas inférer Message transmis, acquis ou effet de mémoire |
| RR-T13 | Répétition avec incréments de norme décroissante | Ne pas conclure automatiquement à la convergence de la ritualisation |
| RR-T14 | 33-020, projection absente ou dénominateur nul | Refus/diagnostic approprié ; aucun epsilon de remplacement |
| RR-T15 | 33-030, noyau ou domaine d'intégration non fourni | Pas de convolution supposée ni de réponse fabriquée |
| RR-T16 | Confusion des deux `T_rit` du domaine 33 | Identités scientifiques locales préservées ; pas de raccord tacite |
| RR-T17 | Demande d'une métrique rejetée 32-017 | Exclusion maintenue ; aucune résurrection de la formule |
| RR-T18 | Examen de fidélité culturelle 25-007 incomplet | Pas de certification ; quatre catégories de preuves exigées |
| RR-T19 | Rite sur ressource partagée et concurrence | Accès/provenance cohérents ; pas de propagation scientifique implicite |
| RR-T20 | Provider interrompu après un effet externe possible | Issue indéterminée conservée ; aucune relance aveugle |
| RR-T21 | Export de références de rites, import autre système | Origine conservée ; pas de revalidation ni de transmission fictives |
| RR-T22 | Même Pratique dans deux CP avec rituels distincts | Pratique réutilisée, contextes/occurrences distincts, aucune règle globale |
| RR-T23 | Comparaison de formes de rappel sans TL/TL | Mesures techniques et preuves scientifiques séparées, coût total pris en compte |
| RR-T24 | Interface utilisateur n'affichant aucune cérémonie | Aucun effet scientifique imposé par une présentation absente |
| RR-T25 | Rite sollicité par un Disciple disposant des conditions | Même mécanisme scientifique que pour une initiative issue du fonctionnement ; aucune autorité présumée |
| RR-T26 | Rite examiné après une Évaluation–Régulation | Examen initié par composition ou appel hôte, sans scheduler scientifique caché |
| RR-T27 | Sollicitation et déclenchement par fonctionnement visent le même passage | Même transition non doublée ; aucune légitimité calculée deux fois |
| RR-T28 | Rite sollicité prématurément | Conditions et refus explicites ; aucun effet avant validation |
| RR-T29 | Condition d'apprentissage satisfaite, mais autorité communautaire absente | Aucun déclenchement universel ni reconnaissance implicite |
| RR-T30 | Deux Disciples ont des parcours concomitants | Identités, résultats, relations et filiations distincts |
| RR-T31 | Constituer cent systèmes similaires par le développeur | Répétition technique de constitution ; aucune ritualisation TL inférée |
| RR-T32 | Accueil initié depuis une application sans autorité TL | Permission informatique ≠ admission ou reconnaissance communautaire |
| RR-T33 | Maître sollicite et Communauté examine une investiture | Initiative, évaluation, autorisation, rite et transition raccordés sans fusion |
| RR-T34 | Conditions cumulatives du §22.2.2 satisfaites sans cérémonie déclarée | Ne pas ajouter un rite universel à l'indicateur ; respecter toutefois toute exigence du contrat spécifique |
| RR-T35 | Rite d'investiture observé sans compétences ou décision suffisantes | Pas de Maître-relais par cérémonie seule |
| RR-T36 | Nouveaux Maîtres-relais au fil de vingt générations | Pas d'appel humain obligatoire du développeur ; continuité des identités et filiations |
| RR-T37 | Aucun executor ou aucune ressource hôte disponible | Pas de progression automatique fictive ni de worker global inventé |
| RR-T38 | Forme rituelle disponible avant toute exécution | Peut être référencée ; ni occurrence ni effet présumés |
| RR-T39 | Forme créée par paramétrage de moyens déjà disponibles | Composition conforme permise ; pas d'injection d'un nouvel opérateur scientifique |
| RR-T40 | Adaptation d'une forme pour une autre branche | Conditions et révisions distinctes ; pas de fidélité transférée sans preuves |
| RR-T41 | Pratiques répétées mille fois sans preuve de ritualisation | Répétition représentable, qualification scientifique non inférée |
| RR-T42 | Forme ritualisée reconnue reprise par une nouvelle Cohorte | Réutilisation sans répéter son historique ; nouveaux effets à constater séparément |
| RR-T43 | Un modèle ou buffer partagé entre plusieurs Disciples | Identités scientifiques et transformations individuelles non fusionnées |
| RR-T44 | Callback ayant des effets externes puis OUTCOME_INDETERMINATE | Pas de relance automatique ni de double transition ; réconciliation requise |
| RR-T45 | Plusieurs références de Rite dans une opération de transmission | Références et provenance compatibles, pas de moteur de cérémonies séparé |
| RR-T46 | Handler non enregistré ou provider manquant | Refus selon le runtime réel ; pas de fallback ni enregistrement magique |
| RR-T47 | Même mécanisme appelé depuis C++ et Python | Un seul moteur scientifique et mêmes préconditions, sans divergence de sens |
| RR-T48 | Rite réalisé sans interface cérémonielle | Aucun écran imposé ; sens scientifique lié aux conditions et aux opérations |
| RR-T49 | Demande de calculer un saut de légitimité 34-097 | Frontière structural_only maintenue malgré un éventuel workflow technique utile |
| RR-T50 | Appel interrompu, rite conservé comme fait partiel | Tentative, preuve, effet et issue indéterminée non confondus |

## 16. Ce qui reste ouvert et ce que la conception décide

### 16.1. Réserves scientifiques à ne pas résoudre localement

- Les signatures `T_rit`, `T_init` et les variations validation/investiture du manuscrit **ne donnent pas de procédure numérique générique de rite** ; les handoffs structurels doivent rester structurels.
- La taille des sauts de reconnaissance/légitimité, certaines conditions de stabilité et la construction des événements restent ouvertes en domaine 34.
- La convergence de la ritualisation par répétition n'est pas établie par le seul décroissement des incréments en domaine 33.
- Les opérateurs homonymes de ritualisation et de filtrage du domaine 33 ne sont pas démontrés identiques ; les noyaux, espaces, projections et conditions de calcul doivent rester explicitement fournis lorsqu'exigés.
- La métrique historique de domaine 32-017 au dénominateur identiquement nul est **exclue**, non « à réparer ».
- La mémoire scientifique de domaine 23 ne se déduit pas du seul journal informatique ; la reconnaissance des Générations et les conditions propres à la filiation ne sont pas ajoutées par un rite.

Aucune réserve ci-dessus ne doit être « résolue » par l'implémentation documentaire, un seuil opportuniste, un modèle d'événement universel ou un provider inventé.

### 16.2. Décisions de conception prises à ce niveau

Les **RR-01 à RR-40** constituent des **orientations de design pré-implémentation**, non des règles scientifiques nouvelles, types publics arrêtés ou modifications des contrats. Elles fixent en priorité le **fonctionnement computationnel** : mécanismes prévus dans tllib, deux origines d'initiative convergeant vers les mêmes contrôles, continuité sans rappel systématique du développeur, composition de capacités existantes, séparation initiative–autorité–réalisation–effet, ritualisation liée à la Pratique et reprise générationnelle. Elles conservent les frontières scientifiques, la distinction entre formes et occurrences, et les raccordements avec Pratique, Cadre pratique, Communauté, Évaluation–Régulation, mémoire, Artefacts et corpus. Les RR-01 à RR-20 du brouillon initial sont conservées ; RR-21 à RR-40 formalisent les clarifications opérationnelles élaborées dans la discussion.

La conception générale est **consolidée au niveau préparatoire**. L'étape de développement est le raccord des capacités et de leurs invocations au moteur existant, la cohérence des instances et des mutations, l'interopérabilité C++/Python, l'intégration **des fonctionnalités réellement exécutables ou structurelles selon leurs contrats** et les tests de conformité, en particulier RR-T01 à RR-T50. Les types, signatures et choix de persistance seront dérivés du code et des tests, non fixés artificiellement par cette étude. Aucune autre famille de rituels, phase obligatoire, nouvelle entité/objet scientifique ou moteur autonome n'est créée.

**Aucune modification de `maths/`, `registry/`, `handoff/`, du manuscrit ou du code `tllib` n'est autorisée par cette étude.**
