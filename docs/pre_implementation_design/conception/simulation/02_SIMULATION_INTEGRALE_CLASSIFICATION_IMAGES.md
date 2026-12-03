# SIM-002 — Classification d'images : simulation intégrale du design TL

> **Date :** 3 décembre 2026. **Statut :** simulation mentale documentaire, non normative, non exécutée scientifiquement.  
> **Système examiné :** S2, indépendant du S0 immobilier de SIM-001. **Objectif :** mettre à l'épreuve le fonctionnement transversal et les raccords techniques/scientifiques, pas obtenir une performance ML.  
> **Autorités :** manuscrits TL → `tllib-specs/main` (maths, registry, handoffs) → branche de conception (décisions non normatives) → `tllib/main` (produit et tests).  
> **Limites :** aucune modification de la théorie, des contrats ou du code ; aucune affirmation que les activités TL imaginées ont été exécutées.  
> **Traçabilité :** événements E01–E40 ; hypothèses H1–H6 ; constats propres à SIM-002 et comparaison avec F01–F13 de SIM-001.

## 1. Ce qui est simulé et comment

On suit **un seul système S2** de sa Constitution à sa Continuité, dans un problème visuel suffisamment simple pour expliquer précisément les données et les calculs. Trois perspectives obligatoires sont distinguées à chaque épisode : **D** = développeur/application ; **L** = tllib selon design/contrat/code ; **S** = système TL résultant. Toute transition mentionne si elle est **[R] référence documentaire vérifiée**, **[C] choix d'événement du scénario**, **[H] conditionnelle**, **[N] non établie** ou **[CALC] calcul classique explicite**. Les conclusions scientifiques ne suivent jamais automatiquement d'une mutation informatique.

Le périmètre couvre Maître, Disciple, Communauté ; huit objets ; six types de relations Entité–Entité et 24 Entité–Objet ; sept phases ; Évaluation–Régulation ; sept dimensions ; Cohortes, Générations, Cascade, cadres, rites, artefacts, Livre sacré, Tradition, ressources partagées, comparaison et reprise. **Couverture documentaire n'est pas preuve de qualification/exécution.**

### Sources vérifiées

- Manuscrits locaux `Tradition Learning - main.pdf` (148 pages) et `TraditionLearning.pdf` (748 pages), consultés pour les définitions, axiomes et structures. Les contrats de `tllib-specs/main` gardent l'autorité contractuelle.
- [Étude de classification sans TL](../../benchmarks/sans_tl/02_classification/ETUDE_DETAILLEE.md), [chronologie complète](../../benchmarks/sans_tl/02_classification/CHRONOLOGIE_COMPLETE.md), [empreintes des originaux](../../benchmarks/sans_tl/02_classification/FICHIERS_ORIGINAUX_SHA256.md), [limites de reproduction](../../benchmarks/sans_tl/README.md).
- [Constitution](../parcours_systeme_tl/01_CONSTITUTION.md), [Consultation](../parcours_systeme_tl/02_CONSULTATION.md), [Complément, Exécution, Continuité](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md), **déjà consolidés fonctionnellement**.
- [Maître](../entities/MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Disciple](../entities/DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Communauté](../entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Pratique/Expérience vécue](../objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [relations](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Évaluation–Régulation](../evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [parcours D0](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md).
- [Cohorte](../structures/COHORTE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Génération](../structures/GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Cascade](../structures/CASCADE_TRANSMISSION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Tradition](../TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), études de rites, Artefacts, Cadre pratique, dimensions, composition et faible volume de données.
- Manifestes et contrats de `tllib-specs/main/handoff/features/` consultés pour `34-034`, `34-053`, `34-061`, `34-091`, `34-098`, `34-108`, `18-011`, `18-013`, `19-005`, `16-001`, `25-007` (voir matrice en fin de document).
- Produit `tllib/main` : `README.md`, `PRODUCT-CONTRACT.md`, `ARCHITECTURE.md`, `FOUNDATION-BEFORE-DOMAINS.md`, `NATIVE-RUNTIME-PROVIDERS.md` ; bibliothèque C++20, Python et runtime présents, fonctionnalités scientifiques des domaines pas encore validées de bout en bout.
- [SIM-001 corrigée](01_SIMULATION_INTEGRALE_IMMOBILIERE.md) et premières simulations documentaires d'images « Markdown collé(1).md » (contexte, **pas** résultats TL exécutés).

**Reproductibilité :** selon le README des benchmarks, seuls les fichiers Markdown figurent dans ce dépôt ; les 91 originaux (scripts, données, checkpoints) sont dans une archive séparée `ETUDE_SIX_FAMILLES_SANS_TL.zip`. Le présent examen n'a pas cette archive. Il **ne rejoue pas** l'apprentissage historique, ne calcule pas de nouvelles accuracies et ne prétend pas accéder aux états internes bruts. Il exploite uniquement les tableaux déjà publiés.

### Terrain et témoin sans TL

Images binaires 7×7, classe 0 = trait horizontal, classe 1 = vertical, variations de position et bruit. **3 200** observations d'entraînement, **600** contrôles, **8** sondes ; graine `20261115`. Le repère en haut à gauche est corrélé à la classe **pendant les 400 premières observations**, puis perd sa fiabilité.

| t historique | Logistique : orientation / repère | Logistique : accuracy | MLP sortie : orientation / repère | MLP couche cachée 1 : repère | MLP couche cachée 2 : repère |
|---:|---:|---:|---:|---:|---:|
| 40 | 0,04532 / 0,10437 | 0,57167 | 0,51164 / 0,48435 | 1,11743 | 1,79710 |
| 120 | 0,26233 / 0,21380 | 0,67667 | 0,99852 / 0,00011 | 0,81637 | 0,04532 |
| 400 | 0,36756 / 0,40246 | 0,63833 | 0,99950 / 0,00001 | 0,91880 | 0,01140 |
| 550 | 0,50158 / 0,28304 | 0,82833 | 0,99940 / 0,00001 | 0,56318 | 0,00596 |
| 800 | 0,64653 / 0,15231 | 0,96500 | 0,99964 / 0,00000 | 0,50993 | 0,00413 |
| 3 200 | 0,94019 / 0,00075 | 0,97667 | 0,99984 / 0,00000 | 0,48095 | 0,00180 |

**Chaque chiffre ci-dessus est une mesure historique [R] sans TL, pas une sortie de S2.** Les contrastes ne sont ni des poids, ni des nombres de schèmes, ni une évaluation scientifique TL. Le MLP historique est 49→12→6→1 ; l'étude comporte aussi Bernoulli Naive Bayes et CART.

### Système, participants, moyens et hypothèses

**Mission [C] :** développer et transmettre des moyens de reconnaissance de configurations visuelles en environnement évolutif. **Problème initial [C] :** reconnaître horizontal/vertical ; l'accuracy n'est pas la Mission, et la source n'est pas la population entière. Le Maître peut ignorer la meilleure solution.

**S2 avant Constitution :** M0 candidat Maître de référence ; C0 Communauté de référence ; D0 et D1 **Apôtres candidats** (désignation produit de Disciples de référence, non quatrième entité). D0 dispose potentiellement de l'algorithme logistique `R_log`, D1 d'un MLP `R_mlp`. Les modèles sont des ressources, pas des identités scientifiques. A0 = **acteur externe** pouvant fournir données ou propositions, sans quatrième entité fondamentale. D2, D3, D4 peuvent apparaître plus tard. CPU, tableaux, fonctions et modèles appartiennent au domaine de l'application hôte et/ou des ressources mobilisables.

Hypothèses explicites de visite des mécanismes :
- **H1 :** M0 et C0 sont scientifiquement qualifiés dans des conditions valides et documentables, mais ces preuves ne sont pas dans le scénario initial.
- **H2 :** D0 et D1 sont admis selon les conditions scientifiques applicables ; l'opérateur initiatique n'est pas inventé.
- **H3 :** les activités ML classiques sont effectivement exécutées par l'application dans des instances distinctes, avec résultats et versions disponibles ; **les chiffres [R] historiques ne leur sont jamais attribués**.
- **H4 :** la reconnaissance d'une révision d'Artefact serait réalisée sous une décision scientifique valable, non déduite d'un simple dépôt de fichier.
- **H5 :** D1 satisferait les conditions de Maître-relais, pour éprouver les filiations sans simuler une promotion.
- **H6 :** D2–D4 seraient admis lorsqu'une relation scientifique de Disciple l'exige ; l'arrivée d'une personne ne prouve pas son admission.

## 2. Trajectoire continue de S2 — Constitution et représentations

### E01 — Constitution, avant tout apprentissage [C]

**D :** fournit Mission, Problème, premiers travaux de classification, ressources CPU et numériques, sources, deux Apôtres candidats ; aucune saisie exhaustive des huit objets. **L :** applique les six responsabilités déjà consolidées ; prépare M0, C0, D0, D1, références, associations et conditions sans fabriquer leurs qualités. **S :** S2 peut être structurellement constitué et consulté, mais aucun rôle scientifique n'est prouvé. **Verdict :** réussite structurelle admissible, première exécution TL non encore admissible.

### E02 — Consultation initiale [C]

**D :** demande les contenus connus, les moyens disponibles et les opérations possibles. **L :** restitution unifiée IA/TL, globale ou ciblée, sans mutation implicite ; distingue présent / absent dans le périmètre / indéterminé / inaccessible / non pertinent. **S :** acquis, Cohortes reconnues et Tradition absents comme résultats produits par S2 ; qualifications M0/C0 non établies. **Verdict :** design fonctionnel déjà consolidé ; API et persistance encore à réaliser.

### E03 — M0 doit satisfaire ses conditions propres [C]

**D :** fournit références et ressources de Guidage, sans attestation de connaissance non triviale, cohérence exemplaire, potentiel transformateur et légitimité contextuelle. **L :** ne confond ni M0 avec un classificateur ni le raccordement de fonctions avec sa maîtrise. Les conditions nécessaires du Maître ne suffisent pas sans axiomes/invariants. **S :** maîtrise non démontrée. **Verdict :** obstacle de preuves initiales, **pas** lacune de la Constitution. On pose H1 pour la suite.

### E04 — C0 doit aussi être qualifiée [C]

**D :** apporte un collectif de référence, sans fournir les preuves suffisantes de cohésion, valeurs/normes partagées, capacité de transmission et continuité intergénérationnelle. **L :** peut conserver collectif et connaissance partielle ; aucun ensemble de modèles ne devient automatiquement Communauté scientifique. **S :** C0 scientifiquement non démontrée. **Verdict :** H1 s'applique à C0 sans la certifier.

### E05 — Admission des Apôtres [H2]

**D :** désigne D0/D1 et leurs ressources. **L :** `TLC-FC-34-TRANSMISSION-LIFECYCLE-034` est `structural_only` : aucune transformation initiatique complète n'est exécutable à partir de sa seule signature. **S :** candidatures représentables ; admissions scientifiques conditionnelles H2. **Verdict :** continuer des calculs classiques ne suppose pas de falsifier l'Initiation.

### E06 — Pratique de classification [C,H3]

**D :** dispose de fonctions d'entraînement logistique incrémental et MLP. **L :** distingue définition de Pratique, adaptation à D0/D1, réalisation effective et résultat ; les registres de handlers TLC-FC ne sont pas des registries automatiques de tous les algorithmes du développeur. **S :** D0/D1 peuvent poursuivre des activités informatiques distinctes ; deux estimateurs ne constituent ni deux schèmes ni deux Compétences TL. **Verdict :** modèle d'intégration cohérent, port numérique C++/Python encore à réaliser et tester.

### E07 — Première image et premier label [C]

**D :** présente un tableau de 49 entrées et son label ; l'application peut entraîner son modèle. **L :** référence données et activité, n'invente pas la réception d'un Message TL. **S :** exposition possible ; ni schème acquis ni transformation du Disciple démontrée. **Verdict :** pixel ≠ Message ≠ Expérience vécue.

### E08 — Historique t=40 [R]

**D :** dispose du témoin : logistique orientation 0,04532, repère 0,10437, accuracy 0,57167 ; MLP sortie orientation 0,51164, repère 0,48435. **L :** les mesures ne peuvent être associées à une activité S2 qu'avec provenance de cette activité, absente ici. **S :** représentation possible d'indices utiles et trompeurs ; aucun acquis TL attribuable à D0/D1. **Verdict :** la sonde renseigne le comportement classique, pas la maturation scientifique.

### E09 — Historique t=120 : trajectoires différentes [R]

**D :** compare logistique 0,26233/0,21380 et MLP 0,99852/0,00011. **L :** les outils existants peuvent adopter plusieurs paradigmes ; aucune phase synchronisée n'est imposée. **S :** D0 et D1 ne sont pas des incarnations des méthodes et leurs qualifications n'évoluent pas automatiquement. **Verdict :** diversité informatique ≠ typologie TL, mais elle doit être supportée.

### E10 — Historique t=400 : repère trompeur [R]

**D :** observe logistique orientation 0,36756 et repère 0,40246 ; CART historique peut privilégier le repère. **L :** peut acheminer les observables vers les mécanismes d'Évaluation–Régulation, **sans diagnostic scientifique automatique** ni sélection universelle de Guidage. **S :** orientations et marqueur peuvent correspondre à des contenus représentationnels partiellement fiables ; aucune preuve de schèmes intégrés ou de Valeurs/Vertus. **Verdict :** l'exactitude d'une mesure ML ne valide pas sa signification TL.

### E11 — MLP : couches cachées et sortie divergentes [R]

**D :** à t=400, sonde de repère 0,91880 en cachée 1, 0,01140 en cachée 2 et ~0,00001 à la sortie. **L :** peut référencer sondes et états internes si un provider ou l'application les rend accessibles ; aucune extraction universelle de schèmes exigée. **S :** une sensibilité cachée peut rester présente sans commander la sortie ; les schèmes ne se réduisent ni à une activation ni à un neurone. **Verdict :** **risque propre à SIM-002** : une API limitée aux seules prédictions n'offre pas la même observabilité qu'une API permettant d'accéder aux supports disponibles.

### E12 — Entre couches : un calcul, pas une relation TL [CALC conceptuel]

Le MLP applique normalement `x(49) → h1=f1(x)(12) → h2=f2(h1)(6) → y=f3(h2)(1)`. Une couche **consomme directement les valeurs produites par la précédente**. Pas de sérialisation JSON obligatoire, pas de « Message TL » pour chaque vecteur interne.
**D :** fournit ses tenseurs et opérations ; **L :** réutilise les supports numériques compatibles, sans confondre le pipeline du modèle avec une transmission Maître–Disciple ; **S :** aucun nouveau Disciple, schème scientifique qualifié, Cohorte ou filiation n'apparaît à chaque couche. **Verdict :** le problème de circulation interne du réseau est déjà résolu par le ML ordinaire ; celui des relations scientifiques TL est différent.

### E13 — Sonde contrôlée explicite, sans scores inventés [C,CALC]

L'application prépare quatre **images nouvelles illustratives**, distinctes des huit sondes historiques : H0/H1 = même ligne centrale horizontale, marqueur (0,0) absent/présent ; V0/V1 = même colonne verticale, marqueur absent/présent. Labels 0/0/1/1. Dans chaque paire seul le pixel du coin change ; orientation et label restent fixes. **Ce calcul structurel est exact** ; les scores des modèles sur ces quatre images restent inconnus.
**D :** peut proposer un constructeur de sondes ordinaires ; **L :** doit rendre une fonction/référence et ses opérandes disponibles dans une Pratique, avec contexte, compatibilité, provenance ; **S :** une différence future de prédiction ne prouve pas une transformation TL. **Verdict :** fonction native transmise ≠ algorithme TL inventé ; son port informatique est un travail d'implémentation.



## 3. Trajectoire continue — intervention, changements de distribution et acquis

### E14 — L'observation n'est pas un diagnostic scientifique TL [C]

**D :** soumet à l'analyse les contrastes de repère et d'orientation [R] ; ceux-ci ne sont pas les résultats de l'exécution S2. **L :** distingue observation, mesure, évaluation, diagnostic, décision habilitée, intervention et contrôle de l'effet (Évaluation–Régulation, IV-01 à IV-03). **S :** aucune autorité scientifique n'a encore décidé d'une correction. **Verdict :** il serait erroné de convertir `0,40246` en « repère causal » ou « M0 doit enseigner telle règle ».

### E15 — M0 n'a pas nécessairement connaissance du générateur [H1,C]

**D :** rend visibles les sondes, mais ne transmet pas à M0 la règle cachée de génération comme une vérité déjà maîtrisée. **L :** peut transmettre les observations disponibles au Maître qualifié sous H1 ; aucune sélection automatique universelle de méthode n'est imposée. **S :** M0 peut constater une discordance apparente et décider **de proposer une investigation**, sans prétendre connaître la solution. **Verdict :** Mission ouverte et limites du Maître préservées.

### E16 — Proposition concrète : isoler orientation et repère [C,H1]

M0 propose « comparer des images à même orientation avec repère présent/absent ». Ce n'est pas une production automatique d'une fonction scientifique `Φθ`.
**D :** peut fournir les quatre paires d'images et un constructeur de sondes [E13]. **L :** identifie l'auteur, le destinataire, le contenu fonctionnel, la Pratique candidate, les relations pertinentes, les ressources, l'opérateur scientifique applicable et ses limites ; `34-053` est `structural_only`. **S :** intervention émise, réception et effet encore inconnus. **Verdict :** l'envoi d'une proposition ne vaut pas Guidage scientifiquement réalisé.

### E17 — D0 écarte la proposition ; D1 la reçoit [C,H2]

**D :** conserve les appels et leurs réponses selon les moyens effectivement disponibles. **L :** doit distinguer émission, réception, accord, mobilisation et résultat ; aucune propagation automatique de transformation sur tous les destinataires. **S :** D0 préfère poursuivre la Pratique initiale ; D1 décide de vérifier le repère. Ni refus de D0 ni accord de D1 n'est automatiquement une Vertu ou une Valeur TL. **Verdict :** plusieurs parcours simultanés, pas sept phases synchronisées.

### E18 — D1 réutilise une fonction sans nouveau contrat scientifique [C,H3]

**D :** fournit une fonction de sonde sur tableaux (paire d'images → sortie(s) du modèle → contraste calculé) et ses références, sans modifier le code scientifique C++20. **L :** selon le design, la fonction peut être associée au contexte de D1 puis mobilisée par une Pratique disponible ; résolution de référence, signature, compatibilité des données, version, durée de vie et provenance restent à implémenter. Les registries TLC-FC gelés ne deviennent pas des plugins scientifiques arbitraires. **S :** D1 possède une activité informatique possible ; réception d'un Message, compétence et transformation ne sont pas encore établies. **Verdict :** raccord **fonctionnellement conçu mais techniquement non réalisé** ; aucune obligation de mettre la fonction ou tous les tenseurs en JSON.

### E19 — À t=401, le repère devient non fiable [R,C]

**D :** la série de référence change son régime générateur après les 400 premières observations. **L :** si l'application expose cette nouvelle source, le Complément peut modifier les ressources disponibles **sans reconstituer S2**. **S :** les interprétations antérieures des participants peuvent devenir fragiles ; réapprentissage, réévaluation ou absence de changement sont tous possibles. **Verdict :** la temporalité et le contexte des observations importent ; un modèle calibré sur une tranche ne reçoit pas rétroactivement une maîtrise TL.

### E20 — À t=550 et 800, l'amélioration existe déjà sans TL [R]

**D :** dans la référence **sans TL**, la logistique passe de sensibilité repère 0,40246 (t=400) à 0,28304 (t=550), puis 0,15231 (t=800) ; l'accuracy contrôle progresse de 0,63833 à 0,82833 puis 0,96500. **L :** ne peut attribuer ces variations à l'intervention de M0. **S :** même si D1 avait accepté une proposition, ces chiffres n'établiraient pas une transformation TL causée par le Guidage. **Verdict :** **nouveau constat critique** : la modification de distribution est un facteur explicatif concurrent, et SIM-002 ne comporte aucun essai contrôlé avec TL.

### E21 — Tentative d'attribution causale refusée [C]

Un membre de la Communauté avance : « après le Guidage, la performance augmente ; donc TL a corrigé le biais ». **D :** ne possède pas de comparaison d'activités équivalentes avec/sans l'intervention dans S2. **L :** conserve l'affirmation comme proposition, non comme résultat scientifique ; `34-061` décrit le feedback causal avec noyau non construit et reste `structural_only`. **S :** aucun lien causal scientifique autorisé. **Verdict :** ni amélioration historique ni proximité temporelle ne suffit. **Ce n'est pas une contradiction de la théorie ; c'est un risque majeur de fausse validation expérimentale.**

### E22 — À t=1 200 et 3 200 : résultats possibles et représentations non exhaustives [R]

**D :** la référence à t=3 200 indique logistique orientation 0,94019, repère 0,00075, accuracy 0,97667 ; MLP sortie repère ~0, tandis que sa cachée 1 répond encore au repère (~0,48095). **L :** doit permettre l'accès sélectif aux observables réellement fournis, sans inventer une extraction canonique de tous les schèmes. **S :** un ancien indice peut rester représenté mais devenir peu mobilisé dans la décision ; contenu trompeur éventuellement résiduel, sans preuve de disparition. **Verdict :** l'examen d'acquis internes est **partiel et architecture-dépendant**, pas une lecture exhaustive de « ce que sait » D1.

### E23 — Les schèmes ne sont pas les huit objets ni des métriques [C]

**D :** peut fournir coefficients de logistique, activations MLP, gradients, distributions, paramètres et sondes lorsque disponibles. **L :** accepte des références/valeurs opaques, buffers et fonctions ; ne transforme pas « détection du repère » en neuvième objet TL. **S :** des régularités, relations, motifs ou abstractions internes constituent des schèmes possibles ; leur caractère fiable, trompeur ou distribué demande examen. L'Expérience vécue demeure un objet scientifique distinct des supports techniques. **Verdict :** ce design est cohérent, mais **aucune API universelle permettant d'inventorier la totalité des schèmes** n'est justifiée.

### E24 — Une nouvelle Pratique n'est pas automatiquement une nouvelle Mission [C]

**D :** ajoute la comparaison d'images décalées et un modèle Naive Bayes comme moyen technique disponible, avec les tests correspondants. **L :** le Complément autorise nouvelles ressources, critères et Pratiques, selon leur compatibilité ; ne recrée ni S2 ni ses Disciples, et n'impose pas une autre Mission. **S :** des orientations de travail se précisent sans présumer leur valeur scientifique. **Verdict :** le design reste générique à travers plusieurs algorithmes de classification.

## 4. Trajectoire continue — coopération, Communauté et décisions

### E25 — Arrivée de D2 [C,H6]

**D :** demande d'associer un candidat D2 à de nouvelles ressources (Bernoulli Naive Bayes) pour une investigation complémentaire. **L :** son arrivée relève du **Complément**, non de la Constitution d'un nouveau système ; identité et admission distinctes. **S :** D2 peut participer sous H6 ; sa méthode probabiliste ne définit pas sa typologie scientifique. **Verdict :** organisation ouverte, aucun rôle créé à partir d'un constructeur Python.

### E26 — Arrivée de D3 et comparaison avec CART [C,H6]

**D :** fournit une autre ressource (arbre CART) et sa méthode de réentraînement ; l'historique sans TL montre qu'à t=400 CART peut dépendre exclusivement du repère dans les sondes, puis se réorganiser. **L :** relie les moyens à D3 sans convertir chaque nœud d'arbre en schème normatif. **S :** D3 peut suivre un parcours divergent ; le fait d'utiliser un arbre ne signifie pas niveau scientifique inférieur ou supérieur. **Verdict :** les quatre familles de modèles du témoin restent des **moyens**, et non quatre entités TL nouvelles.

### E27 — D1 aide D2 sans devenir son Maître [C,H6]

**D :** rend la fonction de sondage de D1 accessible par référence, accompagnée de ses dépendances et conventions d'entrées. **L :** les études Communauté §5.4 et relations R-03 autorisent la proposition entre pairs, avec provenance commune et effets scientifiques propres à chaque relation ; le code n'a pas à injecter un nouveau handler TLC-FC à chaque proposition. **S :** D2 peut réutiliser la fonction, mais cela ne prouve ni acquisition de D1 chez D2, ni nouvelle filiation. **Verdict :** échange informatique plausible ; **mobilisation scientifique à vérifier selon le contrat de la relation et de la Pratique**.

### E28 — Deux Disciples utilisent la même ressource mutable [C]

**D :** met à disposition une ressource de modèle `R_shared` pour des activités distinctes, sans remplacer `R_log` ou `R_mlp`. D0 propose de mettre à jour le modèle tandis que D2 consulte sa version précédente. **L :** R-04/R-05 exigent cohérence locale et prévention/détection de changements incompatibles ; versions, sérialisation ou snapshots compatibles sont des choix techniques, **aucune fusion universelle de poids n'est inventée**. **S :** si D0 modifie `R_shared`, D2 ne devient ni auteur ni bénéficiaire d'un apprentissage TL automatiquement. **Verdict :** scénario de concurrence non résolu par le seul modèle conceptuel ; risque opérationnel élevé en cas d'attribution incorrecte.

### E29 — C0 ne remplace pas une décision ponctuelle par un vote général [C,H1]

**D :** reçoit propositions discordantes : D0 privilégie le flux courant, D1 recommande des sondes, D3 conteste le coût des examens. A0 apporte éventuellement des informations sur le générateur, **sans être une nouvelle entité fondamentale**. **L :** conserve propositions, sources, autorités et conflits distincts ; les instances communautaires doivent pouvoir être composées par références. **S :** désaccord, consultation ciblée et décision éventuellement autorisée ; aucune majorité n'est présumée légitime. **Verdict :** design de la Communauté exploitable en principe ; politique locale d'application et preuve d'autorité demeurent à expliciter dans les instances.

### E30 — Cohorte candidate K0 [C,H6]

**D :** regroupe D0, D1, D2, D3 pour certaines activités. **L :** conserve références, appartenances et profils sans confondre le regroupement avec le quintuplet scientifique de la Cohorte ; `TLC-FC-16-COHORT-001` conserve un profil à douze coordonnées mais est `structural_only` et comporte des réserves de source. **S :** K0 est d'abord **candidate**, pas une Cohorte pleinement qualifiée par le simple fait d'une liste ; les parcours ne sont pas synchronisés. **Verdict :** représentation ouverte, aucune cohésion scientifiquement attestée.

### E31 — Évaluation–Régulation sous données insuffisantes [C]

**D :** souhaite comparer les apprentissages et décider de la reconnaissance éventuelle d'une contribution. **L :** `TLC-FC-18-EVALUATION-011` (conditionnel) impose un ensemble admissible non vide avant moyenne ; `18-013` exige toutes les sources et contraintes ; `34-091` exige évaluateurs, poids, évaluations, reconnaissance, lambda ; `34-098` exige les deux seuils concomitants. Aucun quorum, poids ou seuil n'est fabriqué. `19-005` peut calculer un delta sous conditions mais **ne modifie pas le modèle automatiquement**. **S :** observations et désaccords conservés ; Validation TL non démontrée. **Verdict :** contrainte scientifique explicite ; une interface « accuracy→Validation » serait incorrecte.

### E32 — Une production attribuable devient-elle Artefact ? [C]

**D :** D1 produit une fonction réutilisable de sondage orientation/repère, éventuellement accompagnée d'un descriptif du protocole, d'une version et de références à ses observations. **L :** doit permettre accès au contenu informatique réel, à sa provenance, révision et dépendances, sans exiger la copie de tous les pixels/poids. **S :** contribution proposée ; une fonction disponible n'est pas automatiquement un Artefact scientifiquement reconnu, encore moins une Compétence partagée. **Verdict :** production/transport conçus, reconnaissance distincte.

### E33 — Corpus reconnu et Livre sacré : condition H4 [H4]

**D :** présente une révision de l'Artefact de D1 à l'instance habilitée. **L :** les contrats pertinents déterminent les conditions de reconnaissance ; si les éléments nécessaires manquent, aucune canonisation scientifique n'est autorisée. **S :** dans la trajectoire établie, révision seulement proposée ; **sous H4**, elle pourrait être référencée dans un corpus reconnu/Livre sacré pour des activités futures. **Verdict :** insertion technique, validation et intégration à la Tradition sont trois faits différents.

### E34 — Cadre pratique, répétitions, rites et sollicitation [C]

**D :** rend des environnements et ressources partagés accessibles ; certains participants sollicitent régulièrement la même forme d'examen, d'autres la déclenchent à l'issue d'une activité. **L :** le Cadre pratique peut accueillir plusieurs Pratiques sans être une nouvelle entité ; les rites peuvent être sollicités ou mobilisés à partir d'activités par les mêmes mécanismes autorisés. Des répétitions observées ne démontrent pas une ritualisation scientifique ; pas de planificateur universel ni d'effet double. **S :** occurrences et contexte peuvent être mémorisés ; rite scientifique complet non exécuté sans contrat/preuves suffisants. **Verdict :** fonctionnement consolidé, réalisation technique et conditions scientifiques à éprouver.

## 5. Trajectoire continue — filiations, Tradition et reprise

### E35 — D0 s'autonomise-t-il ? D1 devient-il Maître-relais ? [H5]

**D :** constate éventuellement une indépendance informatique de D0 et des contributions de D1, mais pas les preuves cumulatives d'Autonomisation ou de maîtrise scientifique. **L :** ne peut « promouvoir » D0 sur sa seule accuracy ; `34-108` est `structural_only` pour la liaison vers la propagation générationnelle. **S :** D0 peut continuer sans être Maître ; D1 devient candidat à la transmission. Sous **H5 seulement**, D1 peut exercer comme M1 (même identité d'acteur, rôle scientifique supplémentaire). **Verdict :** distinction correcte entre autonomie, maîtrise, et rôle de transmetteur ; transition complète non démontrée.

### E36 — M1 transmet à D4, filiations et générations [H5,H6]

**D :** rend disponibles une Pratique, le contenu candidat de D1 et des ressources d'images pour D4. **L :** peut conserver une filiation M0→D1/M1→D4 si les opérations scientifiques exigées sont valides, avec références à la provenance sans reconstitution d'individus. La reconnaissance d'une **Génération** a des conditions distinctes de celle d'une filiation ; l'hypothèse G-H1 de conception n'est pas une nouvelle norme. **S :** sous H5/H6, des parcours liés existent ; aucune Génération reconnue scientifiquement ne résulte du seul chiffre « génération 2 ». **Verdict :** filiation représentable, reconnaissance générationnelle non établie.

### E37 — Cascade, branches, maintien et divergence [H5,H6]

**D :** permet à D0 de poursuivre la logistique tandis que M1/D4 travaillent avec des moyens MLP, sondes et nouveaux contextes. **L :** conserve graphes de transmission, branches candidates, références et incompatibilités ; le domaine 17 contient des réserves de symboles, distances, projections et opérateurs non construits que la bibliothèque ne peut corriger arbitrairement. **S :** divergence de ressources et de parcours plausible ; ni schisme, ni fusion, ni qualité de réplication scientifiquement calculée par défaut. **Verdict :** architecture candidate cohérente, transitions de Cascade entièrement scientifiques encore limitées par les contrats.

### E38 — Mémoire, fidélité et développement éventuel de Tradition [H4,H5,H6]

**D :** constate historique de contributions et éventuel corpus accessible. **L :** conserve/retrouve les informations effectivement disponibles et leur contexte ; `TLC-FC-25-CULTURE-007` est conditionnel et demande quatre catégories de preuves externes de fidélité, pas un score inventé. **S :** les transmissions et le Livre sacré ne sont pas la Tradition elle-même. Malgré H4/H5, **le développement réel d'une Tradition reste scientifiquement non démontré**. **Verdict :** impossible d'identifier « Tradition=checkpoint MLP », « Tradition=accuracy » ou « Tradition=somme d'Artefacts ».

### E39 — Interruption d'un provider et effet indéterminé [C]

**D :** une activité sur `R_shared` est interrompue après qu'une mise à jour ait potentiellement atteint une ressource externe. **L :** runtime actuel : providers explicites, annulation, refus de concurrence selon déclaration et possibilité de `OUTCOME_INDETERMINATE` ; R-06 interdit de prétendre rollback des effets externes. L'application doit réconcilier l'état observable avant relance. **S :** aucune acquisition ou répétition de rite ne doit être déduite de la tentative interrompue. **Verdict :** risque critique de duplication d'effet et de faux historique ; solution architecturale à tester, pas théorème TL manquant.

### E40 — S2 continue ; S3 peut réutiliser une contribution [C]

**D :** consulte l'état courant et ses limites, puis associe des images ou un nouveau travail visuel à **S2** sans reconstituer M0/C0/Apôtres ; peut aussi constituer un autre système **S3** à partir de ressources ou d'une Tradition accessible sous ses conditions. **L :** distingue Complément, nouvelle Exécution, poursuite du même système, reprise après interruption, et réutilisation par un autre système ; `.tl` reste piste de portabilité, pas une sauvegarde normative prête. **S :** participants, relations et filiations réellement établis sont préservés dans S2 ; S3 n'hérite pas automatiquement des mêmes rôles, qualifications ou acquis scientifiques. **Verdict :** cinq responsabilités du parcours correctement conçues au niveau fonctionnel ; API, stockage, dépendances et critères de reprise restent à réaliser.

