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


## 5. Quatrième période : patrimoine, lignées, incidents et continuation

### E33 — Contribution : une fonction de sonde et son protocole [C]

**D :** D1 produit un contenu informatique partageable : une fonction qui examine, selon le type d'algorithme, l'influence de Z à X,Y fixés et une notice des limites (numéros de groupes non stables, absence de `predict` DBSCAN, audit séparé). **L :** le design permet attribution, référence à la version, aux dépendances, au contexte, aux propositions et à l'accès effectif au code/données sans les réduire à du texte JSON. **S :** contribution candidate, pas automatiquement Artefact reconnu, ni Compétence acquise. **Résultat :** le fait de partager une fonction opératoire n'autorise pas un statut scientifique que ses contrats ne prouvent pas.

### E34 — Artefact reconnu et Livre sacré, sous H5 seulement [H5]

**D :** soumet une révision de la fonction de sonde avec dépendances et réserve explicite sur DBSCAN. **L :** distingue production, évaluation, décision habilitée, version reconnue, accès comme Discours et conservation éventuelle au Livre sacré. **S :** dans la trajectoire effective, la contribution reste seulement proposée ; **sous H5**, une version précise serait scientifiquement reconnue puis pourrait être mobilisée dans un corpus approprié. **Résultat :** ni un script Python, ni une belle visualisation de clusters, ni un ARI élevé ne valent canonisation.

### E35 — Cadre pratique, répétitions, rites, mémoire [C]

**D :** maintient un environnement de données/CPU partagé, des Pratiques d'ajustement ou de sondage distinctes, et des demandes répétées d'examen des frontières. **L :** Cadre pratique identifiable pouvant accueillir plusieurs Pratiques ; sollicitations globales, orientées et ciblées déjà consolidées dans le parcours fonctionnel ; mémorise provenance/occurrences lorsque réellement disponibles. Les contrats de rites et ritualisation ne sont pas remplacés par des répétitions de `fit`. **S :** aucune ritualisation TL prouvée, même si une procédure est régulièrement appelée. **Résultat :** l'usage répété d'un algorithme n'est pas un rite ; les responsabilités de Continuité restent séparées des phases scientifiques.

### E36 — Autonomisation et éventuel Maître-relais [H6]

**D :** constate que D1 peut concevoir une sonde sans intervention répétée du développeur, mais aucune preuve scientifique complète de sa capacité de transmission, de sa reconnaissance communautaire, de l'accord requis ou des autres conditions du passage à Maître. **L :** `34-108` est `structural_only` ; ne transforme pas un taux d'ARI, une implémentation utile ou une étiquette de cluster en promotion. **S :** D0 peut continuer son travail sans devenir Maître ; D1 demeure candidat, et **sous H6 seulement** il pourrait exercer en M1, même identité d'acteur, nouveau rôle scientifique. **Résultat :** aucune transition réellement attestée dans S3.

### E37 — Nouvelle arrivée D4, filiation et Génération [H4,H6]

**D :** rend disponibles à D4 un contexte, une fonction de sonde et une ressource d'apprentissage, éventuellement différente du K-Means d'origine. **L :** sous admissions/qualifications supposées, peut représenter la filiation M0 → D1/M1 → D4 sans reconstituer les individus ; une Génération TL a des conditions distinctes d'un simple arbre familial ou d'un « batch numéro 2 ». **S :** nouvelle relation de transmission candidate ; aucune Génération scientifique reconnue automatiquement, aucune Cohorte imposée par date de recrutement. **Résultat :** les quatre algorithmes ne représentent pas « quatre générations » et les deux clusters ne sont pas les deux branches de M1.

### E38 — Cascade, fidélité culturelle, branches et Tradition éventuelle [H5,H6]

**D :** deux groupes de travaux continuent : D0 explore des centres et des distances, M1/D4 des distributions et des voisinages. **L :** doit conserver relations, mémoires, versions et contributions, éventuellement branches candidates, sans inventer schisme/fusion ou qualité de réplication ; le domaine 17 conserve ses réserves de graphes/mesures non complètement construites. Le handoff `25-007` n'évalue une fidélité culturelle que sur les **quatre catégories de preuves** requises. **S :** adaptation des moyens ≠ rupture d'une Tradition, maintien du mot « clustering » ≠ fidélité scientifique ; le développement d'une Tradition vivante **reste non démontré**. **Résultat :** branches du travail informatique, clusters de données et branches de Tradition ne doivent jamais être confondus.

### E39 — Provider interrompu sur une ressource commune [C]

**D :** un réajustement ou une mise à jour de `R_shared` via composant externe est interrompu après une possible mutation ; une autre activité attend un état cohérent. **L :** runtime C++20 synchrone, providers explicites, refus de concurrence suivant les capacités déclarées ; après effet externe, l'issue peut être `OUTCOME_INDETERMINATE` et **aucun retry aveugle n'est autorisé**. Contrôles de version/provenance/réconciliation doivent être réalisés par les composants appropriés. **S :** aucune double Pratique, aucun acquis, aucune nouvelle relation ou reconnaissance ne doit être inventé depuis la tentative interrompue. **Résultat :** continuité fonctionnelle conçue, reprise fiable non démontrée dans le code scientifique.

### E40 — S3 continue ; un S4 peut réutiliser sélectivement [C]

**D :** consulte S3, ajoute des observations/ressources ou un nouveau travail d'organisation (par exemple une autre représentation de données) ; il peut constituer séparément S4 en lui donnant accès à certaines ressources ou à une Tradition **si elle existe et est réutilisable**. **L :** distingue Complément de S3, Exécution, reprise informatique de S3, et Constitution de S4 par réutilisation sélective ; pas de copie automatique des rôles, admissions, acquis et filiations. Le format `.tl` reste à définir techniquement. **S :** les participants et états effectivement établis de S3 ne sont pas remis à zéro ; S4 n'hérite pas magiquement d'un Maître ou d'une Tradition. **Résultat :** les cinq responsabilités du parcours sont **déjà conçues fonctionnellement** ; persistance et usages multi-systèmes restent à tester en implémentation.

## 6. État final de S3 : distinctions obligatoires

| Élément | Conclusion vérifiable ou conditionnelle |
|---|---|
| Mission/Problème | [C] Formulations et Portée définies ; ne sont pas un jeu de données |
| S3 | [C] Système structurellement constituable/consultable par le design |
| M0/C0 | [N] Qualifications non attestées ; [H1] pour explorer le reste |
| D0/D1 | [C] Apôtres candidats ; [H2] admissions supposées |
| D2/D3/D4 | [C] Candidats ultérieurs ; [H4] admissions supposées |
| K-Means/MiniBatch/GMM/DBSCAN | [R] Expérience réelle **sans TL**, valeurs historiques publiées |
| Calculs E11–E12 | [CALC] Distances explicites sur centres arrondis et points illustratifs ; pas sorties de l'expérience |
| Activités de modèles en S3 | [H3] Exécutions ordinaires supposées pour traverser la conception ; **aucun entraînement effectué ici** |
| Indices Z et géométrie XY | [R] Dynamique des données et états des modèles **sans TL** |
| Messages/Guidage/Pratiques TL | [C,H] Propositions et moyens, qualifications/effets non prouvés |
| Compétences/Expérience vécue/schèmes | [N] Aucune acquisition scientifique TL démontrée |
| Cohorte K0 | [C] Regroupement de Disciples candidat ; qualification non démontrée |
| Relations Maître/Disciple/Communauté | [C,H] Types examinables, instances scientifiques conditionnelles |
| Décision d'Évaluation–Régulation | [N] Agrégation/validation scientifiques non exécutées |
| Artefact et Livre sacré | [C] Contribution candidate ; [H5] reconnaissance éventuelle |
| M1, nouvelles filiations et Génération | [H6,H4] conditionnelles ; Génération scientifiquement non démontrée |
| Cascade et Tradition | [N] Aucune transformation de Tradition établie |
| Continuité et S4 | [C] Modes conçus ; persistance/imports/exécution scientifique non attestés |
| Gain de précision, robustesse, faible volume de données | [N] **Aucun gain TL chiffré ni démontré** |

**Conséquence :** les chiffres historiques ne prouvent aucune amélioration imputable à TL. Même des clusters parfaitement alignés sur les étiquettes synthétiques d'audit ne suffisent pas à conclure qu'une Communauté ou un Disciple s'est scientifiquement transformé.

## 7. Couverture scientifique de la simulation — pas de validation par cases cochées

### 7.1. Trois entités et huit objets fondamentaux

| Objet TL | Avec Maître (M0 ou M1 conditionnel) | Avec Disciple (D0 à D4) | Avec Communauté C0 |
|---|---|---|---|
| **Message** | M0 propose l'investigation sur Z ; son Discours peut inclure une fonction et des sondes | D1 peut recevoir une proposition, D2 une fonction ; réception ≠ acquisition | Délibérations et transmission possibles ; validation non présumée |
| **Principes** | M0 peut apporter des expressions/contextes pertinents, sans connaître la vraie organisation | Une régularité Z initiale n'est pas un Principe vrai par défaut | Portée et contestation peuvent être examinées |
| **Valeurs** | Stabilité et orientations scientifiques à établir, pas une variable Z | ARI élevé ≠ Valeur | Normes/Valeurs partagées sont des conditions propres à C0 |
| **Vertus** | Exemplarité relève de la qualification, pas du classement de points | Acceptation d'une sonde ≠ Vertu acquise | Appréciation de dispositions selon les contrats, non scores ML |
| **Capacités** | Capacités scientifiques de transmission distinctes de fonctions statistiques | CPU, méthode `fit`, `partial_fit` et `predict` ne sont pas des Capacités TL par identité | Capacité de transmission collective distincte d'une base de données |
| **Compétences** | Maîtrise de M0 non déduite de l'existence d'un GMM | ARI=1, deux clusters et convergence ne prouvent pas les Compétences | Reconnaissance exige conditions, pas vote ou résultat numérique unique |
| **Pratique** | M0 propose un examen ou Guidage | Plusieurs pratiques : centres, lots, EM, densité, sondes, ablations | Pratiques étudiées ou coordonnées, selon autorités et conditions |
| **Expérience vécue** | Parcours antérieur du Maître si effectivement établi | Schèmes géométriques, probabilistes, de densité possibles ; objets non équivalents aux paramètres | Mémoire communautaire ≠ concaténation de centres et covariances |

Ces **24 combinaisons Entité–Objet** correspondent aux 24 types du catalogue ; elles servent à éprouver les responsabilités, **sans inventer 24 instances scientifiques actives**. Une relation Communauté–Objet possède sa composition propre ; aucune relation n'est prouvée simplement parce qu'un tableau contient une cellule.

### 7.2. Les six types Entité–Entité

| Type du catalogue | Exemple dans S3 | Condition réelle |
|---|---|---|
| Maître–Disciple | M0 propose à D0/D1, puis M1→D4 sous H6 | Admission et maîtrise valides, non prouvées ici |
| Maître–plusieurs Disciples | M0 adresse une proposition collective | Composition spécifique : pas la somme de deux relations M–D ni la Cohorte K0 |
| Maître–Maître | M0 et M1, sous H6 | Nouvelle relation candidate, non automatiquement constituée |
| Disciple–Disciple | D1 aide D2/D3 | Aide entre pairs ≠ nouvelle filiation |
| Maître–Communauté | M0 participe à l'examen de C0 | Avis du Maître ≠ décision communautaire |
| Disciple–Communauté | D1 propose sa contribution, D3 donne un avis | Contribution ≠ Validation ni autorité scientifique reconnue |

**Total de couverture : 6 + 24 = 30 types**, aucune complétude scientifique des instances n'est revendiquée. Les trois entités restent distinctes du jeu de points, du logiciel et des regroupements ML.

### 7.3. Sept phases scientifiques

| Phase TL | Épisodes du scénario | Conclusion admissible |
|---|---|---|
| **Initiation** | E03–E05 | Candidatures et obstacle contractuel `34-034 structural_only` |
| **Imprégnation** | E06–E10, E17 | Exposition aux observations et contenus possibles, pas assimilation prouvée |
| **Guidage** | E18–E22 | Proposition, réception ou refus ; opérateurs scientifiques pas improvisés |
| **Incorporation** | E06–E26 | Activités classiques et sondes ; effets scientifiques non déduits automatiquement |
| **Intégration** | E23–E29, E35 | Contenus de centres, distributions, voisinages pouvant être intégrés, sans preuve de totalité |
| **Validation** | E24–E26, E32–E34 | Audit externe, avis de pairs et reconnaissances **distincts** |
| **Autonomisation** | E36–E38 | Indépendance informatique ≠ statut de Maître-relais validé |

Les checkpoints 80, 400, 800, 3 200 ne sont ni des phases TL ni quatre générations. Les phases peuvent se chevaucher et ne sont pas un pipeline figé d'entraînement synchronisé.

### 7.4. Sept dimensions complémentaires et qualité du fonctionnement

| Dimension | Épreuve dans S3 | Limite |
|---|---|---|
| **Temporalité** | Changement Z à t>400, ordres de minibatches, réévaluations | Temps des données, activité scientifique et lignée ne se confondent pas |
| **Mémoire** | Historique des centres, covariances, voisins, contributions | Checkpoint/statistiques ne sont pas automatiquement Mémoire TL |
| **Contexte** | Z corrélé puis indépendant ; zones géométriques et outliers | Une adaptation locale n'est pas une loi universelle |
| **Culture** | Débat sur la fidélité d'une adaptation de Pratique ; contrat `25-007` | Accord majoritaire ou similarité de clusters ≠ fidélité démontrée |
| **Identité** | Même D1 change de moyens puis devient M1 sous H6 | Identité du Disciple ≠ label de cluster ≠ instance d'algorithme |
| **Réflexivité** | Réexamen par M0/D1 des indices Z et de leurs conclusions | Modifier `inertia_` ou comparer ARI ≠ Réflexivité TL garantie |
| **Finalité** | Mission ouverte, nouveau travail de représentation possible | Obtenir deux clusters ne conclut pas la Mission |

**Autres objets d'étude :** Cadre pratique comme contexte partagé de plusieurs Pratiques (E35) ; Artefacts/Livre sacré (E33–E34) ; rites/ritualisation (E35) ; Cohortes (E31) ; Générations et Cascade (E37–E38) ; branches et Tradition (E38) ; composition numérique et interopérabilité hétérogène (E11–E16, E20–E22) ; faible coût et robustesse **à mesurer** ; concurrence/reprise (E30/E39) ; réutilisation dans un autre système (E40).

**Non démontrés :** équité, robustesse supérieure, économie de ressources ou gain de généralisation. Un MiniBatch incrémental peut être moins coûteux qu'un refit complet dans certains contextes, mais les coûts comparatifs réels de S3, du Guidage et des examens TL n'ont pas été mesurés. Un résultat « deux groupes » ne certifie aucune qualité de regroupement applicable en dehors du protocole.


## 8. Contrats TLC-FC vérifiés : limites d'exécution du scénario

**Les statuts ci-dessous concernent les handoffs de `tllib-specs/main`, non des fonctionnalités actuellement exécutées et testées par `tllib`.**

| Contrat | Exécution annoncée | Ce qu'il autorise ou interdit dans S3 |
|---|---|---|
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-034` | `structural_only` | Signature d'Initiation ; aucune procédure initiatique ou transformation inventée |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-053` | `structural_only` | Famille de Guidage conservée, pas de fonction `Φθ` choisie automatiquement à partir de Z |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-061` | `structural_only` | Composition et noyau de feedback conservés ; pas de calcul causal reconstruit librement |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-091` | `conditionally_executable` | Matrice de Validation si évaluateurs, pondérations, évaluations, reconnaissance et lambda réellement fournis |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-098` | `conditionally_executable` | Validation finale uniquement selon les deux seuils simultanés applicables ; aucune valeur choisie ici |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-108` | `structural_only` | Lien entre Autonomisation et propagation générationnelle ; pas de génération produite |
| `TLC-FC-18-EVALUATION-011` | `conditionally_executable` | Ensemble de pairs admissibles non vide requis ; pas de moyenne inventée sur ensemble vide |
| `TLC-FC-18-EVALUATION-013` | `conditionally_executable` | Quatre sources et contraintes effectives ; pas de normalisation ou source communautaire inventée |
| `TLC-FC-19-REGULATION-005` | `conditionally_executable` | Correction calculée seulement avec opérandes/providers requis ; **ne mute pas** l'état par elle-même |
| `TLC-FC-16-COHORT-001` | `structural_only` | Profil de Cohorte à douze coordonnées conservé ; ambiguïtés théoriques non résolues par le code |
| `TLC-FC-25-CULTURE-007` | `conditionally_executable` | Fidélité culturelle conditionnée à quatre catégories de preuves externes, non ARI ou proximité des centres |

**Frontière réelle :** ces contrats montrent qu'une **partie importante des transitions** du scénario ne peut pas être exécutée scientifiquement sur la seule base des ressources présentes. Des contrats conditionnels ne sont pas « exécutés » tant que leur handler conforme, leurs opérandes et éventuellement leurs providers ne sont pas effectivement disponibles. Des fonctions K-Means/GMM/DBSCAN ordinaires ne constituent pas leur implémentation TL cachée.

## 9. Constats propres à SIM-003 : problèmes, reliquats et risques documentés

| ID | Observation vérifiable issue de cette simulation | Nature, pas d'amalgame | Correction ou test minimal à prévoir |
|---|---|---|---|
| **SIM3-F01** | Un **cluster de données** pourrait être pris à tort pour une Cohorte TL, une sous-communauté ou une branche | **Risque de confusion scientifique majeur**, pas contradiction prouvée des études | Tests de rôles/identités : cluster ≠ Disciple ≠ Cohorte ≠ Communauté ; source théorique du clustering relationnel distincte |
| **SIM3-F02** | K-Means/GMM reçoivent `k=2` ; un rapport « deux groupes découverts sans hypothèse » serait faux | **Risque de présentation/observabilité** du travail IA | Consulter paramétrage, méthodes, données et résultats séparément ; ne pas qualifier un algorithme de découvreur universel |
| **SIM3-F03** | Permuter les labels de clusters ou changer une frontière ne correspond pas à une transformation scientifique ni à une Génération | **Identité technique des regroupements** | Historiser centres, versions, affectations et éventuelle correspondance des résultats sans transformer labels en IDs TL |
| **SIM3-F04** | K-Means, MiniBatch, GMM, DBSCAN n'ont pas les mêmes entrées/sorties et méthodes d'inférence | **Raccord technique non trivial**, élargissement de F02/F03 | Interopérabilité par ports/ressources compatibles, sans `predict` artificiel ni nouvel opérateur scientifique par méthode |
| **SIM3-F05** | `ARI` calculé avec labels cachés reste un **audit externe**, dont une réutilisation dans la sélection/entraînement peut introduire une fuite d'information | **Frontière des données et risque méthodologique**, aucune fuite prouvée du benchmark original | Préserver séparation ajustement/audit, provenance des labels, accès et usage permis |
| **SIM3-F06** | Inertie, ARI, variance, densité, part de bruit, écart de centres et métriques TL ont des significations et dimensions différentes | **Incompatibilité d'agrégation automatique** | Exposer les mesures séparées et n'utiliser que les opérateurs scientifiques dont les conditions sont remplies |
| **SIM3-F07** | La corrélation Z/X s'effondre naturellement, même **sans TL**, donc un bénéfice imputé à M0 serait non démontré | **Causalité expérimentale**, similaire à SIM2-F02 | Comparaison de trajectoires avec/sans TL et facteurs confondants, seulement quand exécution TL admissible |
| **SIM3-F08** | Même `k=2` constant, centres, responsabilités, covariances, voisins et états de bruit évoluent fortement ; ce ne sont pas des comptages de schèmes | **Observabilité des supports internes**, similaire à SIM2-F01/F06 | Accès optionnel aux structures natives et sondes ; ne pas imposer « un cluster = un schème » |
| **SIM3-F09** | Deux passages du benchmark DBSCAN semblent citer des compteurs de voisinage différents (5→327 versus `probe_center_core_count=0`) dont la correspondance n'est pas expliquée dans les Markdown | **Réserve de traçabilité du benchmark**, contradiction **non** démontrée | Inspecter l'identité des sondes, le code/JSON originaux et les colonnes avant de qualifier une anomalie ; ne corriger aucun chiffre arbitrairement |
| **SIM3-F10** | Le benchmark existe en Markdown et empreintes, mais pas ses fichiers de données/états originaux dans le dépôt consulté | **Limite de reproduction** de l'expérience sans TL | Obtenir l'archive conservée et vérifier les SHA-256 avant tout rerun ou audit de l'écart SIM3-F09 |
| **SIM3-F11** | D0/D1 peuvent utiliser/modifier la même ressource ; le changement d'un centre ne prouve pas un acquis des deux | **Cohérence, concurrence, provenance**, déjà conçues | Tests de versions, accès, annulation, effets externes, refus de doubles effets et rattachement exact aux activités |
| **SIM3-F12** | Initialisations/admissions, Guidage, validations et relais ne sont pas établis avec les opérandes et contrats disponibles | **Limite scientifique contractuelle**, pas simple API manquante | Exposer « non exécutable/non qualifié », poursuivre les examens conditionnels sans fabriquer de réussite |
| **SIM3-F13** | Artefact de sonde, corpus et branches de travaux ne suffisent pas à établir une Tradition vivante | **Frontière patrimoine/science**, déjà prévue au design | Traçabilité de reconnaissance, mémoire, filiation et preuve scientifique séparée de la sauvegarde |
| **SIM3-F14** | Un MiniBatch ou la réutilisation de sondes peut paraître économiser du calcul mais aucun coût TL global n'a été mesuré | **Validation empirique manquante**, pas gain démontré | Mesurer CPU, mémoire, volume de données, coût des vérifications/Guidages, et robustesse sur protocole contrôlé |

### 9.1. Qu'est-ce qui est réellement nouveau ?

Les constats **F01, F02, F03, F04, F05, F06, F08 et F09** sont les plus spécifiques au clustering : groupes de données versus groupes d'acteurs ; nombre de groupes fixé ; identités arbitraires ; API DBSCAN ; étiquettes cachées d'audit ; métriques non commensurables ; coexistence d'organisations ; compteurs de sondes à relier précisément. Ils sont **des risques ou besoins de vérification**, **pas huit contradictions scientifiques démontrées**.

**F09 est le seul reliquat directement localisable dans deux passages documentaires du benchmark** et mérite une vérification des originaux. Il peut parfaitement s'agir de **deux sondes distinctes** ; on ne peut ni affirmer une contradiction, ni conclure à une erreur scientifique sans cette vérification.

**F04 et F06** testent vraiment la généralité de tllib : il ne serait pas acceptable d'implémenter une interface pensée uniquement pour la classification supervisée puis de considérer DBSCAN non conforme parce qu'il n'a pas de `predict` standard ; pas davantage acceptable d'inventer un méta-score TL en additionnant ARI, inertie et bruit.

### 9.2. Incohérences scientifiques et frontières non résolues

**Aucune contradiction générale nouvelle n'est démontrée** entre les trois entités, huit objets, relations et cinq responsabilités de fonctionnement. **Cela ne démontre pas la complétude exécutable** de ces mécanismes.

Les réserves **déjà connues**, non modifiées ici, comprennent : le profil de Cohorte (`TLC-FC-16-COHORT-001`) et ses ambiguïtés de domaine/dimension, les conditions de reconnaissance de Génération, et les opérateurs non entièrement construits de Cascade. Elles ne peuvent pas être « réparées » dans une simulation de clustering. Les contrats structurels de l'Initiation, du Guidage et du relais générationnel empêchent de revendiquer les effets correspondants ; les préconditions d'Évaluation–Régulation empêchent les quorums et métriques inventés.

Un système informatique qui sait représenter Maître, Disciple et Communauté mais ne peut encore réaliser les opérations nécessaires ne constitue **pas** une réussite scientifique TL. Les hypothèses H1–H6 sont donc **explicitement exclues** des éléments prouvés par SIM-003.

## 10. Comparaison : SIM-001 et SIM-002

### 10.1. Les treize constats de SIM-001, revus un à un

| SIM-001 | Résultat après SIM-003 | Confrontation particulière au clustering |
|---|---|---|
| **F01** constitution/qualification M0,C0 | **Précisé ; ouvert scientifiquement** | Deux Apôtres candidats sont configurables, mais M0/C0 ne sont pas qualifiés par les centres ni les données |
| **F02** intervention→Pratique | **Confirmé comme raccord technique à tester** | Sonde Z, refit, EM et voisinages requièrent opérations concrètes hétérogènes |
| **F03** fonctions dynamiques/registre TLC-FC | **Confirmé comme frontière d'architecture** | Les différents algorithmes restent des ressources, pas de nouveaux handlers normatifs |
| **F04** modèle partagé | **Confirmé comme risque technique** | Deux participants peuvent accéder à des centres mutables, sans fusion des acquisitions |
| **F05** résultat numérique→effet TL | **Précisé : confusion supplémentaire** | Deux groupes/ARI=1 ne permettent pas davantage qu'une bonne accuracy de conclure à une transformation |
| **F06** acquisition Compétences/Expérience | **Toujours ouvert** | Centres, covariances et états de densité ne dénombrent pas les schèmes |
| **F07** Validation communautaire | **Toujours ouvert** | Absence d'étiquettes d'apprentissage ne dispense pas de sources/pondérations/autorités TL |
| **F08** Cohortes/générations/relais | **Précisé ; non résolu** | Cluster de points n'est jamais une Cohorte ni une filiation |
| **F09** sollicitations et orchestration | **Confirmé comme implémentation restante** | Refit, incrémental et densité doivent coexister sans ordonnanceur scientifique inventé |
| **F10** patrimoine/Tradition | **Toujours ouvert** | Fonction de sonde et réemploi ne sont pas canonisation ni Tradition développée |
| **F11** cohérence et reprise | **Confirmé comme exigence technique** | Refit sur une ressource commune et reprise après provider ambigu |
| **F12** portabilité `.tl` | **Toujours ouvert** | Continuer S3 ≠ constituer S4 depuis une ressource ou une Tradition réutilisable |
| **F13** économie/robustesse/équité | **Non démontré** | Pas de mesure TL ; le benchmark sans TL ne peut fournir un bénéfice TL |

### 10.2. Les douze constats de SIM-002, revus un à un

| SIM-002 | Résultat après SIM-003 | Nouvel éclairage |
|---|---|---|
| **SIM2-F01** observabilité des schèmes | **Précisé** | Structures de centres/distributions/densité ; aucune observation exhaustive |
| **SIM2-F02** attribution causale après changement | **Confirmé comme risque méthodologique** | Corrélation Z/X décroît fortement **sans TL** |
| **SIM2-F03** archive brute absente du dépôt | **Confirmé dans ce périmètre** | Originaux de clustering décrits, mais non déposés sur cette branche |
| **SIM2-F04** transmission de fonction | **Précisé** | API par famille : distance, responsabilités probabilistes, voisinages DBSCAN |
| **SIM2-F05** ressource partagée | **Toujours à tester** | État de centres partagé et versions concurrentes |
| **SIM2-F06** poids/sondes ≠ schèmes | **Précisé** | Centroïdes, covariances, points centraux ne sont pas des unités de schèmes |
| **SIM2-F07** signatures structurelles | **Toujours ouvert scientifiquement** | Initiation/Guidage/relai non devenus exécutables grâce au clustering |
| **SIM2-F08** évaluations sources/poids | **Toujours ouvert** | Aucun ARI, silhouette ou accord de participants ne fournit les opérandes TL manquants |
| **SIM2-F09** provenance et temporalité | **Renforcé** | Fit sans labels mais audit avec labels ; préfixes vs apprentissage par lots |
| **SIM2-F10** patrimoine/branche/Tradition | **Toujours ouvert** | Clusters, fonctions de sondes et branches de travaux ne sont pas une Tradition |
| **SIM2-F11** provider et reprise | **Toujours à tester** | Reprise sur état externe incertain : `OUTCOME_INDETERMINATE` |
| **SIM2-F12** pas de bénéfice TL mesuré | **Toujours ouvert** | Aucun protocole TL comparatif réalisé |

**Aucun constat historique n'est déclaré « résolu » par la simulation documentaire seule.** Les documents fonctionnels de Constitution, Consultation, Complément, Exécution et Continuité restent consolidés ; leur non-implémentation n'est pas une absence de décision conceptuelle.

## 11. Épreuves d'implémentation ciblées à préparer

| Priorité | Essai technique ou scientifique futur | Erreur à empêcher |
|---|---|---|
| **P1** | Constituer S3 avec 2 Apôtres candidats, M0/C0 non présumés qualifiés ; consulter l'état | Attribuer maîtrise/Compétence parce qu'un algorithme retourne deux clusters |
| **P1** | Brancher K-Means, MiniBatch, GMM, DBSCAN aux Pratiques via données natives et ports explicites | Exiger `predict` standard ou JSON obligatoire pour tout modèle |
| **P1** | Conserver k, graines, transformations de variables, méthodes, labels audit et moment des observations | Appeler « découverte libre » une valeur k fournie ; laisser les labels d'audit contaminer le fit |
| **P1** | Exposer sondes, états et références avec versions, sans inventer des schèmes identifiables partout | Réduire une Expérience vécue à `cluster_count` ou une covariance |
| **P1** | Vérifier que les identités des clusters statistiques sont indépendantes de M0/D0/C0/K0 | Créer des Cohortes par regroupement des lignes du dataset |
| **P1** | Tester partage et mutation concurrente de `R_shared` puis échec post-effet du provider | Mauvaise version lue, double modification, faux acquis ou faux rollback |
| **P2** | Tester Évaluation–Régulation avec pairs absents et sources non comparables | Produire une moyenne de sources vides ou additionner ARI/inertie/bruit sans contrat |
| **P2** | Rechercher l'origine de la différence des deux compteurs de sondes DBSCAN | Affirmer une contradiction non prouvée ; reproduire un chiffre sans ses identifiants |
| **P2** | Examiner filiation et continuation sous qualifications explicitement valides, Cohorte K0 seulement candidate | Confondre deuxième lot, nouvelle variante de cluster et Génération scientifique |
| **P3** | Lorsque le système TL scientifiquement exécutable existe, mesurer avec/sans TL sur mêmes données et audit préservé | Annoncer gain de robustesse, de coût ou de généralisation depuis le benchmark historique |

Ce sont des **tests candidats**, non des tests exécutés par la présente étude. Les modifications de `tllib` doivent suivre les conventions et contrats vérifiés avant d'être entreprises.

## 12. Verdict sans complaisance

1. **Ce qui tient :** le design distingue correctement système TL, participants, ressources, Pratiques, objets, relations et environnements ; les cinq responsabilités du parcours sont déjà consolidées. Il peut accueillir conceptuellement des algorithmes non supervisés différents sans en faire de nouvelles entités ou objets.
2. **Ce qui ne tient pas si on le simplifie :** une interface universelle exigeant des labels de classe, `predict`, un nombre de clusters « découvert », ou assimilant les groupes statistiques à des Cohortes ferait échouer un système pourtant compatible avec le design. Ce serait **un défaut d'implémentation**, pas une nouvelle définition de TL.
3. **Ce qui n'est pas démontré scientifiquement :** Maître initial, admissions, Guidage causal, acquisition de Compétences, reconnaissance d'une Cohorte, validation collective, Maître-relais, Génération, Cascade pleinement opérée et développement d'une Tradition ; les contrats structurels et preuves absentes interdisent d'annoncer ces résultats.
4. **Ce qui est factuellement fragile dans les sources préparatoires :** l'identification des sondes DBSCAN dans deux résumés numériques (SIM3-F09). C'est un **reliquat de traçabilité à élucider**, non une contradiction admise ni une justification pour corriger la théorie.
5. **Ce que l'expérience historique prouve réellement :** quatre méthodes classiques peuvent produire des organisations différentes sur des observations non étiquetées avec un indice parasite évolutif. **Elle ne mesure ni efficacité, ni supériorité, ni même exécution de Tradition Learning**.

**Conclusion opérationnelle :** SIM-003 montre que la réutilisation d'algorithmes ordinaires est compatible avec la conception TL, mais que l'absence d'étiquettes oblige à soigner davantage les interfaces, la signification des évaluations et l'identité des regroupements. Le défi prioritaire est de rendre ces interactions effectivement exécutables sans fabriquer de science : **ressources/provenance → Pratique → résultat classique → observations → décision scientifique sous contrat → éventuelle transformation reconnue**.

Une exécution réussie de K-Means, MiniBatch, GMM ou DBSCAN ne remplace **aucune** de ces transitions scientifiques. L'examen conserve sa portée de **simulation mentale documentaire**, sans prétendre avoir fait fonctionner tllib ni démontré l'apparition d'une Tradition.

### Conservation et progression

SIM-003 est conservée à côté de SIM-001 et SIM-002 ; ses 14 constats `SIM3-F01` à `SIM3-F14` s'ajoutent au registre d'évolution, sans réécriture des études précédentes. Aucun manuscrit, contrat normatif, handoff, fichier de code ni test de tllib n'est modifié.
