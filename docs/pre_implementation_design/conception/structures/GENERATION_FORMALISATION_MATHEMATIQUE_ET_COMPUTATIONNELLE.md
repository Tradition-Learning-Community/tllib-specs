# Génération — représentation mathématique et computationnelle pour `tllib`

**Projet :** Tradition Learning Community — conception pré-implémentation  
**Date :** 30 novembre 2026  
**Statut :** étude de design non normative, construite sur les mathématiques existantes et des propositions explicitement séparées  
**Périmètre :** appartenance générationnelle, émergence, continuité, différenciation, chevauchement, transmission, preuves, reconnaissance et représentation logicielle.  
**Implémentation :** aucun changement de `tllib`, des équations ou des handoffs ; aucun test scientifique exécuté dans cette étude.

## 0. Sources et statut des propositions

1. **Manuscrit principal :** *Tradition Learning - main.pdf* ; fondements Maître, Disciple, Communauté, identité, continuité et transmission. Il ne fournit pas à lui seul un opérateur complet d'appartenance à une génération transversale.
2. **Manuscrit développé :** *TraditionLearning.pdf*, §§3.15 (cascade), 7.1 (graphe de propagation), 14.1 (parcours et décisions de validation) et 22.2 (passage de Disciple à transmetteur).
3. **Mathématiques de référence :** [Propagation générationnelle, domaine 29](../../../../maths/29-generational-propagation/generational-propagation.md), [Transmission en cascade, domaine 17](../../../../maths/17-cascade-transmission/cascade-transmission-system.md), [Temporalité multi-échelle](../../../../maths/22-temporality/temporality.md), [Mémoire](../../../../maths/23-memory/memory.md), [Évaluation](../../../../maths/18-evaluation/evaluation.md), [Validation communautaire](../../../../maths/34-transmission-lifecycle/validation-phase.md) et [Cohorte](../../../../maths/16-cohort/cohort.md).
4. **Registres :** [29 — fonctionnalités](../../../../registry/domain-progress/generational-propagation/feature-inventory.yaml), [17 — fonctionnalités](../../../../registry/domain-progress/cascade-transmission/feature-inventory.yaml). Le domaine 29 comporte **28 fonctionnalités** (5 `executable`, 9 `conditionally_executable`, 14 `structural_only`) ; le domaine 17 comporte **64 fonctionnalités** (0 `executable`, 12 `conditionally_executable`, 52 `structural_only`) dans les inventaires consultés. Ces qualifications sont celles des fonctionnalités, pas d'une génération entière.
5. **Conception coordonnée :** [Cohorte](COHORTE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [entités](../entities/README.md), [objets](../objects/README.md), [constitution et frontières](../CONSTITUTION_ET_FRONTIERES.md).
6. **Produit :** [contrat V1](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) et [architecture C++20/Python](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md).

**Convention :** les équations des sections 2 et 3 sont reproduites des sources. Les relations de données et schémas proposés en section 5 sont une **formalisation informatique descriptive**, non une nouvelle définition, loi, métrique, fonction de génération ou huitième condition scientifique. Les décisions **G-D** sont préparatoires.

## 1. Problème de représentation

**G-D1 — La Génération ne se confond pas avec une Cohorte, une lignée, une année, une profondeur d'arbre, un numéro d'entraînement ou un niveau de maîtrise.**

- **Cohorte :** collectif structuré de Disciples, relations entre pairs et propriétés collectives.
- **Filiation :** relations de provenance et de transmission des acteurs et contenus.
- **Génération :** configuration reconnaissable de participants et de parcours dans la continuité du développement d'une Tradition, éventuellement partagée par des branches éloignées.
- **Propagation générationnelle :** mécanismes et transformations qui permettent d'étudier la transmission, la préservation, l'adaptation et la diversification à travers les générations.

La troisième ligne constitue **l'hypothèse de design étudiée**, motivée par les contre-exemples et les mécanismes du manuscrit, et non une citation de définition mathématique déjà complète.

Deux participants éloignés dans une filiation peuvent appartenir à une même génération ; deux participants proches dans une filiation peuvent relever de configurations générationnelles distinctes. Cette appartenance ne se conclut pas automatiquement de la structure des arêtes.

**G-D2 — Une génération est contextualisée par la Tradition concernée.** La Mission peut rester la même pendant que les contenus et leurs relations évoluent. Une identité de Mission ne démontre pas, à elle seule, l'identité de Tradition ou de génération ; réciproquement, des parcours différents ne constituent pas nécessairement des Traditions différentes.

L'appartenance peut être constatée **rétrospectivement**, et les frontières peuvent être progressives ou recouvrantes. Il ne faut pas forcer un début, une fin ou une partition nette si les observations ne l'établissent pas.

## 2. Les mathématiques existantes : ce qu'elles représentent réellement

### 2.1. Graphe de transmission des transmetteurs reconnus

Le domaine 29 définit :

\[
G_t=(V_t,E_t,w),
\]

où \(V_t\) contient les transmetteurs reconnus, \(E_t\) les arcs de formation d'un transmetteur par un autre, et \(w(u\to v)\in[0,1]\) représente la qualité de transmission.

Dans le domaine 17, la lignée temporelle est également représentée par :

\[
\mathcal G_L=(V_L,E_L,w_L,t_L).
\]

Ces graphes renseignent **les filiations, les relations et leurs qualités**, et ne sont pas automatiquement l'ensemble des membres de toutes les générations. Le graphe des transmetteurs peut notamment omettre des Disciples qui n'ont pas été reconnus comme Maîtres.

La théorie décrit aussi un graphe des affinités et divergences entre branches, distinct du graphe de filiation. Ils ne doivent pas être fusionnés simplement parce qu'ils utilisent le mot « génération ».

### 2.2. Passage au rôle de transmetteur

Le domaine 29 prévoit un seuil \(\mathcal T_3\) combinant Compétences, Vertu de transmission, Valeurs, Pratique pertinente et fidélité. Le manuscrit développé §22.2 ajoute les conditions sociales de reconnaissance communautaire, d'accord du Maître et de disponibilité des candidats.

La qualification d'un transmetteur **n'est pas automatique** : le Disciple peut poursuivre son apprentissage, être évalué et régulé. Elle ne doit pas créer une nouvelle Génération par simple effet de bord.

**G-D3 — Séparer :** progression individuelle, validation de maîtrise, reconnaissance comme transmetteur, relation de filiation, contribution à la Tradition et reconnaissance générationnelle. Ce sont des faits distincts, dont les preuves peuvent intervenir à des moments computationnels différents.

### 2.3. Variation, préservation et reproduction

Le domaine 29 présente la qualité de réplication, pour le noyau invariant tel que formulé dans la source :

\[
Q_{\mathrm{rep}}(t)=
\frac{1}{|\mathcal N_{\mathrm{inv}}|}
\sum_{x\in\mathcal N_{\mathrm{inv}}}
\omega_x\left(1-\frac{\delta_x(t)}{\delta_x^{\max}}\right)e^{-\lambda t}.
\]

Cette expression relève de la **qualité de réplication** et non d'un score d'appartenance générationnelle. La source conserve explicitement des réserves : noyau potentiellement non discret, division par une grandeur non construite, décroissance temporelle même sans écart, seuils non calibrés.

Les domaines 17 et 29 décrivent aussi la conservation de l'essentiel, les adaptations, les mutations, la diversification et la régulation. Aucune de ces formules ne décide à elle seule que « G2 commence avec D4 ».

### 2.4. Propagation et temporalité

Le taux de reproduction des transmetteurs est défini dans la source par :

\[
R(t)=\frac{\text{nouveaux transmetteurs formés entre }t\text{ et }t+\Delta t}
{\text{transmetteurs à }t}.
\]

Le domaine 22 étudie une temporalité multi-échelle, dont une échelle macro de transformation générationnelle. Le modèle théorique peut comporter des variables de temps, mais **la construction logicielle ne doit pas confondre une génération avec une année civile ou un nombre fixé d'itérations**.

Les équations ci-dessus demeurent celles de leurs domaines et de leurs contrats, non des fonctionnalités scientifiques nouvellement créées pour une classe `Generation`.

### 2.5. Précisions de la partie VII : filiations multiples, réseau et Écoles

Le manuscrit développé, **partie VII, transmission secondaire et cascades générationnelles (pp. 503–518)**, approfondit le domaine [29 — Propagation générationnelle](../../../../maths/29-generational-propagation/generational-propagation.md). Trois conséquences complètent le design sans modifier les décisions G-D1 à G-D8.

1. **Filiations multiples.** Le graphe de transmetteurs reconnus admet un degré entrant supérieur à un : un transmetteur peut avoir reçu la formation de plusieurs Maîtres ou lignées. La représentation des arcs de transmission ne doit donc pas imposer un unique prédécesseur à chaque transmetteur. Ces filiations documentent des rapports de formation et de transmission ; elles ne prouvent pas à elles seules une fusion scientifique de Traditions ou une appartenance générationnelle.
2. **Propriétés du réseau et nœuds d'expansion.** Degrés, centralité, densité, composantes connexes et diversité des branches peuvent être examinés comme propriétés d'un graphe de transmission **effectivement constitué**. Un nœud d'expansion est un rôle topologique ou une qualification du réseau concerné, pas une quatrième entité fondamentale ni un nouveau type de participant TL. Les valeurs topologiques ne doivent pas suffire à déclarer une École, un schisme, une qualité de transmission ou la robustesse scientifique de la Tradition.
3. **Émergence d'Écoles.** La source décrit différenciation, stabilisation, reconnaissance, autonomisation et dialogue entre Écoles. Ces phénomènes peuvent être observés et référencés séparément lorsque leurs conditions sont établies, sans devenir un automate de cinq étapes, un calendrier obligatoire ou des critères d'apparition d'une Génération. Une Branche, une École et une Génération conservent leurs identités conceptuelles distinctes.

Le passage éventuel de D0 au rôle Maître-relais, les nouvelles relations vers D3, la pluralité des prédécesseurs et la coexistence de branches doivent être compatibles avec la gestion d'instances des [30 relations](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md). Les affirmations générales d'« irréversibilité » ou d'« immortalité » de la Tradition, associées dans la source à certains seuils de reproduction, **ne deviennent pas des garanties de produit** : leurs modèles et hypothèses ne permettent pas une certification universelle.

**Contrôles complémentaires à prévoir :** représenter plusieurs arcs entrants vers un transmetteur sans dupliquer son identité ; calculer une propriété topologique uniquement sur le graphe pertinent ; conserver une branche après la cessation d'une autre sans déduire automatiquement un schisme ; suivre une École candidate sans générer ni reconnaître automatiquement une Génération. Aucun test n'est exécuté ici.

## 3. Émergence d'une configuration générationnelle : hypothèse de conception

Une transformation individuelle peut porter sur un Principe, une Pratique, une Compétence, le Message, une Expérience vécue ou d'autres objets scientifiques, selon leurs contrats. Un simple changement de poids ou d'algorithme informatique ne prouve pas cette transformation TL.

Des contributions peuvent être conservées, transmises, intégrées, contestées ou corrigées. Plusieurs participants, dans différentes cohortes ou branches, peuvent alors manifester des acquis ou des façons de travailler apparentées.

**Hypothèse G-H1 :** une génération devient reconnaissable quand une configuration de parcours, de contenus et de relations de transmission manifeste à la fois **une cohérence interprétable** et **une différence pertinente** par rapport à d'autres configurations, dans la continuité d'une Tradition.

Il ne s'agit pas d'une condition nécessaire et suffisante mathématiquement démontrée. Les preuves à examiner doivent concerner :

| Axe d'examen | Éléments possibles | Limite |
| --- | --- | --- |
| Continuité | Provenance des contenus, transmissions, noyau invariant, mémoire et acquis conservés | Pas de conclusion à partir d'une même Mission seule |
| Cohérence interne | Instances et transformations pertinentes chez plusieurs participants, relations et usages comparables | Aucune identité stricte de profils exigée |
| Différenciation | Principes, Pratiques, contenus ou rapports entre objets scientifiquement distincts | Pas de distance numérique universelle entre huit objets |
| Portée collective | Propagation, appropriation, intégration ou reconnaissance des contributions | Une découverte individuelle ne suffit pas à elle seule |
| Qualité des preuves | Observations, évaluations, sources, provenance, limites et éventuelles contradictions | Pas de vote, score ML ou étiquette substitués à la science |

**G-D4 — Aucun seuil de similarité/différence n'est inventé.** Les objets TL sont hétérogènes et leurs relations ne se réduisent pas à un vecteur de huit nombres. La comparaison doit préserver la sémantique de chaque objet, ses conditions et son régime d'exécution.

**G-D5 — Une école, une branche et une génération restent distinctes.** Le chapitre sur la propagation décrit l'émergence d'écoles ; ses conditions ne deviennent pas, par analogie, les critères normatifs d'émergence d'une génération.

## 4. Appartenance, transition, succession et coexistence

### 4.1. Cas de chevauchement proposé

La convention illustrative suivante reprend des **identifiants de participants**, pas des intervalles de temps ni des profondeurs généalogiques :

| Génération candidate | Participants illustratifs | Participant de transition |
| --- | --- | --- |
| G1 | D0 à D4 | D4, susceptible d'être aussi lié à G2 |
| G2 | D4 à D10 | D10, susceptible d'être aussi lié à G3 |
| G3 | D10 à D18 | D10, provenant aussi de G2 |

D4 peut conserver des acquis associés à G1 et contribuer à une évolution caractéristique de G2. D10 peut jouer un rôle analogue entre G2 et G3. Aucune arête de filiation, aucune promotion comme Maître et aucune itération particulière ne produit ces affiliations par défaut.

La notation « D0 à D4 » est **une convention d'énumération d'exemple**, non une loi d'intervalle sur les identifiants des Disciples.

### 4.2. Deux branches éloignées

Considérons :
- branche A : M0 → D0 → D1 ;
- branche B : M5 → D5 → D6 → D7 → D8.

D1 et D8 peuvent participer à une même configuration générationnelle, si des observations scientifiques pertinentes soutiennent cette appartenance, malgré la différence de profondeur. La réciproque est vraie : une profondeur égale n'établit aucune identité générationnelle.

### 4.3. Relations entre générations

**G-D6 — Représenter séparément :**
- **coexistence** : plusieurs configurations peuvent conserver des participants ou des activités simultanément dans un même fonctionnement TL ;
- **succession** : une configuration se développe en rapport avec un héritage transmis ou transformé d'une autre ;
- **transition/recouvrement** : un participant ou une contribution relie des configurations sans frontière nette ;
- **relations entre branches** : influences, échanges ou recompositions, si les faits sont établis.

Ces termes sont des **descriptions de liens constatés**, pas des transitions automatiques entre états scientifiques ni une succession totale unique `G1 → G2 → G3`. Une relation de succession demande sa justification propre ; elle ne se déduit pas de l'ordre numérique des noms.

**G-D7 — Ne pas imposer une partition exclusive** des participants à ce stade. Une appartenance multiple ou indéterminée doit être représentable, et révisable à la lumière de preuves nouvelles. Cette ouverture n'affirme pas qu'une règle scientifique d'appartenance multiple est déjà démontrée.

## 5. Formalisation informatique descriptive (non normative)

Pour penser les structures sans inventer de nouvelle équation scientifique, on peut poser des **ensembles de références informatiques** :

- \(\mathsf{ParticipantRef}\) : références d'identités d'acteurs, rattachées aux rôles Maître/Disciple pertinents ;
- \(\mathsf{GenerationRef}\) : identifiants de regroupements générationnels suivis ;
- \(\mathsf{TraditionRef}\) : références des Traditions concernées, **pas** un quatrième rôle ou un neuvième objet TL ;
- \(\mathsf{EvidenceRef}\) : références vers observations, validations, transformations, provenance et examens scientifiques existants.

Un lien d'appartenance **déclaré ou constaté** peut être stocké comme une entrée de relation entre un participant, une génération et une Tradition, accompagnée de références de preuve. Il s'agit d'un **modèle de données**, et non d'une relation d'équivalence scientifique déjà définie.

| Référence candidate | Responsabilité |
| --- | --- |
| Identité de configuration | Permettre le suivi sans faire de son numéro un calcul |
| Tradition concernée | Délimiter la portée du constat |
| Participants et revendications d'appartenance | Permettre plusieurs affiliations et la connaissance partielle |
| Instances pertinentes des huit objets | Préserver leurs identités et relations scientifiques |
| Contributions et transformations | Référencer des faits examinables et leur provenance |
| Filiations, cohortes, branches, communautés | Fournir du contexte sans les confondre avec la génération |
| Preuves d'évaluation et de reconnaissance | Étayer un constat, conserver les limites et désaccords |
| Relations entre configurations | Documenter coexistence, succession ou chevauchement, lorsqu'établis |
| Historique de révision | Permettre de réexaminer l'interprétation sans effacer les faits |

Illustration de **stockage non normatif** :

~~~yaml
tradition_ref: T0
generation_candidates:
  - ref: G1
    participant_refs: [D0, D1, D2, D3, D4]
    object_instance_refs: []
    evidence_refs: []
  - ref: G2
    participant_refs: [D4, D5, D6, D7, D8, D9, D10]
    object_instance_refs: []
    evidence_refs: []
  - ref: G3
    participant_refs: [D10, D11, D12, D13, D14, D15, D16, D17, D18]
    object_instance_refs: []
    evidence_refs: []
generation_relationships: []
~~~

Ce YAML **ne prouve aucune génération**. Il montre seulement que la couche d'organisation peut stocker un regroupement candidat sans interdire D4 et D10 dans deux listes. Une vraie justification d'appartenance doit référencer les observations et règles scientifiques adéquates ; aucune de ces listes n'a été validée par un moteur TL.

### 5.1. Deux responsabilités à ne pas confondre

**A — Représenter et contrôler une affirmation d'appartenance.** Références valides, identité de la Tradition, existence des participants, traçabilité, distinction entre fait déclaré et constat scientifique, préservation des contradictions : travaux de représentation qui ne réclament pas de créer un opérateur scientifique inédit.

**B — Découvrir scientifiquement des configurations générationnelles.** Établir à partir d'observations que des parcours manifestent une cohérence et une différenciation pertinentes, puis déterminer les appartenances justifiables. Il manque aujourd'hui un contrat d'évaluation complet de cette opération transversale. **Ne pas la présenter comme implémentée ou couverte par le simple calcul des features 17/29.**

**G-D8 — Le système reste ouvert.** On peut former, continuer, réutiliser une Tradition, ajouter des participants, laisser des contenus inconnus et constater des contributions ultérieures. La déclaration d'une génération n'exige pas de saisir dès la constitution toutes les instances des huit objets.

### 5.2. Exécution dans tllib

Une implémentation éventuelle doit réutiliser le moteur C++20 unique, les références et contrats partagés, les résultats/erreurs structurés, le registry, les providers explicites et la façade Python existante. Ne pas créer d'API officielle `Generation`, de seuil d'émergence, de clusteriseur universel ni d'algorithme de segmentation sans décision scientifique et examen de l'architecture réelle.

Les fonctionnalités 29 `executable` ne concernent pas automatiquement l'appartenance générationnelle ; les 14 `structural_only` du domaine 29 et les 52 du domaine 17 ne doivent pas être exécutées comme des algorithmes. Une opération conditionnelle nécessite ses providers, opérandes et préconditions contractuels.

## 6. Évaluation, régulation et mémoire

Les observations peuvent porter sur chaque participant, sur un collectif ou sur la Tradition ; la provenance détermine leur portée. **Une évaluation réussie chez D4 ne valide pas tous les membres de G2.**

Les révisions doivent permettre :
1. d'ajouter une preuve postérieure sans effacer une observation antérieure ;
2. d'enregistrer des constats compatibles, contradictoires ou insuffisants sans leur attribuer une vérité scientifique automatique ;
3. de réexaminer une affiliation à partir de la mémoire et de nouvelles contributions ;
4. de conserver le sens des objets TL : un changement informatique ne prouve pas une transformation du Disciple et une transformation du Disciple ne prouve pas seule l'émergence d'une génération.

Il ne s'agit pas d'imposer une procédure de validation communautaire nouvelle. Lorsque la Communauté intervient dans une qualification scientifiquement définie (comme celle du transmetteur), son mécanisme et ses conditions restent ceux du contrat concerné.

## 7. Contre-épreuves et futurs tests (non exécutés)

| Réf. | Cas | Attente de design |
| --- | --- | --- |
| G-T01 | D4 apparaît dans G1 et G2 | Affiliation multiple représentable, sans collision d'identité |
| G-T02 | D10 apparaît dans G2 et G3 | Deux justifications potentiellement distinctes |
| G-T03 | D1 et D8 ont des profondeurs de filiation très différentes | Aucune interdiction automatique d'une affiliation commune |
| G-T04 | Deux transmetteurs ont la même profondeur | Aucune équivalence générationnelle automatique |
| G-T05 | D0 devient Maître-relais après validation | Pas de génération créée par simple changement de rôle |
| G-T06 | D6 change d'algorithme, de dataset ou de poids | Pas de génération TL constatée par ce seul fait |
| G-T07 | D4 découvre un Principe non encore transmis | Pas de regroupement collectif automatiquement validé |
| G-T08 | G1 et G2 fonctionnent simultanément | Coexistence permise indépendamment du temps civil |
| G-T09 | Plusieurs cohortes ont des participants associés à G2 | Cohorte ≠ Génération ; références distinctes |
| G-T10 | Une même Mission persiste alors que les Pratiques évoluent | Différences observées sans supposer automatiquement une nouvelle Tradition |
| G-T11 | Des preuves nouvelles contredisent l'appartenance de D7 | Historique conservé, appartenance réexaminable |
| G-T12 | Preuves absentes pour un candidat | Déclaration conservée sans qualificatif scientifique inventé |
| G-T13 | Demande de calcul d'une génération à partir de \(G_t\) seul | Aucune inférence générationnelle automatique |
| G-T14 | Demande d'auto-détection sans opérateur contractuel | Refus d'exécution scientifique / description de la limite |
| G-T15 | Domaine 17 structurel déclaré exécutable | Respect de `structural_only`, diagnostic conforme |
| G-T16 | Un même participant contribue à deux Traditions | Conserver les portées distinctes, sans fusion automatique |

Les essais de conformité réels devront porter sur des contrats identifiés, et non sur des étiquettes G1/G2 imaginées.

## 8. Décisions préparatoires et questions ouvertes

**Décisions de travail :**
- **G-D1 :** Génération distincte de Cohorte, filiation, date, profondeur et niveau.
- **G-D2 :** portée contextualisée par une Tradition ; Mission inchangée ≠ contenu inchangé.
- **G-D3 :** ne pas confondre transformation, évaluation, qualification de transmetteur et génération.
- **G-D4 :** comparaison par preuves hétérogènes, pas par score inventé sur les huit objets.
- **G-D5 :** école, branche et génération restent des notions différentes.
- **G-D6 :** représenter succession, coexistence et chevauchement sans ordre total imposé.
- **G-D7 :** pas d'exclusivité d'appartenance supposée.
- **G-D8 :** constitution ouverte, traçabilité et limites d'exécution.

**Questions scientifiques à résoudre sans les trancher arbitrairement :**
1. Quels constats suffisent pour qualifier une configuration générationnelle plutôt qu'une simple transformation individuelle ou une école ?
2. Quelles relations établies par les huit objets fondent une comparaison entre configurations ?
3. Comment la reconnaissance est-elle qualifiée, et par quels acteurs ou opérations selon les sources ?
4. Quand et comment constater succession, coexistence ou affiliation de transition avec preuve suffisante ?
5. Quels sous-domaines existants pourraient fournir les éléments nécessaires à un futur opérateur transversal, sans détourner leurs contrats ?
6. Comment représenter la connaissance partielle et les révisions sans inventer de seuil ou d'état scientifique ?

**Conclusion :** la représentation des générations peut être conçue dès maintenant comme une organisation traçable de **références, relations et preuves**. La **reconnaissance automatique** reste un sujet de définition et de validation scientifique, distinct des mécanismes de propagation déjà formalisés. Aucun nouveau théorème, opérateur TL ou objet fondamental n'est proposé comme acquis.
