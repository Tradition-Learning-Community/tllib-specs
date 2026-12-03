# SIM-003 — Clustering non supervisé : simulation intégrale de Tradition Learning

> **Étude :** SIM-003 · **système :** S3 · **date :** 3 décembre 2026.  
> **Nature :** simulation mentale/documentaire **non normative**, pas une expérimentation TL exécutée.  
> **Branche :** `docs/pre-implementation-design-additions` ; à conserver à côté de [SIM-001](01_SIMULATION_INTEGRALE_IMMOBILIERE.md) et [SIM-002](02_SIMULATION_INTEGRALE_CLASSIFICATION_IMAGES.md).  
> **Périmètre :** développeur → tllib → système TL ; une trajectoire continue E01–E40 ; trois entités, huit objets, trente types de relations, sept phases, Cohortes, Générations, Cascade, communauté et Tradition éventuelle.  
> **Interdit :** ne pas réécrire la théorie ni inventer un algorithme TL, des qualifications, des seuils, des acquisitions ou des performances scientifiques.

## 1. Pourquoi le clustering apporte une épreuve différente

Le système S3 étudie **l'organisation non supervisée d'observations**, sans classe-cible connue du modèle pendant son apprentissage. Il ne s'agit ni de la classification d'images de SIM-002 ni d'une nouvelle analyse de prix de SIM-001, même si le benchmark emploie des parcelles fictives. Le premier **Problème** est de découvrir et examiner des regroupements dans un espace numérique à trois variables ; la **Mission** demeure ouverte : développer, examiner, adapter et transmettre des moyens d'organisation de données spatiales en contexte évolutif.

Cette épreuve est utile parce que des résultats informatiques apparemment évidents (« deux groupes », « l'algorithme retrouve les régions », « moins de bruit ») peuvent **ne pas** signifier ce qu'une Communauté TL en conclurait. Elle force à séparer :
1. **cluster statistique** : groupe/centre/composante/zone de densité retourné par un algorithme ;
2. **Cohorte TL** : organisation scientifique de Disciples selon ses conditions propres ;
3. **sous-communauté, branche, Génération, Tradition** : phénomènes scientifiques distincts ;
4. **coefficient de clustering d'un graphe communautaire**, présent dans la théorie du Réseau relationnel : métrique de triangles du réseau social, **pas** la sortie d'un K-Means.

### 1.1. Sources consultées et hiérarchie

- Manuscrits fournis : `Tradition Learning - main.pdf` (148 pages), `TraditionLearning.pdf` (748 pages). Le principal pose notamment le **Réseau relationnel (§3.24.3)** et son coefficient de clustering communautaire, qu'il ne faut pas assimiler au regroupement non supervisé de parcelles.
- Benchmark **exécuté sans TL** : [Étude détaillée 03_clustering](../../benchmarks/sans_tl/03_clustering/ETUDE_DETAILLEE.md), [chronologie des 40 états algorithmiques](../../benchmarks/sans_tl/03_clustering/CHRONOLOGIE_COMPLETE.md), [empreintes des sept originaux](../../benchmarks/sans_tl/03_clustering/FICHIERS_ORIGINAUX_SHA256.md), [avertissement d'archivage](../../benchmarks/sans_tl/README.md).
- Études consolidées du parcours : [Constitution](../parcours_systeme_tl/01_CONSTITUTION.md), [Consultation](../parcours_systeme_tl/02_CONSULTATION.md), [Complément / Exécution / Continuité](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md). Ce sont des **décisions fonctionnelles déjà prises**, pas des manques à redéfinir.
- Études pertinentes : [Maître](../entities/MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Disciple](../entities/DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Communauté](../entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Pratique et Expérience vécue](../objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [relations](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Évaluation–Régulation](../evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Cohorte](../structures/COHORTE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Génération](../structures/GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Cascade](../structures/CASCADE_TRANSMISSION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Tradition](../TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [composition](../INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), études du Cadre pratique, des rites, de la Culture, des dimensions et de l'efficacité des ressources.
- Contrats et statuts d'exécution consultés : `tllib-specs/main/handoff/features/.../manifest.json` et leurs `contract.json` (notamment 34-034, 34-053, 34-061, 34-091, 34-098, 34-108, 18-011, 18-013, 19-005, 16-001 et 25-007) ; ces contrats sont **normatifs**, la branche de conception ne l'est pas.
- Produit `tllib/main` : `README.md`, `docs/v1/PRODUCT-CONTRACT.md`, `ARCHITECTURE.md`, `FOUNDATION-BEFORE-DOMAINS.md` et `NATIVE-RUNTIME-PROVIDERS.md`. Fondations C++20, Python, providers et runtime explicites présentes ; fonctionnalités scientifiques encore en cours de réalisation/validation.

**Reproductibilité limitée :** les sept originaux du clustering (script Python, NPZ, JSON d'états, CSV, manifeste, README technique et ZIP) figurent dans **un inventaire de conservation**, pas dans le dépôt GitHub consulté. Les tableaux Markdown sont accessibles. **Aucun algorithme n'est réexécuté ici**, aucune valeur nouvelle n'est présentée comme une observation TL, et nous ne prétendons pas inspecter tous les états internes de l'archive séparée.

### 1.2. Protocole de référence **sans TL** (fait vérifié)

3 200 observations synthétiques, chacune décrite par `(geometry_x, geometry_y, spurious_indicator_z)`, deux régions géométriques sous-jacentes, quelques points atypiques, **aucune étiquette de région donnée aux algorithmes lors du fit**. L'indice Z est corrélé à la région pendant les 400 premières observations, puis devient indépendant. Graine : `20261115` ; 10 checkpoints : 80, 160, 280, 400, 560, 800, 1 200, 1 800, 2 400 et 3 200.

Les quatre moyens **classiques** de l'étude sont : (1) **K-Means, k=2**, réajusté à partir de zéro sur chaque préfixe ; (2) **MiniBatch K-Means, k=2**, apprentissage incrémental par lots de 40 ; (3) **Gaussian Mixture, deux composantes**, ajusté par EM sur préfixes ; (4) **DBSCAN**, regroupements par densité, points centraux/périphériques/bruit, sans `predict` standard de l'implémentation choisie.

**Deux pièges déterminants :** K-Means et GMM cherchent **deux** groupes parce que ce nombre a été fourni ; ils n'ont pas « découvert » librement `k=2`. L'indicateur `ari_audit_not_used_in_fit` est calculé avec des étiquettes cachées pour **audit postérieur** : un ARI élevé ne prouve ni que les étiquettes ont été utilisées à l'entraînement ni que les regroupements possèdent un sens scientifique TL. **Aucune étiquette cachée ne sera exposée aux Disciples pour leur fit**.

| Observation historique, sans TL | n=80 | n=400 | n=800 | n=3 200 |
|---|---:|---:|---:|---:|
| Corrélation observée X/Z | 0,924 | 0,900 | 0,472 | 0,113 |
| Distance entre moyennes K-Means selon Z | 2,588 | 2,545 | 1,243 | 0,259 |
| Variance Z moyenne GMM | 0,240 | 0,235 | 1,110 | 1,245 |
| Groupes DBSCAN | 2 | 2 | 2 | 2 |
| Points centraux DBSCAN | 56 | 382 | 727 | 3 109 |
| Bruit DBSCAN (points) | 6 | 7 | 29 | 35 |

Toutes ces valeurs relèvent d'un **benchmark historique sans TL** ; leurs arrondis et significations proviennent de l'étude publiée. Variance, différence de moyennes, comptes et corrélation ne sont pas des nombres de schèmes, de Compétences ou de Cohortes. Le nombre de points centraux croît en partie parce que la population de points augmente.

### 1.3. Échelle de preuve utilisée dans toute la simulation

- **[R]** résultat du benchmark **sans TL** ou contrat/document effectivement consulté ; ne pas l'attribuer à S3.
- **[C]** événement d'un **scénario mental**, plausible, non réalisé par le produit.
- **[Hn]** hypothèse conditionnelle permettant de continuer à éprouver une partie de S3, **non démontrée**.
- **[CALC]** calcul mathématique ordinaire contrôlable sur des nombres explicités, sans nouveau résultat TL.
- **[N]** phénomène scientifique non établi ou capacité technique non vérifiée.

À chaque événement : **D** = développeur et application ; **L** = ce que tllib peut représenter ou exécuter selon ses sources et son code ; **S** = participants et système TL résultant. Ne pas confondre le temps des données, le temps des activités, les versions des ressources et les périodes historiques du système.

### 1.4. Constitution initiale de S3, distinct de S0 et S2

**Mission [C] :** développer et transmettre des moyens d'explorer des organisations émergentes dans des données évolutives ; la Mission peut rester ouverte, le Maître peut ignorer la bonne organisation. **Problème initial [C] :** examiner les regroupements de parcelles fictives représentées par X, Y, Z, en tenant compte de l'évolution de la pertinence de Z.

**Participants candidats :** M0 Maître de référence, C0 Communauté de référence, D0 et D1 **Apôtres candidats** (désignation produit de Disciples de référence ; pas quatrième entité, ni admission). Les ressources sont associées **sans se confondre avec les acteurs** :
- `R_km` : K-Means complet, accessible au travail de D0 ;
- `R_mb` : MiniBatch K-Means, accessible au travail de D1 ;
- ressources GMM et DBSCAN réservées à des investigations ultérieures et éventuellement à d'autres participants D2/D3 ;
- fonctions de centres, affectations, responsabilités, voisins, sonde XY fixe/Z variable, statistiques descriptives et métriques d'audit ;
- `A0` : apporteur de données ou observateur extérieur, sans quatrième entité TL.
La communauté peut compter d'autres membres non inventoriés. Une ressource peut soutenir plusieurs acteurs et un acteur peut mobiliser plusieurs moyens.

**État à t=avant E01 :** S3 n'existe pas encore ; M0/C0 non qualifiés ; D0/D1 non admis ; aucun acquis TL, Cohorte, Artefact validé, Génération, Cascade ou Tradition produit par S3. Les études sans TL ont leurs résultats propres, **étrangers aux réalisations de S3**.

**Hypothèses nécessaires pour traverser le design entier :**
- **H1** — M0/C0 seraient valablement qualifiés suivant **toutes** leurs conditions ; rien dans le jeu de données ne suffit à le prouver.
- **H2** — D0/D1 seraient scientifiquement admis ; la signature initiatique ne produit pas cette admission.
- **H3** — des activités d'apprentissage **classique** propres à S3 seraient effectuées par l'application avec leurs données, paramètres, versions et traces ; aucun résultat [R] ne leur sera réattribué.
- **H4** — les nouveaux candidats D2/D3/D4 seraient admis lorsque leurs relations scientifiques l'exigent.
- **H5** — une production de D1 recevrait une reconnaissance scientifique valable ; on peut étudier un corpus conditionnel, pas revendiquer sa canonisation.
- **H6** — D1 serait reconnu Maître-relais selon toutes les conditions pertinentes, sans déduire sa promotion d'un indicateur de regroupement.

## 2. Première période : Constitution, observations et organisations informatiques

### E01 — Le développeur demande la Constitution de S3 [C]

**D :** fournit Mission/Problème, deux Apôtres candidats, ressources et accès progressif aux 3 200 observations synthétiques. Les étiquettes cachées d'audit sont séparées des entrées du fit. **L :** assume les six responsabilités de Constitution déjà consolidées : formulation, inventaire, rôles initiaux, Capacités, examen des conditions scientifiques et mise à disposition ; aucune saisie exhaustive des huit objets ni maîtrise automatique. **S :** S3 structurellement identifiable, aucune qualification de M0/C0/D0/D1 encore démontrée. **Résultat :** structure concevable, pas exécution scientifique TL.

### E02 — Consultation avant tout apprentissage [C]

**D :** consulte l'état, les moyens, les travaux, l'historique accessible et les blocages. **L :** restitution globale/ciblée et distinguant présent, absent établi, indéterminé, inaccessible, non pertinent ; aucune opération cachée déclenchée. **S :** deux Apôtres candidats et deux algorithmes possibles ; pas de Cohorte ni de Tradition établie. **Résultat :** Consultation déjà conçue, API non encore testée sur ces instances.

### E03 — La maîtrise de M0 n'est pas un modèle oracle [C]

**D :** rend accessibles des observations et des fonctions de sonde ; il n'apporte ni preuve suffisante de connaissance non triviale, cohérence exemplaire, potentiel transformateur, légitimité contextuelle, ni satisfaction des axiomes/invariants. **L :** M0 reste référence, non modèle statistique doté de vérité cachée. **S :** Maître scientifiquement non établi, même si une fonction de Guidage existe. **H1** permettra de continuer sous qualification supposée ; ce n'est pas une correction du design de Constitution.

### E04 — La Communauté n'est ni l'ensemble des points ni celui des modèles [C]

**D :** propose C0 comme collectif de référence ; les conditions scientifiques de cohésion, normes/valeurs partagées, transmission, continuité, etc., ne sont pas prouvées. **L :** conserve collectif préexistant possible et qualifications partielles. **S :** C0 non reconnue scientifiquement dans la trajectoire établie. L'espace de données contient des **parcelles**, pas les membres d'une Communauté TL. **Résultat :** obstacle de preuves, pas confusion de vocabulaire.

### E05 — Initiation des Apôtres [H2]

**D :** présente D0/D1 et leurs ressources. **L :** `TLC-FC-34-TRANSMISSION-LIFECYCLE-034` est `structural_only` : la signature d'Initiation peut être conservée, sans construction d'une procédure ni d'un état de Disciple transformé. **S :** pas d'admission scientifique démontrée ; H2 sert seulement à l'étude de la suite. **Résultat :** on n'obtient pas un Disciple scientifiquement formé à partir d'un simple K-Means.

### E06 — Définir une Pratique de regroupement sans renommer l'algorithme « TL » [C,H3]

**D :** fournit X,Y,Z, fonctions K-Means complet et MiniBatch ainsi que les données progressives. **L :** distingue définition réutilisable de Pratique, adaptation à chaque Disciple et réalisation sous conditions, avec références aux buffers/ressources et au provider pertinent. **S :** D0 et D1 peuvent poursuivre des activités différentes sous H2/H3 ; leurs modèles ne sont pas leurs identités. **Résultat :** le design est fonctionnellement préparé, le port numérique C++20/Python non réalisé ici.

### E07 — À 80 observations, deux groupes ne signifient pas « découverte du nombre de groupes » [R]

**D :** témoin sans TL : K-Means, MiniBatch et GMM sont configurés à deux groupes/composantes ; DBSCAN trouve deux groupes. **L :** doit distinguer un paramètre initial (k=2) d'un résultat observé et conserver la provenance « benchmark sans TL ». **S :** aucun Disciple n'a démontré avoir découvert scientifiquement « deux catégories de parcelles ». **Résultat :** un rapport qui attribuerait « découverte de deux groupes » à D0 sans rappeler `k=2` serait trompeur.

### E08 — Les labels de cluster sont arbitraires [C]

**D :** deux exécutions peuvent appeler le même centre « groupe 0 » et « groupe 1 » dans des ordres différents. **L :** doit conserver identités de ressources et versions ; il ne peut pas assimiler `cluster_label=0` à une identité scientifique stable, ni aligner des clusters sans critère connu et explicite de l'application. **S :** aucune relation de filiation, Cohorte ou Tradition ne peut dépendre d'un label numérique arbitraire. **Résultat :** **risque propre au clustering : identité d'un groupe statistique ≠ identité de participant ni continuité scientifique**.

### E09 — À 160 et 280 : évolution des états sans changement du nombre de groupes [R]

**D :** la chronologie révèle deux groupes pour les quatre méthodes à ces checkpoints, mais des paramètres, effectifs et voisinages évolutifs. **L :** peut référencer les états et sondes disponibles sans stocker toutes les observations dans chaque objet TL. **S :** contenus représentationnels candidats multiples ; pas deux schèmes obligatoires parce que deux clusters. **Résultat :** compter les groupes ne mesure ni acquisition ni maturation du Disciple.

### E10 — À 400 : le faux indice Z domine encore [R]

**D :** corrélation X/Z environ 0,900 ; écart des centres K-Means selon Z environ 2,545 ; variance Z moyenne du GMM 0,235. **L :** peut enregistrer ces observables comme références historiques et proposer des analyses, mais pas les qualifier de résultat TL. **S :** plusieurs organisations possibles (géométrie XY, séparation Z, frontières, densité) coexistent dans des moyens informatiques. **Résultat :** le « bon groupe » n'est pas une Vérité ou une Compétence TL identifiée par son score.

### E11 — Calcul contrôlé d'affectation, non résultat exécuté du benchmark [CALC]

Utilisons **les centres K-Means arrondis publiés à 400** : gauche `(-2,29; -0,22; -1,25)`, droite `(2,22; 0,32; 1,30)`. Pour un point **illustratif non déclaré présent dans le dataset** `P=(-2,0,1)` et une distance euclidienne carrée classique :
- vers gauche : `(0,29)^2 + (0,22)^2 + (2,25)^2 = 5,195` ;
- vers droite : `(-4,22)^2 + (-0,32)^2 + (-0,30)^2 = 18,0008`.
Le centre **gauche** reste plus proche malgré le Z opposé. **Ce calcul est indépendant de toute acquisition TL** et ne mesure aucune réponse d'une sonde historique ni les distances exactes non arrondies du modèle.

**D :** peut calculer ces distances directement sur des tableaux. **L :** peut référencer une sortie de fonction dans une activité valide, sans sérialiser un centre en Message TL. **S :** aucun contenu acquis du Disciple n'est démontré par ce calcul.

### E12 — Le point proche de la frontière change d'affectation dans le calcul illustratif [CALC]

Pour `Q=(0,0,0)` et les mêmes centres **arrondis** :
- à 400 : distance carrée gauche `6,8550` ; droite `6,7208` → droite plus proche ;
- à 3 200, avec centres publiés gauche `(-2,27;-0,22;-0,13)` et droite `(2,30;0,29;0,13)` : gauche `5,2182` ; droite `5,3910` → gauche plus proche.

La comparaison montre comment une frontière **géométrique peut changer** même si `k=2` reste fixe. **Ce point Q n'est pas une observation historique fournie, et la permutation des noms gauche/droite n'est pas un mécanisme de filiation scientifique.** Les résultats sont sensibles aux centres arrondis ; ne pas les traiter comme des prédictions archivées du modèle original.

### E13 — MiniBatch : la proximité finale ne révèle pas une trajectoire commune [R]

**D :** compare K-Means réajusté sur préfixes et MiniBatch qui évolue par `partial_fit` sur lots de 40. À 3 200, leurs centres X/Z sont proches selon le benchmark ; plusieurs premières lignes publiées sont même égales aux décimales rapportées. **L :** doit conserver la **méthode de mise à jour et la provenance** ; deux états semblables ne prouvent ni mêmes opérations ni même trajectoire. **S :** deux Disciples ne deviennent pas un seul acteur scientifique parce que leurs ressources convergent. **Résultat :** la similitude des résultats finaux ne dispense pas de suivre l'histoire des opérations ; la reproductibilité des états intermédiaires exige les originaux.

### E14 — GMM : responsabilités probabilistes et covariances, sans classe-cible [R]

**D :** à t=400, GMM a deux composantes, écart Z 2,545 et variance Z moyenne 0,235 ; après changement de régime, à 800 l'écart devient 1,243 et la variance 1,110. Les assignations peuvent être graduelles via responsabilités, non des catégories imposées. **L :** peut mobiliser moyennes, covariances, probabilités/valeurs numériques natives si disponibles ; n'invente pas une acquisition de Principe scientifique à partir d'une matrice de covariance. **S :** plusieurs relations représentationnelles peuvent être mises en jeu, sans « un schème par composante ». **Résultat :** la signification d'un paramètre dépend de la méthode informatique, pas d'un schéma TL universel.

### E15 — DBSCAN : deux groupes constants ne signifient pas stabilité [R]

**D :** l'étude recense deux groupes aux checkpoints publiés ; exemples centraux 56 (80), 382 (400), 727 (800), 3 109 (3 200), et bruit 6, 7, 29, 35. **L :** référence statut et voisinages ainsi que nombre d'observations ; ne convertit pas le nombre de points centraux en mesure d'acquis. **S :** organisation des voisinages modifiée, quantité de groupes inchangée. **Résultat :** **nouvelle limite de comparaison entre méthodes** : « nombre de groupes = 2 » masque des états et modes d'inférence très différents.

### E16 — DBSCAN n'a pas la même forme de `predict` que K-Means [C,R]

**D :** tente d'attribuer une nouvelle observation hors entraînement. Un K-Means muni de ses centres sait proposer un groupe par distance ; dans l'implémentation du benchmark, DBSCAN n'a pas de `predict` standard. Pour examiner des sondes, l'application emploie des voisinages/états adaptés, pas un « score de classification » universel. **L :** doit préserver cette **hétérogénéité des interfaces** et autoriser des activités pertinentes pour chaque ressource, plutôt que d'exiger `predict` pour tous les modèles. **S :** absence d'un `predict` standard n'invalide ni le modèle ni un Disciple. **Résultat :** test d'interopérabilité impératif : *fit/predict*, *partial_fit*, *predict_proba*, *fit_predict*, voisinage et refit ne sont pas interchangeables.


## 3. Deuxième période : changement de distribution, Guidage et résultats

### E17 — À partir de l'observation 401, le marqueur cesse d'être fiable [R,C]

**D :** la source historique produit désormais des valeurs Z moins liées aux régions spatiales ; le développeur peut compléter S3 en autorisant l'accès aux observations suivantes sans reformuler la Mission. **L :** traite les nouvelles données comme ressources d'activité ; conserve moment, provenance et portée du changement, sans inventer un Principe selon lequel Z est toujours inutile. **S :** les parcours sous H2 peuvent diverger ; leurs représentations antérieures deviennent éventuellement trompeuses. **Résultat :** le simple changement d'un jeu de données est un facteur **externe** à toute intervention TL.

### E18 — Le Maître ne reçoit pas une vérité cachée gratuitement [C,H1]

**D :** fournit à M0 des observations accessibles et des moyens d'examen, **pas** les étiquettes cachées d'audit ni le mécanisme générateur comme une révélation certaine. **L :** la maîtrise de M0, posée seulement sous H1, n'est pas l'omniscience. **S :** M0 peut proposer de vérifier l'influence de Z à X,Y fixés ou de comparer l'organisation avec/sans Z. **Résultat :** proposition d'investigation admissible comme scénario, pas opération de Guidage scientifique déjà exécutée.

### E19 — Proposition de M0, réponses divergentes de D0 et D1 [C,H1,H2]

**D :** peut mettre à disposition une fonction de sonde et une fonction de comparaison d'ajustements. **L :** distingue Message, Discours, proposition émise, réception, refus, acceptation, Pratique, observation et éventuelle acquisition. Le contrat `34-053` conserve la famille d'opérateurs pédagogiques sans réaliser un opérateur concret ; `34-061` ne fournit pas le noyau causal manquant. **S :** D0 continue d'abord sa Pratique de refit complet ; D1 accepte d'étudier des contre-exemples. **Résultat :** aucune transformation scientifique automatique ni politique centrale prescrivant l'attitude de tous les Disciples.

### E20 — Sonde à X,Y fixes et Z variable [R,C]

**D :** les sondes historiques mesurent un changement d'affectation K-Means quand Z varie à X,Y fixes : ~60 % des comparaisons à 400 observations contre ~13,3 % à 3 200. Ce sont des mesures du benchmark **sans TL**. Pour S3, une fonction ordinaire peut construire des paires où seul Z change et faire calculer distances ou appartenances ; **aucun résultat de S3 n'est fourni**. **L :** peut mobiliser cette fonction sous une Pratique avec version, opérandes, entrée/sortie et provenance ; ne transforme pas la sensibilité en schème quantifié. **S :** D1 peut recevoir une Pratique, pas son succès présumé. **Résultat :** la sonde est une méthode d'observation utile, **pas** une validation scientifique TL.

### E21 — Comment une fonction est-elle effectivement transmise ? [C,H3]

D1 propose une fonction numérique ordinaire `probe_z(model_or_state, fixed_xy, z_values)`, dont la réalisation informatique dépend du type de modèle : calcul de distances, responsabilités GMM ou examen de voisinages DBSCAN. Il ne s'agit **pas** d'un nouvel opérateur TLC-FC ni d'une seule signature universelle déjà disponible.

**D :** fournit ou référence la fonction et les ressources compatibles ; elle peut retourner tableaux de distances, probabilités ou états de voisinage selon la méthode, et non toujours un `cluster_id`. **L :** association d'un contenu exécutable, résolution de références, contrôles de portée, compatibilité et durée de vie ; le registre TLC-FC gelé demeure séparé des contenus disponibles dans les activités. **S :** D1 peut transmettre le moyen à D2 par une relation entre pairs plus tard, **sans transmettre automatiquement sa Compétence ni ses schèmes internes**. **Résultat :** le design a déjà le bon principe fonctionnel ; l'interface C++/Python et ses adaptateurs concrets ne sont pas testés.

### E22 — L'ablation de Z n'est pas un théorème TL [C,H3]

**D :** peut proposer deux appels classiques comparables, sur `(X,Y,Z)` et sur `(X,Y)`, avec mêmes tranches de données lorsque les méthodes le permettent. C'est une contre-épreuve statistique de l'influence de Z, non une procédure TL universelle ; les paramètres, distances, modèles et protocoles sont propres à chaque méthode. **L :** l'activité peut être référencée sous une Pratique sous ses conditions, mais aucun contrat ne garantit que retirer Z soit toujours correct. **S :** D1 peut comparer les résultats ; aucune acquisition scientifique n'est reconnue sans l'examen applicable. **Résultat :** ne pas fabriquer des valeurs de performance, des poids corrigés ou une règle « TL supprime Z ».

### E23 — L'affaiblissement de Z est mesuré **sans TL** [R]

**D :** l'écart des centres K-Means selon Z tombe de 2,545 à 400 à 1,880 à 560, 1,243 à 800, 0,259 à 3 200 ; le GMM voit croître la variance Z dans chaque composante. **L :** sépare chronologie du benchmark, interventions hypothétiques de M0 et résultats réels de S3. **S :** aucune preuve que le Guidage a provoqué l'affaiblissement ; la distribution source a changé. **Résultat :** même erreur causale possible que dans SIM-002 ; l'explication par les données **préexiste à toute opération TL**.

### E24 — Une « bonne » note d'audit peut être trompeuse [R,C]

**D :** le CSV présente `ari_audit_not_used_in_fit = 1.0` pour K-Means, MiniBatch et GMM à plusieurs checkpoints (dans la chronologie publiée, sur l'ensemble des 10 checkpoints pour ces méthodes). Ce score compare des groupes aux **étiquettes cachées de la génération** après l'ajustement. Ce n'est pas un apprentissage supervisé tant qu'aucune étiquette cachée ne pénètre le fit. **L :** doit conserver le statut « audit externe avec vérité synthétique », différent d'un critère d'apprentissage, d'une décision collective et d'une Validation TL. **S :** ni Maître ni Disciple ne devient qualifié à cause d'un ARI égal à 1. **Résultat :** premier risque spécifiquement non supervisé : **fuite d'étiquettes d'audit**, si un développeur réinjecte sans déclaration ces étiquettes dans la construction ou le choix des groupes.

### E25 — Les observations de DBSCAN sont incomplètement comparables [R]

**D :** pour une sonde dans la région gauche à Z=0, l'étude détaillée annonce **5** points centraux dans le voisinage à 400 et **327** à 3 200 ; la colonne `probe_center_core_count` de la chronologie vaut **0** aux checkpoints pour DBSCAN. **L :** ces chiffres ne doivent pas être déclarés contradictoires sans connaître **l'identité exacte des sondes et la définition de chaque colonne** ; les fichiers bruts/manifeste détaillé ne sont pas accessibles dans ce dépôt. **S :** aucune conclusion sur l'efficacité du Guidage ou l'acquisition d'un Disciple. **Résultat :** **ambiguïté de traçabilité documentaire à vérifier** : sonde de région gauche et « probe_center » sont-elles différentes, et leurs décomptes portent-ils sur la même population et le même rayon ? Ne pas corriger les chiffres ni inventer leur correspondance.

### E26 — Une Évaluation–Régulation ne peut pas fusionner des métriques hétérogènes [C]

**D :** dispose d'inertie K-Means, variance/répartition GMM, bruit DBSCAN, ARI d'audit et sondes. **L :** l'étude Évaluation–Régulation distingue observation/mesure/diagnostic/décision/intervention/effet ; une moyenne de ces nombres serait **sans unité ni contrat scientifique commun**. Les règles et pondérations de `18-013` ne sont pas inventées. **S :** des avis concurrents peuvent être conservés ; aucune note communautaire globale calculable avec ce seul tableau. **Résultat :** nécessité d'évaluer **ce que chaque mesure signifie**, son accès, ses limitations et ses préconditions.

## 4. Troisième période : les Disciples se croisent, sans que les points deviennent Cohorte

### E27 — D2 rejoint S3 avec le mélange gaussien [C,H4]

**D :** complète les participants et rend une ressource GMM disponible ; les moyennes, covariances et responsabilités peuvent soutenir des Pratiques distinctes. **L :** Complément du système existant, pas nouvelle Constitution ; conditions d'admission conservées et non devinées. **S :** D2 candidat, Disciple scientifique seulement sous H4. Une composante gaussienne n'est pas une Cohorte ni un type de Disciple. **Résultat :** absence de classes-cibles ne justifie pas une nouvelle entité TL.

### E28 — D3 rejoint S3 avec DBSCAN [C,H4]

**D :** ajoute une ressource DBSCAN et des fonctions d'accès aux voisins/points centraux/bruit, sans exiger d'elle une prédiction sur observation nouvelle. **L :** accepte la diversité des surfaces d'exécution lorsque les conditions sont satisfaites, et expose une indisponibilité au lieu d'inventer `predict`. **S :** D3 peut étudier la densité, mais ni ses résultats ni un nombre de groupes ne suffisent à établir une Compétence. **Résultat :** conception générique confirmée ; **contrats de ressources propres à chaque famille** à implémenter.

### E29 — D1 transmet une sonde à D2 et D3 [C,H4]

**D :** rend les fonctions/adaptateurs accessibles, par version et provenance, avec les opérandes pertinents. **L :** une activité peut mobiliser plusieurs relations (R-03) avec provenance commune, sans multiplier artificiellement les preuves ; un Disciple peut intervenir auprès d'un autre sans devenir son Maître. **S :** D2 accepte une représentation de l'investigation ; D3 doit l'adapter à une méthode par densité, ou refuser si incompatible. Aucune filiation automatique. **Résultat :** **transmission de contenu réutilisable ≠ transfert de paramètres ≠ transmission de schèmes déjà intégrés**.

### E30 — Deux Disciples modifient une ressource commune [C]

**D :** associe à D0/D1 une ressource mutable `R_shared` ou des centres de travail partagés ; D0 réajuste tandis que D1 lit l'état antérieur. **L :** R-04/R-05 imposent cohérence locale, détection ou prévention des modifications incompatibles d'une instance/ressource, en préservant les autres activités indépendantes ; pas de fusion automatique de centres. **S :** les deux participants n'ont pas « appris ensemble » parce que l'un a modifié le modèle commun. **Résultat :** versions, accès, propriété et attribution des effets restent à implémenter.

### E31 — Des regroupements de points ne constituent pas K0, une Cohorte TL [C,H4]

**D :** des acteurs proposent deux rassemblements : (i) les « deux clusters » de parcelles, (ii) un groupe de Disciples D0,D1,D2,D3 qui travaillent sur les mêmes observations. **L :** (i) est une sortie ML portant sur des **observations** ; (ii) est un regroupement candidat de **Disciples**. Le second n'est pas automatiquement une Cohorte scientifique ; sa qualification dépend du quintuplet théorique du domaine 16 et des contrats. **S :** `K0` peut être proposée comme Cohorte candidate, sans que les points « gauche/droite » deviennent des membres. **Résultat :** **confusion de niveaux la plus grave propre à SIM-003 : cluster statistique ≠ Cohorte ≠ Communauté ≠ Génération**.

### E32 — Une Communauté étudie des interprétations concurrentes [C,H1,H4]

**D :** reçoit plusieurs propositions : D0 décrit deux régions, D2 relève des responsabilités graduelles aux frontières, D3 souligne les points considérés comme bruit, A0 apporte éventuellement une description de la provenance des données. **L :** conserve la pluralité des avis, l'autorité de chacun et les résultats partiels ; ne crée ni vote universel ni valeur morale à partir d'un label « bruit ». `18-011` refuse moyenne des pairs si ensemble admissible vide ; `18-013` requiert quatre sources et contraintes ; `34-091/098` nécessitent leurs propres opérandes/seuils. **S :** une reconnaissance peut être discutée, pas calculée depuis ARI ou nombre de groupes. **Résultat :** les divergences sont légitimes et les conditions de décision peuvent laisser le résultat **non établi**.
