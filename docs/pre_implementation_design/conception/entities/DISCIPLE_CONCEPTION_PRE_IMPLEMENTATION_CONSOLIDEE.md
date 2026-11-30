# Disciple individuel — conception pré-implémentation consolidée pour `tllib`

**Projet :** Tradition Learning Community — `tllib`  
**Date :** 30 novembre 2026  
**Statut :** conception consolidée, non normative ; progression et orientations clarifiées sans changement des mathématiques ni des handoffs  
**Périmètre :** Disciple individuel — constitution, typologie, archétypes, fonctionnement, maturation, identité, continuité, représentation et tests. Cohortes, générations, affiliations et Communauté sont hors périmètre, sauf comme dépendances déjà reconnues.  
**Résultat :** décisions de conception exploitables pour qualifier ensuite des lots d'implémentation, **pas** autorisation de coder des opérations scientifiques encore bloquées.

## 0. Autorité, existant et limites

1. **Théorie :** `Tradition Learning - main.pdf`, notamment §§3.11–3.18 (type à cinq profils : §3.17 ; cycle de vie : §3.18) ; `TraditionLearning.pdf`, notamment §1.17 et §§3.14.2–3.14.5 (douze traits et six archétypes).
2. **Mathématiques déposées :** [`maths/01-disciple/disciple.md`](https://github.com/Tradition-Learning-Community/tllib-specs/blob/main/maths/01-disciple/disciple.md), plus les objets scientifiques référencés par les contrats.
3. **Spécifications :** [`handoff/features/TLC-FC-01-DISCIPLE-009/contract.json`](https://github.com/Tradition-Learning-Community/tllib-specs/blob/main/handoff/features/TLC-FC-01-DISCIPLE-009/contract.json), [`manifest.json`](https://github.com/Tradition-Learning-Community/tllib-specs/blob/main/handoff/features/TLC-FC-01-DISCIPLE-009/manifest.json), [`registry/domain-progress/disciple/domain-status.yaml`](https://github.com/Tradition-Learning-Community/tllib-specs/blob/main/registry/domain-progress/disciple/domain-status.yaml), et les neuf autres TLC-FC du domaine.
4. **Conception préexistante :** [`APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md`](https://github.com/Tradition-Learning-Community/tllib-specs/blob/docs/pre-implementation-design-additions/docs/pre_implementation_design/conception/APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md), [`SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md`](https://github.com/Tradition-Learning-Community/tllib-specs/blob/docs/pre-implementation-design-additions/docs/pre_implementation_design/conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [`EXPERIENCE_DE_PENSEE_MAITRE_DISCIPLES_EXERCICES_PHYSIQUES.md`](https://github.com/Tradition-Learning-Community/tllib-specs/blob/docs/pre-implementation-design-additions/docs/pre_implementation_design/conception/EXPERIENCE_DE_PENSEE_MAITRE_DISCIPLES_EXERCICES_PHYSIQUES.md) et études individuelles des huit objets fondamentaux.
5. **Produit réel :** [`tllib/docs/v1/PRODUCT-CONTRACT.md`](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md), [`ARCHITECTURE.md`](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md), [`FOUNDATION-BEFORE-DOMAINS.md`](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/FOUNDATION-BEFORE-DOMAINS.md) ; headers `include/tllib/core/{identity,result}.hpp`, `include/tllib/shared/contracts.hpp`, `include/tllib/runtime/{registry,execution_context}.hpp`.

**Frontière :** une décision de conception peut organiser la représentation et les obligations de traçabilité, mais ne crée ni équation, seuil, indicateur scientifique, transition normative ni capacité d'exécution de TL. Les termes *candidat*, *profil déclaré*, *ressource liée*, *preuve associée* désignent ici une organisation du système logiciel ; ils n'ajoutent pas d'entité ou d'objet scientifique.

## 1. Constitution et caractérisation

### 1.1. Identité du Disciple

**Décision D1 — Une unité scientifique d'apprentissage.** D0 possède une identité propre au sein du système TL, indépendamment de ses modèles, données, algorithmes, notebooks, étapes d'entraînement, checkpoints et scores.

- Le **candidat D0** peut être référencé avant admission. Une candidature n'est pas une admission : conserver les tentatives et ne reconnaître l'admission que si la relation scientifique et les conditions requises sont satisfaites.
- D0 n'est pas automatiquement constitué par l'instanciation d'un modèle IA, et `FeatureId` (`TLC-FC-...`) identifie une fonctionnalité du runtime, **pas** D0. L'identifiant de l'entité doit rester distinct de ces identifiants.
- L'identité de suivi et la continuité scientifique ne sont pas synonymes : un identifiant constant ne démontre pas l'invariant d'identité de base de la théorie.
- Les huit objets fondamentaux ne sont pas des colonnes obligatoires à fournir à la naissance de D0 ; les contenus et acquis peuvent apparaître au cours de l'activité.

### 1.2. Typologie : progression, innovation, fidélité et transmission

**Source scientifique :** cinq types purs — **Initié, Apprenti, Innovateur, Mentor en formation, Fidèle dévoué** — et hybrides. La conception conserve intégralement ces noms et propriétés, sans modifier la formule théorique des profils hybrides.

**Décision D2 — Traduction du parcours en design.** Le Disciple commence comme **Initié**, puis progresse vers **Apprenti** au cours de sa formation. Une fois suffisamment formé, il peut poursuivre sa Mission et son activité, **innover**, **conserver fidèlement** les enseignements ou **combiner innovation et conservation**. Cette orientation s'applique aussi bien à son travail et à ses découvertes qu'à une transmission éventuelle. L'analogie avec les masters « professionnel » et « recherche » ne constitue pas deux voies ou diplômes TL à implémenter.

| Type théorique | Sens pertinent pour la conception | Limite à respecter |
|---|---|---|
| **Initié** | Début, exploration, potentiel latent et réceptivité diffuse | Ni admission automatique ni durée d'apprentissage prédéfinie |
| **Apprenti** | Formation engagée et consolidation des acquis | Ni simple compteur d'itérations ni palier universel obligatoire |
| **Innovateur** | Orientation vers les découvertes et extensions créatives du reçu | Ni niveau final, ni innovation à chaque activité |
| **Fidèle dévoué** | Orientation vers la fidélité, la préservation et la continuité du reçu | Ni niveau final, ni simple copie de modèle |
| **Mentor en formation** | Développement possible d'aptitudes et de métaconnaissances pour guider et transmettre | Ni étape obligatoire, ni rôle Maître déjà conféré |

**Parcours de référence :** `Initié → Apprenti`, puis **activité et contributions** orientées vers l'innovation, la conservation ou leurs deux manifestations. **Cette lecture n'est pas une machine d'états normative de la typologie.** La source admet notamment le profil *Initié–Innovateur*, donc l'innovation peut aussi apparaître précocement, et le cycle de vie scientifique du §3.18 reste une construction distincte.

**Tout Disciple accompli peut devenir Maître** si les conditions scientifiques du rôle Maître sont satisfaites, qu'il soit ou non passé par le profil *Mentor en formation*. L'accomplissement ne se déduit pas de la seule typologie, d'un score ou de la fin d'un entraînement. Cette possibilité n'est pas une promotion automatique et **devenir Maître n'est pas une destination obligatoire** : le Disciple peut poursuivre sa Mission sans transmettre. Celui qui prépare ou réalise une transmission autorisée peut également continuer à apprendre.

**Décision D3 — Profils hybrides et coexistence.** Un hybride reste **un seul Disciple** et peut retenir deux, trois, quatre ou cinq types purs, sans devoir contenir les cinq. Innovation et fidélité peuvent coexister **dans l'activité comme dans la transmission** ; la préparation à transmettre peut également coexister avec ces orientations.

- La théorie donne une **combinaison convexe** ; une liste déclarative de profils n'est pas un calcul mathématique de cette combinaison. Ne pas inventer de coefficients.
- Si une composition numérique est fournie et autorisée, respecter les conditions de la source (coefficients non négatifs, somme égale à 1) avec un contrôle numérique fondé sur les contrats, sans définir une tolérance scientifique arbitraire.
- Aucun héritage multiple obligatoire de classes, addition de Disciples, politique d'optimisation, perte ML, fréquence de comportement ni transition automatique déduite d'une étiquette.
- La continuité de D0 se conserve au cours de ses apprentissages et contributions compatibles avec la théorie ; la requalification typologique et la réversibilité restent soumises aux conditions scientifiques disponibles.

**Exemple :** D0, d'abord Initié puis Apprenti, conserve une méthode transmise par M0 tout en proposant une nouvelle application. Il peut continuer à travailler sur la Mission ; il peut aussi, **si les conditions distinctes du rôle sont réunies**, agir comme Maître, avec ou sans caractérisation antérieure « Mentor en formation ».

**Statut de cette lecture :** décision de design pré-implémentation. Elle organise les propriétés de la typologie existante sans réécrire le manuscrit, `maths/`, `registry/` ni les handoffs.

### 1.3. Archétypes à six profils

**Source étendue :** douze traits dans quatre familles — cognitive (analytique, intuitif, créatif), affective (réceptif, résilient, empathique), comportementale (discipliné, explorateur, collaboratif), motivationnelle (intrinsèque, extrinsèque, transcendant). Six attracteurs représentatifs : **Analyste, Intuitif, Pragmatique, Émotif, Volontaire, Visionnaire**. Les profils peuvent être mixtes et évoluent selon le manuscrit.

**Décision D4 — Deux caractérisations coexistantes de D0.** La typologie à cinq profils et l'archétype à six profils peuvent être décrits indépendamment, simultanément, ou rester initialement partiellement inconnus. Un couple `Apprenti / Analyste` n'ajoute pas une nouvelle classe scientifique ; la combinatoire 5 × 6 constitue **30 cas de caractérisation**, pas 30 implémentations.

- Le type renseigne **principalement** une dynamique de développement ; l'archétype **principalement** une configuration de traits. La réceptivité, l'exploration et la créativité peuvent apparaître dans les deux : indépendance parfaite non démontrée.
- **Stabilité relative, non fixité :** un archétype initial ne doit pas changer pour chaque update de poids ni être réputé immutable à vie. Une requalification exige des observations pertinentes et, pour une constatation scientifique, les conditions théoriques requises.
- Choisir un archétype au démarrage est une **déclaration ou orientation**, et non une preuve que D0 possède déjà les traits correspondants.
- Ne pas imposer une troisième taxonomie de « niveaux » qui dupliquerait le cycle de vie existant.

**Réserve théorique explicite :** le manuscrit étendu écrit un produit tensoriel de quatre sous-espaces à trois dimensions et le dit isomorphe à `R^12`. Sous l'interprétation usuelle du produit tensoriel, les dimensions ne coïncident pas. Le design n'interprète pas cette expression comme un contrat numérique exécutable sans décision scientifique ; il ne la « corrige » pas silencieusement.

### 1.4. Ressources et capacités de départ

**Décision D5 — Association souple des ressources.** Le développeur apporte ressources, formulation et conditions nécessaires ; `tllib` constitue les structures permises. Ressources : modèles, algorithmes, données, solveurs, environnements, observations, capacités de calcul, autres supports. L'application demeure responsable des mécanismes métier/ML ; le système TL leur associe un sens scientifique seulement selon ses contrats.

Configurations admissibles à **représenter** et à qualifier pour l'exécution : un Disciple + un modèle ; un Disciple + plusieurs modèles ; plusieurs Disciples + une ressource commune ; ressources partiellement partagées ; mécanismes non neuronaux ou non-ML. Les modifications d'une ressource commune ne constituent pas automatiquement la transformation de chaque Disciple qui y a accès.

Les **Capacités** scientifiques sont des objets TL distincts des capacités matérielles et des déclarations de cible ; leur existence ou leur actualisation n'est pas prouvée par le seul rattachement d'une ressource.

### 1.5. Résultat de constitution

Produire une représentation stable de **candidat/Disciple**, des références de ressources, des caractérisations déclarées si disponibles et des dépendances scientifiques explicitement vérifiées. Cette représentation signifie **système structurellement constitué**, non « apprentissage réalisé » ou « Disciple déjà mûri ».

---

## 2. Fonctionnement et maturation

### 2.1. Les huit composantes scientifiques : ne pas les réimplémenter par analogie

Le Disciple reste le huit-uplet du manuscrit :

`D = (S0, P, R, T, F, G, A, C)`.

| Composante | Signification existante | Design : observations et limites |
|---|---|---|
| `S0` — état initial structuré | Point de départ théorique | Référence à l'état initial si représentable ; ne pas confondre avec l'initialisation de poids |
| `P` — potentiel multi-échelle | Actualisé et latent, plusieurs dimensions | Distinguer cible, potentiel supposé, capacité possible et acquis réalisés |
| `R` — réceptivité adaptative | Structurelle, dynamique, interactive, adaptative | Tracer exposition, réception et feedback ; ne pas mesurer R par une variable ML homonyme |
| `T` — trajectoire | Développement dynamique | Distinguer trace historique, évolution observée et opérateur scientifique de trajectoire |
| `F` — feedback | Perception, évaluation, intégration, régulation | Séparer feedback émis, reçu, traité et effet réellement établi |
| `G` — identité émergente | Formation et préservation de l'identité de base | L'identifiant stable n'est pas la preuve scientifique d'identité |
| `A` — actualisation | Passage de potentiel latent à actualisé | Une performance technique isolée ne suffit pas à prouver une actualisation TL |
| `C` — cohérence interne | Intégration et stabilité | Ne pas substituer un score de perte, une accuracy ou une métrique universelle |

**Décision D6 — Réutiliser les opérations TLC-FC et leurs providers.** Une caractérisation typologique/archétypale ne sélectionne pas implicitement Adam, SGD, un `loss`, un simulateur ou un noyau TL. Les opérations scientifiques ne sont exécutées que sous statut exécutable/conditionnel, avec opérandes et providers explicitement disponibles.

### 2.2. Apprentissage IA, acquis et maturation

**Décision D7 — Trois constats séparés :**

1. **Résultat informatique** (modèle modifié, score, poids, prédiction, etc.).
2. **Acquisition et intégration étudiées** (contenus, schèmes, Compétences, Expérience vécue et autres objets s'ils sont pertinents, avec leurs conditions propres).
3. **Transformation/maturation scientifique TL** (constat seulement par opérations et conditions de la théorie).

Un événement peut alimenter les trois examens, sans les rendre équivalents. Les quatre cas (ni changement ML ni maturation ; ML seul ; maturation seule ; les deux) restent concevables ; ils ne sont pas quatre nouveaux états scientifiques normatifs.

Un schème est un **terme de travail** pour le contenu représentationnel acquis ou modifié en interne, non un neuvième objet TL ni un poids, une activation ou une feature automatiquement isolable. Le Maître peut ignorer la solution ; D0 peut découvrir, et une proposition de D0 n'est pas automatiquement reconnue ni intégrée à la Tradition.

### 2.3. Formation, orientations, cycle de vie et sept phases

**Décision D8 — Séparer les axes plutôt que créer un automate supplémentaire.**

- **Progression de référence en design :** Initié puis Apprenti, sans durée ou seuil scientifique inventé ; un hybride Initié–Innovateur autorise une créativité précoce.
- **Orientations au cours de l'activité :** innovation et/ou conservation fidèle des enseignements, possibles dans le travail, la découverte, l'exécution et la transmission.
- **Aptitude à transmettre :** Mentor en formation représente une préparation *possible* ; ce profil n'est ni le passage obligé vers Maître ni un arrêt d'apprentissage.
- **Cycle de vie théorique, §3.18 :** formation, émergence de compétence, pic d'apprentissage, déclin, issues terminales (maîtrise, plateau, régression).
- **Sept phases du parcours TL :** Initiation, Imprégnation, Guidage, Incorporation, Intégration, Validation et Autonomisation ; leurs opérations, recouvrements et conditions sont celles des contrats existants.

Un Disciple suffisamment accompli peut **poursuivre sa Mission sans enseigner**, ou **devenir Maître si les conditions scientifiques sont réunies**, quel que soit son type initial et sans obligation de profil Mentor en formation. L'activité et l'apprentissage propres peuvent se poursuivre pendant une transmission autorisée.

Aucun chemin scientifique forcé `Initié → Apprenti → Innovateur → Mentor → Fidèle`, aucun seuil universel d'accomplissement et aucune nouvelle équation de maturation ne sont créés.

### 2.4. Transformations, tensions et limites

**Décision D9 — Admettre les parcours non favorables.** Prévoir les faits observables suivants sans prédire des statuts scientifiques arbitraires : absence de réception, apprentissage technique sans progrès TL constaté, stagnation, refus, interruption, retour, acquisition contestée, incohérence, limite de ressources, réorientation, nouvelle Pratique, changement de modèle, nouvelle observation.

La théorie a déjà des axiomes (potentiel latent, information transformationnelle, résonance sélective, préservation de l'identité), invariants (plasticité, identité, résonance), dynamiques et limites (horizon, fossé d'interprétation, surcharge, fracture, bornes de transformation). Aucune perte ML, probabilité inventée ni score unique ne les remplace.

### 2.5. Expérience de pensée : pompes, course et étirements

Dans le scénario documentaire : D0 reçoit une consigne de **100 pompes**, D1 **50**, D2 **5** ; il existe également course, étirements et équilibre. Les exemples sont fictifs, non physiologiques et ne démontrent pas un apprentissage TL effectif.

- **D1 fait 35/50 pompes :** un Apprenti–Analyste pourrait examiner ses erreurs ; un Apprenti–Volontaire tenter une poursuite ; un Innovateur–Pragmatique une réorganisation. Ce sont des hypothèses, pas des politiques d'exécution ni des attributions automatiques de Vertu.
- **D2 s'arrête à 3/5 :** les caractéristiques individuelles peuvent influer sur l'interprétation, mais le chiffre 3 ne prouve ni manque de persévérance ni prudence.
- **D0 atteint 100/100 :** réussite technique possible chez un Fidèle–Pragmatique, Innovateur–Analyste ou Mentor–Émotif, avec parcours potentiellement différents ; aucune attribution scientifique automatique.
- **Hybride Apprenti–Innovateur / Analyste–Pragmatique :** peut manifester consolidation et recherche d'adaptations sans script obligatoire. **Innovateur–Fidèle / Analyste :** peut conserver une méthode et proposer une extension, au travail comme dans une transmission autorisée, sans devenir deux Disciples.

La matrice **5 × 6 = 30** combinaisons pures doit servir de catalogue de contre-exemples et d'hypothèses de test, **pas** de table de 30 algorithmes TL ou de 30 classes C++.

---

## 3. Représentation computationnelle, continuité et tests

### 3.1. Organisation minimale en responsabilités logicielles

**Décision D10 — Un même Disciple, plusieurs vues, sans nouveaux objets scientifiques.** Nous proposons un assemblage logique, **non une API décidée** :

1. **Référence de l'entité** : identité stable du candidat/Disciple dans le système et provenance de constitution.
2. **Références de caractérisation** : typologie et archétype déclarés lorsque disponibles ; leurs fondements et observations ; une éventuelle caractérisation scientifique constatée reste séparée d'une simple déclaration.
3. **Liaisons de ressources** : identifiants, versions, durée/portée des liaisons et droits d'accès selon l'application et le produit ; aucune correspondance 1–1 imposée.
4. **Références au matériau scientifique** : enveloppe/valeurs opaques, objets et opérations TLC-FC associés selon les handoffs ; respect des tokens non résolus.
5. **Provenance et histoire** : références aux activités, décisions, effets techniques, constats scientifiques lorsqu'ils existent, événements d'interruption/reprise. L'historique de l'application n'est pas l'Expérience vécue en tant qu'objet scientifique.

**Interdiction contractuelle :** ne pas injecter ces rubriques comme champs « scientifiques normatifs » du feature `TLC-FC-01-DISCIPLE-009`. Ce dernier est une **enveloppe composite structurelle sans effet scientifique**, dont le handoff interdit d'inférer des champs internes, dimensions, valeurs, alias et transitions. Les besoins d'identité, de caractérisation et d'association relèvent du design de constitution et des structures partagées, et ne deviennent des champs publics que lorsqu'un contrat produit les autorise.

### 3.2. Illustration de déclaration initiale — pas un schéma public

```yaml
# Exemple de configuration au niveau de l'application / constitution
# Pas de structure normative de TLC-FC-01-DISCIPLE-009
disciple_ref: D0
candidate: true
initial_characterizations:
  typology:
    proposed_profiles: [initie]
    # coefficients absents : intention de profil multiple,
    # pas combinaison scientifique convexe calculée.
  archetype:
    proposed_profiles: [analyste]
resources:
  - resource_ref: model-A
  - resource_ref: optimizer-A
# Innovation, fidélité et aptitude à transmettre restent ouvertes
# à des manifestations et qualifications ultérieures.
```

- `candidate: true` signifie ici une représentation de l'état de constitution dans l'application, **pas** un nouveau statut scientifique canonique.
- Une liste de deux profils ne donne pas automatiquement une interpolation mathématique et ne rend pas l'apprentissage correspondant exécutable.
- Il doit être possible de ne pas renseigner un profil initial lorsque son absence est compatible avec la constitution et ses contrats.
- Les ressources peuvent être remplacées, partagées ou détachées sans suppression automatique de D0.

### 3.3. Gestion de la continuité

**Décision D11 — Identité continue + preuve distincte.**

- Les répétitions d'apprentissage, changements d'algorithme, versions de modèle, modifications de schèmes et requalifications de profils ne créent pas **automatiquement** un autre Disciple.
- Les contenus/états scientifiques d'un Disciple ne sont pas une simple projection de ses checkpoints. Le suivi peut conserver les états et décisions successifs sans prétendre que leur présence valide les invariants de TL.
- Un Disciple qui n'atteint pas son objectif technique garde son parcours et ses tentatives ; aucun effacement rétrospectif.
- Lorsqu'une ressource est partagée, les événements de mise à jour et les contributions de chaque Disciple sont distingués autant que les preuves le permettent ; aucune contribution scientifique n'est imputée automatiquement à tous les utilisateurs de cette ressource.
- La révision d'un archétype ou type reste traçable par provenance, contexte et justification ; une nouvelle classification ne crée pas une nouvelle identité d'entité.

### 3.4. Intégration à `tllib` existant

**Décision D12 — Réutilisation plutôt que second moteur.**

- `include/tllib/core/identity.hpp` contient notamment `FeatureId`, `DomainId`, `Fingerprint` et les statuts de package/science/exécution ; **aucun de ces identifiants ne doit être pris pour l'identifiant scientifique de D0**.
- `include/tllib/shared/contracts.hpp` porte les huit contrats structurels communs dont `ScientificReference`, valeurs opaques, traçabilité, enveloppe descripteur et erreurs structurées.
- `include/tllib/runtime/registry.hpp` gère l'association TLC-FC → statut/version/provenance/capacités ; `ExecutionContext` porte contexte, annulation, deadline et corrélation ; les providers restent explicites.
- Le moteur scientifique **C++20 unique** reste l'autorité ; les surfaces C++ et Python partagent les mêmes décisions et effets, sans second calcul normatif Python.
- Le runtime ne charge pas directement les sources de `tllib-specs` ; il utilise les handoffs/snapshots verrouillés et les mécanismes d'intégration approuvés.

**État actuel exact de TLC-FC-01-DISCIPLE-009 :** handoff `package: finalized`, `scientific: preserved_unresolved`, `execution: structural_only`. Son contrat porte l'assemblage déterministe de l'enveloppe composite, la préservation des références, des 31 tokens mathématiques ouverts, de deux sous-symboles opaques du Maître et de neuf fonctionnalités dépendantes. Ce n'est **pas** un opérateur de maturation.

Le registre de domaine reconnaît dix features/contrats/IR, 32 questions non résolues et quatre dépendances bloquant l'exécution ; le domaine n'est pas qualifié pour génération de code scientifique sans réserves. La conception peut être finie **avant** cette qualification, mais ne doit pas prétendre lever les blocages.

### 3.5. Matrice de tests et critères d'acceptation — à exécuter ultérieurement

Les **tests ci-dessous sont proposés, non exécutés**. Les assertions scientifiques doivent être liées à un TLC-FC et à son `acceptance.json` ; les assertions de design/logiciel ne doivent pas se faire passer pour des théorèmes TL.

| ID | Scénario | Vérification attendue | Niveau |
|---|---|---|---|
| D-T01 | Constitution d'un candidat D0 | Référence stable ; aucune admission fictive | Structure |
| D-T02 | Deux candidats distincts sur le même modèle | Deux identités ; une ressource | Structure |
| D-T03 | Un Disciple, trois notebooks | Trois activités ; un Disciple | Structure |
| D-T04 | Un Disciple utilise successivement les modèles A et B | Identité conservée ; liaisons historisées | Structure |
| D-T05 | D0 sans type/archétype fourni | Absence non inventée ; gestion conforme au contexte | Structure |
| D-T06 | Profil pur (5 types) | Référence exacte au type ; aucun comportement ML automatique | Structure |
| D-T07 | Profil hybride à 2, 3, 4, 5 types | Déclaration possible ; pas de création de Disciples supplémentaires | Structure |
| D-T08 | Coefficients hybrides fournis | Rejeter les valeurs contraires aux conditions théoriques de convexité ; aucune valeur inventée | Conditionnel |
| D-T09 | Archétype pur (6 profils) | Référence préservée ; non-assimilation à l'identité | Structure |
| D-T10 | Archetypes hybrides | Caractérisation multiple sans algorithme prescrit | Structure |
| D-T11 | 30 couples type pur × archétype pur | 30 configurations représentables ; pas 30 classes ou moteurs | Structure |
| D-T12 | Modèle amélioré sans preuve TL | Résultat ML conservé ; aucune maturation affirmée | Frontière |
| D-T13 | Pratique effectuée sans progrès | Activité enregistrée ; aucune Compétence inventée | Frontière |
| D-T14 | D0 candidat non admis | D0 et tentative conservés ; admission absente | Frontière |
| D-T15 | Feedback envoyé, non reçu | Trace de l'envoi ; aucun effet imputé à D0 | Frontière |
| D-T16 | D0 autonome ne transmet pas | Mission poursuivie sans obligation de devenir Maître | Frontière |
| D-T17 | Requalification de type ou d'archétype | Même référence D0 ; qualification/traces distinctes | Structure |
| D-T18 | Mise à jour d'un modèle partagé | Pas de maturations multiples inférées du seul changement | Frontière |
| D-T19 | Handoff D009 valide | Ordre, unicité, 31 tokens, deux sous-symboles, neuf dépendances ; sortie déterministe | Acceptation D009 |
| D-T20 | D009 avec demande d'exécution scientifique | Résultat indisponible / erreur prescrite ; aucune opération scientifique simulée | Acceptation D009 |
| D-T21 | Exécution avec capability manquante | Respect du statut et des exigences du feature, erreur structurée | Handoff applicable |
| D-T22 | Parité C++ / Python | Même décision de support, erreurs et provenance pour l'opération exposée | Produit |
| D-T23 | Cas des pompes D0=100, D1=35/50, D2=3/5 | Aucune attribution automatique de Vertu, Valeur ou type | Contre-épreuve |
| D-T24 | Cycle de vie / sept phases / typologie | Aucune promotion forcée ni ordre scientifique non spécifié | Frontière |
| D-T25 | D0 passe d'une caractérisation Initié à Apprenti | Parcours de design représentable ; progression scientifique non déduite de SGD | Conception |
| D-T26 | D0 accompli innove tout en conservant un enseignement | Les deux orientations coexistent au travail, sans imposer deux acteurs | Conception |
| D-T27 | D0 accompli, jamais qualifié Mentor en formation | Accès éventuel au rôle Maître selon les conditions scientifiques, sans filtre logiciel de type | Frontière |
| D-T28 | D0 Mentor en formation poursuit sa propre activité | Pas d'arrêt automatique de l'apprentissage ou de promotion de rôle | Frontière |
| D-T29 | D0 participe à une transmission autorisée et poursuit sa Mission | Continuité, provenance et rôles correctement distingués | Conception |

**Exigence de livraison scientifique :** seule une opération dont les conditions du handoff sont réunies peut être exécutée et déclarée conforme ; les tests d'identité/traçabilité ou une trace ML réussie ne valident pas la maturation d'un Disciple.

---

## 4. Décisions stabilisées, réserves restantes et ordre d'implémentation

### 4.1. Décisions stabilisées pour le design

- **D1–D5 :** identité scientifique distincte des ressources ; constitution progressive ; parcours Initié puis Apprenti en design ; innovation/conservation dans l'activité ou la transmission, Mentor en formation facultatif ; cinq types et hybrides conservés ; six archétypes et hybrides ; déclarations distinctes des constats.
- **D6–D9 :** réemploi du huit-uplet ; distinction acquis/maturation/ML ; cycle de vie, phases et profils séparés ; tout Disciple accompli pouvant devenir Maître sous conditions sans passer nécessairement par Mentor en formation ; parcours défavorables conservés.
- **D10–D12 :** représentation par responsabilités, continuité, structures/registry/providers actuels réutilisés, aucun changement arbitraire du handoff D009.

### 4.2. Réserves *scientifiques*, non à résoudre par une invention informatique

1. Formalisation scientifique des transitions : la conception distingue désormais formation de référence Initié → Apprenti, orientations innovation/conservation et préparation facultative à transmettre ; la théorie ne prescrit pas de machine universelle de transitions ni de seuil d'accomplissement.
2. Effets scientifiques calculables d'une double caractérisation type × archétype : pas de fonction automatique autorisée de sélection de Pratique/algorithme.
3. Calcul et observation des douze traits et des mixtures d'archétypes, y compris incompatibilité apparente de dimension du produit tensoriel dans le manuscrit étendu.
4. Réversibilité/requalification typologique : évolution du Disciple ≠ autorisation d'une transition scientifique arbitraire.
5. Exécution des opérateurs, invariants et limites du Disciple encore conditionnée par les blocages de `tllib-specs` ; pas d'oracle scientifique nouveau.

Ces réserves sont **documentées**, non des raisons de recommencer la définition du Disciple.

### 4.3. Livraison de conception et suite produit

1. **Conception pré-implémentation du Disciple : clôturable avec réserves explicites.** Le présent document donne les responsabilités logicielles, frontières et tests attendus.
2. **Qualification ciblée d'un lot dans `tllib` :** choisir d'abord le support structurel effectivement couvert par les handoffs (notamment D009), vérifier les interfaces existantes, tests, snapshot verrouillé et absence de duplication.
3. **Implémentation :** seulement sur demande et après vérification du dépôt ; commencer par les comportements structurels/traçabilité autorisés. Ne pas créer un `Disciple.learn()` scientifique en simulant les dynamiques TL.
4. **Conformité/expérimentation :** tests structurels, tests des frontières, parité C++/Python, cas positifs conditionnels lorsque disponibles, puis études scientifiques ciblées sur les questions non résolues.
5. **Périmètre futur :** les relations d'affiliation, cohortes, générations et Communauté seront étudiées séparément, sans revenir modifier artificiellement la définition du Disciple individuel.

**Aucun entraînement TL, test scientifique ni modification de `tllib` ou `tllib-specs` n'est effectué par cette consolidation.**