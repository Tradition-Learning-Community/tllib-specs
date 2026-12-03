# Disciple individuel — conception pré-implémentation consolidée pour `tllib`

**Projet :** Tradition Learning Community — `tllib`  
**Date :** 30 novembre 2026  
**Statut :** conception consolidée, non normative ; trois axes de design (niveau, typologie, archétype), sans modification du manuscrit ni des handoffs  
**Périmètre :** Disciple individuel — constitution, niveaux, typologie, archétypes, fonctionnement, maturation, identité, continuité, représentation et tests. Cohortes, générations, affiliations et Communauté sont hors périmètre, sauf comme dépendances déjà reconnues.  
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

### 1.2. Trois dimensions distinctes du Disciple : niveau, typologie et archétype

**Décision de conception révisée :** distinguer **trois dimensions** de caractérisation dans la couche de design : **niveau de développement**, **typologie d'orientation** et **archétype de traits**. Elles peuvent coexister chez un seul Disciple et ne remplacent ni le huit-uplet scientifique, ni le cycle de vie, ni les sept phases TL.

**Frontière scientifique :** le manuscrit et `maths/01-disciple/disciple.md` continuent de définir **cinq types purs** (Initié, Apprenti, Innovateur, Mentor en formation, Fidèle dévoué) et leurs hybrides. Cette **taxonomie de design à trois catégories d'orientation n'est pas une relecture normative de cette liste**, ni un nouveau contrat scientifique déjà validé. Elle s'applique à l'interface de constitution/caractérisation préparatoire, sans autoriser un mapping automatique vers les propriétés du manuscrit.

#### A. Niveau de développement : Initié, Apprenti, Accompli

| Niveau de travail | Signification pour la conception | Limite |
|---|---|---|
| **Initié** | Disciple qui commence et a encore besoin d'être formé | Ne présume ni une admission scientifique ni un niveau mesuré |
| **Apprenti** | Disciple en formation, qui peut observer, participer et aider dans les conditions appropriées | L'aide apportée ne prouve pas à elle seule sa maturité |
| **Accompli** (nom provisoire de design) | Disciple suffisamment formé pour réaliser une activité autonome, travailler, contribuer ou poursuivre une Mission, **avant toute éventuelle accession au rôle Maître** | Aucune note, durée, compétence ou seuil universel inventé ne décide de ce niveau |

**Parcours de référence de design :** `Initié → Apprenti → Accompli`. Il ne s'agit **pas d'une nouvelle séquence scientifique obligatoire** : passage, régression, requalification et critères d'accomplissement ne sont pas définis ici. Les phases scientifiques (Initiation, etc.) et le cycle de vie (§3.18) restent distincts. Un apprenti peut déjà aider ; un Disciple accompli peut continuer à apprendre.

« Accompli » est un **libellé de travail**, et non un sixième type théorique, un quatrième rôle TL ou un nouveau résultat scientifique. Il ne signifie pas « Maître ».

#### B. Typologie d'orientation : Innovateur, Conservateur, Hybride

| Typologie retenue pour le design | Signification |
|---|---|
| **Innovateur** | Tend à découvrir, prolonger, transformer ou proposer des nouveautés par rapport aux enseignements reçus |
| **Conservateur** | Tend à préserver, appliquer et maintenir fidèlement les enseignements et acquis reçus |
| **Hybride** | Réunit **les deux orientations**, innovation et conservation, chez un seul Disciple |

Cette typologie caractérise **la manière de travailler et de contribuer**, y compris dans une transmission ultérieure éventuelle ; elle n'est **pas** une orientation « recherche versus profession » ni un parcours vers l'enseignement. Elle peut être déclarée initialement ou rester indéterminée. Un Initié peut déjà manifester une tendance innovatrice et un Apprenti une tendance conservatrice : le niveau n'interdit pas l'orientation.

« **Conservateur** » est le terme de **design** demandé ; il correspond à une orientation de préservation, mais n'est **pas déclaré mathématiquement identique** au type théorique « Fidèle dévoué », dont la définition est plus spécifique. De même, « Innovateur » en design ne vaut pas preuve de toutes les propriétés de l'Innovateur théorique.

L'hybride n'implique **ni somme de deux Disciples**, ni héritage multiple obligatoire, ni coefficients imaginés, ni choix probabiliste automatique d'un comportement. La formule convexe à **cinq types** du manuscrit reste dans sa source ; elle ne devient pas une formule de combinaison normative de nos trois catégories de design. Une proportion innovation/conservation peut être documentée comme déclaration d'application, **jamais comme mesure TL calculée par défaut**.

#### C. Archétype : six profils théoriques

Les archétypes sont **Analyste, Intuitif, Pragmatique, Émotif, Volontaire, Visionnaire**, avec possibilités de profils mixtes et avec les **douze traits** répartis en quatre familles :

- Cognitive : analytique, intuitif, créatif.
- Affective : réceptif, résilient, empathique.
- Comportementale : discipliné, explorateur, collaboratif.
- Motivationnelle : intrinsèque, extrinsèque, transcendant.

Ils décrivent des **traits de fonctionnement et d'apprentissage**, non le niveau ni la préférence innovation/conservation. Un archétype peut rester relativement stable pendant une longue évolution du Disciple ; le manuscrit étendu permet aussi des transformations, sans imposer qu'une nouvelle pratique fasse changer d'archétype.

#### D. Coexistence et exemples

Le même D0 peut être **Apprenti + Innovateur + Analyste** ; D1, **Accompli + Conservateur + Émotif** ; D2, **Accompli + Hybride + Visionnaire**. Il n'existe **aucune classe informatique par combinaison**. Pour les catégories pures du design, cela représente **3 niveaux × 2 orientations pures × 6 archétypes purs = 36 cas de combinaison**, et davantage si l'orientation hybride ou les profils archétypaux mixtes sont admis ; **36 n'est ni un nombre de types scientifiques ni un nombre de classes C++**.

La **typologie**, le **niveau** et l'**archétype** peuvent être déclarés séparément et ne sont pas des preuves scientifiques d'acquisition, de maturation ou de transformation. Leurs effets sur les composantes du Disciple doivent rester fondés sur les contrats disponibles.

#### E. Accès éventuel au rôle Maître

**Tout Disciple accompli peut devenir Maître si les conditions scientifiques du rôle Maître sont réunies.** Il n'a pas à être qualifié « Mentor en formation », innovateur ou conservateur pour pouvoir y prétendre. Devenir Maître n'est jamais obligatoire et **ne signifie pas cesser d'apprendre** ; un Disciple accompli peut continuer à travailler et à contribuer sans être Maître.

La notion théorique **Mentor en formation** n'est pas supprimée des sources : elle reste citée comme type de la classification historique à cinq profils. Elle **n'est pas un quatrième niveau du design** ni un troisième axe supplémentaire.

**Réserve :** cette nouvelle répartition est une **décision de conception produit**, non une correction ou une validation de la théorie. Les règles formelles d'équivalence, de passage entre niveaux, de reconnaissance des profils et d'attribution du rôle Maître restent à résoudre dans les cadres scientifiques compétents ; le logiciel ne les invente pas.

### 1.4. Ressources et capacités de départ

**Décision D5 — Association souple des ressources.** Le développeur apporte ressources, formulation et conditions nécessaires ; `tllib` constitue les structures permises. Ressources : modèles, algorithmes, données, solveurs, environnements, observations, capacités de calcul, autres supports. L'application demeure responsable des mécanismes métier/ML ; le système TL leur associe un sens scientifique seulement selon ses contrats.

Configurations admissibles à **représenter** et à qualifier pour l'exécution : un Disciple + un modèle ; un Disciple + plusieurs modèles ; plusieurs Disciples + une ressource commune ; ressources partiellement partagées ; mécanismes non neuronaux ou non-ML. Les modifications d'une ressource commune ne constituent pas automatiquement la transformation de chaque Disciple qui y a accès.

**Correspondance computationnelle de travail : unité de réalisation de l'apprentissage.** Dans un notebook ou un programme classique, certaines cellules ou fonctions préparent les données, réalisent `fit()`, exécutent une boucle sur des batches, évaluent un modèle et conservent ses résultats. Une réalisation de D0 peut regrouper les responsabilités d'exécution et de continuation de ces activités avec ses Pratiques et ressources associées, sans recréer SVM, Random Forest, PyTorch, leurs optimiseurs ou leurs mécanismes de calcul. D0 peut mobiliser successivement plusieurs Pratiques et modèles ; D1 peut exploiter d'autres configurations, répéter des activités ou proposer des modifications. L'interaction avec M0 et C0 utilise des moyens informatiques ordinaires et les opérations scientifiques TL pertinentes, plutôt qu'un échange humain simulé mot à mot.

Le Disciple ne s'identifie ni au notebook, ni à une cellule, ni à une seule invocation de `fit()`, ni automatiquement au modèle ou à ses neurones. Cette illustration précise le **support de son activité d'apprentissage**, pas la définition scientifique du Disciple, sa maturation ou ses acquis. Une même unité conserve son identité à travers des entraînements répétés, des algorithmes différents et des contributions éventuelles.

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

### 2.3. Niveaux, typologie, archétypes, cycle de vie et phases

**Décision D8 — Séparer les trois dimensions de design du parcours scientifique.**

- **Niveau :** Initié (encore à former), Apprenti (en formation, pouvant observer et aider), Accompli (peut exercer une activité autonome et contribuer avant une éventuelle prise de rôle Maître). C'est un parcours de référence de design ; **pas** une suite de transitions scientifiques exécutables par défaut.
- **Typologie :** Innovateur, Conservateur ou Hybride (innovation **et** conservation). Elle porte sur les contributions, le travail ou une éventuelle transmission, indépendamment du niveau.
- **Archétype :** Analyste, Intuitif, Pragmatique, Émotif, Volontaire ou Visionnaire, éventuellement mixte. Il renseigne les traits sans être déduit du niveau ni de la typologie.
- **Cycle de vie scientifique (§3.18) :** formation, émergence de compétence, pic d'apprentissage, déclin, issues terminales (maîtrise, plateau, régression) ; ses conditions théoriques sont conservées.
- **Sept phases TL :** Initiation, Imprégnation, Guidage, Incorporation, Intégration, Validation, Autonomisation ; ni le niveau « Initié » ni la typologie « Innovateur » ne se confondent avec une phase.

**Tout Disciple accompli peut devenir Maître** si les conditions scientifiques requises sont satisfaites, **sans passage obligatoire par « Mentor en formation »**. Il peut aussi rester Disciple accompli, travailler et poursuivre la Mission. Le changement éventuel de rôle ne découle ni d'un label ni d'une performance ML ; une activité de transmission ne met pas automatiquement fin à son propre apprentissage.

**Aucun seuil de niveau, aucun changement de profil et aucune règle de promotion scientifique ne sont inventés.** Les types purs à cinq profils de la théorie demeurent intacts dans leurs sources.

### 2.4. Transformations, tensions et limites

**Décision D9 — Admettre les parcours non favorables.** Prévoir les faits observables suivants sans prédire des statuts scientifiques arbitraires : absence de réception, apprentissage technique sans progrès TL constaté, stagnation, refus, interruption, retour, acquisition contestée, incohérence, limite de ressources, réorientation, nouvelle Pratique, changement de modèle, nouvelle observation.

La théorie a déjà des axiomes (potentiel latent, information transformationnelle, résonance sélective, préservation de l'identité), invariants (plasticité, identité, résonance), dynamiques et limites (horizon, fossé d'interprétation, surcharge, fracture, bornes de transformation). Aucune perte ML, probabilité inventée ni score unique ne les remplace.

### 2.5. Expérience de pensée : pompes, course et étirements

Dans le scénario documentaire : D0 reçoit une consigne de **100 pompes**, D1 **50**, D2 **5** ; il existe également course, étirements et équilibre. Les exemples sont fictifs, non physiologiques et ne démontrent pas un apprentissage TL effectif.

- **D1 fait 35/50 pompes :** un Apprenti–Innovateur–Analyste pourrait analyser et proposer une variante ; un Apprenti–Conservateur–Volontaire pourrait rechercher une reprise fidèle de la méthode reçue. Ces interprétations demeurent hypothétiques, pas des politiques d'exécution ni des attributions de Vertu.
- **D2 s'arrête à 3/5 :** les caractéristiques individuelles peuvent influer sur l'interprétation, mais le chiffre 3 ne prouve ni manque de persévérance ni prudence.
- **D0 atteint 100/100 :** un Accompli–Conservateur–Pragmatique et un Accompli–Innovateur–Analyste peuvent atteindre le même résultat avec des démarches distinctes ; aucun niveau ni profil n'est déduit du seul score.
- **Accompli–Hybride–Analyste :** peut préserver un enseignement tout en proposant une extension dans le travail ou une transmission autorisée. Une hybridité d'orientation n'est pas une combinaison de deux Disciples.

La grille de **3 niveaux × 2 orientations pures × 6 archétypes purs = 36 configurations de design** est une contre-épreuve de représentation, **pas** une matrice scientifique de 36 algorithmes. Les profils hybrides étendent ces configurations. La grille historique des 5 types théoriques n'est pas supprimée de la source.

---

## 3. Représentation computationnelle, continuité et tests

### 3.1. Organisation minimale en responsabilités logicielles

**Décision D10 — Un même Disciple, plusieurs vues, sans nouveaux objets scientifiques.** Nous proposons un assemblage logique, **non une API décidée** :

1. **Référence de l'entité** : identité stable du candidat/Disciple dans le système et provenance de constitution.
2. **Références de caractérisation** : **niveau, typologie et archétype**, déclarés lorsqu'ils sont disponibles, avec provenance et observations. Les catégories de design restent distinctes des références scientifiques et des propriétés démontrées.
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
  level: initie             # niveau de travail, pas constat scientifique
  typology: hybride        # innovateur + conservateur ; orientation déclarée
  archetype: analyste      # archétype déclaré, pas preuve de traits
# Les trois caractérisations peuvent rester indéterminées au départ.
resources:
  - resource_ref: model-A
  - resource_ref: optimizer-A
# Innovation, fidélité et aptitude à transmettre restent ouvertes
# à des manifestations et qualifications ultérieures.
```

- `candidate: true` signifie ici une représentation de l'état de constitution dans l'application, **pas** un nouveau statut scientifique canonique.
- La typologie de design `hybride` réunit innovation et conservation ; elle ne calcule aucune somme convexe, ne crée pas deux Disciples et ne rend aucune opération TL exécutable.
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
| D-T06 | Typologie de design : Innovateur ou Conservateur | Orientation conservée, sans comportement ML automatique ni confusion avec les cinq types théoriques | Structure |
| D-T07 | Typologie de design : Hybride | Innovation et conservation représentées pour un seul Disciple ; pas de classe double ni de calcul convexe présumé | Structure |
| D-T08 | Coefficients de mélange déclarés par l'application | Aucune propriété TL ou probabilité automatique déduite ; s'il s'agit de la composition scientifique à cinq types, appliquer seulement le contrat scientifique correspondant | Frontière |
| D-T09 | Archétype pur (6 profils) | Référence préservée ; non-assimilation à l'identité | Structure |
| D-T10 | Archetypes hybrides | Caractérisation multiple sans algorithme prescrit | Structure |
| D-T11 | 3 niveaux × 2 typologies pures × 6 archétypes | 36 configurations représentables, plus l'hybride ; pas 36 classes ou moteurs | Structure |
| D-T12 | Modèle amélioré sans preuve TL | Résultat ML conservé ; aucune maturation affirmée | Frontière |
| D-T13 | Pratique effectuée sans progrès | Activité enregistrée ; aucune Compétence inventée | Frontière |
| D-T14 | D0 candidat non admis | D0 et tentative conservés ; admission absente | Frontière |
| D-T15 | Feedback envoyé, non reçu | Trace de l'envoi ; aucun effet imputé à D0 | Frontière |
| D-T16 | D0 autonome ne transmet pas | Mission poursuivie sans obligation de devenir Maître | Frontière |
| D-T17 | Requalification de niveau, typologie ou archétype | Même référence D0 ; qualification/traces distinctes ; aucune transition scientifique déduite | Structure |
| D-T18 | Mise à jour d'un modèle partagé | Pas de maturations multiples inférées du seul changement | Frontière |
| D-T19 | Handoff D009 valide | Ordre, unicité, 31 tokens, deux sous-symboles, neuf dépendances ; sortie déterministe | Acceptation D009 |
| D-T20 | D009 avec demande d'exécution scientifique | Résultat indisponible / erreur prescrite ; aucune opération scientifique simulée | Acceptation D009 |
| D-T21 | Exécution avec capability manquante | Respect du statut et des exigences du feature, erreur structurée | Handoff applicable |
| D-T22 | Parité C++ / Python | Même décision de support, erreurs et provenance pour l'opération exposée | Produit |
| D-T23 | Cas des pompes D0=100, D1=35/50, D2=3/5 | Aucune attribution automatique de Vertu, Valeur ou type | Contre-épreuve |
| D-T24 | Cycle de vie / sept phases / niveaux | Aucune assimilation ni promotion scientifique forcée | Frontière |
| D-T25 | D0 est Initié, puis Apprenti, puis Accompli en design | Trois niveaux distincts représentables ; pas de seuil ni de progression scientifique inférés de SGD | Conception |
| D-T26 | D0 Accompli–Hybride conserve et innove | Les deux orientations coexistent au travail ou en transmission, sans deux acteurs | Conception |
| D-T27 | D0 accompli, jamais qualifié Mentor en formation | Accès éventuel au rôle Maître selon les conditions scientifiques, sans filtre logiciel de type | Frontière |
| D-T28 | D0 accompli poursuit sa propre activité ou prépare une transmission | L'orientation pédagogique ne crée pas de quatrième niveau ni de promotion Maître automatique | Frontière |
| D-T29 | D0 participe à une transmission autorisée et poursuit sa Mission | Continuité, provenance et rôles correctement distingués | Conception |

**Exigence de livraison scientifique :** seule une opération dont les conditions du handoff sont réunies peut être exécutée et déclarée conforme ; les tests d'identité/traçabilité ou une trace ML réussie ne valident pas la maturation d'un Disciple.

---

## 4. Décisions stabilisées, réserves restantes et ordre d'implémentation

### 4.1. Décisions stabilisées pour le design

- **D1–D5 :** identité et ressources indépendantes ; trois axes de design distincts : niveau (Initié, Apprenti, Accompli), typologie (Innovateur, Conservateur, Hybride), archétype (six profils et mélanges) ; caractérisations déclarées et constatées distinguées ; la typologie théorique à cinq types demeure dans ses sources.
- **D6–D9 :** réemploi du huit-uplet ; distinction acquis/maturation/ML ; cycle de vie, phases et profils séparés ; tout Disciple accompli pouvant devenir Maître sous conditions sans passer nécessairement par Mentor en formation ; parcours défavorables conservés.
- **D10–D12 :** représentation par responsabilités, continuité, structures/registry/providers actuels réutilisés, aucun changement arbitraire du handoff D009.

### 4.2. Réserves *scientifiques*, non à résoudre par une invention informatique

1. Formalisation scientifique des transitions entre niveaux : le design propose Initié, Apprenti et Accompli, mais les conditions exactes de changement et leur articulation avec le cycle de vie ne sont pas des contrats exécutables décidés ici. Les cinq types du manuscrit ne sont pas effacés.
2. Effets scientifiques calculables de la triple caractérisation **niveau × typologie × archétype** : aucune fonction automatique de sélection de Pratique/algorithme ou de maturation n'est autorisée.
3. Calcul et observation des douze traits et des mixtures d'archétypes, y compris incompatibilité apparente de dimension du produit tensoriel dans le manuscrit étendu.
4. Réversibilité et requalification des niveaux, orientations et archétypes : l'évolution d'un Disciple ne constitue pas une autorisation de transitions automatiques.
5. Exécution des opérateurs, invariants et limites du Disciple encore conditionnée par les blocages de `tllib-specs` ; pas d'oracle scientifique nouveau.

Ces réserves sont **documentées**, non des raisons de recommencer la définition du Disciple.

### 4.3. Livraison de conception et suite produit

1. **Conception pré-implémentation du Disciple : clôturable avec réserves explicites.** Le présent document donne les responsabilités logicielles, frontières et tests attendus.
2. **Qualification ciblée d'un lot dans `tllib` :** choisir d'abord le support structurel effectivement couvert par les handoffs (notamment D009), vérifier les interfaces existantes, tests, snapshot verrouillé et absence de duplication.
3. **Implémentation :** seulement sur demande et après vérification du dépôt ; commencer par les comportements structurels/traçabilité autorisés. Ne pas créer un `Disciple.learn()` scientifique en simulant les dynamiques TL.
4. **Conformité/expérimentation :** tests structurels, tests des frontières, parité C++/Python, cas positifs conditionnels lorsque disponibles, puis études scientifiques ciblées sur les questions non résolues.
5. **Périmètre futur :** les relations d'affiliation, cohortes, générations et Communauté seront étudiées séparément, sans revenir modifier artificiellement la définition du Disciple individuel.

**Aucun entraînement TL, test scientifique ni modification de `tllib` ou `tllib-specs` n'est effectué par cette consolidation.**

### 4.4. Raccord aux voies de maturation

L'étude [Voies de maturation du Disciple inspirées des traditions spirituelles](../VOIES_DE_MATURATION_DU_DISCIPLE_INSPIREES_DES_TRADITIONS_SPIRITUELLES.md) complète le §2.2 : le Disciple peut entreprendre, individuellement ou avec sa Cohorte, des activités de retrait, intériorisation, expression, consécration, conversion, épreuve et service, proposées par le Maître ou initiées selon ses Capacités et les conditions applicables. Ces activités sont complémentaires de l'acquisition et des travaux IA, toutes orientées par la Mission. Leur réalisation n'atteste pas à elle seule une maturation, un passage de niveau ou une amélioration de modèle. Réutiliser les Pratiques, relations, Cadres pratiques et opérations existants ; la formalisation et les tests restent à qualifier lors de l'implémentation.
