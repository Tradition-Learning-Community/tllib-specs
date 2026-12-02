# Tradition TL — développement, transformations, portabilité et continuité : conception pré-implémentation (A–B–C)

**Statut :** conception produit consolidée, préparatoire et non normative — 1er décembre 2026.  
**Produit visé :** `tllib` (moteur scientifique C++20 unique ; API C++ et Python ; runtime et providers explicites).  
**Périmètre :** étude A (développement et organisation de la Tradition), étude B (transformations, codification et fidélité), étude C (dérive, régulation, réforme, branches et continuité).  
**Livraison :** décisions de design à confronter au code et aux contrats au moment de l'implémentation. Aucune définition, équation, fonctionnalité TLC-FC ou preuve scientifique n'est créée, modifiée ou exécutée ici.

## 1. Autorité, réemploi et objectif

Le manuscrit *Tradition Learning - main.pdf* reste l'autorité théorique générale ; le manuscrit développé *TraditionLearning.pdf*, notamment les **parties VIII et IX** (expansion, institutionnalisation, stabilité, dérive et correction) et ses passages sur la transmission secondaire, expose les mécanismes concernés. Leurs équations et démonstrations **ne sont pas recopiées** dans cette étude.

Dans `tllib-specs`, les autorités directement utiles sont :

- [Cascade de transmission — domaine 17](../../../maths/17-cascade-transmission/cascade-transmission-system.md), [Évaluation — domaine 18](../../../maths/18-evaluation/evaluation.md), [Régulation — domaine 19](../../../maths/19-regulation/regulation.md) ;
- [Invariants — domaine 04](../../../maths/04-invariants/invariants.md), [Mémoire — domaine 23](../../../maths/23-memory/memory.md), [Contexte — domaine 24](../../../maths/24-context/context.md), [Identité — domaine 26](../../../maths/26-identity/identity.md), [Réflexivité — domaine 27](../../../maths/27-reflexivity/reflexivity.md) et [Finalité — domaine 28](../../../maths/28-finality-and-evolutionary-teleology/finality-and-evolutionary-teleology.md) ;
- [Propagation générationnelle — domaine 29](../../../maths/29-generational-propagation/generational-propagation.md), [Expansion — domaine 30](../../../maths/30-expansion/expansion.md), [Institutionnalisation — domaine 31](../../../maths/31-institutionalization/institutionalization.md), [Dérive et correction — domaine 32](../../../maths/32-drift-and-correction/stability-drift-and-correction.md), [Fidélité — domaine 35](../../../maths/35-fidelity-to-invariant-core/fidelity-to-the-invariant-core.md) ;
- leurs inventaires `registry/domain-progress/` et contrats `handoff/features/TLC-FC-...`, **consultables fonctionnalité par fonctionnalité** au snapshot retenu.

Cette conception **réutilise**, sans leur substituer une seconde implémentation :

- [Constitution et frontières](CONSTITUTION_ET_FRONTIERES.md), [Mission — représentation](MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md) et [Mission — Portée](MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md) ;
- [Entités](entities/README.md), [Objets](objects/README.md), [Relations — R-01 à R-06](relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md) ;
- [Cohortes, Générations et Cascades](structures/README.md), en particulier [Cascade — CT-1 à CT-3](structures/CASCADE_TRANSMISSION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md) ;
- [Évaluation–Régulation — IV-01 à IV-10](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Dimensions complémentaires](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md), [Pratique et Expérience vécue](objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [Message](objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [Principe](objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md) et [Étude IML/SciML](APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md).

**Question produit commune :** comment un système TL fait-il vivre, transforme-t-il, évalue-t-il, transporte-t-il et poursuit-il un héritage scientifique, sans confondre la représentation informatique des faits avec leur qualification scientifique ?

Les codes **A-01 à A-20**, **B-01 à B-15** et **C-01 à C-15** ci-dessous désignent des **orientations de conception de ce document**, et non des identifiants TLC-FC, de nouvelles lois ou des engagements d'API.

## 2. Frontières communes aux études A, B et C

La Tradition est l'héritage vivant, intégré, évolutif et transmissible de TL. Elle **n'est pas** un neuvième objet fondamental, un fichier, une solution, un modèle, des poids, un ensemble de schèmes, un graphe ou une collection d'artefacts. Elle met en jeu les **trois entités** (Maître, Disciple, Communauté), les **huit objets** (Message, Principes, Valeurs, Vertus, Capacités, Compétences, Pratique, Expérience vécue), leurs relations et les mécanismes scientifiques concernés.

| Notion | Responsable ou rôle dans la conception | Confusion interdite |
| --- | --- | --- |
| **Système TL** | Périmètre de constitution et de gestion des instances, activités, relations et ressources associées | Un système = toute l'application, ou = une Tradition |
| **Tradition** | Héritage scientifique auquel des participants, contenus, transmissions et contributions se rapportent | Un conteneur complet dont tous les champs seraient connus dès l'initialisation |
| **Objet TL** | Instance de l'un des huit objets, avec ses définitions et relations propres | Une catégorie générique de métadonnées techniques |
| **Mission / Problème** | Orientation et problème computationnels de l'entreprise ; formulations évolutives | Score, solution ou configuration du modèle |
| **Ressource / modèle** | Moyen, état ou résultat informatique mobilisable dans une activité | Maître, Disciple ou Tradition par sa seule nature |
| **Schème** | Terme de travail pour des contenus représentationnels internes acquis ou modifiés, parfois distribués | Poids individuel, activation, neuvième objet TL |
| **Contribution / transformation** | Fait ou activité documentable, éventuellement reconnu selon ses conditions | Développement de Tradition acquis dès qu'un fichier ou poids change |
| **Paquet portable `.tl`** | Représentation technique exportée avec un périmètre et des dépendances explicites | La Tradition vivante elle-même ou une preuve de transmission |

Les frontières de fonctionnement restent distinctes : **système constitué**, **opération scientifiquement exécutable**, **apprentissage effectivement constaté** et **développement de Tradition étayé**. Une représentation peut rester partielle ; aucune structure déclarative ne doit faire croire à une exécution ou à une reconnaissance scientifique.

## 3. Étude A — Développement, représentation, portabilité et continuation

### 3.1. Représentation du patrimoine vivant

**A-01 à A-08 — orientation :** représenter l'héritage par les références et compositions des **instances scientifiques déjà gérées**, leurs contenus accessibles, acquis, relations, transmissions, activités, preuves et contributions. La représentation peut être **partielle, distribuée et évolutive** ; elle ne requiert ni une unique classe « Tradition » propriétaire de tout, ni huit champs toujours remplis, ni une base centrale pour tous les systèmes.

Répartition logique, sans duplication des autorités :

| Information | Responsable logique à réutiliser | Représentation au niveau de l'héritage |
| --- | --- | --- |
| Acteurs, rôles scientifiques et participation | Entités et gestionnaire du système | Références contextualisées ; identité des participants non dupliquée |
| Huit objets et acquis accessibles | Instances propres de chaque objet et ressources pertinentes | Références à leurs représentations et conditions ; jamais un substitut uniforme |
| Relations, filiation, Cohortes, Générations et Cascades | Études Relations et Structures | Relations pertinentes vers les mêmes instances |
| Activités, transformations, évaluations et interventions | Activités, ER, contrats concernés | Provenance et résultats référencés une fois |
| Continuité, mémoire, contributions et reconnaissances | Mécanismes scientifiques applicables | Historique étayé, non une synthèse inventée |
| Modèles, données, logiciels et environnements | Application, ressources et providers | Références ou dépendances explicites ; aucun transfert de propriété automatique |

Un Disciple peut produire un nouvel acquis, une Pratique peut être adaptée et une Communauté peut reconnaître une contribution ; **ces faits ne doivent pas fusionner** en un événement unique « Tradition mise à jour ». La diffusion ou duplication d'un contenu n'établit pas sa transmission scientifique, et une mise à jour de modèle n'établit pas la transformation d'un Disciple.

### 3.2. Plusieurs systèmes, Traditions et modèles

Une Tradition peut contribuer à plusieurs systèmes TL. Un système ou une application peut mobiliser plusieurs Traditions. Un modèle peut être utilisé par plusieurs travaux et recevoir des contributions associées à plusieurs Traditions, **sans les contenir nécessairement comme entités informatiques**.

Exemples de cardinalités à préserver :

- une Tradition T0 intervient dans les activités de **30 modèles** différents ;
- un modèle M0 est travaillé au moyen de contributions provenant de **quatre Traditions** distinctes ;
- deux systèmes partagent une ressource sans partager automatiquement tous leurs participants, relations ou filiations ;
- deux expressions d'un même Principe peuvent utiliser des représentations mathématiques distinctes ; leur équivalence exige une justification appropriée.

La provenance est rattachée **aux activités, représentations, révisions, contributions et usages concernés**. Aucun champ exclusif `model.tradition_id` n'est requis ou acceptable comme modèle général.

**Centres, écoles, Communautés, systèmes et Traditions restent différents.** Le polycentrisme ne prescrit ni synchronisation globale ni autorité informatique centrale unique.

### 3.3. Trois modes développeur et héritage interne

| Situation | Attendu | Ne pas inférer |
| --- | --- | --- |
| **Fondation** | Constituer le système avec les informations initialement disponibles ; permettre acquisitions, acteurs et relations futurs | Huit objets et tous les acteurs déjà renseignés |
| **Réutilisation d'une Tradition** | Mobiliser un héritage accessible dans un nouveau système ou travail | Nouvelle transmission Maître–Disciple accomplie |
| **Continuation d'un système** | Reprendre les instances, activités, relations et états nécessaires d'une situation antérieure | Nouvel état scientifique de la Tradition par la seule restauration |
| **Transmission interne** | Enregistrer des transmissions établies entre Maîtres, Disciples, Communautés et générations | Identité avec l'importation technique |

La filiation intergénérationnelle **n'est pas** un mode développeur. Un nouveau Disciple peut rejoindre un système repris sans que son arrivée constitue d'emblée une Génération ou une Branche reconnue.

### 3.4. Portabilité : un `.tl` proposé, deux exploitations

**`.tl` est mentionné au §22.5.5 du manuscrit développé pour la transmission du Livre sacré ; son format physique et son emploi élargi restent des choix de design, non une norme ou une API déjà définie.** Un export représente ce qui est **accessible et transportable** de l'héritage et, si nécessaire, de l'état du système. Il ne capture jamais à lui seul toute la Tradition vivante.

| Périmètre exporté | Exploitation possible | Garanties nécessaires |
| --- | --- | --- |
| **Acquis réutilisables** | Importer seulement les contenus, pratiques, représentations, ressources et dépendances choisies ; commencer un autre travail sans restaurer les anciens participants comme acteurs actifs | Origine consultable, références, compatibilité, conditions et limites d'usage |
| **Situation de continuation** | Reprendre un système TL à un état cohérent, retrouver participants, relations, contenus, preuves et activités nécessaires ; accueillir de nouveaux Disciples | Identités suivies, cohérence du point de capture, états nécessaires, dépendances et effets externes explicités |

Un export destiné à la continuation peut aussi permettre une **sélection d'acquis**. Un export réduit aux acquis ne promet **pas** la reprise intégrale du système. L'importation technique n'est ni une transmission ni une Validation scientifique.

### 3.5. Représentation portable minimale relative à l'usage

La taille minimale n'est pas d'abord une question d'octets : elle résulte des **dépendances effectives de l'exploitation demandée**. Cinq responsabilités de paquet suffisent au niveau logique, sans prescrire cinq fichiers ou classes :

| Responsabilité | Exigence conceptuelle |
| --- | --- |
| **Identification** | Origine, périmètre exporté, points de référence et versions de format/contrats |
| **Contenus et acquis** | Représentations disponibles des instances et résultats utiles, sans huit rubriques scientifiques obligatoires |
| **Relations et provenance** | Origines, transmissions établies, transformations, contributions et justifications pertinentes |
| **Ressources et dépendances** | Inclusions possibles ou références externes vérifiables, formats natifs conservés lorsque approprié |
| **Conditions de reprise ou d'exploitation** | Capacités, contrats, compatibilité, dépendances manquantes, limites et état de cohérence |

Deux modalités techniques de paquet sont envisagées : **autonome** quand les dépendances nécessaires sont incluses, **référencée** quand certaines restent externes. Un paquet référencé n'est pas nécessairement exploitable hors ligne.

Distinguer explicitement **lecture**, **résolution des références**, **exploitation effective** et **reprise technique à un point précis**. Par exemple, restaurer les seuls poids d'un modèle ne garantit pas la reprise exacte d'un entraînement nécessitant d'autres états (optimiseur, aléa, environnement, etc.). Une activité interrompue chez un provider peut avoir une issue indéterminée ; elle ne doit pas être automatiquement relancée.

Les exportations successives et les continuations indépendantes peuvent diverger. Préserver les origines et révisions, **sans fusion automatique** ni déduction de Branche, de schisme ou d'identité scientifique à partir d'un nom, d'un hash ou d'un fichier identique.

### 3.6. Décisions de conception A consolidées

| Référence | Décision préparatoire |
| --- | --- |
| A-01 | Héritage représentable de façon partielle, distribuée et évolutive |
| A-02 | Tradition réutilisable dans plusieurs systèmes sans transmission fictive |
| A-03 | Réemploi des mêmes instances d'objets et relations ; plusieurs représentations permises |
| A-04 | Contribution, transformation, résultat et intégration distincts |
| A-05 | Centres autonomes ; ne pas les confondre avec les entités ou les systèmes |
| A-06 | Représentation relationnelle plutôt qu'un « super-objet » fermé |
| A-07 | Fonctionnement par composition des contrats et moyens existants |
| A-08 | Développement scientifique distinct de diffusion, nombre de modèles ou participants |
| A-09 | Provenance plusieurs-à-plusieurs entre Traditions, modèles, travaux et ressources |
| A-10 | Export/import d'une représentation accessible, non certification de transmission |
| A-11 | Réutilisation des acquis distincte de la continuation d'un système |
| A-12 | Continuations indépendantes avec origine conservée et sans fusion implicite |
| A-13 | `.tl` comme conteneur commun **proposé**, périmètre explicite |
| A-14 | Deux exploitations : continuer le système ou sélectionner les acquis |
| A-15 | Minimum portable défini par le besoin d'exploitation et ses dépendances |
| A-16 | Provenance préservée même sans réactivation des acteurs historiques |
| A-17 | Point de continuation cohérent ; états et effets externes incertains identifiables |
| A-18 | Pluralité de Traditions et de continuations sans identité automatique |
| A-19 | Inclus, référencé, manquant et incompatible distinguables |
| A-20 | Clôture conceptuelle A ; format physique, stockage et API reportés à l'architecture réelle |

## 4. Étude B — Transformations, codification, fidélité et intégration

### 4.1. Transformation d'un contenu scientifique : traitement non réducteur

Le mécanisme dépend de l'objet scientifique, de la représentation effectivement accessible et des contrats applicables. **Il n'existe pas ici d'opérateur informatique universel substitué aux transformations TL.**

| Situation | Ce qui doit rester représentable | Conclusion non autorisée |
| --- | --- | --- |
| Reformulation ou traduction | Expressions initiale et produite ; contexte ; vérifications éventuelles | Même contenu scientifique automatiquement |
| Adaptation d'une Pratique | Définition réutilisable, instance adaptée, réalisation effective et résultats distincts | Simple configuration = nouvelle Pratique |
| Correction | Contenu concerné, proposition, intervention et résultat | Diagnostic = mutation appliquée |
| Contribution ou découverte | Origines connues ou partielles, participant, contenu proposé et preuves | Toute découverte = noyau ou Tradition modifiés |
| Codification | Expression formelle exploitable, conditions et référence | Codification = fidélité, maîtrise ou transmission réussie |
| Innovation examinée | Prédicats, opérandes, preuves et autorité propres à chaque examen | Prédicat favorable = validation communautaire |

**Responsabilités d'information**, réparties entre instances, activités, relations et preuves déjà prévues : **origine(s) ; activité et contexte ; participants/relations ; résultat(s) accessibles ; évaluations/justifications ; continuité/reprise**. Ce ne sont pas six champs d'une nouvelle classe obligatoire. Les origines ou résultats peuvent être multiples, partiels ou non isolables.

L'expression symbolique modifiée, l'évolution d'un Principe TL, l'acquisition de schèmes par le Disciple et la formation d'une Tradition **restent quatre questions différentes**.

### 4.2. Exploitation des représentations sans inventer les calculs

Pour notre Principe P1 immobilier, la monotonie conditionnelle du prix selon la superficie est spécifiée dans l'[étude du Principe individuel](objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md). Les conditions de comparabilité restent pertinentes ; **non-décroissance** ne signifie pas automatiquement croissance strictement positive.

Le Principe conserve sa signification TL ; les calculs qui permettent de l'exprimer ou de le mobiliser peuvent réutiliser **NumPy, SciPy, BLAS/LAPACK, dérivation automatique, calcul symbolique, solveurs, outils SciML/IML, ou d'autres moyens appropriés**. Cela ne transforme pas TL en apprentissage classique « avec contraintes » ni ne la borne au DL, aux PINNs ou à une modalité.

Une même Pratique peut être réalisée avec des ressources et algorithmes différents. La **codification**, sa **configuration**, son **exécution**, son **effet sur le Disciple** et son **éventuelle intégration à l'héritage** doivent rester distinguables.

La spécification d'un format mathématique ou le succès d'un solveur ne décide pas, à lui seul, de l'identité scientifique de deux Principes. Symétriquement, l'inaccessibilité de schèmes distribués ne justifie pas d'inventer une représentation interne exhaustive.

### 4.3. Raccords contractuels à respecter

| Contrat TLC-FC | Portée de design | Limite à préserver |
| --- | --- | --- |
| `30-EXPANSION-007` | Préservation du noyau lors d'une traduction | Projection/semantique fournie ; pas de traduction automatique |
| `30-EXPANSION-011` / `012` | Objectif structurel d'adaptation / examen conditionnel de faisabilité | Pas d'optimiseur ou de distance universels inventés |
| `31-INSTITUTIONALIZATION-001` / `004` | Codification d'un Message / description de Pratique codifiée | Pas de grammaire, texte de référence par défaut ou codeur universels |
| `31-INSTITUTIONALIZATION-007` | Sélection canonique avec authenticité et seuil fournis | Pas de calcul d'authenticité ou de reconnaissance fabriqué |
| `35-FIDELITY-TO-INVARIANT-CORE-015` | Examen conditionnel d'une innovation fidèle | Norme, projection et seuil fournis ; pas d'intégration implicite |
| `35-FIDELITY-TO-INVARIANT-CORE-016` | Garde de la validation communautaire non construite | Aucun vote, quorum ou mécanisme d'acceptation automatique inventé |

Les identifiants ci-dessus sont des **raccourcis de lecture** ; l'implémentation s'appuiera sur les identifiants `TLC-FC-...` complets, le snapshot verrouillé, les manifestes, handoffs et contrats correspondants. Une fonctionnalité `structural_only` demeure représentable, pas scientifiquement exécutée.

### 4.4. Examen, usage et reconnaissance

Un contenu candidat peut être **conservé**, **exploité pour une activité autorisée**, **examiné**, **reconnu**, puis **éventuellement intégré** selon des conditions qui ne coïncident pas nécessairement. Ces distinctions ne définissent ni machine à états normative ni séquence de phases TL.

Une contribution reconnue ne remplace pas automatiquement toutes les représentations antérieures ; les interprétations concurrentes, décisions et réserves doivent pouvoir coexister. L'intégration conserve une histoire traçable, pas seulement le dernier contenu.

**Cristallisation et sélection canonique.** La cristallisation d'un Message (voir [Message individuel, §2.2](objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md)) ne suffit pas à établir son authenticité ou son appartenance au canon. Dans [l'institutionnalisation](../../../maths/31-institutionalization/institutionalization.md), la codification stabilise des expressions et Pratiques mais peut accroître la rigidité ; la sélection canonique du contrat 31-007 exige les opérandes et le seuil d'authenticité fournis. Conserver les références aux expressions, candidats, évaluations, décisions et révisions, avec leur portée, sans calculer l'authenticité ou fixer le seuil arbitrairement. Le canon et la sélection canonique ne sont pas automatiquement le Livre sacré et son intégration : cette distinction est consolidée dans [Artefacts, Livre sacré et corpus validé](ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md). Ne pas assimiler le Livre sacré, l'ensemble des ressources numériques exportées et la Tradition vivante.

**Transmission secondaire.** Le chapitre 22 du manuscrit développé relie la fidélité et la variation, la formation de nouveaux Disciples et l'extension des Cascades. Le [parcours D0, §10.5](SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md) traite la continuation et les conditions du passage au relais ; l'étude présente conserve les raccords de codification, de fidélité et de continuité. Le raccord de ces mécanismes au corpus adressable et à la portabilité .tl est précisé dans [Artefacts, Livre sacré et corpus validé](ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md). Le fichier .tl est déjà évoqué au §22.5.5 du manuscrit comme moyen de transmission du corpus validé ; son extension n'établit pas un format informatique normatif ni une identité avec toute la Tradition.

### 4.5. Décisions de conception B consolidées

| Référence | Décision préparatoire |
| --- | --- |
| B-01 | Plusieurs représentations techniques sans langage unique imposé |
| B-02 | Origine, résultat, conditions, opérations et provenance des transformations conservés |
| B-03 | Codification, définition scientifique et réalisation opérationnelle distinctes |
| B-04 | Fidélité examinée uniquement avec contrats, opérandes et providers appropriés |
| B-05 | Contribution, reconnaissance et intégration séparées |
| B-06 | Réutilisation des bibliothèques de calcul éprouvées sans dépendance universelle |
| B-07 | Conditions et dépendances des transformations conservables dans un export `.tl` |
| B-08 | Modification d'expression ≠ nouvel objet scientifique automatique |
| B-09 | Provenance plusieurs-vers-plusieurs ; pas de duplication des preuves |
| B-10 | Résultat calculé, décision et effet réellement appliqué séparés |
| B-11 | Identité scientifique non déduite d'un identifiant, hash ou équivalence technique seule |
| B-12 | Codification exploitable sans réduction des huit objets à des formats |
| B-13 | Intégration justifiée, variantes et contestations conservées |
| B-14 | Portabilité des transformations sans preuve implicite de fidélité ou transmission |
| B-15 | Clôture conceptuelle B ; backends, grammaires et interfaces reportés aux besoins réels |

## 5. Étude C — Diagnostic, régulation, réforme, branches et continuité

### 5.1. C1 — Diagnostic sans assimilation du changement à la dérive

Les diagnostics du domaine 32 portent notamment sur la criticité d'éléments, la dogmatisation, la rigidité institutionnelle, l'intensité de Mission et les conditions de rupture. Ils **ne forment pas un score universel de « santé de la Tradition »** et ne remplacent pas les invariants du domaine 04.

| Fonctionnalités du domaine 32 | Responsabilité contractuelle de référence |
| --- | --- |
| `001`–`004` | Score diagnostique et appartenance noyau/périphérie avec composantes fournies ; test de suppression non construit |
| `005`–`007` | Expressions de répétition/pression vers l'écrit, avec garde de calibration |
| `008`–`010` | Indices distincts de dogmatisation, rigidité et intensité de Mission |
| `011` | Prédicat conditionnel de rupture avec **quatre conditions simultanées** |
| `012` | Ambiguïté des voies conceptuelles de schisme ; aucune classification générale inventée |
| `017`–`018` | Exclusion d'une métrique invalide et non-substitution aux invariants du domaine 04 |

**C-01 à C-03 — orientation :** conserver le **sujet, la portée temporelle, le contexte, la référence, les observations, les contrats, les opérandes, les résultats et les limites d'un diagnostic**. Plusieurs diagnostics peuvent rester incomplets ou divergents ; aucun seuil, normalisation, consensus ou jugement favorable/défavorable n'est produit silencieusement.

La dégradation d'une performance de modèle, une divergence de Pratique, une erreur de Principe et une dérive de Tradition sont **distinctes**, même lorsqu'elles sont reliées par des observations.

### 5.2. C2 — Diagnostic, décision, intervention et effets constatés

Le système ER existant suffit comme référence : **observation / examen / diagnostic / décision / intervention / constat des effets** désignent des responsabilités liées, pas des phases TL nouvelles ni un automate obligatoire.

Réutiliser les décisions **IV-01 à IV-10** et **R-01 à R-06** :

| Fonctionnement | Exigence de conception |
| --- | --- |
| Résultat d'une opération de correction | Conserver opérandes, résultat et portée ; aucune mutation automatique |
| Proposition d'intervention | Relier aux instances et observations concernées ; ne pas attribuer l'effet à toutes les relations voisines |
| Décision habilitée | Conserver l'autorité et la justification lorsque les mécanismes applicables les établissent |
| Modification locale | Préparer et publier de manière cohérente, contrôler les conflits |
| Effet externe | Distinguer réalisé, non réalisé et issue indéterminée ; réconcilier sans reprise aveugle |
| Réévaluation | Conserver l'état examiné, le temps et les effets effectivement observés ; ne pas réécrire l'histoire |

Le contrat `TLC-FC-19-REGULATION-005` fournit une correction guidée sous conditions, **pas** une mutation d'état. Les interventions sur des systèmes, modèles ou providers ne sont ni globales ni uniformément annulables.

### 5.3. C3 — Adaptation, réforme, évolution de Mission, reset et rupture

| Phénomène | Distinction produit à conserver | Sources à mobiliser |
| --- | --- | --- |
| **Adaptation** | Ajustement de contenu ou de Pratique à un Contexte pertinent ; fidélité à examiner séparément | 24, 30, 35 |
| **Réforme** | Diagnostic et transformation visant les conditions scientifiques de la réforme ; pas de cycle universel exécutable | 31, 32, 19 |
| **Précision de Mission** | Évolution de la formulation d'une même entreprise et de sa Portée justifiée | Études Mission, 28 |
| **Réorientation de Mission** | Changement réel de l'entreprise ou de sa Portée ; continuité à justifier | Études Mission, 28 |
| **Reset scientifique** | Candidat à une régénération de l'état pertinent, admissibilité et continuité sous contrats | `32-014`, `32-015`, `32-016` |
| **Rupture** | Conditions propres de séparation ou discontinuité ; ne pas inférer par changement technique | 17, 29, `32-011`, `32-012` |

La formulation de travail de Mission `(E, P)` sert à distinguer **entreprise poursuivie**, **Portée**, **formulations** et **réalisations** ; elle ne remplace aucune équation normative. Le « Mission Reset » du domaine 32 concerne un état scientifique et ses conditions de continuité : **il n'est pas automatiquement le remplacement de la Mission `(E, P)`**.

**Restaurer un fichier `.tl` n'est pas effectuer un reset TL.** Le handoff `32-014` examine un reset candidat à partir de trois conditions strictes, `32-015` examine sa continuité avec des opérandes fournis et `32-016` protège le dénominateur nul. Ces fonctionnalités **ne génèrent pas** le nouvel état, les projections ou le seuil.

Le contrat `32-013` conserve explicitement l'absence de modèle mathématique détaillé du cycle de réforme : la bibliothèque peut en représenter les éléments observés, mais n'invente ni ordonnanceur, ni automate scientifique, ni transition obligatoire.

### 5.4. C4 — Branches, schismes, recompositions et centres autonomes

Réutiliser la [Cascade](structures/CASCADE_TRANSMISSION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), sans dupliquer ses graphes :

- le **graphe de lignée** documente les filiations, transmissions et Maîtres-relais reconnus ;
- le **graphe doctrinal** documente les affinités et divergences entre branches ;
- les **relations collectives** et la provenance conservent les participations, décisions, transformations et reconnaissances pertinentes.

Une **Branche**, une **École**, une **Génération**, une **Communauté**, un **centre**, un **système TL** et une **continuation informatique indépendante** ne sont pas des synonymes.

| Événement | Représentation attendue | Conclusion non inférée |
| --- | --- | --- |
| Deux centres font évoluer un héritage commun | Origine et évolutions propres conservées | Deux schismes |
| Un Maître-relais forme de nouveaux Disciples | Relations et filiations qualifiées selon leurs contrats | Nouvelle Branche ou Génération automatique |
| Des contenus divergent | Divergences, conditions et preuves séparées des filiations | Rupture sans examen scientifique |
| Une rupture est examinée | Prédicat `32-011` avec **ET** entre ses quatre conditions ; `32-012` protège l'ambiguïté des autres voies | Quatre classificateurs de schisme inventés |
| Une ramification ou fusion est envisagée | Opérations, participants et contrats du domaine 17 consultés | Fusion scientifique par union de listes |
| Des branches se réconcilient | Relations, examens et effets conservés sans supprimer les provenances | Réunification automatique de toute la Tradition |

Les opérations du domaine 17 sont majoritairement **structurelles ou conditionnellement exécutables** dans les handoffs consultés. Une fusion technique d'archives, un fork logiciel ou l'usage d'un même modèle ne satisfont pas, par eux-mêmes, les conditions de ramification, de fusion ou de rupture TL.

### 5.5. Décisions de conception C consolidées

| Référence | Décision préparatoire |
| --- | --- |
| C-01 | Diagnostics distincts ; aucun indice global inventé |
| C-02 | Examens contextualisés, temporalisés et traçables |
| C-03 | Indétermination et manque d'opérandes préservés |
| C-04 | Aucun changement scientifique provoqué par le seul diagnostic ou résultat numérique |
| C-05 | Intervention et constat de ses effets séparés |
| C-06 | Cohérence, concurrence et effets externes selon R-04 à R-06 |
| C-07 | Adaptation, réforme, Mission, reset et rupture non interchangeables |
| C-08 | Réforme représentable sans procédure manquante inventée |
| C-09 | Reset examiné exclusivement par les contrats applicables |
| C-10 | Continuité justifiée ; identité non déduite de la persistance d'un identifiant |
| C-11 | Filiation et divergence doctrinale représentées séparément |
| C-12 | Séparations sans effacement des origines et contributions |
| C-13 | Ramification/fusion scientifiques distinctes d'opérations informatiques |
| C-14 | Centres et continuations autonomes, sans synchronisation ou schisme implicite |
| C-15 | Clôture conceptuelle C ; calculs, providers et mécanismes non construits laissés à leur autorité |

## 6. Articulation des études A–B–C dans le produit

### 6.1. Une gestion des références, pas trois moteurs parallèles

| Besoin transversal | Fondations déjà préparées pour `tllib` |
| --- | --- |
| Identités, rôles, contenus, relations | Gestion d'instances par système TL ; références partagées ; aucune copie contradictoire |
| Transformations et provenance | Activités communes, révisions, preuves et liens ciblés vers les instances |
| Examens scientifiques | Runtime, registry, contrats TLC-FC, snapshot et providers explicitement résolus |
| Interventions | Publication locale cohérente, contrôle de concurrence et réconciliation des effets externes |
| Mémoire, branches et continuité | Relations, graphes de lignée/doctrine et mécanismes TL existants |
| Export/import | Projection cohérente d'un sous-ensemble utile, avec dépendances et capacités explicites |
| Calcul numérique | NumPy, DLPack, BLAS/LAPACK, solveurs, SciML ou autres outils selon le besoin, sans second moteur TL |

Le [contrat produit V1 de tllib](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) et son [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) imposent un **moteur scientifique C++20 unique**, des API C++/Python sur le même runtime, une interopérabilité numérique et une résolution explicite des providers. Le choix des types, de l'ownership, de la persistance et du format physique se fera **après examen du code réel**, sans remplacer les abstractions déjà présentes.

**Important :** les statuts `executable`, `conditionally_executable` et `structural_only` sont ceux des fonctionnalités du snapshot contractuel, **pas** des propriétés globales d'une Tradition ou d'un dossier de design. `tllib` doit rendre l'impossibilité d'exécution explicite plutôt que produire un résultat scientifique de substitution.

### 6.2. Parcours concret commun, sans ordre scientifique imposé

Exercice de conception avec Mission immobilière ouverte ; un Maître M0, des Disciples D0 et D1, une Communauté C0, un Principe P1 de monotonie conditionnelle, une Pratique PR1 et des ressources externes :

| Situation | Responsabilité de représentation | Garde-fou |
| --- | --- | --- |
| M0 constitue S0 ; la solution est inconnue | Mission/Problème, rôles initiaux et ressources disponibles | Système constitué ≠ apprentissage effectué |
| D0 réalise PR1 ; un modèle change | Ressource et activité référencées, observations conservées | Modèle modifié ≠ transformation scientifique établie |
| D1 propose une adaptation PR2 | Origine, contextes, réalisations et contributions tracés | PR2 ≠ automatiquement intégrée à T0 |
| P1 est reformulé dans une autre notation | Représentations et justifications conservées | Égalité de syntaxe ou calcul ≠ identité TL |
| Un examen de fidélité manque de projection | Examen partiel ou indisponible enregistré | Aucun verdict fabriqué |
| Une intervention corrective est décidée | Décision, autorité et modification effectuée séparées | Résultat de diagnostic ≠ intervention |
| S0 est exporté dans `immobilier.tl` | Point de capture, relations, acquis, dépendances et provenance | Fichier ≠ Tradition |
| Le même export sert à accueillir D2 et D3 | Reprise de S0 ou continuation indépendante, nouvelles relations éventuelles | Import ≠ Génération/Branche automatiquement |
| Un autre travail importe seulement les acquis | Sources exploitables et origine conservées sans réactiver les anciens acteurs | Réutilisation ≠ transmission Maître–Disciple |
| Deux centres divergent puis échangent des apports | Histoires distinctes, origine commune, relations connues | Divergence ≠ schisme, échange ≠ fusion |

Le même raisonnement s'applique aux six familles de travaux étudiées **sans TL** (régression, classification, clustering, génération, représentation, politique de décision) et à d'autres activités computationnelles. Ces familles ne constituent pas une limitation scientifique de TL.

## 7. Vérifications d'acceptation à préparer — aucune exécutée

Ces contrôles sont des **tests de conception**. Les tests réellement exécutables devront suivre les handoffs, le snapshot sélectionné, le code, les providers et les exigences d'API C++/Python.

### 7.1. A — patrimoine, portabilité, continuation

| Cas | Comportement attendu |
| --- | --- |
| A-T01 — un système mobilise plusieurs Traditions | Références et provenances distinctes ; aucune Tradition propriétaire exclusive |
| A-T02 — une Tradition contribue à de nombreux modèles | Plusieurs usages documentables sans copies des objets |
| A-T03 — un modèle reçoit des contributions de plusieurs Traditions | Provenance par activité/contribution ; pas de champ exclusif obligatoire |
| A-T04 — exporter un périmètre d'acquis | Import sélectif sans anciens participants actifs |
| A-T05 — exporter une continuation de S0 | Instances, relations et activités nécessaires retrouvables à un point cohérent |
| A-T06 — ressource référencée indisponible | Paquet lisible si possible, capacités affectées explicitement indisponibles |
| A-T07 — reprise d'entraînement avec état incomplet | Aucune promesse de reprise technique exacte |
| A-T08 — deux importations indépendantes | Origine commune conservée, sans fusion ni schisme inférés |
| A-T09 — une contribution non reconnue est exportée | La représentation ne lui attribue aucune reconnaissance automatique |
| A-T10 — issue externe indéterminée | Possibilité de réconciliation ; pas de répétition aveugle |

### 7.2. B — transformations et intégration

| Cas | Comportement attendu |
| --- | --- |
| B-T01 — deux expressions d'un Principe | Identité scientifique non déduite des représentations |
| B-T02 — une Pratique configurée différemment | Définition, configurations et réalisations distinctes |
| B-T03 — plusieurs origines ou résultats | Provenance plusieurs-vers-plusieurs sans perte |
| B-T04 — découverte de D0 sans source M0 connue | Aucun Message ou filiation fabriqué |
| B-T05 — codification non exécutée | Aucune Pratique réalisée ou transformation du Disciple annoncée |
| B-T06 — fidélité `35-015` vérifiée | Pas de validation communautaire ou d'intégration déduite |
| B-T07 — examens contradictoires | Sources, contextes et conclusions partielles conservés |
| B-T08 — transformation exportée puis réutilisée | Origine et dépendances conservées, sans transmission fictive |

### 7.3. C — diagnostics, corrections et branches

| Cas | Comportement attendu |
| --- | --- |
| C-T01 — changement de Pratique sans diagnostic | Aucune dérive automatique |
| C-T02 — composante `32-001` absente | Pas de score complet fabriqué |
| C-T03 — indice `32-008` ou `32-009` | Résultat non tronqué ni converti en verdict universel |
| C-T04 — correction `19-005` calculée | Aucune mutation d'état implicite |
| C-T05 — intervention locale concurrencée | Conflit explicite, aucune publication partielle trompeuse |
| C-T06 — Mission précisée ou réorientée | Formulations et continuité examinées sans seuil inventé |
| C-T07 — candidat reset `32-014` / `32-015` | Conditions vérifiées séparément ; échec structuré si dénominateur nul |
| C-T08 — deux centres divergent | Filiation et graphe doctrinal distincts ; pas de schisme automatique |
| C-T09 — rupture `32-011` | Quatre conditions reliées par **ET**, aucun classificateur supplémentaire |
| C-T10 — deux branches échangent ou réunissent leurs fichiers | Aucun accomplissement scientifique de fusion inféré |
| C-T11 — réforme dont la procédure complète est absente | Descriptor/observations disponibles, pas de faux automate `32-013` |

## 8. Décisions consolidées, non-décisions et passage à l'implémentation

**Décisions de conception retenues pour préparation de l'implémentation :** A-01 à A-20, B-01 à B-15 et C-01 à C-15. Elles sont **préparatoires, révisables avec le produit réel**, et ne changent ni la science ni les contrats de `tllib-specs`.

**Non-décisions explicites :**

- pas de classe géante `Tradition` contenant obligatoirement huit objets, toutes les ressources et toute l'histoire ;
- pas de neuvième objet, de quatrième entité, ni de nouveaux seuils, métriques, équations, opérateurs ou critères de reconnaissance ;
- pas de format physique `.tl`, manifeste JSON, conteneur binaire, moteur de stockage, event sourcing, base centrale, sérialiseur, provider ou API figés à ce stade ;
- pas d'intégration scientifique à l'import, à la codification ou à la réussite d'un test de fidélité ;
- pas de validation communautaire, d'algorithme de réforme, de classificateur universel de schisme ou de reset généré automatiquement en dehors des handoffs ;
- pas de dépendance obligatoire à PINN, SciML, ML, DL, RL, LLM, Python ni à une famille de modèles ;
- pas de preuve de bénéfices en généralisation, robustesse, réduction des biais ou faible volume de données sans essais comparatifs.

**Questions de réalisation à résoudre dans `tllib` après inspection ciblée des conventions, interfaces et tests :**

1. **Identités et références.** Types d'instances, portée, durée de vie, modes de partage entre systèmes et contrôle des révisions ; réemploi des structures déjà codées.
2. **Persistance et transport.** Point de capture cohérent, sélection des dépendances, références externes, compatibilité/versionnement des données et reprise indépendamment des choix de stockage.
3. **Composition des capacités.** Articulation des contrats réellement exécutables ou conditionnels, mapping des providers et diagnostic des capacités absentes, avec parité C++/Python.
4. **Preuves et effets.** Provenance, décisions, interventions, résultats partiels et réconciliation des opérations externes, sans déclarer d'effet scientifique non vérifié.
5. **Conformité et expérimentation.** Tests issus des handoffs et scénarios A/B/C, puis expériences mesurant les effets TL par rapport aux travaux comparables sans TL.

**Conclusion :** les études A, B et C fournissent une architecture **relationnelle, non exhaustive et évolutive** pour préserver, mobiliser, transformer et poursuivre l'héritage scientifique de TL. Le produit doit l'exploiter par composition des entités, objets, relations, structures, opérations et preuves existants. Les décisions scientifiques demeurent celles de la théorie et de ses contrats ; les choix informatiques précis se décideront à la lumière de `tllib` réel.

Ce document **clôt le travail de conception transversal A–B–C**, pas l'implémentation ni la validation expérimentale. Aucun code, aucune équation normative et aucun test scientifique n'ont été modifiés ou exécutés dans sa rédaction.
