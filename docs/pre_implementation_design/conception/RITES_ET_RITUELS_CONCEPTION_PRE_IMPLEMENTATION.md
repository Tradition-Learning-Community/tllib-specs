# Rites et rituels — conception pré-implémentation pour tllib

**Statut :** conception générale préparatoire consolidée, **non normative** ; interfaces, stockage et tests restent à réaliser.  
**Date :** 2 décembre 2026.  
**Périmètre :** rites d'accueil, de passage, de validation, de transmission et d'investiture ; pratiques ritualisées, mémoire, rappel, fidélité, adaptation, reconnaissance, continuité et mise en œuvre computationnelle.  
**Produit :** `tllib` (moteur scientifique C++20 unique, API C++/Python, runtime et providers explicites).  
**Livraison :** responsabilités de conception, frontières contractuelles, exemples et cas d'acceptation à préparer ; **aucune exécution scientifique TL, aucune nouvelle équation ni nouveau contrat**.

## 1. Autorité, sources et continuité

Cette étude complète les trois derniers travaux ciblés : [Artefacts, Livre sacré et corpus validé](ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md) ; [Cadre pratique](CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md) ; et les précédents travaux de [Pratique et Expérience vécue](objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [Communauté](entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Évaluation–Régulation](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [sept phases](SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [mémoire et dimensions complémentaires](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md), [Tradition A–B–C](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md) et [ressources/low-data](FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md). **Ne pas les réécrire ni les réouvrir.**

Le manuscrit scientifique principal `Tradition Learning - main.pdf` pose les fonctions de la Communauté, de la Pratique, de la validation et de la transmission ; le manuscrit développé `TraditionLearning.pdf` précise notamment :

- **§10.1.2 (p. 542–543 imprimées)** : rituels comme soutiens de mémoire, fidélité, incorporation, identification, transmission, validation ; formes périodiques, de passage, réparation et commémoration ; adaptations sous conditions.
- **§12.1.3–12.1.4 (pp. 560–562)** : Pratique répétée, ritualisation, redondance et ancrages mémoriels en environnements peu dotés.
- **§15.5.3 (p. 594)** : rituels d'accueil en Initiation ; **§20.4.1–20.4.4 (pp. 666–667)** : rites de passage, légitimité, reconnaissance, typologie et opérateur de rite de validation.
- **§21.5.5 (p. 681)** : rituel de transmission ; **§22.2.2–22.2.3 (pp. 686–688)** : conditions et investiture du Maître-relais.
- Les sections connexes sur la Communauté, les Messages et Discours, les Principes, les Valeurs, la culture, la mémoire et l'institutionnalisation conservent leur portée scientifique propre.

Sur **`tllib-specs/main`**, les autorités mathématiques directement pertinentes sont : [Pratique, domaine 13](../../../maths/13-practice/practice.md), [Communauté, 02](../../../maths/02-community/community.md), [Cascade, 17](../../../maths/17-cascade-transmission/cascade-transmission-system.md), [Mémoire, 23](../../../maths/23-memory/memory.md), [Culture, 25](../../../maths/25-culture/culture.md), [Institutionnalisation, 31](../../../maths/31-institutionalization/institutionalization.md), [Faibles données, 33](../../../maths/33-low-data-architecture/architectural-principles-for-low-data-environments.md), [Initiation, 34](../../../maths/34-transmission-lifecycle/initiation-phase.md), [Validation, 34](../../../maths/34-transmission-lifecycle/validation-phase.md) et [Autonomisation, 34](../../../maths/34-transmission-lifecycle/empowerment-phase.md). Les handoffs TLC-FC, leurs statuts et leurs acceptance.json définissent les possibilités d'exécution ; **ce document n'y substitue pas une interprétation plus permissive**.

## 2. Nature des rites, rituels et ritualisation

**RR-01 — Trois fonctions à distinguer dans le design.**

| Notion présente dans les sources | Portée scientifique et fonction de conception | Contresens à éviter |
| --- | --- | --- |
| **Rite de passage/reconnaissance** | Acte situé, associé à une transition, à sa publicité communautaire, à une légitimité ou à une transmission, lorsque les conditions scientifiques s'appliquent | Simple modification de `status`, envoi d'une notification, cérémonie informatique supposée suffisante |
| **Rituel** | Forme d'activité symbolique et/ou codifiée qui porte une signification, une temporalité et des fonctions de mémoire, identité, transmission, fidélité ou validation selon son contexte | Boucle informatique, périodicité `cron`, entraînement `epoch`, checklist exécutée sans signification |
| **Ritualisation** | Stabilisation/codification progressive de Pratiques par répétition, interprétation et mémoire selon les sources, sans garantie universelle de convergence | Déduction automatique d'un rituel après N répétitions, mise en cache, compression ou `fit()` |

Les rites et rituels **ne sont ni une quatrième entité ni un neuvième objet fondamental de TL**. Ce sont des formes d'activité, de transmission et de reconnaissance à articuler avec les trois entités, les huit objets et les relations scientifiques déjà définies. Le rite de passage ne remplace pas la phase Validation, la reconnaissance et la légitimation prévues par les contrats.

**RR-02 — La forme symbolique n'impose pas une modalité humaine.** Les manuscrits donnent des exemples d'espaces, paroles, gestes, objets, insignes et rencontres ; leurs fonctions ne se réduisent ni au religieux ni à la cérémonie anthropomorphique. Dans un système informatique, une présentation de contenu, une manifestation observable, une action contextuelle, une transmission codifiée ou un acte communautaire référencé peut servir de **support ou de réalisation** de ces fonctions lorsque scientifiquement justifié. Ni interface graphique, ni langage naturel, ni agent LLM, ni « geste numérique » inventé ne sont obligatoires. Un message envoyé, une signature cryptographique, un événement logiciel ou un fichier ne devient pas un rite TL par nature.

**RR-03 — La signification est portée par les relations et conditions, non par le format.** Une forme rituelle n'est pas scientifiquement qualifiée par un nom (`initiation`, `investiture`) ou une suite de commandes. Sa fonction, les participants concernés, le Contexte, les contenus, l'autorité compétente, les réalisations effectives et leurs conséquences scientifiques doivent être examinés **seulement selon les sources applicables**. L'absence de preuve ou de moyen ne peut être compensée par une valeur par défaut.

## 3. Fonctions à couvrir sans nouveau moteur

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

## 4. Une représentation computationnelle légère, explicite et évolutive

**RR-05 — Distinguer forme, occurrence, pièces et effets.** Ce sont quatre **responsabilités techniques** de représentation, pas quatre objets scientifiques supplémentaires :

1. **Forme identifiable** : référence d'une pratique ou d'un rite codifié lorsqu'elle existe, portée, contexte d'origine, versions, contenus et éléments symboliques **disponibles**, fonction éventuelle, relations et conditions applicables. Une forme peut être incomplète, locale, évolutive, ou simplement référencée.
2. **Occurrence située** : réalisation effectivement constatée ou tentative explicitement rapportée, instant/période, Cadre pratique, participants présents/représentés selon les faits, éléments effectivement mobilisés, contexte, source de l'observation. L'identification de l'occurrence n'en valide pas la portée scientifique.
3. **Pièces, contenus et preuves** : références aux Discours, Messages, Artefacts, sélections de corpus, travaux, observations, évaluations, validations, autorités et autres éléments, avec leurs révisions et dépendances. Ne pas imposer texte, vidéo, fichier, certificat ou extraction de schèmes internes.
4. **Conclusions et effets** : décisions scientifiquement autorisées, reconnaissance et limites, changements effectivement établis et références de mémoire. Les résultats partiels, divergents, non résolus ou inconnus restent distincts ; une intention ne devient pas un effet.

La **structure minimale d'information** doit permettre des références, une provenance et la distinction des trois faits suivants : *forme disponible*, *réalisation attestée*, *effet scientifiquement établi*. Elle ne doit pas exiger l'existence d'un rite au moment de la constitution de tout système TL ni une liste de champs exhaustifs avant toute activité.

**RR-06 — Identités et rattachements.** Un même rite peut être repris à différents moments, dans plusieurs Cadres pratiques et par des générations ou branches distinctes. Les occurrences sont distinctes ; des contenus et personnes peuvent être communs. L'enregistrement des participants et des contenus se fait par références vers les instances existantes, sans copies contradictoires. Le Cadre pratique n'est ni l'auteur du rite, ni l'autorité de validation ; la Communauté demeure l'entité scientifique concernée selon ses conditions.

**RR-07 — Versions et adaptation.** Une forme ritualisée peut être codifiée, adaptée au Contexte et évoluer. Distinguer une nouvelle version de forme, une nouvelle occurrence, une adaptation technique de représentation, une adaptation scientifiquement recevable et une réforme ou divergence de Tradition. Préserver l'historique, l'origine, les conditions de compatibilité et la portée des décisions. Une version adaptée n'hérite pas automatiquement de la fidélité démontrée pour une autre version. Le domaine 25 exige quatre catégories de preuves pour certains examens de fidélité culturelle ; ne pas inventer la métrique ou le rayon manquant.

## 5. Accueil, validation, transmission et investiture : séparer les actes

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

## 6. Ritualisation, répétition, mémoire et faible volume de ressources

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

## 7. Interfaces avec Artefacts, Livre sacré et Cadre pratique

**RR-16 — Artefacts et Discours.** Un rite peut mobiliser ou produire des contenus dans des formes numériques natives : arrays, séquences, graphes, traces, Artefacts attribués et contenus accessibles du Livre sacré. Un contenu peut être présenté comme Discours lors d'un rituel ; l'accès, la présentation, la réception, la compréhension et l'acquisition doivent rester distincts. Un fichier d'insigne ou une séquence numérique ne constitue pas automatiquement un Artefact attribué ou un rite scientifiquement reconnu.

**RR-17 — Livre sacré.** Le corpus validé peut fournir des contenus à un acte de rappel ou de transmission par sélection adressable de révisions, sans chargement intégral. L'inscription d'un rituel dans un corpus est une question distincte de la reconnaissance communautaire d'un **Artefact** et de la validité des occurrences du rituel. Ne pas confondre corpus accessible, contenu canonique, codification d'un rite et Tradition ; une branche peut employer des formes adaptées et des reconnaissances différentes selon les conditions autorisées.

**RR-18 — Cadre pratique.** Un rituel peut être réalisé dans un CP disponible, partagé et évolutif ; plusieurs rites ou occurrences peuvent se rapporter à plusieurs cadres si leurs contextes le justifient. Les ressources, participants, défis et conditions sont référencés, non dupliqués ; un CP peut servir d'accès ciblé aux occurrences et productions. Un CP n'est pas une Communauté, ne valide pas les rites et n'impose pas de rituel à ses participants.

**RR-19 — Culture, identité, temporalité, filiation.** Adapter les formes de rite à un milieu n'autorise ni la dissolution du noyau ni la certitude d'une fidélité globale. Le [contrat TLC-FC-25-CULTURE-007](../../../handoff/features/TLC-FC-25-CULTURE-007/README.md) est conditionnel et requiert quatre catégories de preuves, sans fournir de seuil scientifique universel de fidélité. Les occurrences peuvent contribuer aux références de mémoire et à la reconnaissance ; la Génération résulte d'une filiation établie, non d'une répétition chronologique ou d'une simple commémoration. Des Cohortes, Maîtres-relais et branches coexistent sans calendrier rituel global.

## 8. Architecture de produit : responsabilités à construire, pas une deuxième théorie

**RR-20 — Réutiliser les fondations réelles de tllib.** Les [README de tllib](https://github.com/Tradition-Learning-Community/tllib/blob/main/README.md), [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md), [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) et [runtime/providers](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/NATIVE-RUNTIME-PROVIDERS.md) prévoient un moteur scientifique C++20 unique, des identités, un dispatch et des providers explicites, des contrats de buffers, des erreurs structurées, une concurrence déclarée et un accès Python au même moteur. **Les 36 domaines scientifiques ne sont pas encore intégralement implémentés.** Aucun moteur rituel distinct, scheduler de cérémonies, base d'événements obligatoire ou interpréteur de scripts rituels n'est prescrit ici.

### 8.1. Responsabilités informationnelles minimales

| Responsabilité logicielle à raccorder à l'existant | Réalisation conceptuelle | Ce qui ne doit pas être revendiqué |
| --- | --- | --- |
| Référencer une forme ou une codification | Identité, version, portée et supports accessibles lorsque disponibles | Création d'un opérateur rituel scientifique complet |
| Constater une occurrence | Références aux participants, CP, temps, contenus, observations, origine | Rituel reconnu par le seul enregistrement |
| Accéder aux preuves | Sélections d'Artefacts/corpus, décisions, évaluations et provenance | Vérification scientifique automatique de toutes les preuves |
| Raccorder aux opérations autorisées | TLC-FC et conditions propres ; refus explicite des `structural_only` en calcul | Transfert du sens des contrats à une bibliothèque de workflow |
| Conserver les effets établis | Décision, reconnaissance, filiation ou mémoire avec preuve et portée | Mutation implicite de l'identité du Disciple ou de la Communauté |
| Continuer, importer, consulter | Identités/révisions/dépendances et portée de continuation | `.tl` = rite réalisé, mémoire scientifique ou Tradition |

Ces responsabilités peuvent être réalisées par les mécanismes communs d'instances, références, activités, preuves et portabilité déjà envisagés. **Aucune classe publique `Rite`, `RitualEngine`, `CeremonyManager` ou API nouvelle n'est décidée dans cette étude.** Les types exacts doivent dériver des besoins concrets des fonctionnalités et de l'architecture du produit.

### 8.2. L'appel réel d'une fonctionnalité reste régi par son handoff

Pour un TLC-FC `structural_only`, la bibliothèque peut représenter le descripteur et ses références, **mais ne doit pas présenter une procédure scientifique de rite comme exécutable**. Pour un TLC-FC `conditionally_executable`, vérifier les entrées, moyens externes et sorties exigés ; ne pas créer de provider par commodité. Une capacité technique qui enregistre une occurrence est distincte d'un handler de transformation TL.

Pour une activité impliquant des effets externes (fichiers, modèle partagé, callback, réseau), distinguer effet local, effet externe et issue indéterminée. Utiliser les garanties réellement disponibles du runtime ; son `OUTCOME_INDETERMINATE` après interruption externe interdit une relance aveugle. Les mutations locales conjointes qui doivent être cohérentes nécessiteront les garanties d'instances prévues par [R-04 à R-06](relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), **non encore garanties par le simple runtime actuel**.

### 8.3. Un exemple technique de raccord, non une API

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

## 9. Exemples transversaux non normatifs

### 9.1. Entrée d'un Disciple D0

M0, C0 et un candidat D0 sont constitués selon les conditions du système. Des évaluations et éléments contractuels peuvent être disponibles. Le système peut consigner l'accueil, le Discours présenté et les participants d'une occurrence. **Cela ne convertit pas automatiquement un candidat en Disciple admis.** L'admission, les relations scientifiques et les effets de `T_init` dépendent des contrats applicables ; l'opérateur 34-034 reste structurel.

### 9.2. Rappel périodique d'un contenu dans un Cadre pratique

Une Communauté exploite un contenu validé et adressable de son Livre sacré, sous une forme récurrente dans CP1. Les références de corpus/révision, occurrences et participants peuvent être conservées. L'utilisation répétée de ce contenu peut être pertinente pour une Pratique et la mémoire ; elle **ne prouve ni transformation du Disciple, ni fidélité parfaite, ni efficacité mnésique calculée**. Les opérations 33-020 et 33-030 exigent leurs opérandes et moyens externes.

### 9.3. Passage à la transmission dans une autre génération

D1 démontre certains acquis et une capacité à enseigner ; des avis communautaires et un acte d'investiture peuvent exister. Le produit garde séparément les preuves, l'acte, l'autorisation reconnue, les relations transformées et la filiation. **Un modèle d'IA partagé, son fine-tuning, une distillation ou la mise à jour d'un rôle technique ne crée pas automatiquement un Maître-relais.** Plusieurs branches et transmissions peuvent coexister.

### 9.4. Une forme ritualisée adaptée par une autre Communauté

CP2 mobilise des supports numériques ou des modalités de présentation différentes de CP1. La forme d'origine, sa version adaptée, les contenus partagés et les conditions de reconnaissance sont identifiables. Une adaptation technique ne démontre ni conservation du noyau ni schisme ; les conditions du domaine Culture et les procédures scientifiques éventuelles s'appliquent séparément.

Ces exemples sont illustratifs de responsabilités du produit, non des réalisations ou réussites scientifiques observées.

## 10. Cas d'acceptation de design à préparer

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

## 11. Ce qui reste ouvert et ce que la conception décide

### 11.1. Réserves scientifiques à ne pas résoudre localement

- Les signatures `T_rit`, `T_init` et les variations validation/investiture du manuscrit **ne donnent pas de procédure numérique générique de rite** ; les handoffs structurels doivent rester structurels.
- La taille des sauts de reconnaissance/légitimité, certaines conditions de stabilité et la construction des événements restent ouvertes en domaine 34.
- La convergence de la ritualisation par répétition n'est pas établie par le seul décroissement des incréments en domaine 33.
- Les opérateurs homonymes de ritualisation et de filtrage du domaine 33 ne sont pas démontrés identiques ; les noyaux, espaces, projections et conditions de calcul doivent rester explicitement fournis lorsqu'exigés.
- La métrique historique de domaine 32-017 au dénominateur identiquement nul est **exclue**, non « à réparer ».
- La mémoire scientifique de domaine 23 ne se déduit pas du seul journal informatique ; la reconnaissance des Générations et les conditions propres à la filiation ne sont pas ajoutées par un rite.

Aucune réserve ci-dessus ne doit être « résolue » par l'implémentation documentaire, un seuil opportuniste, un modèle d'événement universel ou un provider inventé.

### 11.2. Décisions de conception prises à ce niveau

Les **RR-01 à RR-20** constituent des **orientations de design pré-implémentation**, non des règles scientifiques nouvelles, types publics arrêtés ou modifications des contrats. Elles fixent la séparation entre rites, rituels, ritualisation, occurrences et effets ; permettent leur représentation partielle ; préservent l'articulation avec Pratique, CP, Communauté, Évaluation–Régulation, mémoire et corpus ; interdisent les transformations et promotions automatiques ; et raccordent les statuts TLC-FC au moteur et runtime réels.

La conception générale peut être considérée **consolidée au niveau préparatoire**. L'étape de développement future est l'architecture des instances/références et l'intégration **des fonctionnalités qui sont réellement exécutable ou structurelles selon leurs contrats**, avec tests de conformité et exemples traversant C++ et Python. Aucune autre famille de rituels, phase obligatoire, nouvelle entité/objet scientifique ou moteur autonome n'est créée.

**Aucune modification de `maths/`, `registry/`, `handoff/`, du manuscrit ou du code `tllib` n'est autorisée par cette étude.**
