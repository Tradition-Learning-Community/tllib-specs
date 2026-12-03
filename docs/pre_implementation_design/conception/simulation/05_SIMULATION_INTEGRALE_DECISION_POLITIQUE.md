# SIM-005 — Politique de décision : simulation intégrale de Tradition Learning

> **Étude :** SIM-005, cinquième simulation (sur six prévues). **Système :** S5, indépendant des précédents S0, S2, S3 et S4. **Date :** 3 décembre 2026.  
> **Classement documentaire :** dans les six benchmarks sans TL, *Politique de décision* est **06/06** et *Apprentissage de représentations* est **05/06**. Le présent ordre des **simulations** suit la demande du projet : **SIM-005 = Décision** ; SIM-006 pourra examiner la famille encore non simulée, *Représentation*.  
> **Statut :** étude mentale/documentaire **non normative**, ni implémentation ni expérimentation scientifique TL exécutée.  
> **But :** éprouver un système TL complet sur une activité de décision séquentielle, avec conséquences différées, exploration, politique et simulation interne. Conserver les frontières entre le travail informatique, ses résultats et les transformations scientifiques des Disciples.  
> **Trajectoire :** un même S5, E01–E40 ; hypothèses H1–H6 explicites ; résultats historiques toujours attribués à l'étude **sans TL**.

## 1. Méthode et sources de SIM-005

À chaque événement, trois perspectives : **D** = développeur/application/environnement ; **L** = tllib (fonctionnalités réellement conçues, conditions, opérandes, providers et erreurs) ; **S** = entités, relations, objets et activités du système scientifique TL résultant.

Statuts : **[R]** résultat publié/constat de source ; **[C]** événement choisi pour éprouver le design, non effectué ; **[Hn]** prolongement conditionnel sans validation ; **[CALC]** calcul ordinaire sur des données explicites ; **[N]** non établi scientifiquement ou non vérifié dans le produit. Le document n'affirme pas que S5 a exécuté une fonction TLC-FC, entraîné réellement ses modèles ou généré une Tradition.

### 1.1. Sources consultées

- Manuscrits locaux **`Tradition Learning - main.pdf`** (148 p.) et **`TraditionLearning.pdf`** (748 p.), lus pour les fondements, relations, Évaluation–Régulation, mémoire et interactions ; la théorie ne se réduit pas à une politique RL.
- **Témoin exécuté sans TL :** [06_politique_decision/ETUDE_DETAILLEE.md](../../benchmarks/sans_tl/06_politique_decision/ETUDE_DETAILLEE.md), [chronologie des 40 lignes](../../benchmarks/sans_tl/06_politique_decision/CHRONOLOGIE_COMPLETE.md), [inventaire SHA-256](../../benchmarks/sans_tl/06_politique_decision/FICHIERS_ORIGINAUX_SHA256.md), [périmètre de conservation séparée](../../benchmarks/sans_tl/README.md).
- **Parcours consolidé :** [01_CONSTITUTION](../parcours_systeme_tl/01_CONSTITUTION.md), [02_CONSULTATION](../parcours_systeme_tl/02_CONSULTATION.md) et [03_COMPLEMENT_EXECUTION_CONTINUITE](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md). Ces responsabilités sont déjà décidées **fonctionnellement** ; absence d'API réalisée ≠ absence de conception.
- **Études de conception :** [Maître](../entities/MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Disciple](../entities/DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Communauté](../entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Pratique/Expérience vécue](../objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [relations](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Évaluation–Régulation](../evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [composition/simulation](../INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Tradition](../TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), Cohortes/Générations/Cascade, Cadre pratique, rites et sept dimensions.
- **Autorité contractuelle :** `tllib-specs/main` (manifestes et `contract.json` de features ciblées). **Produit :** `tllib/main` : `README.md`, `docs/v1/PRODUCT-CONTRACT.md`, `ARCHITECTURE.md`, `FOUNDATION-BEFORE-DOMAINS.md` et `NATIVE-RUNTIME-PROVIDERS.md`. Noyau C++20, API Python, runtime/providers explicites ; fonctionnalités scientifiques des domaines pas encore publiées comme V1 conforme.
- Études précédentes : [SIM-001](01_SIMULATION_INTEGRALE_IMMOBILIERE.md), [SIM-002](02_SIMULATION_INTEGRALE_CLASSIFICATION_IMAGES.md), [SIM-003](03_SIMULATION_INTEGRALE_CLUSTERING.md), [SIM-004](04_SIMULATION_INTEGRALE_GENERATION_TRANSFERT_LEARNING.md).

Le benchmark décrit **deux réalisations expérimentales séparées** : l'expérience principale `politique_decision_6e` et une complémentaire `politique_decision_experiment/` ; **elles ne sont pas fusionnées**. Les originaux (scripts, dataset, JSON, paramètres et checkpoints) sont inventoriés, mais **ne figurent pas dans le dépôt** consulté : pas de réexécution ni d'inspection complète des états originaux. Les chiffres qui suivent sont ceux des Markdown vérifiés.

### 1.2. Terrain exact du benchmark sans TL

Environnement fictif d'irrigation/récolte, **sans validité agronomique externe revendiquée** :
- **Observation** `(dry, mature, marker)` avec trois bits, donc **8 états observables**, trois actions `0=attendre`, `1=irriguer`, `2=récolter`, soit **24 couples état–action**.
- **Récompense et transition** [R] : attendre en croissance sèche → rester sec/en croissance, `−0,25` ; irriguer → humide sans avancer la maturité, `−0,20` ; attendre en croissance humide → mûr et sec, `+0,15` ; récolter mûr/humide → `+5,00` ; récolter mûr/sec → `+1,50` ; récolter immature → `−2,00` ; attendre mûr → sec, `−0,50`. Récolte termine l'épisode.
- **Actualisation** `γ=0,92`, choix **du protocole RL**, pas constante TL.
- **Indice parasite** `marker=dry` pendant **les 400 premières transitions** ; après, marqueur indépendant, sans effet causal sur transition physique ni récompense.
- **Données** : **3 200 transitions fixes**, recueillies par **une politique exploratoire uniforme** indépendamment des quatre apprenants ; checkpoints 0, 40, 120, 300, 400, 550, 800, 1 200, 2 000, 3 200.
- **Méthodes** : Q-Learning tabulaire (8×3, α=0,18) ; Expected SARSA (8×3, α=0,18, cible epsilon-greedy ε=0,15 **mais journal collecté hors politique cible**), Dyna-Q (table et modèle empirique, **5 mises à jour simulées supplémentaires par transition réelle**) ; DQN (3→12 tanh→8 tanh→3 sorties, replay, loss Huber, réseau cible).
- **Audit** : l'environnement synthétique possède une politique optimale de référence pour des sondes postérieures ; elle **n'a pas été donnée** aux apprenants. Même journal ≠ exploration individuelle comparée, même nombre de transitions ≠ même budget CPU.

| Mesure historique **sans TL** | 40 | 400 | 550 | 800 | 3 200 |
|---|---:|---:|---:|---:|---:|
| Couples état–action visités (sur 24) | 10 | 12 | 24 | 24 | 24 |
| Contraste de Q dû au marqueur — Q-learning | 0,976 | 4,702 | 1,569 | 0,479 | ~0,00028 |
| Contraste marqueur — Expected SARSA | 0,964 | 4,284 | 1,437 | 0,441 | ~0,00037 |
| Contraste marqueur — Dyna-Q | 1,752 | 6,131 | 0,070 | ~0 | 0 |
| Contraste marqueur — DQN | 0,306 | 1,002 | 0,421 | 0,056 | ~0,008 |
| Accord des actions Q-learning avec la politique d'audit | 0,375 | 0,625 | 1,0 | 1,0 | 1,0 |
| Accord DQN avec la politique d'audit | 0,375 | 0,625 | 0,875 | 1,0 | 1,0 |

Les contrastes et l'accord sont **observables classiques**, pas scores TL, ni quantité de schèmes, ni récompenses réellement récoltées par une politique déployée. L'accord avec une référence sur **huit états** ne suffit pas à démontrer comportement robuste, déploiement sûr ou bénéfice en conditions réelles.

### 1.3. S5, participants, moyens et hypothèses

**Mission [C] :** développer, évaluer, adapter et transmettre progressivement des moyens de prendre des décisions séquentielles dans des environnements évolutifs en tenant compte de leurs conséquences différées. Elle reste ouverte ; le Maître peut ignorer la meilleure politique.

**Problème initial [C] :** découvrir et étudier quelles décisions prendre dans l'environnement synthétique, sans confondre cet environnement avec la Mission, ni les récompenses RL avec les Valeurs TL.

**Avant Constitution :** S5 inexistant ; M0 candidat Maître, C0 collectif candidat, D0/D1 **Apôtres candidats** selon défaut configurable ; A_ext contributeur de ressources/simulateur sans nouvelle entité scientifique. D0 dispose potentiellement de Q-learning, D1 d'Expected SARSA ; D2 (Dyna-Q) et D3 (DQN) peuvent arriver plus tard. Une méthode peut être partagée, remplacée ou associée à plusieurs participants. Les modèles, tables Q, politiques, replay buffers et simulateurs ne sont **pas** des Disciples ni des Maîtres.

**H1 :** maîtrise de M0 et qualification de C0 scientifiquement établies par des preuves inconnues du scénario. **H2 :** D0/D1 admis selon conditions applicables, sans inventer d'Initiation. **H3 :** l'application peut réellement réaliser des interactions/entraînements RL propres à S5 avec provenance, ressources et traces (aucun chiffre de l'étude historique n'est réattribué à S5). **H4 :** D2/D3 et d'autres candidats sont scientifiquement admis lorsqu'une relation de Disciple le requiert. **H5 :** une contribution de D1 obtient reconnaissance scientifique valable ; ce n'est pas établi ici. **H6 :** D1 satisfait les conditions de Maître-relais et peut transmettre à D4, sans promotion par score.

Les événements ci-dessous poursuivent les trajectoires conditionnelles pour examiner le design complet ; **ils n'attestent pas d'apprentissage TL réellement constaté**.

## 2. Parcours événementiel, période initiale

### E01 — Mission et Problème avant Constitution [C]

**D :** exprime la Mission et le premier Problème de choix séquentiel, fournit environnement fictif, observations et actions possibles ; l'application contrôle l'environnement, non tllib. **L :** la Constitution prévoit les six responsabilités : Mission/Problème, ressources, rôles initiaux, Capacités, vérification des conditions scientifiques, mise à disposition, non six appels nécessairement successifs. **S :** pas encore de système scientifiquement en fonctionnement. **Constat :** une « décision de politique » n'est pas la Finalité scientifique TL.

### E02 — Références initiales et ressources [C]

**D :** prépare M0/C0/D0/D1, l'environnement, le journal commun, fonctions `step(state,action)` et d'update des méthodes, trois actions et une gamma. **L :** représente candidats, associations et conditions sans réduire Capacités TL au CPU ou aux opérateurs RL. **S :** candidats seulement ; aucun schème ou Compétence. **Constat :** une politique numérique peut servir une Pratique sans être le Maître.

### E03 — Constitution structurelle de S5 [C]

**D :** demande la mise à disposition du système avec deux Apôtres candidats par défaut. **L :** peut constituer la structure ouverte sans exiger huit objets remplis ni solution connue ; les rôles de référence sont non qualifiés. **S :** S5 identifiable, consultable, complétable ; opération scientifiquement exécutable **non établie**. **Constat :** création informatique de S5 ≠ processus initiatique.

### E04 — Consultation globale avant activités [C]

**D :** demande moyens, état du système, provenance et opérations admissibles. **L :** la Consultation consolidée prévoit état global/ciblé, historique uniquement si conservé, présent/absent/indéterminé/inaccessible/non pertinent, sans mutation cachée. **S :** aucun acquis scientifique produit ; M0 et C0 non qualifiés dans les preuves du scénario. **Constat :** « politique RL définie » n'est pas « tout TL opérationnel ».

### E05 — Qualification initiale M0/C0 [C,H1]

**D :** n'a pas fourni les preuves scientifiques complètes de connaissance non triviale, maîtrise/legitimité, cohésion, transmission, normes collectives et autres conditions applicables. **L :** conserve candidats, conditions non établies ; ne transforme pas l'existence d'une politique optimale du simulateur en maîtrise de M0. **S :** aucun Maître/C0 scientifiquement qualifiés démontrés. **Sous H1 seulement**, parcourir la suite. **Constat :** difficulté de preuve initiale, pas absence de design de Constitution.

### E06 — Initiation de D0/D1 [C,H2]

**D :** associe les moyens des deux algorithmes aux premiers Apôtres candidats. **L :** `TLC-FC-34-TRANSMISSION-LIFECYCLE-034` est `structural_only` ; aucune procédure ni admission scientifique exécutée. **S :** D0/D1 restent candidats dans la trajectoire prouvée ; sous H2, leurs Pratiques peuvent être étudiées. **Constat :** un appel à `fit`/mise à jour TD ne valide pas l'Initiation TL.

### E07 — Définir une Pratique séquentielle sans créer une science supplémentaire [C,H3]

**D :** fournit fonctions `observe`, `act`, `step`, `update`, `reset`, éventuellement `replay` et `plan`, avec leurs signatures, sources et effets ; les algorithmes restent à l'application. **L :** distingue définition de Pratique, adaptation au Disciple, réalisation effective ; port/provider et ressources doivent être explicitement disponibles. **S :** choix d'action et activité informatique peuvent soutenir un Disciple sans attester sa transformation. **Constat :** récompense n'est ni Valeur TL, ni Vertu, ni validation communautaire.

### E08 — Identité de la transition et du signal [C]

**D :** propose l'unité classique (observation, action, récompense, observation suivante, fin d'épisode) et les identifiants de source/temps/version. **L :** doit référencer cet opérande sans inventer un nouvel objet fondamental ; `done` doit éviter de propager un bootstrap vers un état terminal. **S :** cette transition est une donnée d'apprentissage informatique, pas un Message TL reçu par définition. **Constat :** l'absence de provenance d'une transition compromet à la fois l'audit classique et toute évaluation future, sans créer un nouvel objet scientifique.

### E09 — Le journal fixé ne décrit pas la politique de D0 [R]

**D :** explique que les 3 200 transitions historiques furent produites par une **politique uniforme externe**, et non par D0, D1, Dyna-Q ou DQN. **L :** lie séparément « politique collectrice », « politique d'évaluation/target », « politique dérivée du modèle », « politiques éventuellement déployées », sans les assimiler. **S :** une décision consignée dans le journal n'est pas automatiquement une décision prise par D0. **Constat :** danger de faux récit d'agent autonome et de fausse causalité.

### E10 — Calcul explicite d'un retour différé [CALC]

Trajectoire **illustrative conforme aux règles**, depuis (sec, en croissance), en ignorant le marqueur causalement inerte :
1. irriguer : récompense immédiate `−0,20` → humide/en croissance ;
2. attendre : `+0,15` → sec/mûr ;
3. irriguer : `−0,20` → humide/mûr ;
4. récolter : `+5,00` → fin d'épisode.

Retour ordinaire actualisé avec `γ=0,92` : `−0,20 + 0,92×0,15 + 0,92²×(−0,20) + 0,92³×5,00 = 3,66216`. Récolter **immédiatement** avant maturité produit `−2,00`. **Ce retour n'est ni une valeur Q apprise dans S5 ni une formule TL.** Le chiffre ~3,66 apparaît aussi dans les tables historiques pour irriguer en croissance sèche à t=3 200 : la proximité est explicable, mais n'est pas une démonstration de politique optimale en dehors du modèle synthétique.

**D :** peut calculer et vérifier le retour par fonctions ordinaires. **L :** reçoit les étapes de transition et résultats, sans renommer le gamma du RL en principe TL. **S :** aucune Compétence ou Vertu n'est attribuée à D0 sur cette démonstration externe. **Constat :** valeur différée ≠ récompense immédiate ; le sens temporel importe.

### E11 — L'état initial est celui de l'algorithme, pas l'Expérience vécue [R]

**D :** à t=0, tables Q 8×3 initialisées à zéro ; le DQN possède des activations aléatoires non acquises. **L :** sépare état numérique initial, paramètres, disponibilité des ressources, acquis et qualification. **S :** aucun contenu scientifique TL démontré. **Constat :** une valeur initiale n'est pas un schème appris.

### E12 — À 40 transitions : pénalité de récolte prématurée [R]

**D :** dans l'étude sans TL, sur l'état sec/en croissance/marker=1, Q-Learning donne environ attendre `−0,04`, irriguer `−0,01`, récolter `−1,26`. **L :** peut consulter une sonde si elle a été calculée **par S5** ; ici, elle reste référence historique. **S :** un lien représentationnel avec la conséquence négative devient plausible dans l'algorithme, pas une Valeur TL inférée. **Constat :** une politique exploratoire peut produire des erreurs formatrices pour un algorithme sans que ce soit une Initiation TL.

### E13 — À 120 transitions : anticipation positive [R]

**D :** le Q-Learning historique donne attendre `0,04`, irriguer `0,65`, récolter `−1,39` sur le même état. **L :** distingue récompense reçue, retour estimé, politique dérivée et action effectivement choisie. **S :** un contenu « une irrigation coûteuse peut aider plus tard » est une régularité représentationnelle possible, **pas** une Compétence TL certifiée. **Constat :** décision séquentielle ne se réduit pas à classer les actions d'après leur seule récompense immédiate.

### E14 — Les quatre méthodes ne partagent pas le même budget de calcul [R]

**D :** toutes voient le même journal, mais Dyna-Q exécute 5 mises à jour simulées supplémentaires par transition, DQN utilise replay et réseau cible, Expected SARSA une cible epsilon-greedy distincte de la collecte uniforme. **L :** doit garder moyens/algorithmes/coûts séparés, et ne pas prétendre une comparaison à budget d'entraînement identique. **S :** aucun progrès TL commun n'est déduit d'une même quantité d'observations. **Constat :** comparabilité de données ≠ comparabilité de coût, ni équivalence de Pratiques scientifiques.


## 3. Période de confusion, intervention et réorganisation

### E15 — Expected SARSA ici est hors politique de collecte [R]

**D :** la politique qui a collecté les transitions choisit uniformément les actions ; Expected SARSA apprend en utilisant une espérance sous une politique cible ε-greedy de ε=0,15. **L :** doit enregistrer les deux références de politique distinctes : comportement de collecte et cible de mise à jour. **S :** D1 ne peut revendiquer avoir vécu ces 3 200 décisions comme ses propres choix scientifiques. **Constat :** **un RL off-policy ne doit pas être rebaptisé apprentissage interactif de D1**, même si les valeurs Q évoluent.

### E16 — Dyna-Q : simulation interne n'est pas deuxième vie scientifique [R,C]

**D :** Dyna-Q maintient un modèle empirique de transitions et de récompenses et effectue cinq étapes de planification simulée après chaque transition collectée. **L :** si une Pratique le mobilise, elle doit distinguer transition observée et transition échantillonnée **dans le modèle**, sans les compter comme deux interactions physiques. **S :** aucune nouvelle Expérience vécue TL, ni nouvelle Cohorte ou génération, n'est créée par une mise à jour planifiée. **Constat :** « simulation numérique » ≠ « activité scientifique TL effectivement accomplie », surtout si le modèle empirique est imparfait.

### E17 — DQN : activations internes et sortie Q distinctes [R]

**D :** le témoin DQN emploie entrée 3, couches cachées 12 et 8, sortie 3 valeurs Q ; replay et réseau cible restent des ressources classiques. **L :** un provider peut rendre accessibles sorties, paramètres et sondes si ces éléments existent ; aucune extraction canonique des schèmes. **S :** un motif relatif à l'humidité ou à la maturité pourrait être distribué ; une activation n'est pas automatiquement un acquis scientifique. **Constat :** le DQN n'est pas une entité nouvelle, et son « réseau cible » n'est pas un Maître TL.

### E18 — À 400 : les observations contradictoires du marqueur sont absentes [R]

**D :** le marqueur vaut toujours dry pendant la première tranche ; les quatre états où il le contredit ne sont **jamais rencontrés** à ce stade. **L :** consulte les états visités et non visités, sans déduire du défaut zéro une « preuve d'absence de schème ». **S :** D0 et D1 ne peuvent être déclarés experts des contextes non observés. **Constat :** une différence Q entre état rencontré et état initialisé par défaut peut **mimer un faux biais acquis** ; l'inférence doit distinguer absence de données et représentation effectivement apprise.

### E19 — À 400 : forte sensibilité de Q au marqueur [R]

**D :** le témoin donne un contraste de marqueur 4,702 pour Q-learning, 4,284 pour Expected SARSA, 6,131 pour Dyna-Q et 1,002 pour DQN. Les méthodes ont des états et budgets différents. **L :** ces contrastes sont **historiques sans TL** ; aucun opérateur d'Évaluation–Régulation TL n'est invoqué par un tableau de mesures importées. **S :** une sensibilité au marqueur est observée dans la sortie des méthodes, mais les schèmes précis et leurs causes ne sont pas exhaustivement déterminés. **Constat :** « marqueur trompeur appris » serait une formulation trop affirmative pour les cellules non visitées.

### E20 — Après la 400e transition : arrivée des états auparavant impossibles [R,C]

**D :** les données suivantes rendent marker indépendant de dry. Au checkpoint 550, le témoin a visité **8 états et 24 couples état–action** au lieu de 4 et 12. **L :** le Complément peut rendre de nouvelles observations disponibles sans recréer S5, en conservant leur ordre et les politiques qui les ont produites. **S :** les activités des Disciples peuvent s'adapter, ne pas changer ou empirer, selon leurs ressources ; aucune maturité TL proclamée. **Constat :** changement du support observé est un facteur explicatif concurrent de toute intervention scientifique de M0.

### E21 — À 550 et 800 : quatre trajectoires de contraste différentes [R]

**D :** entre 400 et 550, Q-learning descend de 4,702 à 1,569, Expected SARSA de 4,284 à 1,437, Dyna-Q de 6,131 à 0,070, DQN de 1,002 à 0,421 ; à 800 leurs contrastes deviennent respectivement 0,479, 0,441, proche de 0, 0,056. **L :** sépare versions de modèles, modèles empiriques, actions imaginées et données réelles. **S :** D0/D1 n'ont pas automatiquement été « guidés » ni « transformés » parce que le signal parasite cesse d'influencer l'action. **Constat :** avec Dyna-Q, **cinq opérations supplémentaires de planification** empêchent toute attribution d'un apprentissage plus rapide à une meilleure transmission TL.

### E22 — À 800, l'accord d'action n'est pas un retour de déploiement [R]

**D :** les tableaux publiés montrent l'accord avec la politique optimale **du simulateur** égal à 1,0 sur les huit états pour les quatre méthodes à t=800. Aucune politique n'a été déployée en boucle dans cette expérience à la place de la politique collectrice uniforme. **L :** doit distinguer score d'audit statique, valeur Q, rendement réel d'épisodes nouveaux et validation TL. **S :** même une politique parfaite sur ces huit états au sens du contrôle **n'établit pas une Compétence TL**, l'équité ou la sûreté. **Constat :** un pourcentage d'accord ne prouve ni succès d'une Mission ouverte ni qualité hors environnement synthétique.

### E23 — Le DQN conserve une sensibilité interne au marqueur [R]

**D :** à t=3 200, la première couche cachée répond encore au changement de marker avec norme ~0,664, seconde ~0,080, alors que l'écart des valeurs Q n'est plus que ~0,008. **L :** peut relier ces observables, mais pas les sommer ou convertir des normes d'activations en nombre de schèmes. **S :** des contenus représentationnels peuvent être présents à un niveau et peu mobilisés en sortie. **Constat :** « la politique est devenue indépendante du marqueur » concerne cette sonde de sortie, **pas** une preuve d'effacement interne total ni une maîtrise TL.

### E24 — M0 propose une enquête, mais ignore encore la meilleure politique [C,H1]

**D :** rend accessibles à M0 les observables temporels (pré/post 400), visites d'états et sondes, sans lui donner automatiquement la politique optimale calculée par l'environnement. **L :** peut associer Message/Discours et une proposition de Pratique à leurs ressources, mais `TLC-FC-34-TRANSMISSION-LIFECYCLE-053` reste `structural_only`. **S :** M0 sous H1 suggère d'isoler la variation du marqueur à humidité/maturité constantes et d'examiner les actions réellement possibles. **Constat :** une proposition utile peut être formulée sans prédire la solution ni exécuter le Guidage scientifique complet.

### E25 — D0 accepte une sonde, D1 poursuit d'abord son évaluation [C,H2]

**D :** prépare deux appels possibles, l'un à une fonction de sonde sur la table Q, l'autre aux règles d'évaluation de la politique cible. **L :** distingue émission, réception, acceptation/refus, invocation de Pratique, sortie et examen d'acquisition ; aucune propagation automatique des effets d'un Disciple à l'autre. **S :** D0 et D1 peuvent réagir différemment, poursuivre en parallèle et changer d'avis. **Constat :** pas de synchronisation artificielle des sept phases TL sur les checkpoints du RL.

### E26 — Sonde concrète : garder dry et mature, inverser marker [C]

**D :** fournit une fonction ordinaire `compare_q(model, (dry,mature,0), (dry,mature,1))` renvoyant les trois valeurs Q par état, différences vectorielles et éventuellement actions greedy. Les entrées et sorties sont de simples tableaux ; les valeurs réelles **de S5** restent inconnues. **L :** lier fonction/référence, opérandes, version et provenance à la Pratique ; pas de nouveau handler scientifique TLC-FC par fonction. **S :** une variation de Q observée est un signal de travail informatique, pas la preuve qu'un Message a été assimilé. **Constat :** opérateur de sonde réutilisable techniquement ; le raccord scientifique doit rester distinct.

### E27 — Évaluation–Régulation : résultat, diagnostic, décision et effet [C]

**D :** fournit contrastes, visites d'états, accord d'audit, coûts d'actions et retours simulés, mais ni toutes les sources, ni pondérations ni preuves TL requises. **L :** applique la distinction IV-01/IV-03 : observation/mesure, évaluation, diagnostic, décision habilitée, intervention, effet ; `18-011/013`, `34-091/098` ne peuvent être exécutés sans leurs opérandes. **S :** la Communauté pourrait discuter un résultat, mais pas consacrer D0 Maître ou déclarer une Vertu par `probe_action_agreement=1`. **Constat :** récompense, coût, Valeur TL et note de Validation scientifique ne sont **pas interchangeables**.

### E28 — L'environnement réel ne se laisse pas annuler par un rollback TL [C]

**D :** l'application **simule** une décision `récolter` avant maturité, dont la conséquence est `−2` et la fin de l'épisode. Cette action, si elle est effectivement appliquée à un environnement externe, peut produire un effet irréversible (dans ce benchmark seulement, fin d'épisode). **L :** le runtime n'impose aucun rollback de ressources externes, aucune garantie de sécurité ou de contrôle de l'environnement et aucun « bouton annuler » scientifique universel. **S :** un épisode terminé ne prouve pas réussite/échec du Disciple scientifique ; responsabilité, autorité et prévention des actions dangereuses relèvent des conditions de l'application. **Constat :** dans une décision séquentielle, **l'effet d'action peut modifier les futures observations**, ce qui rend plus important le contrôle avant exécution que dans la classification passive.


## 4. Vie collective, patrimoine et continuation

### E29 — D2 arrive avec Dyna-Q ; D3 arrive avec DQN [C,H4]

**D :** complète S5 en proposant D2/D3, et associe à l'un un modèle empirique de transitions/planification, à l'autre un DQN avec replay/réseau cible. **L :** Complément dynamique du système existant, sans nouvelle Constitution ; admissions sous H4, jamais issues de l'instanciation d'algorithmes. **S :** deux nouveaux Disciples potentiels aux moyens différents, non deux nouveaux objets fondamentaux. **Constat :** plusieurs types de politiques et d'états de modèles doivent coexister, sans spécialiser les Disciples par famille.

### E30 — Dyna-Q représente deux sources de connaissance informatique différentes [R,C]

**D :** l'étude historique rapporte que l'action irriguer dans l'état sec/en croissance/marqueur présent a été vue **151 fois** ; après elle, le marqueur de l'état suivant vaut 0 dans **90** occurrences et 1 dans **61**. La dynamique physique « irriguer rend humide » est stable, le marqueur peut varier. **L :** doit distinguer comptes observés et contenu simulé ultérieurement à partir du modèle empirique, et conserver leur état/version. **S :** ces données peuvent soutenir des schèmes représentationnels sur la dynamique, sans prouver une Compétence ou une Expérience vécue du Disciple. **Constat :** un modèle de transitions et une table de valeurs sont deux supports informatiques distincts, **pas deux nouveaux objets TL**.

### E31 — D2 transmet une fonction de planification, pas une Génération [C,H4]

**D :** D2 partage avec D0 une fonction de sélection de transitions du modèle empirique et de mise à jour Q, avec dépendances et provenance des transitions réelles. **L :** peut associer le contenu à une Pratique disponible, mais n'inscrit pas un nouvel opérateur TLC-FC scientifique pour chaque callback ni ne suppose la compatibilité entre table et réseau neuronal. **S :** l'assistance entre Disciples n'implique ni promotion de D2 ni acquisition automatique de D0. **Constat :** fonctionnalité de partage conçue ; adaptation de signature, validation des opérandes et autorité scientifiques restent des raccords d'implémentation.

### E32 — Le modèle empirique de Dyna-Q peut se tromper [C]

**D :** un modèle issu du premier régime peut ne pas connaître les combinaisons marker≠dry ; planifier sur ce modèle avant mise à jour peut propager des valeurs biaisées, même si chaque mise à jour numérique est correcte. **L :** ne transforme pas les transitions simulées en observations du monde ; doit permettre de retrouver quel modèle et quelle population d'observations les ont générées. **S :** erreur de représentation, Guidage éventuellement utile, et réexamen sont possibles, sans diagnostic TL automatique. **Constat :** une **simulation d'environnement** ne garantit ni vérité ni apprentissage scientifique effectif, et son influence sur Q demande une provenance explicite.

### E33 — Désaccord communautaire : politique recommandée et décision scientifique [C,H1,H4]

**D :** D0 veut choisir l'action au plus grand Q ; D1 préfère une exploration epsilon-greedy pour certains travaux ; D3 demande une vérification de sûreté des actions hors distribution ; A_ext fournit les règles de l'environnement. **L :** conserve les avis, droits, sources et objets concernés sans réduire une décision habilitée de C0 à `argmax Q`, ni convertir un vote sans conditions en Validation. **S :** la Communauté candidate peut examiner les propositions sous H1, mais sa décision scientifique n'est pas obtenue par le seul tableau RL. **Constat :** **le mot « décision » désigne deux activités différentes** : sélection d'action par politique informatique et évaluation/régulation par une Communauté TL.

### E34 — Cohorte K0 candidate, et relations simultanées [C,H4]

**D :** regroupe D0/D1/D2/D3 pour discuter des stratégies, avec périodes et participations possiblement chevauchantes. **L :** Cohorte candidate représentée par références à des Disciples, non par les huit états de l'environnement, les trois actions ou les « agents » numériques. `TLC-FC-16-COHORT-001` est `structural_only` ; des réserves subsistent sur le profil mathématique. **S :** K0 n'est pas qualifiée scientifiquement par l'inscription de quatre noms ; Générations ne se déduisent pas des checkpoints. **Constat :** cohabitation des participants, politiques et ressources n'implique pas cohésion de Cohorte.

### E35 — Production de D1 : une fonction et un protocole d'audit [C,H5]

**D :** D1 produit une Pratique candidate combinant sonde marker/dry, comptage de visites, audit de politique hors apprentissage et séparation des transitions simulées/réelles. **L :** références vers fonction, données, versions, auteur, contrôles et résultats ; une reconnaissance habilitée serait nécessaire à la qualification d'Artefact. **S :** sous H5 uniquement, une révision pourrait devenir un Artefact reconnu puis entrer éventuellement dans un corpus/Livre sacré ; **aucune Tradition n'est engendrée** par le seul fichier. **Constat :** Artefact, validation communautaire, livre/corpus et Tradition doivent demeurer des phénomènes distincts.

### E36 — Cadre pratique, activités répétées et rites [C]

**D :** configure environnement synthétique, journal, générateur de transitions, tables, réseau DQN, buffers et sondes ; les contrôles reviennent à chaque checkpoint, certains sont sollicités après une activité. **L :** Cadre pratique organise les moyens de plusieurs Pratiques ; l'Exécution peut être globale, orientée ou ciblée, avec occasions internes documentées ; répétition ≠ rituel scientifique automatiquement effectué. **S :** aucune ritualisation établie ni nouvelle Vertu née du simple rythme des essais. **Constat :** les reprises et déclenchements ne doivent pas appliquer plusieurs fois une action externe ni confondre expérience simulée et activité TL.

### E37 — D1 pourrait devenir autonome sans être Maître [C,H6]

**D :** constate une capacité informatique de D1 à proposer des tests, choisir des politiques et évaluer un système RL ; les preuves de maîtrise et transmission scientifiques restent absentes. **L :** autonomie du travail informatique ≠ statut scientifique ; `34-108` est `structural_only` pour la propagation générationnelle. **S :** D1 demeure candidat Maître-relais ; **sous H6 seulement**, il peut être suivi comme M1, même acteur, rôle supplémentaire. **Constat :** produire de meilleures actions ou savoir faire tourner Dyna-Q n'autorise aucune promotion TL.

### E38 — Filiation, Générations, Cascades et branches [H4,H6]

**D :** un nouveau candidat D4 reçoit sous H6 de M1 des contenus, moyens de sonde, principes ou Pratiques, et peut utiliser un algorithme différent. **L :** distingue filiation scientifique M0→D1/M1→D4, Cohortes, changements de ressource, groupes de politiques et **Génération** selon ses conditions. Le domaine Cascade conserve ses réserves de mathématiques partiellement construites. **S :** branches concurrentes de travaux (approche tabulaire, simulation Dyna, DQN) peuvent coexister ; elles ne sont ni branches reconnues de Tradition ni Cascades validées par défaut. **Constat :** la profondeur d'un arbre de décisions n'est pas la profondeur d'une lignée TL.

### E39 — Concurrence, interruption et effet extérieur indéterminé [C]

**D :** deux participants consultent/modifient un `R_shared` (table Q ou replay partagé) ; une action d'environnement ou une écriture peut avoir eu lieu avant qu'un provider ne signale erreur/délai. **L :** runtime documenté synchrone, providers explicites, garde de concurrence selon propriétés déclarées ; après effet externe possible, `OUTCOME_INDETERMINATE`, aucun rollback/retry aveugle. Le propriétaire de l'environnement doit réconcilier état réel, transition, action et éventuelles récompenses avant une reprise. **S :** ni double décision, ni double Pratique, ni double Compétence, ni succès TL fictifs ne doivent être écrits dans l'histoire. **Constat :** en décision séquentielle l'ordre des effets change les observations futures ; l'idempotence logique d'une requête n'efface pas une récolte déjà effectuée.

### E40 — S5 continue ; un autre S6 peut réutiliser des ressources ou une Tradition accessible [C]

**D :** poursuit S5 avec des variations d'environnement, d'autres travaux ou de nouveaux participants sans recréer les rôles historiques ; peut constituer indépendamment S6 pour un autre problème en réutilisant une politique, des tests ou une Tradition **seulement si elle est effectivement constituée et accessible**. **L :** distingue Complément de S5, nouvelle Exécution, reprise informatique, continuation scientifique du même S5 et réutilisation d'héritage dans S6 ; le format `.tl` n'est pas une norme de sauvegarde prête. **S :** identités/relations réellement établies de S5 conservées ; aucune migration automatique de Maître, Disciples, acquis ou Tradition vers S6. **Constat :** **la sixième simulation future** sur les représentations sera **une étude documentaire indépendante**, pas nécessairement ce système S6 réutilisateur.

## 5. État final de S5 : établi, simulé, conditionnel et absent

| Sujet | État exact à l'issue de l'épreuve |
|---|---|
| Mission/Problème | [C] définis ; S5 structurellement constituable/consultable |
| M0 et C0 | [N] qualifications non démontrées ; H1 pour la suite |
| D0/D1 | [C] deux Apôtres candidats ; H2 pour les admissions |
| D2/D3/D4 | [C] candidats ultérieurs ; H4 pour admission si nécessaire |
| Ressources Q-learning/Expected SARSA/Dyna-Q/DQN | [R] méthodes et résultats documentés **sans TL** ; [H3] ressources propres à S5 supposées exécutables, pas testées ici |
| Journal fixe 3 200 transitions | [R] collecte historique par politique exploratoire uniforme, non par les Disciples |
| Visites état–action | [R] 12/24 à t=400, 24/24 à t=550 dans le témoin |
| Contrastes marker et accord avec politique d'audit | [R] observables historiques sans TL ; **aucun score S5 produit** |
| Retour `3,66216` | [CALC] calcul ordinaire illustratif à 4 décisions, non valeur Q issue d'un entraînement |
| Schèmes et Expérience vécue des Disciples | [N] pas d'inventaire ou d'acquisition TL prouvés |
| Message, Principes, Valeurs, Vertus, Capacités, Compétences, Pratique | [C] représentations/activités à distinguer ; aucun effet scientifique obtenu par la seule simulation |
| ER et décisions de C0 | [N] opérandes/évaluateurs/seuils manquants, aucune Validation ou régulation TL effective |
| K0 et activités communautaires | [C] collectif/candidature cohérente ; qualification scientifique non démontrée |
| Contribution/Artefact de D1 | [C] contenu proposé ; reconnaissance **seulement H5** |
| M1, filiation, Génération, Cascade | [H6,H4] trajectoires conditionnelles ; aucune promotion/génération validée |
| Tradition développée | [N] non établie |
| Suspension/reprise du système | [C] scénario de test ; non exécuté dans tllib |
| Robustesse, équité, efficacité TL | [N] **aucun gain ou coût TL comparatif mesuré** |

La simulation démontre **la possibilité de mettre à l'épreuve les frontières fonctionnelles du design**, pas la naissance réelle d'un système scientifiquement actif. Aucune prédiction ou politique S5 n'a été calculée ici ; les valeurs [R] viennent uniquement du benchmark historique exécuté **sans TL**.
