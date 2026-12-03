# Maître individuel — conception pré-implémentation consolidée pour tllib

**Projet :** Tradition Learning Community — tllib  
**Date :** 30 novembre 2026  
**Statut :** conception consolidée, non normative ; aucune modification de la théorie, des contrats ni du moteur  
**Périmètre :** le Maître individuel, sa constitution, son anatomie, sa typologie, son fonctionnement, sa continuité et ses relations utiles à l'apprentissage. Les règles détaillées du Disciple, de la Communauté, des cohortes, générations et Traditions restent dans leurs domaines.  
**Résultat :** des décisions de conception et des scénarios de tests **à réaliser** ; ce document n'atteste aucune exécution scientifique TL.

## 0. Sources et autorité

1. **Manuscrit principal :** *Tradition Learning - main.pdf*, chapitre 3, particulièrement §§3.1–3.10 (définition, conditions, septuplet, axiomes, invariants, dynamiques, limites, typologie, cycle de vie et place du Maître).
2. **Source scientifique du dépôt :** [maths/00-master/master.md](../../../../maths/00-master/master.md), sections 1 à 11. Les équations et conditions de ce fichier conservent leur autorité. Le présent document n'en modifie aucune.
3. **Contrats :** [registry/domain-progress/master/domain-status.yaml](../../../../registry/domain-progress/master/domain-status.yaml), [readiness.yaml](../../../../registry/domain-progress/master/readiness.yaml), [unresolved-audit.yaml](../../../../registry/domain-progress/master/unresolved-audit.yaml), handoffs [TLC-FC-00-MASTER-016](../../../../handoff/features/TLC-FC-00-MASTER-016/README.md) (état composite, structurel seulement), [TLC-FC-00-MASTER-004](../../../../handoff/features/TLC-FC-00-MASTER-004/README.md) (contraintes réservées, exécution conditionnelle par provider opaque), et les autres contrats applicables.
4. **Études déjà réalisées :** [Disciple individuel](DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [constitution et frontières](../CONSTITUTION_ET_FRONTIERES.md), [parcours IA D0](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [six travaux immobiliers](../EXERCICES_PARCELLES_SIX_FAMILLES_11_ELEMENTS.md), [expérience de pensée des exercices physiques](../EXPERIENCE_DE_PENSEE_MAITRE_DISCIPLES_EXERCICES_PHYSIQUES.md), [Mission et portée](../MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md), et [huit objets fondamentaux](../objects/README.md).
5. **Produit à réutiliser :** `tllib`, moteur scientifique C++20 unique, interfaces C++/Python, `Result/Error`, registry TLC-FC, `ExecutionContext`, providers explicites, contrats partagés et tests de conformité, selon ses documents `docs/v1/` et son code réel.

**Règle :** les décisions ci-dessous organisent le produit ; elles ne constituent pas des théorèmes ou de nouvelles règles TL. Les limites scientifiques restent visibles au lieu d'être comblées par des valeurs ou des algorithmes arbitraires.

## 1. Constitution et identification du Maître

### 1.1. Définition opérationnelle retenue

**Décision M1 — Le Maître est une unité scientifique de maîtrise et de transmission, capable d'induire ou guider une transformation d'un Disciple par des interactions fondées sur l'exemplarité.**

Cette formulation opérationnelle abrège la définition théorique, sans la remplacer. Le Maître n'est pas une simple unité qui connaît une réponse ou qui supervise un entraînement. Sa maîtrise comprend les plans **ontologique** (cohérence connaissances–valeurs–actions), **pragmatique** (maîtrise et contexte) et **relationnel** (intervention auprès d'un Disciple).

Le Disciple demeure une **unité scientifique d'apprentissage**. Ces rôles sont fonctionnellement distincts, sans être exclusifs de toute autre activité : le Maître apprend et évolue ; le Disciple peut contribuer, découvrir et, sous conditions, devenir Maître.

### 1.2. Ni source de données, ni l'un des onze éléments d'un entraînement classique

**Décision M2 — L'identité de M0 est distincte des sources d'apprentissage et des onze éléments de description d'un travail IA classique.**

Dans l'étude immobilière, `parcelles.csv` est une **source d'apprentissage** hypothétique, non le Maître. Le modèle `HistGradientBoostingRegressor`, le gradient boosting, les prétraitements, le critère d'apprentissage et les évaluations restent des composants du travail informatique. Aucune équivalence « Maître = dataset », « Maître = modèle préentraîné », « Maître = algorithme » ou « Maître = cellule de notebook » n'est imposée.

Un notebook, quelques cellules, un processus, un modèle, des règles, des composants ou des services **peuvent soutenir l'activité de M0** ; c'est la constitution scientifique, les capacités et les relations applicables qui déterminent le rôle. Une même ressource peut soutenir plusieurs participants sans déterminer leur identité ni leur statut.

Une unité fonctionnelle de guidage identifiable dans l'architecture peut servir de **support logiciel** de M0, mais elle ne devient pas automatiquement un Maître TL parce qu'elle émet des consignes ou calcule un score.

**Correspondance computationnelle de travail : spécifier et guider sans réimplémenter l'apprentissage.** Dans un notebook classique, le développeur peut sélectionner des observations, définir le problème, choisir un SVM, ses paramètres, les modalités d'entraînement et de vérification, puis modifier ces choix après observation des résultats. Une réalisation de M0 peut organiser et réutiliser ce travail de cadrage, rendre accessibles des Discours issus des données existantes, proposer ou adapter des Pratiques et intervenir auprès de plusieurs Disciples, sans réécriture humaine de chaque cellule à chaque cycle. Par exemple, M0 peut proposer à D0 une Pratique utilisant un SVM, puis à D1 une variante mobilisant une forêt aléatoire, et réviser son guidage à partir de leurs retours. Les mécanismes ML restent assurés par les bibliothèques ordinaires.

Cette correspondance décrit **un support fonctionnel possible du Maître**, non une identité scientifique « Maître = configuration », « Maître = notebook » ou « Maître = superviseur d'optimiseur ». Le Maître conserve ses composantes, fonctions de transmission et conditions scientifiques ; il peut ignorer la solution, apprendre de D0 et D1, et guider des travaux non-ML. Spécifier une Pratique ne signifie pas que celle-ci a été réalisée ni qu'une transformation scientifique a été établie.

### 1.3. Constitution initiale et qualification

**Décision M3 — Distinguer la désignation du rôle, la structure constituée et la maîtrise scientifiquement établie.**

La constitution générale du système TL conserve ses six responsabilités : Mission/Problème, inventaire des Ressources, rôles initiaux, association des Capacités, vérification scientifique et mise à disposition ; il ne s'agit pas nécessairement de six étapes strictement ordonnées.

Pour M0, la conception doit permettre de référencer :

- **son identité de suivi**, distincte des identifiants TLC-FC, des ressources informatiques et de l'identité scientifique effectivement vérifiée ;
- **sa candidature/désignation comme Maître** et ses relations scientifiques pertinentes, sans qualification inventée ;
- **les ressources associées** à sa maîtrise et à ses interventions, éventuellement incomplètes, remplacées ou partagées ;
- **les références aux sept composantes théoriques**, lorsqu'une représentation scientifique est disponible, sans imposer des valeurs fictives ;
- **les conditions de maîtrise et preuves disponibles**, les incertitudes et les responsabilités de vérification ;
- **les liens à D0 et C0** et la provenance des interventions, décisions et éventuelles reconnaissances.

L'absence d'une mesure de l'exemplarité, d'une fonction d'autorité ou d'un seuil n'autorise pas à déclarer que ces conditions ont été satisfaites. Une structure valide ne garantit ni opération exécutable, ni transmission réussie.

### 1.4. Les quatre conditions nécessaires

La source énonce quatre conditions nécessaires, **non suffisantes** :

| Condition | Sens scientifique | Frontière informatique |
| --- | --- | --- |
| **R1 — Connaissance non triviale** | Base de connaissances riche et structurée, selon complexité/entropie théoriques | Ne pas assimiler taille d'un modèle, nombre de fichiers ou exemples à la satisfaction de R1 |
| **R2 — Cohérence exemplaire** | Alignement du système de valeurs et des actions observables | Ne pas substituer une accuracy ou un « score de confiance » arbitraire |
| **R3 — Potentiel transformateur** | Existence d'un mécanisme pédagogique pouvant transformer un Disciple approprié | Un appel de fonction ou un message envoyé ne prouve pas la transformation |
| **R4 — Légitimité contextuelle** | Autorité reconnue dans une Communauté selon ses conditions | Ni propriété déclarée seule, ni rôle d'administrateur logiciel, ni nombre d'utilisateurs |

Les **cinq axiomes** théoriques (cohérence connaissance-action, seuil d'exemplarité, stabilité du système de valeurs, capacité de transmission, intégration lignagère) et les **trois invariants** (éthique, transmission, structural) demeurent des exigences distinctes à apprécier conformément aux sources. Les constantes théoriques ne sont pas des paramètres empiriques librement inventés ; les seuils contextuels doivent être fournis/calibrés selon les contrats applicables.

### 1.5. Typologie du Maître : conserver les cinq profils de la théorie

**Décision M4 — Réutiliser les cinq types purs et leurs hybrides, sans établir artificiellement des niveaux de Maître.**

| Type théorique | Caractérisation |
| --- | --- |
| **Sage** | Connaissance explicite dominante et transmission par dialogue |
| **Artisan** | Connaissance tacite, démonstration et pratique guidée |
| **Réformateur** | Innovation, exhortation et analyse critique |
| **Mentor** | Force relationnelle, écoute et accompagnement |
| **Gardien** | Préservation, rituel et mémorisation |

Les hybrides sont décrits par des **combinaisons convexes** dans la théorie. Une déclaration « Sage et Artisan » n'est pas un calcul conforme sans ses coefficients et conditions. Aucun pourcentage automatique, comportement probabiliste, équivalence à un algorithme ML ni héritage multiple de classes C++ ne découle de ces noms.

Les cinq types décrivent des **formes de maîtrise et d'intervention**, pas les cinq étapes successives du cycle de vie. Il n'est pas nécessaire de reproduire les trois axes de design (niveau, typologie, archétype) retenus pour le Disciple : ces axes restent propres à l'étude individuelle du Disciple, non une taxonomie universelle TL.

## 2. Anatomie et fonctionnement du Maître

### 2.1. Sept composantes scientifiques

La source définit le septuplet :

\[
\mathcal M=(\mathcal K,\nu,\mathcal E,\mathcal P,\mathcal A,\mathcal R,\mathcal S).
\]

| Composante du Maître | Ce que définit la théorie | Responsabilité de design |
| --- | --- | --- |
| \(\mathcal K\) — connaissances | Base explicite et connaissances tacites, modélisées par un fibré | Référencer les états/sources pertinentes ; ne pas l'assimiler à `parcelles.csv` ou à un vecteur de poids |
| \(\nu\) — système de valeurs | Complexe simplicial de valeurs et relations | Réutiliser l'objet TL Valeur selon son contrat ; ne pas remplacer le complexe par une liste de poids ML |
| \(\mathcal E\) — exemplarité | Cohérence entre valeurs et actions | Distinguer activité observée, preuve et valeur scientifique calculée |
| \(\mathcal P\) — modèle pédagogique | Famille d'opérateurs sur les états du Disciple et contextes | Décrire les interventions disponibles, leurs conditions et providers ; ne pas les identifier à SGD/Adam |
| \(\mathcal A\) — autorité | Légitimité liée à la Communauté, à l'exemplarité et à l'histoire | Préserver provenance et dépendance communautaire ; aucune auto-légitimation |
| \(\mathcal R\) — capacité relationnelle | Facultés relationnelles modulant le guidage | Ne pas l'inférer d'une simple réponse envoyée ou d'une latence réseau |
| \(\mathcal S\) — statut symbolique | Centralité, prestige et profondeur de lignée | Représenter les relations et filiations autorisées, non un rang arbitraire ou un titre informatique |

**Décision M5 — Septuplet théorique conservé tel quel.** Ce sont **sept composantes du Maître**, non sept nouveaux objets fondamentaux, ni sept champs automatiquement calculables. Les huit objets TL conservent leurs fonctions et relations scientifiques. Aucun schème n'est ajouté comme neuvième objet.

### 2.2. Transmission, guidage et transformation

Le Maître peut sélectionner une intervention, présenter un **Discours** véhiculant un **Message**, mobiliser des **Principes**, des **Valeurs**, des **Vertus**, des **Capacités**, des **Compétences**, une **Pratique** et une **Expérience vécue** selon les conditions scientifiques de ces objets.

Ne pas confondre :

1. **Intervention préparée ou émise par M0** ;
2. **Intervention présentée et reçue par D0**, si cela est observé ;
3. **Activité informatique ou Pratique effectivement réalisée** ;
4. **Acquis et effets scientifiques éventuels**, lorsque leur preuve existe ;
5. **Régulation et reconnaissance communautaires**, selon les conditions applicables.

Un message réseau, une instruction de notebook, une ligne de log ou l'exécution de `fit()` n'est pas une preuve de transformation de D0.

Le Maître ne connaît **pas nécessairement la solution finale de la Mission**. Il peut guider la recherche sans fournir une cible numérique parfaite ou une réponse à imiter ; D0 peut découvrir et proposer des éléments que M0 ignorait.

### 2.3. Le Maître apprend également

**Décision M6 — La maîtrise n'est pas un état figé.** La théorie comporte des dynamiques d'évolution de \(\mathcal K\), \(\nu\), \(\mathcal E\) et \(\mathcal A\). La connaissance de M0 peut évoluer par affinement interne, rétroaction des Disciples, apports externes et mécanismes d'exploration du modèle théorique.

La rétroaction d'un Disciple n'implique pas automatiquement une modification prouvée de \(\mathcal K\). L'historique doit distinguer une contribution **proposée**, une contribution **examinée**, une contribution **effectivement intégrée** et les effets scientifiquement établis.

L'amélioration d'un modèle informatique associé à M0 n'est pas, à elle seule, la preuve d'une croissance de maîtrise.

### 2.4. Limites et cycle de vie

La théorie fournit les limites : horizon de compétence, fossé d'interprétation Maître–Disciple, surcharge, fracture éthique, effondrement pédagogique et borne de transmission dépendant des possibilités du Maître, du Disciple et du canal. Le produit ne peut déclarer un guidage universellement efficace.

Le cycle de vie scientifique décrit **formation**, **émergence**, **pic de maîtrise**, **déclin** et **états terminaux**. Les désignations terminales **conservateur, innovateur, cérémoniel** figurent dans cette partie de la théorie ; elles ne sont **pas identiques** à la typologie de cinq Maîtres ni à la typologie de design du Disciple. Ne pas fabriquer d'automate de cycle de vie supplémentaire.

L'indisponibilité temporaire de M0, la baisse de certaines capacités ou le retrait de la relation ne doit pas entraîner automatiquement la suppression des Disciples, des acquis, des références ou de la filiation.

## 3. Articulation avec le Disciple et la Communauté

### 3.1. Trois entités, fonctions distinctes

| Entité | Fonction scientifique dominante | Peut aussi… |
| --- | --- | --- |
| **Maître M0** | Maîtrise et transmission ; guidage d'une transformation | Apprendre, évoluer, intégrer des contributions |
| **Disciple D0** | Apprentissage, acquisition et transformation de ses acquis | Découvrir, contribuer, devenir Maître sous conditions |
| **Communauté C0** | Relations collectives, mémoire, régulation et reconnaissance | Accueillir des branches, cohortes et filiations selon ses contrats |

Le Maître, le Disciple et la Communauté sont des **entités**, pas les onze éléments d'une activité informatique. Une Cohorte regroupe des Disciples ; elle n'est pas une quatrième entité.

Une ressource numérique peut soutenir l'activité de M0 et celle de D0 ; ce partage ne fusionne pas leurs identités, ne crée aucune transformation et n'accorde pas de légitimité communautaire.

### 3.2. Cas immobilier — prix de parcelles

Notre exercice préparatoire **sans TL** utilise un fichier fictif `parcelles.csv` avec 10 000 observations hypothétiques. Il décrit des travaux de régression, classification, clustering, génération, représentation et décision. Les prix et caractéristiques sont des **sources d'apprentissage**, pas le Maître.

**Exemple d'organisation conceptuelle (non exécuté) :**

| Élément | Identification |
| --- | --- |
| **M0** | Unité TL de maîtrise et de transmission, soutenue éventuellement par des composants de connaissances, de guidage et d'observation |
| **D0** | Unité TL d'apprentissage, soutenue éventuellement par un notebook ou plusieurs cellules et un modèle entraînable |
| **C0** | Communauté TL pouvant contribuer à la régulation et à la reconnaissance selon ses contrats |
| **Sources d'apprentissage** | Données immobilières, observations et autres informations de l'activité |
| **Ressource de D0** | Estimateur de régression et algorithme, par exemple `HistGradientBoostingRegressor` dans l'étude originale |
| **Activité informatique** | Prétraitements, `fit()`, prédictions, métriques d'erreur |
| **Intervention TL éventuelle** | M0 présente des connaissances pertinentes, propose des Discours/Pratiques ou adapte son guidage dans les conditions scientifiques disponibles |

Supposons que D0 surestime des parcelles à accès difficile. M0 peut proposer l'examen de l'accès routier et de situations contrastées, **sans fournir nécessairement le prix correct de chaque parcelle**. D0 poursuit son activité et peut mettre en évidence une relation non prévue par M0. M0 peut ensuite examiner cette découverte.

**Limite de preuve :** une réduction d'erreur de régression démontre au plus une évolution informatique au titre du protocole testé. Elle ne démontre ni une transformation TL de D0 ni une croissance de \(\mathcal K\) chez M0, en l'absence des conditions scientifiques applicables.

Le même partage des rôles peut être étudié dans les cinq autres travaux : classification (catégories de prix), clustering (ressemblances), génération (descriptions synthétiques), représentation (projection), décision (acheter/attendre/renoncer). La politique de décision demande un environnement et des transitions non contenus dans `parcelles.csv` : ne pas fabriquer ces ressources. **Un Maître unique peut être relié à plusieurs Disciples ou travaux ; aucun nombre fixe n'est imposé.**

### 3.3. Cas physique — M0, D0 à D5 et relais D1

Dans l'expérience de pensée, M0 propose des **Pratiques** : pompes, course, étirements, équilibre. Les consignes d'origine pour les pompes sont **D0 = 100**, **D1 = 50**, **D2 = 5**. M0 cherche à cultiver certaines Valeurs et Vertus sans pouvoir les copier comme une donnée portable.

- D0 accomplit 100 pompes : réussite d'une consigne, **pas** preuve automatique de Valeur ou Vertu.
- D1 s'arrête à 35 sur 50, examine et reprend éventuellement : M0 peut adapter son intervention ; D1 peut développer des acquis.
- D2 propose une adaptation : M0 peut examiner une proposition qu'il ignorait initialement.

Si, **ultérieurement et seulement sous les conditions scientifiques de maîtrise**, D1 peut tenir le rôle de **Maître-relais**, il peut guider D6, éventuellement en mobilisant une autre Pratique que M0. Le passage ne découle pas du score 35/50. L'histoire de D1 comme Disciple et l'exercice de son nouveau rôle doivent être reliés par provenance, sans duplication automatique ni effacement de son parcours.

### 3.4. Continuité et transmission intergénérationnelle

**Décision M7 — Préserver identité, rôles et filiation sans synchronisation artificielle.**

- Un même participant D1 peut avoir une histoire de Disciple, puis exercer un rôle Maître si les conditions sont satisfaites ; le support informatique peut évoluer sans constituer une nouvelle entité par simple changement de fichier.
- M0 peut poursuivre, se retirer ou être remplacé dans certaines relations si les mécanismes TL l'autorisent ; les Disciples et les branches existantes continuent sans effacement automatique.
- Une génération décrit une **filiation**, pas une promotion collective de modèles à une étape d'entraînement.
- La **Tradition** est un héritage vivant, intégré, évolutif et transmissible ; ni un modèle, ni un notebook, ni un checkpoint, ni une liste de règles validées par défaut.
- Une innovation proposée par D0 ou D1 reste distincte d'une contribution examinée ou reconnue et d'une transformation de la Tradition.

## 4. Représentation logicielle et frontières de conformité

### 4.1. Structure conceptuelle minimale — non API

**Décision M8 — Représenter M0 par une identité scientifique associée à des responsabilités, sans créer une classe « modèle expert » ni un second moteur.**

Rubriques de conception, à relier aux types partagés et aux contrats réels avant de décider des champs publics :

1. **Identité et rôle :** référence de M0, contexte du système, origine du rôle et condition de qualification.
2. **État scientifique :** références aux sept composantes et aux objets scientifiques déjà définis, y compris les éléments opaques et non résolus.
3. **Ressources informatiques :** références/versionnement de supports de connaissance, modèles éventuels, mécanismes d'intervention et interfaces externes.
4. **Relations :** liens scientifiques à D0, C0, lignage, appartenance, interventions et historique des décisions autorisées.
5. **Provenance :** source, feature TLC-FC, version, opérandes, provider explicite, temps/contexte, résultat ou indisponibilité, et preuve d'évaluation.
6. **Continuité :** changements de ressources, de relations et de rôles sans déduction automatique de transformation scientifique.

Ces rubriques sont des **responsabilités logicielles proposées**, pas des objets scientifiques supplémentaires ou un schéma normatif du Maître.

### 4.2. Illustration de constitution informatique

```yaml
# Illustration applicative non normative ; PAS une API tllib
master_ref: M0
requested_role: master
resources:
  - resource_ref: guidance-component-A
  - resource_ref: knowledge-support-B
relations:
  - disciple_ref: D0
  - community_ref: C0
scientific_evidence:
  qualification: unresolved
  source_feature_refs: []
# Les données immobilières et l'algorithme de D0 restent
# les sources et ressources du travail d'apprentissage,
# non les constituants automatiques de M0.
```

Ce fragment n'atteste ni la satisfaction des conditions R1–R4, ni une légitimité scientifique, ni un droit à exécuter un opérateur TL. Les identifiants sont illustratifs, l'organisation définitive restant subordonnée aux contrats produits.

### 4.3. État réel des spécifications du Maître

Le registre `registry/domain-progress/master/domain-status.yaml` indique **16 fonctionnalités, 16 contrats et 16 IR**, **7 contrats non computationnels** et **26 éléments non résolus**, avec statut **`complete_to_ir_with_reservations`**. Le registre de préparation ne qualifie pas le domaine pour la planification d'implémentation scientifique ou la génération de code.

Deux exemples de frontières :

- **TLC-FC-00-MASTER-016** : descripteur structurel composite, `execution: structural_only` ; conservation exacte des références, des éléments non résolus, des statuts et de la provenance. Son descripteur **n'est pas** une valeur scientifique complète du septuplet.
- **TLC-FC-00-MASTER-004** : contraintes réservées, `execution: conditionally_executable`, `scientific: preserved_unresolved` ; mode évalué seulement avec les dépendances et providers opaques explicitement requis. Le contrat ne permet pas de compléter les significations scientifiques manquantes.

**Décision M9 — Conformité conditionnée par les handoffs.** Réutiliser `FeatureId`, `Result/Error`, les huit contrats communs, registry, contexte d'exécution et providers déjà existants dans `tllib`. Un descripteur n'est pas un calcul scientifique ; un contrat conditionnel n'est pas toujours exécutable ; une capacité absente doit rester absente avec diagnostic conforme. Parité C++/Python requise pour les surfaces réellement exposées.

Ne pas inventer : valeur d'autorité, représentation des distributions d'exemplarité, métrique comportementale, coefficients des dynamiques, seuils, solveur d'optimisation pédagogique, transitions normatives de cycle de vie ou preuves de maîtrise.

### 4.4. Tests à préparer — aucun test exécuté dans cette étude

Les scénarios suivants sont **des critères de conception**, non des tests scientifiques déjà réalisés. Les tests de chaque TLC-FC doivent ensuite dériver de son `acceptance.json` et du snapshot verrouillé.

| ID | Cas | Résultat attendu |
| --- | --- | --- |
| M-T01 | M0 désigné, preuves de maîtrise absentes | Représentation possible ; maîtrise non déclarée scientifiquement établie |
| M-T02 | Deux unités M0 et D0 utilisent un même composant numérique | Identités et rôles scientifiques distincts |
| M-T03 | `parcelles.csv` est associé au travail de D0 | Source d'apprentissage ; aucune transformation en Maître |
| M-T04 | Le notebook regroupe plusieurs cellules de guidage | Support de M0 possible, non preuve du rôle Maître |
| M-T05 | Modèle préentraîné utilisé dans une intervention | Ressource associée, non Maître automatique |
| M-T06 | Un composant d'entraînement lance `fit()` | Aucun guidage TL automatiquement inféré |
| M-T07 | R1–R4 partiellement ou totalement inconnues | Qualification scientifique non inventée |
| M-T08 | Seuils de légitimité/exemplarité manquants | Pas de valeur de secours ni d'approbation fictive |
| M-T09 | Profil Sage, Artisan, Réformateur, Mentor ou Gardien déclaré | Référence préservée ; aucune stratégie ML imposée |
| M-T10 | Profils théoriques hybrides déclarés | Un seul M0 ; aucune convexité calculée sans opérandes/contrat |
| M-T11 | Intervention émise, non reçue par D0 | Émission conservée ; transformation non attribuée |
| M-T12 | D0 améliore une prédiction après intervention | Résultat informatique distinct d'une preuve d'effet TL |
| M-T13 | D0 découvre une relation inconnue de M0 | Proposition traçable ; connaissance de M0 non réputée modifiée |
| M-T14 | M0 apprend éventuellement de D0 | Distinguer rétroaction, intégration effective et preuve scientifique |
| M-T15 | M0 ignore une solution finale de Mission | Représentation possible sans réponse-oracle imposée |
| M-T16 | M0 guide plusieurs Disciples distincts | Plusieurs relations ; aucun Disciple fusionné ou synchronisé |
| M-T17 | Maître initial indisponible ou retiré | Historique, identité de D0, filiation et ressources préservés |
| M-T18 | D1 accompli devient candidat au rôle Maître | Aucune promotion fondée sur le niveau seul |
| M-T19 | D1 devient Maître-relais après vérification autorisée | Continuité/provenance des rôles ; nouvelle relation à D6 possible |
| M-T20 | M0 ou D1 change de ressource/algorithme | Pas de changement d'identité ni de transformation TL inférée |
| M-T21 | Demande d'exécution scientifique au descripteur M016 | Refus/erreur conformes ; aucune complétion scientifique |
| M-T22 | M016 reçoit références incorrectes ou dupliquées | Contrôle exact, erreur structurée, pas de résultat partiel |
| M-T23 | M004 en mode évalué sans provider ou dépendance | Échec/indisponibilité contractuelle, pas de résultat fictif |
| M-T24 | Variantes C++ et Python d'une fonctionnalité exposée | Même statut, erreurs, provenance et résultat observable selon contrat |
| M-T25 | Distinction typologie / cycle de vie / état terminal | Aucun niveau fictif ou transition arbitraire |
| M-T26 | Régression, classification, clustering, génération, représentation, décision | Même distinction M0/D0/ressources, sans dépendance à une seule famille IA |

## 5. Décisions retenues et réserves

### 5.1. Décisions de conception consolidées

- **M1–M3 :** Maître = unité scientifique de maîtrise et transmission, distincte de ses ressources et des onze éléments du travail classique ; constitution/désignation et qualification scientifique séparées.
- **M4–M5 :** conservation des **cinq types et hybrides** et des **sept composantes théoriques**, sans nouvelle taxonomie ni équation.
- **M6–M7 :** guidage, rétroaction, apprentissage continu de M0, Disciple autonome ou Maître-relais et filiation sans machine à générations synchronisées.
- **M8–M9 :** identité, relations, ressources, provenance et support contractuel reliés aux fondations de `tllib`, sans invention d'API ni promesse d'exécution scientifique non établie.

### 5.2. Réserves scientifiques explicitement préservées

1. Qualification effective R1–R4, cinq axiomes, trois invariants et seuils : les sources/contrats ne fournissent pas ici toutes les mesures, représentations ou méthodes exécutables nécessaires.
2. Modèle pédagogique \(\mathcal P\), conditions d'application, opérateurs, critères et rétroactions : ne pas identifier ces mécanismes à un optimiseur informatique.
3. Calcul de \(\mathcal E\), \(\mathcal A\), \(\mathcal R\), \(\mathcal S\) et des dynamiques : espaces, observations, métriques et providers à qualifier selon contrats.
4. Passage Disciple → Maître : conditions scientifiques de maîtrise, reconnaissance communautaire et continuité, sans promotion automatique du niveau **Accompli** du design Disciple.
5. Forme computationnelle de la Tradition et reconnaissance des contributions : garder cette étude dans ses frontières, sans assimiler Tradition à modèles/artefacts.
6. Les **26 éléments non résolus** et dépendances externes du registre Maître restent ouverts ; aucun comportement n'est arbitrairement « réparé » ici.

### 5.3. Livraison de cette étude et suite produit

**La conception individuelle du Maître est consolidée**, avec ces réserves. Elle est exploitable pour préparer les contrats d'entrée, le suivi structurel et la conformité, **pas** comme preuve que la maîtrise est calculée ou que tous les opérateurs sont implémentables.

La suite utile dans `tllib` est de choisir une fonctionnalité réellement admissible et ses acceptations, examiner les interfaces existantes, puis réaliser une implémentation ciblée et ses tests **sur demande**, sans nouvel audit général ni modification ordinaire de `tllib-specs`.

**Aucune opération scientifique TL, aucun entraînement TL et aucun test logiciel ne sont exécutés par ce seul document.**

### 5.4. Raccord aux voies de maturation

Dans le prolongement du §2.3 (« Le Maître apprend également »), le Maître peut lui-même mobiliser les voies étudiées dans [Voies de maturation du Disciple inspirées des traditions spirituelles](../VOIES_DE_MATURATION_DU_DISCIPLE_INSPIREES_DES_TRADITIONS_SPIRITUELLES.md), selon ses fonctions, Capacités et conditions scientifiques. Il peut notamment se consacrer à une contribution à la Mission, se retirer temporairement de certaines activités, réexaminer ses acquis ou orientations, entreprendre une activité formatrice, servir d'autres participants et exprimer au développeur ses propres besoins ou des sollicitations pour autrui (inspiration de la prière et de l'intercession). Ces activités ne sont pas réservées au Disciple et ne supposent ni abandon du rôle Maître, ni nouvelle entité, ni garantie de transformation. Elles réutilisent les mécanismes existants ; les preuves d'effets et autorisations demeurent propres aux contrats applicables.
