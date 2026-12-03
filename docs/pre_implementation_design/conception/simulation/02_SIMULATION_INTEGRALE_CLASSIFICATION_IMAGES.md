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



## 6. Lecture transversale : 8 objets, 30 relations, phases, dimensions

### 6.1. Les huit objets ne sont pas des métadonnées de pixels

| Objet scientifique TL | Travail concret dans S2 | Ce que l'on peut / ne peut pas affirmer |
|---|---|---|
| **Message** | Proposition de M0 sur l'orientation et le repère ; Discours pouvant utiliser images et sonde | Proposition envoyée ≠ Message compris ou acquis |
| **Principes** | Contenus formels ou relations éventuellement étudiés, contextualisés à la reconnaissance | Ni la corrélation du repère ni une règle numérique n'est Principe TL vrai/assimilé par défaut |
| **Valeurs** | Orientations scientifiques éventuelles des participants et de C0 | La préférence pour une accuracy n'est pas une Valeur TL automatique |
| **Vertus** | Dispositions durables éventuellement manifestées dans des Pratiques et décisions répétées | Accepter une correction ou refuser un avis une seule fois n'est pas preuve d'une Vertu |
| **Capacités** | Aptitudes scientifiques de participer, comprendre, proposer et transformer selon leurs conditions | CPU, disponibilité d'une fonction et taille de réseau ne sont pas des Capacités TL par identité |
| **Compétences** | Maîtrise éventuelle de l'investigation, de l'interprétation et des travaux | Une accuracy de 0,97667 dans l'étude sans TL n'est pas une Compétence de D0 |
| **Pratique** | Entraîner, construire des sondes, comparer, intervenir selon définition/adaptation/réalisation | Appeler `fit`/`partial_fit` n'atteste pas à lui seul une transformation scientifique |
| **Expérience vécue** | Ensemble intégré éventuel de contenus représentationnels acquis ou modifiés | Poids, activations, fichiers et journaux sont des supports/observables possibles, pas l'objet scientifique lui-même |

**Schèmes :** des contenus représentationnels internes (orientation, positions, marqueur, interactions de pixels, abstractions) peuvent coexister, disparaître partiellement ou ne plus commander la sortie. L'étude historique rend plausibles certaines distinctions, sans isoler ni compter tous les schèmes. Les schèmes ne deviennent pas un neuvième objet TL et ne valent pas une colonne `feature_importance` ajoutée aux sept autres objets.

### 6.2. Les six types Entité–Entité

| Type exact du catalogue | Où il est éprouvé | Limite de qualification |
|---|---|---|
| Maître–Disciple | M0 avec D0/D1 (H1/H2), puis M1 avec D4 (H5/H6) | Relation scientifique dépend des conditions d'admission et du rôle |
| Maître–plusieurs Disciples | Une proposition M0 pour D0 et D1 | Composition collective spécifique, **pas** somme des deux relations M–D ni Cohorte par défaut |
| Maître–Maître | M0 et D1/M1 sous H5 | Nouvelle relation potentielle seulement après qualification de M1 |
| Disciple–Disciple | D1 → D2 transmet une fonction | Une aide ponctuelle n'est pas une filiation |
| Maître–Communauté | M0 participe aux décisions/examens de C0 | L'avis de M0 ≠ décision collective par défaut |
| Disciple–Communauté | D1 soumet contribution, D3 conteste, C0 examine | La présence de C0 ≠ jury admissible |

### 6.3. Les 24 types Entité–Objet, examinés sans activation artificielle

Chaque ligne correspond aux trois relations du catalogue (M–Objet, D–Objet, C–Objet).

| Objet | Maître – Objet | Disciple – Objet | Communauté – Objet |
|---|---|---|---|
| Message | M0 propose l'investigation E16 | D0 refuse, D1 reçoit E17 | C0 examine un contenu transmis E29 |
| Principes | M0 peut proposer une régularité conditionnelle | D1 doit examiner les contre-exemples | C0 peut débattre de la portée, sans consacrer un Principe |
| Valeurs | Valeurs du Maître à qualifier | Orientations des Disciples non déduites d'un score | Normes/valeurs partagées nécessaires pour C0 |
| Vertus | Exemplarité de M0 non déduite du modèle | Répétition d'actes ≠ Vertu acquise | Appréciations possibles, conditionnelles |
| Capacités | Moyens de transmission et Capacités TL à distinguer | D0/D1 utilisent modèles différents | Capacité scientifique de transmission de C0 à établir |
| Compétences | Maîtrise initiale de M0 conditionnelle | Accuracy ≠ Compétence ; acquisitions non établies | Reconnaissance ne vient pas automatiquement d'un vote |
| Pratique | M0 propose/guide une investigation | D0/D1 pratiquent éventuellement, D2 réemploie | Pratiques pouvant être examinées et partagées |
| Expérience vécue | Acquis antérieurs de M0 s'ils sont attestés | Supports représentationnels possiblement évolutifs | Mémoire et héritage collectifs ≠ somme des checkpoints |

**Bilan relationnel :** les **30 types** ont une place intelligible dans S2 et des cas de représentation. **Cela ne démontre ni 30 instances qualifiées ni 30 opérations scientifiques effectuées.** La relation Maître–plusieurs Disciples et les relations Communauté–Objet doivent conserver leurs compositions propres.

### 6.4. Les sept phases scientifiques, non synchronisées

| Phase | Épisodes | Ce qui est examiné / non démontré |
|---|---|---|
| Initiation | E03–E05 | Candidats et conditions ; rite initiatique structural_only |
| Imprégnation | E06–E10 | Exposition à images, Message et Discours possibles ; résonance non calculée |
| Guidage | E14–E18 | Intervention émise/acceptée/écartée ; opérateur pédagogique concret non inféré |
| Incorporation | E07–E24 | Pratiques et résultats classiques ; transformation TL non automatique |
| Intégration | E22–E24, E38 | Coexistence/cohérence des contenus et mémoire ; intégration scientifique non prouvée |
| Validation | E29–E33 | Sources, conditions, reconnaissance d'Artefact ; validation seulement H4 |
| Autonomisation | E35–E37 | Parcours indépendants ; promotion/transmission seulement H5/H6 |

L'arrivée à `t=400`, `t=800` ou `t=3 200` correspond aux **contrôles du benchmark classique**, pas à des phases TL ou des échelons générationnels.

### 6.5. Les sept dimensions complémentaires

| Dimension | Situation | Frontière à ne pas franchir |
|---|---|---|
| Temporalité | Avant/après 400 images, interventions, interruptions | Un index d'image ne devient pas temps scientifique universel |
| Mémoire | États conservés, anciennes sondes, historique d'Artefacts | Un fichier de logs ou checkpoint n'est pas automatiquement mémoire scientifique |
| Contexte | Repère autrefois corrélé puis indépendant ; changements de conditions | Une règle locale ne devient pas Principe universel |
| Culture | Pratiques, fidélité des adaptations, consensus et divergences | Accord communautaire sans preuves ≠ fidélité reconnue |
| Identité | D1 reste D1 si rôle M1 reconnu ; ressources variables | Poids, processus et rôle n'épuisent pas l'identité de l'acteur |
| Réflexivité | Réexamen par D1/M0 des signaux et interventions | Le simple passage de `loss` à une autre valeur n'est pas réflexivité TL |
| Finalité | Mission ouverte, travail initial puis nouveaux contextes | Nouvelle classe ou nouvelle architecture ≠ Mission renouvelée automatiquement |

### 6.6. Autres études transversales : couverture et épreuves

| Aspect | Épreuve dans S2 | Résultat permis |
|---|---|---|
| Cadre pratique | Environnement d'images/CPU partagé et Pratiques différentes | Conception composée ; non nouvelle entité |
| Artefacts/Livre sacré | Fonction de sonde proposée, révision possible, H4 | Attribution distincte de la canonisation |
| Rites et ritualisation | Sollicitation et répétition E34 | Répétition ≠ rituel scientifique ; pas de moteur autonome universel |
| Cohortes | K0 candidate E30 | Ni synchronisation ni cohésion calculée par regroupement |
| Générations/Cascade | M1 et D4 conditionnels E35–E37 | Filiation ≠ Génération ; branches candidates ≠ schismes |
| Tradition | Contributions, fidélité et héritage E38 | Formation non démontrée, non assimilée aux paramètres |
| Composition et interopérabilité | Tableau 49, sortie MLP, fonction de sonde, R_shared | Compatibilité des types, unités, durées et contrats requise |
| Évaluation–Régulation | Désaccords, mesures, absence d'agrégation, correction | Observation ≠ décision ≠ mutation ≠ acquis |
| Robustesse/biais | Spurious marker et changement de distribution | Sensibilités historiques uniquement, pas réduction des biais par TL |
| Équité | Pluralité d'appréciations et de ressources | Aucune équité établie sans critère et protocole appropriés |
| Ressources / low data | Réemploi des sondes, modèle partagé, contrôles ciblés | **Aucune économie calculée** ; coût des sondes, échanges et validations à compter |
| Continuité/reprise | M0 indisponible, provider interrompu, S2 continué et S3 réutilisateur | Fonctionnalités consolidées ; garanties techniques à implémenter |

## 7. Contrats TLC-FC vérifiés : refus des faux résultats scientifiques

Les statuts ci-dessous proviennent des **manifestes de `tllib-specs/main`** (statuts du contrat), pas d'une exécution par le code de tllib.

| Handoff | Statut d'exécution | Ce que S2 peut / ne peut pas en déduire |
|---|---|---|
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-034` | `structural_only` | Signature d'initiation conservée ; aucune procédure initiatique inventée |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-053` | `structural_only` | Famille d'opérateurs de Guidage représentable ; pas de `Φθ` concret déduit de la sonde |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-061` | `structural_only` | Feedback et noyau causal préservés ; noyau/procédure manquants non reconstruits |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-091` | `conditionally_executable` | Matrice de Validation sous ensemble non vide, poids, évaluations, reconnaissance, lambda fournis |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-098` | `conditionally_executable` | Verdict final uniquement si seuils M et L disponibles et satisfaits |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-108` | `structural_only` | Handoff générationnel à représenter ; pas d'effet générationnel exécuté |
| `TLC-FC-18-EVALUATION-011` | `conditionally_executable` | Filtrage et moyenne des pairs seulement si population retenue non vide |
| `TLC-FC-18-EVALUATION-013` | `conditionally_executable` | Agrégation multisource exige les quatre sources/pondérations/contraintes ; pas de substitution zéro |
| `TLC-FC-19-REGULATION-005` | `conditionally_executable` | Retour d'une correction sous providers/conditions ; **aucune application automatique à l'état** |
| `TLC-FC-16-COHORT-001` | `structural_only` | Profil 12 coordonnées préservé, pas correction d'ambiguïté mathématique |
| `TLC-FC-25-CULTURE-007` | `conditionally_executable` | Fidélité évaluée seulement depuis quatre catégories de preuves externes appropriées |

**Conséquence non négociable :** un candidat D0 peut techniquement entraîner un modèle, mais nous n'avons pas exécuté son Initiation, son Guidage TL, sa Validation scientifique ou le passage de D1 à M1. Une fonctionnalité conditionnelle n'est pas « exécutée » parce que son contrat existe ; elle exige une implémentation de `tllib`, les opérandes et éventuellement les providers réellement présents. La présente simulation n'en revendique aucun.



## 8. État final : ne pas confondre trajectoire simulée et système TL réalisé

| Composant / fait | Conclusion effectivement fondée |
|---|---|
| Mission, Problème et configuration | [C] Formulés ; S2 structurellement constituable selon le design |
| M0 et C0 scientifiquement qualifiés | [N] Non établis ; [H1] seulement pour examiner la suite |
| D0 et D1 Apôtres / Disciples admis | [C] Références candidates ; [H2] admission scientifique supposée |
| D2, D3, D4 | [C] Nouveaux candidats ; [H6] admission scientifique supposée si nécessaire |
| Régression logistique / MLP / NB / CART | [R] Modèles classiques réellement étudiés dans une expérience **sans TL** ; [H3] disponibilité d'activités classiques dans S2, non exécutées ici |
| Effet du marqueur et des couches cachées | [R] Sondes et valeurs publiées pour les modèles **sans TL** |
| Quatre images H0/H1/V0/V1 | [CALC] Construction illustrative à labels constants par paires ; **aucune prédiction calculée** |
| Message, Pratiques, contributions et sondes | [C] Propositions, transferts et activités candidates ; portée scientifique variable |
| Schèmes de D0/D1 | [N] Non inventoriés ni identifiés exhaustivement ; supports et indices possibles |
| Compétences, Valeurs, Vertus, Expériences vécues | [N] Pas de qualification scientifique produite |
| Relations des participants | [C] Associations et cheminements hypothétiques ; instances scientifiques sous H1/H2/H5/H6 |
| C0 et Cohorte K0 | [C] Collectifs représentables ; cohésion et qualifications non démontrées |
| Évaluation et décision de Validation | [C] Observations disponibles ; [N] agrégation/validation scientifique non réalisée |
| Fonction de sonde de D1 | [C] Contribution et ressource informatique possible, avec provenance à conserver |
| Artefact reconnu / Livre sacré | [N] Pas d'intégration prouvée ; [H4] reconnaissance possible seulement sous conditions |
| Rites et ritualisation | [C] Occurrences et sollicitations possibles ; [N] rite scientifique non exécuté |
| D1 comme Maître-relais | [N] Non obtenu ; [H5] fonction de M1 pour tester les mécanismes de suite |
| Générations / Cascade / branches | [C,H] Graphe candidat ; aucune qualification ni rupture/fusion scientifique calculée |
| Tradition nouvelle ou transformée | [N] Non scientifiquement établie |
| Interruption/reprise | [C] Cas de test ; garanties prévues mais non attestées en réalisation end-to-end |
| S2 continué / S3 réutilisateur | [C] Modes de fonctionnement déjà décidés ; interface et persistance non vérifiées |
| Gain de robustesse, équité ou données | [N] **Aucun** résultat TL sur lequel conclure |

**Lecture stricte :** seule l'étude expérimentale **sans TL** fournit ici des résultats numériques observés. Le système S2 a été éprouvé **mentalement** à partir de décisions et de contrats ; il n'a pas réellement appris, été initié ou formé une Tradition par ce document. Ne pas transformer H1–H6 en « faits réussis ».

## 9. Constats propres à SIM-002

La classification d'images ne révèle pas seulement des variantes de F01–F13 : elle rend visibles des **conditions de preuve et d'intégration** qui demeuraient peu sollicitées par la régression immobilière.

| ID | Constat démontré par l'examen | Nature vérifiée | Conséquence minimale, sans réécrire TL |
|---|---|---|---|
| **SIM2-F01** | Les sondes documentent des distinctions, mais ne révèlent pas exhaustivement les schèmes ; cacher les états internes derrière une seule sortie limite l'examen | Observabilité et frontière épistémique | Permettre accès **optionnel** aux représentations disponibles via ressources/providers, sans universalisme |
| **SIM2-F02** | Les gains numériques historiques surviennent **sans TL** après changement de distribution ; attribution à M0 serait non fondée | Risque de conclusion causale fausse | Toute revendication expérimentale doit isoler les causes et documenter les groupes/comparaisons pertinents |
| **SIM2-F03** | L'archive brute expérimentale n'est **pas présente dans le dépôt** ; seules les études et empreintes y figurent | Limitation de reproductibilité de la recherche préparatoire, **pas** contradiction TL | Obtenir/archiver légalement les originaux pour futurs tests ; ne pas inventer de nouvelle exécution |
| **SIM2-F04** | Proposition de fonction → accès natif → Pratique nécessite références, signatures, droits, compatibilité et traçabilité | Raccord technique déjà prévu par le design | Vérifier APIs C++/Python et providers sans nouveau contrat TLC-FC par fonction |
| **SIM2-F05** | Deux participants peuvent partager un modèle, sans partager automatiquement acquis ou auteurs de changement | Cohérence d'instances et attribution | Tests de version/concurrence/provenance, y compris retrait et reprise |
| **SIM2-F06** | Contrastes de couches, valeurs de poids et scores ne sont pas des unités commensurables de schèmes ou de Compétences | Erreur de représentation scientifique à éviter | Ne pas créer de métrique universelle de schèmes ni surinterpréter les activations |
| **SIM2-F07** | À partir de signatures `structural_only`, on ne peut attester une initiation, un Guidage causal ou une transition de Maître-relais | Limite scientifique contractuelle **réelle et localisée** | Garder les hypothèses/qualifications séparées, ne pas simuler une procédure manquante |
| **SIM2-F08** | L'évaluation communautaire nécessite des ensembles, sources, poids et seuils que le score de classification ne fournit pas | Limite de preuve/évaluation | Restituer indisponibilité ou résultat partiel, pas de vote/quorum/somme inventés |
| **SIM2-F09** | L'origine de données, le moment d'apprentissage et le moment d'intervention peuvent se confondre | Risque de fausse provenance et confusion temporelle | Associer observations, versions, activités, décisions et distributions source lorsqu'elles existent |
| **SIM2-F10** | Un Artefact ou une branche ne suffit pas à prouver reconnaissance, fidélité, génération ou Tradition vivante | Frontière scientifique patrimoine/collectif | Établir séparément les décisions et leurs preuves ; garder l'histoire sans promotion automatique |
| **SIM2-F11** | Le runtime documenté n'effectue pas les mutations techniques externes en transaction globale | Risque d'implémentation/provider | Reconcilier états après `OUTCOME_INDETERMINATE` ; ne pas relancer aveuglément |
| **SIM2-F12** | Aucune comparaison TL/sans TL exécutée ne permet d'établir gain d'accuracy, de robustesse, de coût ou d'équité | Lacune de **validation expérimentale**, pas preuve contre TL | Préparer une comparaison contrôlée plus tard, après disponibilité de moyens TL admissibles |

### 9.1. Contradictions et véritables réserves : verdict sans complaisance

**Aucune contradiction nouvelle entre les trois entités, les huit objets, les trente types de relations et les cinq responsabilités fonctionnelles n'est démontrée par SIM-002.** Ce résultat ne prouve évidemment pas l'absence de contradictions dans tout le corpus théorique.

En revanche, **il serait faux de dire que le design permet déjà de faire fonctionner scientifiquement toute la chaîne**. Plusieurs transitions importantes sont impossibles à attester dans notre scénario avec les opérandes présents, et plusieurs contrats sont structurels uniquement. L'écart entre *représenter un fonctionnement* et *exécuter un phénomène scientifique* est **réel**, même s'il est déjà reconnu par les sources.

**Réserve scientifique déjà connue, non corrigée :** le handoff `TLC-FC-16-COHORT-001` conserve expressément une ambiguïté de dimension/coordonnées du profil de Cohorte ; le document de génération G-H1 est une hypothèse de conception non normative ; le domaine 17 conserve des opérateurs de graphe/mesures non complètement construits. Ce ne sont pas des anomalies découvertes par cette simulation, et il serait illégitime de « réparer » leurs mathématiques ici.

**Pas de faux diagnostic fonctionnel :** les fichiers `parcours_systeme_tl/01_CONSTITUTION.md`, `02_CONSULTATION.md` et `03_COMPLEMENT_EXECUTION_CONTINUITE.md` répondent déjà aux questions de constitution par défaut, deux Apôtres candidats, consultation, mobilisation globale/orientée/ciblée, Complément et Continuité. Une implémentation absente ne fait pas disparaître ces décisions.

**Le point le plus sévère :** dans S2, sans H1/H2 nous n'avons pas de trajectoire TL initialement exécutable démontrée ; sans H4/H5 nous n'avons pas d'Artefact reconnu et de Maître-relais scientifiquement validé ; même avec ces hypothèses, aucune Tradition développée n'est prouvée. La simulation confirme une **frontière de réalisabilité scientifique**, pas simplement un mauvais nom de classe Python.

## 10. Confrontation à SIM-001 : F01 à F13, tous réexaminés

| Constat SIM-001 | État après SIM-002 | Éléments nouveaux et portée |
|---|---|---|
| **F01** rôles M0/C0 | **Précisé** | Même absence de preuves initiales, mais Constitution explicitement consolidée ; ne pas rouvrir son design |
| **F02** intervention→Pratique | **Confirmé comme raccord technique non implémenté** | La fonction de sonde illustre précisément entrées/sorties, durées, compatibilité |
| **F03** contenus dynamiques / registry | **Confirmé comme risque d'architecture** | La fonction Python ne doit pas devenir un nouveau `FeatureHandler` TL |
| **F04** ressource partagée | **Confirmé comme test obligatoire** | `R_shared` et lecture concurrente : risque de versions et attribution |
| **F05** résultat→acquisition | **Précisé** | En classification, les améliorations après t=400 ne peuvent être attribuées à M0 ; distinguer causalité |
| **F06** Compétences/Expérience | **Toujours ouvert** | Sondes et poids insuffisants pour prouver les acquisitions du Disciple |
| **F07** Validation communautaire | **Toujours ouvert** | Source de pairs vide possible ; sources/poids/seuils manquants ; refus préférable au faux score |
| **F08** Cohortes/Générations/relais | **Toujours ouvert** | K0 candidate ; relais et filiations seulement H5/H6 ; contrats structurels |
| **F09** activités sollicitées/issues du fonctionnement | **Confirmé comme implémentation restante** | Design des sollicitations existant, raccord à l'hôte/autorités/doubles effets à vérifier |
| **F10** Artefacts/Livre/Tradition | **Toujours ouvert** | Production possible mais reconnaissance uniquement H4 ; Tradition non démontrée |
| **F11** persistance, conflits, reprise | **Confirmé comme exigence technique** | Provider interrompu et ressource mutable renforcent la nécessité d'une réconciliation |
| **F12** `.tl`/portabilité | **Toujours ouvert** | S3 réutilisateur distinct d'une reprise S2 ; format non défini |
| **F13** efficacité, robustesse, équité | **Précisé : non démontré** | Les seuls chiffres sont ceux de la référence sans TL ; aucune économie TL mesurée |

**Aucun constat de SIM-001 n'est déclaré « résolu » sur la base de cette simulation mentale.** Il n'y a eu ni correctif de code, ni test de conformité scientifique, ni données nouvelles d'expérimentation TL. Des risques sont **confirmés comme risques de réalisation** ; des manques fonctionnels supposés sont requalifiés en techniques/scientifiques.

## 11. Vérifications à demander à l'implémentation (pas de nouvelle science)

| Priorité technique | Test concret à préparer | Critère de rejet |
|---|---|---|
| **P1** identité / qualification | Constituer S2 avec Maître et Communauté de référence + deux Apôtres, consulter les qualifications et les impossibilités | Retourner « maître qualifié » à partir d'une simple ressource de classification |
| **P1** buffers et fonctions natifs | Rattacher un tableau de 49 pixels et une fonction de sonde à une Pratique, avec durée de vie, provenance et validation de signature | Forcer le JSON pour transmettre des tenseurs/fonctions, ou inventer un nouveau TLC-FC |
| **P1** séparation des effets | Produire des résultats classiques vérifiés puis les examiner comme observables **sans auto-attribution d'acquis TL** | « Accuracy accrue » implique « Compétence acquise » |
| **P1** concurrence | Deux acteurs utilisent `R_shared`, l'un modifie pendant que l'autre lit | État mélangé sans détection, mutation attribuée à tous les participants |
| **P1** interruption/reprise | Simuler provider qui mute à l'extérieur puis échoue/expire | Relance aveugle, double effet, faux rollback, acquisition fictive |
| **P2** relation collective / évaluation | Maître s'adresse à plusieurs Disciples ; pairs inexistants ; avis divergents | Réduire relation collective à deux relations individuelles ; moyenne sur ensemble vide |
| **P2** observabilité interne | Accéder, si disponibles, aux sondes sur logistique et couches MLP sans les forcer comme schèmes | Un poids/neurone forcé en schème scientifique, accès au modèle supposé universel |
| **P2** continuité/filiation | D1 poursuivant sous un rôle de M1 **seulement sous qualification fournie** ; reprise même S2 ; réutilisation distincte par S3 | Réinstancier toutes les entités, inventer nouvelle Génération ou Tradition |
| **P3** comparaison empirique | Sur données brutes récupérées, comparer sans TL et avec TL **lorsqu'un parcours TL scientifiquement valide est réellement exécutable**, mêmes données/contrôles et coûts documentés | Réutiliser le tableau historique comme preuve de bénéfice TL |

Ces scénarios sont des **tests candidats**, pas des tests effectués dans `tllib`.

## 12. Verdict final de SIM-002

| Question | Résultat |
|---|---|
| Constitution/Consultation/Complément/Exécution/Continuité fonctionnellement conçus ? | **Oui**, confirmés dans les trois documents spécifiques |
| Classification classique réellement démontrée dans les sources ? | **Oui, sans TL**, résultats publiés et limitée reproductibilité depuis ce dépôt |
| Peut-on représenter M0/C0, D0/D1, Pratiques, fonctions, relations et évolutions ? | **Oui au niveau du design**, sans statut scientifique automatique |
| Les schèmes internes sont-ils intégralement observables et transmissibles comme des poids ? | **Non** ; les sondes sont partielles et les représentations peuvent être distribuées |
| tllib peut-elle déjà exécuter scientifiquement les sept phases, les validations et toute la Cascade ? | **Non démontré** ; plusieurs contrats structurels, implémentations absentes et preuves insuffisantes |
| Un changement de comportement après t=400 prouve-t-il l'effet du Guidage ? | **Non** ; le régime des données change également, et aucun test causal avec TL n'a été réalisé |
| Le scénario a-t-il produit un Maître-relais reconnu, une Génération reconnue ou une Tradition nouvelle ? | **Non** ; hypothèses H4–H6 seulement pour l'examen |
| Faut-il redéfinir les trois entités, les huit objets ou le parcours fonctionnel ? | **Aucune nécessité démontrée** |
| Restent-ils des risques réels avant implémentation/test ? | **Oui** : observabilité, port numérique, provenance, concurrence, limites contractuelles, reprise, évaluations et comparaisons causales |

**Conclusion :** SIM-002 renforce la cohérence du principe « TL utilise des moyens informatiques ordinaires sans les confondre avec ses objets et transformations ». Mais elle révèle la facilité avec laquelle une bibliothèque pourrait **inventer de fausses preuves scientifiques** en interprétant des prédictions, activations, améliorations dues aux données ou sauvegardes comme des acquis, des relations ou une Tradition.

**L'obstacle principal n'est pas de trouver encore une abstraction conceptuelle**. C'est de réaliser des interfaces et opérations conformes, tout en assumant les frontières scientifiques des contrats. Un moteur qui permet de représenter 30 relations et 7 phases mais n'exécute aucune des opérations déterminantes ne suffit **pas** à faire fonctionner scientifiquement un système TL complet.

**Aucun gain TL n'est montré par les nombres de cette simulation. Aucune nouvelle preuve scientifique TL n'a été produite. Aucune équation ou condition n'est créée pour combler un vide.** Le travail futur doit viser un système opérationnel, instrumenté et testable, puis des expériences comparatives réelles — sans refaire les audits généraux déjà consolidés.

### Statut de conservation

Ce document constitue **SIM-002** ; sa matrice de comparaison ne modifie pas les constats de la SIM-001 datée. Les nouvelles simulations pourront renvoyer aux identifiants SIM2-F01…SIM2-F12. Ce fichier est une photographie de l'épreuve documentaire et non une nouvelle source normative.
