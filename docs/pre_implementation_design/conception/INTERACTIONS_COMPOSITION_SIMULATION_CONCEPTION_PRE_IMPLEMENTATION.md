# Interactions transversales, composition et simulation TL — conception pré-implémentation (groupe 2)

**Statut :** conception produit préparatoire, non normative — 2 décembre 2026.  
**Produit :** `tllib`, moteur scientifique C++20 unique, API C++/Python, runtime, contrats versionnés et providers explicites.  
**Périmètre :** hiérarchie des représentations, interactions entre dimensions, composition d'opérations TL, modèles couplés, simulation et cohortes synthétiques.  
**Livraison :** responsabilités informatiques, décisions de conception et vérifications à préparer. Aucune nouvelle équation, aucun opérateur TL, aucun contrat scientifique, aucun moteur de simulation autonome ni test scientifique ne sont introduits ou exécutés.

## 1. Sources, positionnement et réemploi

**Autorité théorique :** *Tradition Learning - main.pdf* (fondements) ; *TraditionLearning.pdf*, **chapitre 4, pages imprimées 490–493** (métamodélisation hiérarchique), **chapitre 5, pages imprimées 494–499** (interactions transdimensionnelles), **chapitre 24, pages imprimées 707–708** (cohortes synthétiques) et **chapitre 26, pages imprimées 714–718** (modélisation intégrée pour la simulation). Le chapitre 26 développe ensuite d'autres propositions de mesures de transformation, déjà examinées au groupe 1.

**Sources mathématiques déjà consolidées dans `tllib-specs` :**
- [Synthèse et intégration suprême](../../../maths/integration/synthesis-and-supreme-integration.md) : niveaux de métamodélisation, cohérence, dimensions couplées, stabilité et limites de formalisation ;
- [Vers l'implémentation](../../../maths/integration/towards-implementation.md) : observabilité, paramètres, équations intégrées et cohortes synthétiques ;
- [Dynamiques — domaine 05](../../../maths/05-dynamics/dynamics.md), [Cascade — 17](../../../maths/17-cascade-transmission/cascade-transmission-system.md), [Évaluation — 18](../../../maths/18-evaluation/evaluation.md), [Régulation — 19](../../../maths/19-regulation/regulation.md), [Temporalité — 22](../../../maths/22-temporality/temporality.md), [Mémoire — 23](../../../maths/23-memory/memory.md), [Contexte — 24](../../../maths/24-context/context.md), [Culture — 25](../../../maths/25-culture/culture.md), [Identité — 26](../../../maths/26-identity/identity.md), [Réflexivité — 27](../../../maths/27-reflexivity/reflexivity.md), [Finalité — 28](../../../maths/28-finality-and-evolutionary-teleology/finality-and-evolutionary-teleology.md), [Propagation générationnelle — 29](../../../maths/29-generational-propagation/generational-propagation.md), [Robustesse — 20](../../../maths/20-robustness/robustness.md).

Ces sources d'**intégration** ne doivent pas être prises, dans leur ensemble, pour des handoffs indépendamment exécutables. La disponibilité d'un sous-calcul se vérifie **fonctionnalité par fonctionnalité** dans `registry/` et `handoff/` du snapshot scientifique sélectionné. L'existence d'une expression dans un chapitre ne suffit pas à créer son opérateur exécutable.

**Décisions de conception déjà établies, à réutiliser sans réécriture :**
- [Dimensions complémentaires — V-01 à V-07](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md) : représentation ouverte, non-uniformité des espaces, composition explicite et différence entre calcul, effet et transformation ;
- [Relations — R-01 à R-06](relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Cohortes, Générations, Cascade](structures/README.md), [Évaluation–Régulation — IV-01 à IV-10](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md) ;
- [Tradition — études A–B–C](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md) ;
- [Robustesse, équité et observabilité — groupe 1](ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md) ;
- [Constitution et frontières](CONSTITUTION_ET_FRONTIERES.md), [Mission](MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md), [parcours des sept phases](SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md) et [réutilisation des outils IML/SciML](APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md).

**Question produit :** comment exploiter plusieurs représentations, espaces, dynamiques et opérations TL dans un travail conjoint, puis observer des trajectoires simulées, sans postuler une correspondance mathématique universelle ou convertir une simulation en fonctionnement scientifique réel ?

## 2. Frontières de conception communes

| Élément | Responsabilité de tllib | Ce qu'il ne devient pas |
| --- | --- | --- |
| **Instance d'un objet, entité ou relation TL** | Même référence scientifique utilisée à travers les activités pertinentes | Copie dans un grand vecteur unique |
| **Niveau de modèle / métamodèle** | Représentation d'un niveau **lorsqu'il est caractérisé**, et référence vers ses opérations ou relations disponibles | Couche logicielle C++ / Python, niveau d'un réseau de neurones ou hiérarchie calculable par défaut |
| **Dimension complémentaire** | Espace particulier, élément, représentation et capacités opératoires propres | Colonne numérique obligatoire de chaque état |
| **Interaction de dimensions** | Opération ou relation théorique pertinente avec ses conditions et ses opérandes | Corrélation ou produit de tenseurs automatiquement interprété comme interaction TL |
| **Dynamique intégrée** | Articulation éventuelle d'opérations admissibles, avec contrats et dépendances explicites | Système d'équations global nécessairement fermé et soluble |
| **Simulation** | Expérience computationnelle sur un modèle/scénario et ses hypothèses | Évolution réelle, formation de Disciple, reconnaissance communautaire ou développement effectif d'une Tradition |
| **Cohorte synthétique** | Population virtuelle de simulation, résultats et hypothèses | Cohorte réelle ou quatrième entité fondamentale |
| **Ressource numérique / solveur** | Moyen d'exécution, choisi selon les opérations compatibles | Maître, Disciple, opération scientifique TL ou moteur normatif parallèle |

Les trois entités et huit objets fondamentaux conservent leurs identités et relations. Un même système TL peut suivre plusieurs travaux, domaines mathématiques, ressources, centres ou Traditions, sans imposer une synchronisation globale ni un modèle neuronal.

## 3. Métamodélisation hiérarchique : ce que le produit peut représenter

La source décrit des niveaux de modèles, des transformations entre niveaux, un opérateur de métamodélisation et des contraintes de cohérence. [La synthèse mathématique](../../../maths/integration/synthesis-and-supreme-integration.md) conserve explicitement plusieurs limites : catégories des « foncteurs » non construites, inclusions entre niveaux non justifiées, objets de types apparents différents dans la comparaison métamodèle/état et limite inductive non opérationnalisée.

**IC-01 — Niveaux de représentation non imposés.** Conserver, pour un niveau ou une représentation effectivement disponible, le sujet scientifique, l'espace concerné, la portée, les références et les possibilités d'opérations. Ne pas fabriquer une tour de modèles obligatoire, un `level=0..N`, une classe `Metamodel` universelle ou un modèle concret du niveau idéal.

**IC-02 — Relations entre niveaux conditionnées.** Une transformation, un changement d'abstraction ou un contrôle de cohérence n'est exploitable que si les applications, types, opérations et conditions nécessaires sont connus et compatibles. Une relation informatique « construit à partir de » ne prouve pas l'existence d'un foncteur au sens mathématique.

**IC-03 — Auto-référence et cohérence sans auto-validation.** Les résultats d'inspection de ressources, l'historique d'un état, des dérivées fournies ou une représentation enrichie peuvent être conservés et utilisés. Ils ne suffisent ni à définir l'opérateur `Méta` complet ni à garantir la non-contradiction scientifique d'un système TL.

À ne pas confondre : le niveau scientifique `M0`, `M1`, etc. du manuscrit avec `core/shared/runtime/providers` de l'architecture produit, avec les états de maturité du Disciple, ou avec les couches d'un modèle IA.

## 4. Composition transdimensionnelle : compatibilité avant calcul

### 4.1. Préserver les espaces et leurs bases

La synthèse décrit un produit fibré et une dynamique générale couplant notamment Temporalité, Mémoire, Contexte, Identité, Finalité et métamodélisation. Elle mentionne des conditions de compatibilité, des dérivées croisées et des émergences. La source **ne construit pas** les fibrations, leurs applications vers la base, toutes les géométries et les termes de la dynamique.

**IC-04 — Unité scientifique des références, diversité des représentations.** Une même instance du système peut intervenir dans plusieurs dimensions ; celles-ci ne deviennent pas automatiquement des composantes d'un vecteur ordonné ni des tenseurs commensurables. Les références doivent pointer vers les mêmes instances et situer les observations dans le contexte/temps pertinent.

**IC-05 — Compatibilité explicite des opérations.** Pour composer deux calculs, les éléments réellement requis doivent être compatibles : signature et espace scientifique, types et unités si pertinents, dépendances temporelles, métriques, domaines, géométries, opérandes, représentations et fournisseurs. Un symbole `X` ou `F` identique dans deux chapitres ne démontre pas une identité de type.

**IC-06 — Adaptations vérifiables, pas de conversions cachées.** Une représentation symbolique, un tableau numérique, une fonction, un graphe et un état opaque peuvent coexister. Les transformations nécessaires entre eux sont des opérations techniques explicites, distinctes de la transformation scientifique d'un objet TL ; une adaptation inconnue ne sera ni inférée ni silencieusement approximée.

### 4.2. Interactions et émergences

**IC-07 — Interaction examinable sans requalification automatique.** Un calcul de couplage ou une comparaison entre dimensions fournit, au mieux, un résultat dans son espace et selon son contrat. Il ne qualifie pas automatiquement la cohérence globale, une propriété émergente, la formation d'une Tradition ou la stabilité du système.

Les résultats sur l'émergence, l'existence globale, la convergence et la stabilité de la [synthèse](../../../maths/integration/synthesis-and-supreme-integration.md) sont **énoncés dans la source avec les limites reconnues en section 9**. Les espaces d'émergence, applications, hypothèses analytiques et mesures ne sont pas tous construits. Le produit peut préserver l'énoncé et les résultats ou certificats fournis ; il ne peut annoncer une démonstration/validation automatique de ces résultats.

**IC-08 — Résultats systémiques sans synthèse inventée.** Lorsque certains indicateurs d'interaction, d'harmonie ou de robustesse sont accessibles, conserver séparément leurs calculs, conditions et provenances. Ne pas créer un `global_harmony_score`, imposer un bornage `[0,1]` ni certifier une attractivité/stabilité sur la seule base d'un nombre technique.

## 5. Composition opérationnelle : orchestration sans nouveau moteur TL

Les contrats existants peuvent être combinés **si** la sortie d'un calcul est scientifiquement et techniquement admissible comme opérande d'un autre. Cette possibilité relève du fonctionnement produit et n'implique pas une nouvelle opération normative.

| Responsabilité | Traitement de design envisagé |
| --- | --- |
| **Identifier la demande** | Système TL, instances, activité, période, contexte, opérations TLC-FC réellement demandées |
| **Résoudre les dépendances** | Handoffs/versions, opérandes requis, providers disponibles et conditions propres à chaque contrat |
| **Préserver les frontières** | Vérification de compatibilité ; absence de coercition entre espaces simplement parce que les valeurs sont des nombres |
| **Exécuter uniquement le possible** | Opérations `executable` ou `conditionally_executable` satisfaites ; représentation seulement pour `structural_only` |
| **Conserver les résultats** | Résultats et erreurs structurés, provenance et effets externes éventuellement indéterminés |
| **Raccorder à la suite** | Autre calcul compatible, évaluation, intervention autorisée ou expérience de simulation |

Ces responsabilités **ne prescrivent pas** six phases scientifiques, une nouvelle API `ComposeTL`, un DAG systématique, un runtime de workflow général ni un ordre global des domaines. Un résultat peut alimenter plusieurs opérations indépendantes ou être consulté ultérieurement ; il n'est pas nécessaire de construire un plan d'exécution total à chaque activité.

**IC-09 — Composition explicite des fonctionnalités autorisées.** Composer des opérations disponibles sans fusionner leurs contrats, préconditions, erreurs, statuts et preuves ; ne pas rendre exécutable un domaine structurel du fait de sa présence dans un pipeline.

**IC-10 — Cohérence et pluralité d'activités.** Réutiliser R-01 à R-06 et IV-01 à IV-10 : références uniques aux instances, modifications locales cohérentes, activités concurrentes permises, résultats partiels conservés, effets chez les providers suivis sans relance aveugle. Une série de calculs réussie n'applique ni correction ni transformation du Disciple par défaut.

## 6. Simulation TL : frontière entre modèle, expérience virtuelle et système vivant

### 6.1. Trois usages à séparer

| Usage | Objet informatique manipulé | Ce qu'il permet d'affirmer |
| --- | --- | --- |
| **Évaluation d'une expression scientifique** | Contrat TLC-FC et opérandes admissibles | Résultat de cette seule opération, dans sa portée |
| **Simulation numérique de dynamiques** | Modèle de simulation spécifié, conditions initiales, paramètres, méthode et ressources de calcul | Trajectoire virtuelle **du modèle fourni**, sous ses hypothèses et son erreur numérique |
| **Activité réelle d'un système TL** | Participants, relations, Pratiques, interventions, observations et confirmations scientifiques | Seulement les faits établis par les mécanismes et évaluations réellement appliqués |

**IC-11 — Une simulation n'est pas une seconde exécution scientifique de TL.** Les dynamiques de l'environnement ou du modèle simulé, même inspirées par TL, ne deviennent pas des évolutions constatées de Maîtres, Disciples, Communautés ou Traditions. Un simulateur externe reste une ressource ; tllib ne délègue pas son autorité scientifique normative.

### 6.2. Ce qu'il faut fournir pour une simulation exploitable

L'[intégration vers l'implémentation](../../../maths/integration/towards-implementation.md) présente cinq blocs couplés : évolution individuelle, Cohorte, Communauté, Régulation, dimensions complémentaires. Cela n'établit **pas** que le système est fermé ou exécutable dès qu'il est nommé.

| Ressource / responsabilité | Ce qui doit être effectivement disponible |
| --- | --- |
| **Sous-systèmes retenus** | Expressions, membres droits, transformations ou modèles réellement définis pour le scénario |
| **Signatures de raccord** | Espaces, variables, unités, domaines, ordre et conditions de compatibilité |
| **Situation initiale** | État(s) simulé(s), hypothèses et contexte/scénario identifiables |
| **Paramètres** | Valeurs de travail, origine, portée et limites connues ; pas de valeurs TL par défaut inventées |
| **Évolutions externes** | Perturbations, signaux, actions, environnements, règles/ordres d'événements lorsque requis |
| **Moyen numérique** | Solveur, intégrateur, méthode, précision/tolérances selon le besoin, options d'aléa si pertinentes |
| **Observation des sorties** | Trajectoires, évènements virtuels, diagnostics numériques et éventuels prédicats TL effectivement applicables |

Cette table ne crée ni une nouvelle équation de simulation TL ni un contrat exigeant sept champs. Les besoins dépendent du modèle fourni. Si une équation contient des points de suspension, un terme `noise` non défini, une fonction abstraite ou une dérivée non construite, **le solveur ne peut pas fermer cette lacune scientifique à lui seul**.

**IC-12 — Modèle de simulation explicite et partiel admis.** Une simulation peut porter sur un sous-système réellement spécifié, sans exiger la construction du produit total des dimensions ou l'initialisation complète des huit objets. L'absence de données empêche les opérations qui en dépendent, sans empêcher les études partielles valides.

**IC-13 — Réutilisation de solveurs éprouvés.** Ne pas réimplémenter l'intégration d'EDO/EDS, les solveurs de systèmes, l'algèbre linéaire, les méthodes de recherche de points fixes ou les visualisations. Utiliser des solutions existantes adaptées via les moyens numériques/interops/providers du produit (par exemple bibliothèques compatibles C++/Python), **sans imposer SciML, PINN ou un solveur unique** ni créer une implémentation scientifique divergente de `tllib`.

### 6.3. Simulations de Cohortes et scénarios

La source du chapitre 24 propose des **cohortes synthétiques**, avec participants virtuels, distribution de profils et règles de simulation. Le chapitre 26 propose des trajectoires de réussite, stagnation, déviance ou crise, et des perturbations telles que départ d'un Maître, fragmentation ou pression extérieure.

**IC-14 — Statut hypothétique explicite.** Les profils simulés, Cohortes virtuelles, branches expérimentales et évènements numériques sont des éléments du **scénario**. Ils ne créent automatiquement ni des entités scientifiquement reconnues dans le système réel, ni des Cohortes/Générations effectives, ni des preuves de formation ou de rupture.

**IC-15 — Variantes parallèles avec origine commune.** Plusieurs simulations peuvent partager un état et différer par perturbations, ressources, paramètres de scénario ou méthodes numériques. Conserver leur origine et leurs hypothèses propres. Les comparer ne doit ni fusionner les trajectoires ni modifier silencieusement la situation réelle.

**IC-16 — Résultat simulé ≠ constat expérimental.** La comparaison avec des observations réelles, la validation du modèle de simulation, l'évaluation de stabilité, l'identification des causes et la décision d'intervention sont des examens supplémentaires. Un point fixe numérique ne certifie pas, à lui seul, un attracteur de la Tradition. Une trajectoire prédisant une « promotion » n'établit pas une reconnaissance communautaire.

## 7. Provenance, reproductibilité et expérience virtuelle

La provenance des expériences réutilise les travaux précédents sur les activités et les preuves. En fonction du modèle et de l'outil, conserver les **références** permettant d'expliquer : source mathématique ou modèle hypothétique, versions et paramètres, état de départ, contexte et perturbations, provider/solveur, options, source d'aléa, ressources externes, résultats, erreurs et observations ayant servi à l'examen.

**IC-17 — Reproductibilité proportionnée au scénario.** Les ressources, méthodes, paramètres numériques et états aléatoires nécessaires à la reproduction doivent être disponibles ou signalés manquants. Deux exécutions stochastiques identiques en intention ne sont pas promises strictement identiques sans conditions techniques appropriées.

**IC-18 — Simulation isolée des effets réels par défaut.** Une expérience virtuelle est calculée sans mutation scientifique des participants, relations ou Traditions effectifs. Toute action externe sur une ressource ou un système est distincte, explicitement autorisée, tracée et soumise aux mêmes règles de cohérence/réconciliation que les interventions ordinaires.

**IC-19 — Évaluation des effets à la bonne portée.** Un modèle externe peut fournir ses propres indicateurs (erreur numérique, vitesse, survie virtuelle, stabilité approximative). tllib ne transforme ces indicateurs en résultats TL que si des contrats applicables et des opérandes/conditions valides l'autorisent. Une grandeur inventée pour explorer un scénario reste une hypothèse de simulation, pas une valeur normative de TL.

## 8. Exercice de conception — parcelles, plusieurs Disciples et deux dynamiques

**Situation :** S0 poursuit une Mission ouverte d'étude des parcelles. M0 et C0 participent avec D0 et D1 à des activités différentes ; P1 exprime une monotonie conditionnelle du prix avec la superficie. Une ressource de régression, des contenus, relations, évaluations et contextes sont disponibles à des degrés différents.

| Événement / demande | Traitement attendu dans le design | Ne pas déduire |
| --- | --- | --- |
| D0 fait évoluer un modèle prédictif et enregistre une performance | Observation d'un travail, ressource et activité correctement attribuées | État scientifique complet de D0 |
| D1 utilise une Pratique adaptée au même P1 | Transformation référencée, conditions et provenance préservées | Équivalence des Pratiques ou transfert de Compétence |
| Des examens d'Identité et de Mémoire utilisent des états de D0 | Résultats distincts ; raccord seulement avec les espaces et opérandes compatibles | Un vecteur concaténé automatiquement admissible |
| Une expression de régulation fournit un terme numérique | Résultat de contrat, puis éventuelle intervention décidée séparément | Modification immédiate de D0 |
| Un scénario suppose le départ de M0 | Modification hypothétique des influences simulées, si le modèle est défini | Départ effectif ni rupture de filiation dans S0 |
| Des « Disciples virtuels » sont tirés selon une distribution | Population de simulation avec provenance des distributions | Nouvelle Cohorte scientifique réelle |
| Un intégrateur calcule deux trajectoires différentes | Deux résultats de simulation avec solver/configuration/scénario | Plusieurs Traditions reconnues |
| Un solveur trouve une stabilité locale d'un sous-système | Constat mathématique/numerique avec hypothèses explicites | Stabilité globale ou développement de la Tradition |

L'exemple teste les frontières sans limiter TL à la régression ni transformer P1 en une fonction de perte obligatoire.

## 9. Frontières scientifiques et contractuelles à conserver

| Source / fonctionnalité | Périmètre permis | Interdiction de conception |
| --- | --- | --- |
| [Intégration suprême, §9](../../../maths/integration/synthesis-and-supreme-integration.md) | Décrire métamodélisation, interactions, espace total et énoncés source | Foncteurs, produit fibré, cohérence des types et théorèmes rendus exécutables sans construction |
| [Vers l'implémentation, §10](../../../maths/integration/towards-implementation.md) | Préserver les modèles et indicateurs de simulation proposés | Système numérique « complet » alors que fonctions, bruits ou termes restent ouverts |
| `TLC-FC-22-TEMPORALITY-004` | Membre droit héréditaire conditionnel à ses termes | Intégrateur ou noyau d'histoire construit automatiquement |
| `TLC-FC-23-MEMORY-...` | Opérations de mémoire selon leurs handoffs propres | Historique informatique pris pour mécanisme mnésique scientifique |
| `TLC-FC-26-IDENTITY-...` / `27-REFLEXIVITY-...` | Expressions et examens dans leurs géométries/contextes respectifs | Couplage de deux états simplement parce que leurs tableaux ont même forme |
| `TLC-FC-28-FINALITY-AND-EVOLUTIONARY-TELEOLOGY-...` | Descripteurs de buts et calculs contractuels conditionnels | Projet de Mission remplacé par `loss` ou simulation de l'auto-finalisation par défaut |
| Domaine 17, notamment dynamique couplée | Références et contrats de Cascade, majoritairement structurels | Création d'un simulateur de Cascade autonome sur des descripteurs |
| Domaine 05, registre avec réserves | Dynamiques locales réellement admissibles selon le statut de chaque feature | Assimilation d'équations hétérogènes à un champ de vecteurs global |
| [Études Évaluation–Régulation](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md) | Résultats, décisions, interventions et effets | Calcul de correction pris pour mutation scientifique |
| [Groupe 1 — observabilité](ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md) | Observations et résultats contextualisés | Indicateur de simulation pris pour preuve d'un Disciple réel |

**Point important :** les dossiers `maths/integration/` sont des **textes scientifiques d'intégration** ; les registres/handoffs des domaines connexes ne constituent pas une certification générale de l'opérateur `F_total`, d'un foncteur de métamodélisation ou d'une simulation intégrée. Tout raccord non couvert par un contrat et ses préconditions doit rester **structurel, hypothétique ou externe**, jamais présenté comme une fonctionnalité TL scientifiquement exécutée.

Les réserves de ces textes sont conservées : catégorisation des foncteurs, absence de fibrations construites, types non compatibles dans certaines formules, preuves/hypothèses incomplètes, métrique d'harmonie susceptible de ne pas être bornée dans `[0,1]`, sous-systèmes non fermés, validations des cohortes synthétiques non indépendantes. Ce document ne les corrige pas.

## 10. Raccordement au produit `tllib`

Le [contrat produit V1](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) et l'[architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) maintiennent un **moteur scientifique unique en C++20** et une seule autorité normative `tllib-specs`, avec API C++ et Python, runtime/registry et providers explicites.

| Partie du produit | Responsabilité envisagée sans nouveau moteur |
| --- | --- |
| **Gestion des instances** | Références aux acteurs/objets/relations, activités, contextes et points de situation ; maintien de l'identité |
| **Runtime et registry** | Contrat TLC-FC, snapshot, opérandes, préconditions, statut d'exécution et erreurs structurées |
| **Providers et calcul externe** | Géométrie, fonctions, solveurs, intégrateurs, différentiation ou perturbations réellement fournis ; jamais implicites |
| **Interop numérique** | Vues de tableaux, NumPy, DLPack, BLAS/LAPACK et bibliothèques pertinentes selon le besoin |
| **Évaluation–Régulation** | Examens des résultats, décisions et interventions autorisées ; gestion des effets indépendamment de la simulation |
| **Observation / portabilité** | Origines, scénarios, simulations et traces accessibles ; aucune confusion avec mémoire TL ou état effectif de la Tradition |
| **Bindings C++/Python** | Parité des contrats, diagnostics et résultats scientifiques ; Python ne porte pas une seconde sémantique normative |

**Choix à laisser au code réel :** orchestration des opérations compatibles, interfaces de solveurs éventuellement mobilisées, persistance et durée de vie des scénarios/trajectoires, conditions de calcul numérique, limites des ressources, configuration du contexte d'exécution. Ni framework SciML, ni programme d'EDO, ni graphe d'exécution universel, ni classificateur d'émergence n'est imposé dans la fondation.

## 11. Vérifications d'acceptation à préparer — non exécutées

| Cas | Situation | Attendu |
| --- | --- | --- |
| IC-T01 | Même symbolique `X` utilisée dans deux domaines incompatibles | Pas de composition implicite |
| IC-T02 | Niveaux de modèles référencés sans foncteur construit | Représentation partielle, aucune « montée » numérique fabriquée |
| IC-T03 | Comparaison métamodèle/état entre types différents | Aucune norme soustraite sans morphisme fourni et justifié |
| IC-T04 | Dimension sans fibration ni application vers base | Pas de produit fibré scientifiquement qualifié |
| IC-T05 | Deux TLC-FC compatibles avec dépendances présentes | Résultats composables sans fusion de leurs contrats |
| IC-T06 | Une fonctionnalité `structural_only` figure dans une composition | Exécution scientifique refusée/indisponible |
| IC-T07 | Fonction générique `F_total` sans membre droit défini | Aucun simulateur universel exécuté |
| IC-T08 | Sous-système défini avec solveur compatible | Trajectoire numérique du sous-système identifiable et contextualisée |
| IC-T09 | Modèle avec `noise` ou coefficients non spécifiés | Fourniture explicite ou indisponibilité ; aucun terme fabriqué |
| IC-T10 | Scénarios numériques identiques sauf une perturbation | Origine commune et différences conservées |
| IC-T11 | Cohorte virtuelle de Disciples | Aucune formation, reconnaissance ou Génération réelle déduite |
| IC-T12 | Simulation montrant un schisme | Aucun schisme scientifique réel déclaré |
| IC-T13 | Point fixe/valeurs propres fournis par un solveur | Aucun certificat de stabilité globale sans hypothèses et contrat |
| IC-T14 | Simulation modifiant une ressource externe | Autorisation et effets propres ; aucune modification TL implicite |
| IC-T15 | Reprise d'une expérience aléatoire sans état aléatoire | Reproductibilité exacte non promise |
| IC-T16 | Même fonctionnalité sous API C++ et Python | Identité des contrôles, erreurs et calculs contractuels |
| IC-T17 | Résultats de deux simulations comparés à une observation réelle | Comparaison documentée, validation scientifique non automatique |
| IC-T18 | Plusieurs simulations et activités TL concurrentes | Références stables, pas de sérialisation globale ou duplication des instances imposée |

Les tests pour des opérations encore absentes des handoffs ne présupposent **pas** leur implémentation numérique : ils vérifient la représentation, l'indisponibilité et l'absence de conclusions fictives.

## 12. Décisions et non-décisions consolidées

| Décision | Portée |
| --- | --- |
| **IC-01** | Niveaux de modèles représentables sans tour ni classes obligatoires |
| **IC-02** | Transformations entre niveaux uniquement lorsqu'elles sont construites |
| **IC-03** | Métamodélisation distincte d'une validation scientifique automatique |
| **IC-04** | Espaces distincts, références communes, pas de grand vecteur par défaut |
| **IC-05** | Compatibilité des opérations et de leurs signatures explicitement vérifiée |
| **IC-06** | Adaptations informatiques explicites, sans conversion scientifique inférée |
| **IC-07** | Couplages et émergences qualifiés seulement dans les limites des contrats |
| **IC-08** | Aucun indicateur global d'harmonie ou certificat ajouté |
| **IC-09** | Composition des TLC-FC sans fusion de leurs statuts ni garanties |
| **IC-10** | Cohérence locale et concurrence selon les études précédentes |
| **IC-11** | Simulation numérique distincte de l'exécution scientifique TL réelle |
| **IC-12** | Sous-systèmes simulables sans supposer l'ensemble intégré clos |
| **IC-13** | Réemploi de solveurs éprouvés ; pas de dépendance numérique universelle |
| **IC-14** | Cohortes et acteurs virtuels identifiés comme hypothèses de scénario |
| **IC-15** | Scénarios autonomes et comparables sans fusion des histoires |
| **IC-16** | Résultat virtuel distinct d'une validation empirique et communautaire |
| **IC-17** | Provenance et reproductibilité limitées aux éléments réellement disponibles |
| **IC-18** | Absence de mutation du système réel par une simulation seule |
| **IC-19** | Indicateurs et conclusions exclusivement à leur portée scientifique réelle |

**Non-décisions :** pas de nouveau modèle formel universel TL, de produit fibré calculable par simple déclaration, de foncteur fabriqué, de représentation systématique à six ou sept vecteurs, de simulateur normatif global, de générateur automatique de Maîtres/Disciples scientifiquement reconnus, de propriétés émergentes automatiquement détectées, de courbe « type » interprétée comme transformation réelle, de calibration implicite ni de nouvel objet/entité TL.

**Décision de clôture du groupe 2 :** la conception pré-implémentation peut être close à son niveau : **composer ce qui est réellement compatible et exécutable, représenter ce qui reste structurel, et permettre des simulations explicites de modèles partiels ou complets lorsqu'ils sont effectivement spécifiés**, sans attribuer aux trajectoires virtuelles une validité scientifique non établie.

**Suite :** groupe 3 — fonctionnement à faibles ressources et calibration. La calibration des paramètres et la validation empirique de simulations restent traitées à cette étape ; elles ne sont pas définies arbitrairement dans le présent document.
