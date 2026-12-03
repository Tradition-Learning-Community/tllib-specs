# SIM-002 — Classification d'images : simulation intégrale du design TL

> **Date :** 3 décembre 2026. **Statut :** simulation mentale documentaire, non normative, non exécutée scientifiquement.  
> **Système examiné :** S2, indépendant du S0 immobilier de SIM-001. **Objectif :** mettre à l'épreuve le fonctionnement transversal et les raccords techniques/scientifiques, pas obtenir une performance ML.  
> **Autorités :** manuscrits TL → `tllib-specs/main` (maths, registry, handoffs) → branche de conception (décisions non normatives) → `tllib/main` (produit et tests).  
> **Limites :** aucune modification de la théorie, des contrats ou du code ; aucune affirmation que les activités TL imaginées ont été exécutées.  
> **Traçabilité :** événements E01–E36 ; hypothèses H1–H6 ; constats propres à SIM-002 et comparaison avec F01–F13 de SIM-001.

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

