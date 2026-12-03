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


## 6. Couverture TL : trois entités, huit objets et trente types de relations

Cette matrice indique **les situations où chaque type a été examiné**, et non des instances qualifiées. Le catalogue 30 est établi dans [RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md) ; les six Entité–Entité et les vingt-quatre Entité–Objet possèdent **des compositions différentes**, non une classe « relation » uniforme réalisant tout.

### 6.1. Huit objets et 24 relations Entité–Objet

| Objet scientifique TL | Maître–Objet | Disciple–Objet | Communauté–Objet |
|---|---|---|---|
| **Message** | M0 propose la sonde `marker` (E24) et peut recourir à un Discours | D0/D1 acceptent/reçoivent différemment la proposition (E25) | C0 peut examiner les propositions, sans réception ou reconnaissance automatique |
| **Principes** | M0 peut expliciter un lien contextuel action→conséquence différée, si scientifiquement admissible | Les relations observées récompense/transition ne deviennent pas automatiquement des Principes scientifiques TL | C0 peut examiner une proposition sans la déclarer loi générale |
| **Valeurs** | Orientations scientifiques de M0 à qualifier | Récompense RL et maximisation de retour ≠ Valeur du Disciple | C0 possède une problématique propre de valeurs partagées ; `reward=+5` n'en donne pas la mesure |
| **Vertus** | Exemplarité de M0 relève de sa constitution scientifique | Refuser une action risquée une seule fois ≠ Vertu acquise | Appréciation collective de dispositions selon conditions, pas score d'accord |
| **Capacités** | Conditions de transmission et d'intervention du Maître | CPU, Q-table, replay et aptitude du policy `act()` ne constituent pas automatiquement des Capacités TL | Capacité scientifique collective ≠ nombre de modèles RL |
| **Compétences** | Maîtrise scientifique de M0 non déduite de l'optimum du simulateur | Accord avec politique d'audit=1 ≠ Compétence scientifiquement reconnue | Validation/Compétence demandent des preuves et opérateurs adéquats |
| **Pratique** | M0 peut proposer une investigation des états opposés | Apprentissage tabulaire, Dyna, DQN, sonde et évaluation classique mobilisés distinctement | C0 peut coordonner ou examiner des Pratiques si habilitée |
| **Expérience vécue** | Acquis antérieurs de M0 seulement s'ils sont établis | Représentations de coûts/retours/transitions peuvent être acquises ; tables Q/états du réseau ne suffisent pas à l'Expérience vécue TL | Mémoire collective et transmission vivante ≠ concaténation de replay buffers |

**Total 24 relations Entité–Objet :** trois colonnes pour chaque objet ; les entités scientifiques ont les mêmes types de rattachement mais pas les mêmes opérations. **Aucune ligne n'est un calcul scientifique TL accompli.** Les schèmes restent des contenus représentationnels internes possibles, fiables ou trompeurs, parfois distribués, non un neuvième objet ni des cellules individuelles de Q.

### 6.2. Six relations Entité–Entité

| Type exact | Épisode S5 | Condition / risque |
|---|---|---|
| **Maître–Disciple** | M0 propose à D0/D1 ; M1→D4 sous H6 | Admission/maîtrise sous H1/H2/H4/H6 ; émission de sonde ≠ Guidage valide |
| **Maître–plusieurs Disciples** | Même proposition M0 à D0 et D1, réactions divergentes | Relation collective spécifique, ni somme de deux M–D ni Cohorte automatique |
| **Maître–Maître** | M0 et D1/M1 sous H6 | Relations possibles entre Maîtres qualifiés, pas entre deux algorithmes tabulaires |
| **Disciple–Disciple** | D2 transmet une fonction de planification à D0 | Intervention entre pairs ≠ promotion ou filiation |
| **Maître–Communauté** | M0 peut participer à l'examen des propositions | Son avis ≠ Validation communautaire automatique |
| **Disciple–Communauté** | D1 propose une contribution ; D3 conteste une politique | Contribution et reconnaissance restent deux opérations distinctes |

**Total catalogue examiné : 6 + 24 = 30 types.** Le scénario n'a pas établi 30 instances relationnelles scientifiques. Une « politique multiagents » serait un autre outil informatique possible, **pas une création d'une quatrième entité TL**.

## 7. Sept phases scientifiques, sept dimensions et compléments

### 7.1. Phases, distinctes des checkpoints et épisodes

| Phase TL | Épreuve dans S5 | Statut |
|---|---|---|
| **Initiation** | E05–E06 : M0/C0 et Apôtres candidats | Contrat `34-034 structural_only`, admission H2 uniquement |
| **Imprégnation** | E07–E19 : exposition aux transitions, propositions, données historiques | Ni état visité ni table remplie ne démontre Imprégnation scientifique |
| **Guidage** | E24–E26 : enquête proposée et réactions divergentes | Contrat `34-053 structural_only`, effet scientifique non exécuté |
| **Incorporation** | E10–E23 : exercice de Pratiques, valeurs Q, modèles de transition | Apprentissage ML ordinaire possible, transformation TL non déduite |
| **Intégration** | E20–E32 : articulation de représentations et contexte, mémoire d'activité | Schèmes et Expérience vécue scientifiquement intégrés non attestés |
| **Validation** | E27, E33, E35 : mesure, jugement, contribution candidate | Contrats conditionnels, preuves manquantes, H5 pour Artefact |
| **Autonomisation** | E37–E38 : autonomie et éventuel M1 | H6 uniquement, pas de promotion depuis reward/accuracy |

**Les épisodes d'un environnement RL ne sont pas les sept phases TL.** Les phases ne sont pas un calendrier obligatoire par tranche de 400 transitions ni un entraînement commun à toutes les Cohortes.

### 7.2. Sept dimensions complémentaires

| Dimension | Épreuve sur politique séquentielle | Limite |
|---|---|---|
| **Temporalité** | Transition t→t+1, retard de récompense, checkpoints, interventions et filiation | Temps RL des pas, durée de la Mission et temps générationnel distincts |
| **Mémoire** | Replay buffer, tables, modèle Dyna, logs et états d'activité | Buffer d'expérience RL ≠ Mémoire scientifique ou Expérience vécue du Disciple |
| **Contexte** | Régime marker=dry puis indépendant ; validité locale des politiques | « Politique optimale » pour huit états synthétiques ≠ Principe universel |
| **Culture** | Dialogue sur critères, droits de décision, fidélité et héritage des Pratiques | Valeur de reward et adoption par les pairs ≠ fidélité culturelle TL |
| **Identité** | D1 continue malgré changement de méthode/rôle éventuel | Même Q-table partagée ≠ même Disciple ; nom d'action ≠ identité |
| **Réflexivité** | Comparaison entre actions prédites, visites et conséquences, réexamen d'une proposition | Mettre à jour TD/error n'est pas automatiquement Réflexivité TL |
| **Finalité** | Mission ouverte, évolution de l'environnement et nouveaux travaux | Maximiser la récompense de cet épisode n'est pas résoudre toute la Mission |

### 7.3. Autres mécanismes

| Domaine | Épreuve | Verdict strict |
|---|---|---|
| **Cohortes** | K0 avec quatre Disciples candidats | Pas de Cohorte scientifiquement qualifiée ; relations non synchronisées |
| **Générations et Cascade** | M0→D1/M1→D4 sous H6 | Filiations conditionnelles ; pas de Génération ni Cascade reconnue |
| **Artefact et Livre sacré** | Fonction d'audit, méthode de sonde, révision versionnée | Contribution ≠ Artefact reconnu (H5) ≠ Tradition |
| **Cadre pratique** | Environnement, politiques, modèle Dyna, fonctions de sonde, coûts | Organisation des Pratiques sans nouvelle entité |
| **Rites et ritualisation** | Appels répétitifs aux diagnostics après checkpoints | Rappel/épisode/`reset()` n'est pas un rite scientifique |
| **Interactions et composition** | Environnement, données et modèles couplés, providers séparés | Simuler un futur état dans Dyna n'est pas exécuter une relation TL |
| **Évaluation–Régulation** | Mesures de politique, retour, coût, sécurité, débat de C0 | Aucune agrégation scientifique TL fabriquée depuis les récompenses |
| **Robustesse et biais** | Marker parasite, états inobservés, politique hors distribution | Aucune supériorité TL ou sécurité universelle démontrée |
| **Équité** | Plusieurs participants et sources de jugement | Pas de métrique ou résultat d'équité scientifiquement établi |
| **Efficacité des ressources** | Dyna 5 plans/transitions, DQN replay, tabulaires légers | Aucun coût CPU/énergie mémoire comparatif TL mesuré |
| **Continuité** | Interruption, concurrence, environnement externe, S5 conservé et S6 possible | Infrastructure et décisions fonctionnelles prévues ; pas de conformité scientifique exécutée |

## 8. Contrats normatifs : structure, conditions et interdits

Statuts **vérifiés dans les manifestes** de `tllib-specs/main/handoff/features/`. L'exécution contractuellement admissible **n'implique pas** qu'un handler correspondant soit présent dans le produit `tllib/main`.

| Contrat | Statut d'exécution | Incidence sur SIM-005 |
|---|---|---|
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-034` | `structural_only` | Initiation non exécutable avec sa seule signature |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-053` | `structural_only` | Famille de Guidage représentable ; pas d'opérateur d'investigation ou politique RL créé arbitrairement |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-061` | `structural_only` | Feedback causal non calculable sans les opérateurs et moyens requis |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-091` | `conditionally_executable` | Validation exige évaluateurs, poids, mesures et reconnaissance applicables |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-098` | `conditionally_executable` | Verdict final sous double condition de seuil pertinent, non fourni |
| `TLC-FC-34-TRANSMISSION-LIFECYCLE-108` | `structural_only` | Propagation intergénérationnelle non réalisée dans cette simulation |
| `TLC-FC-18-EVALUATION-011` | `conditionally_executable` | Agrégation des pairs refuse ensemble admissible vide |
| `TLC-FC-18-EVALUATION-013` | `conditionally_executable` | Agrégation multisource exige quatre sources et contraintes applicables |
| `TLC-FC-19-REGULATION-005` | `conditionally_executable` | Résultat de correction sous conditions, **pas** application automatique à une politique ou Q-table |
| `TLC-FC-16-COHORT-001` | `structural_only` | Profil de Cohorte reste partiellement défini, non inventé depuis groupes de RL |
| `TLC-FC-25-CULTURE-007` | `conditionally_executable` | Fidélité culturelle requiert les quatre catégories de preuves applicables |

La bibliothèque possède un runtime C++20, des providers/registries explicites et des mécanismes de concurrence/cancellation, **mais aucun provider scientifique par défaut n'est enregistré dans l'infrastructure commune** ; les domaines complets restent à implémenter et tester. Les fonctions `step` et `update` sont des moyens **ordinaires** de l'application, pas des handlers TLC-FC reconnus par leur seul nom.

**Réalité contraignante :** sans H1/H2, S5 ne dispose pas d'une première interaction TL scientifiquement qualifiée démontrée. Même sous ces hypothèses, la reconnaissance d'acquis et les générations ne sont pas obtenues ; la matrice de couverture ci-dessus n'est pas une matrice de tests passés.

## 9. Registre des constats propres à SIM-005

**Chaque constat est qualifié après relecture des décisions de conception et des contrats.** « Risque » ne signifie pas contradiction démontrée ; « opération non exécutable » peut résulter d'un contrat scientifique structurel intentionnel.

| ID | Fait ou risque mis en évidence | Qualification exacte | Vérification ou correction minimale justifiée |
|---|---|---|---|
| **SIM5-F01** | Récompense RL, valeur Q et retour actualisé pourraient être confondus avec les **Valeurs** scientifiques TL | **Risque de contresens scientifique** déjà prévenu par les définitions, pas contradiction du design | Typage et restitution séparés des métriques RL et objets TL ; aucune Valeur auto-calculée depuis `reward` |
| **SIM5-F02** | `argmax Q` ou choix de politique pourrait être confondu avec une décision habilitée de la Communauté C0 | **Frontière entre décision informatique et décision scientifique** | Séparer opérateur d'action/politique et processus communautaire ER ; droits et preuve de décision |
| **SIM5-F03** | Les quatre modèles ont appris sur **un journal uniforme externe**, pas chacun sur ses propres décisions interactives | **Provenance des trajectoires / défaut de conclusion possible** | Conserver politique comportementale, politique cible, politique évaluée et activité de déploiement distinctes |
| **SIM5-F04** | Expected SARSA emploie une cible ε-greedy alors que le comportement collecteur est uniforme | **Précision expérimentale nécessaire**, off-policy explicitement documenté | Ne pas annoncer un SARSA ordinaire on-policy ; définir les ports de probabilités/espérance selon la méthode |
| **SIM5-F05** | Dyna-Q effectue cinq mises à jour à partir de transitions **simulées** pour chaque transition réelle | **Confusion de provenances et de notion de Simulation** | Distinguer modèle empirique, échantillons simulés, traces réelles et activités TL ; ne pas compter des observations inventées |
| **SIM5-F06** | Même nombre de transitions ≠ même quantité de calculs/optimisations pour tabulaires, Dyna-Q et DQN | **Comparabilité empirique insuffisante** | Mesurer opérations, coût CPU/mémoire/latence/énergie par méthode ; éviter toute « efficience TL » présumée |
| **SIM5-F07** | À t=400, quatre états contradictoires marker≠dry et 12 couples état–action sont absents | **Limite de couverture causant une interprétation biaisée des sondes** | Distinguer non visité, valeur par défaut, valeur apprise, version de ressource et état interpolé |
| **SIM5-F08** | Le contraste marker s'effondre après t=400 lorsque les nouveaux états apparaissent **sans TL** | **Fausse causalité possible** | Isoler effets du changement de données, planification Dyna, modèle cible et interventions TL |
| **SIM5-F09** | Accord avec politique optimale **du simulateur sur huit états** peut être pris pour une politique sûre et efficace en environnement ouvert | **Risque de survalidation** | Tester retours en ligne et robustesse hors régime, sans réutiliser la référence optimale pendant le fit |
| **SIM5-F10** | Tables Q, activations DQN, replay buffers et écarts de sondes ne dénombrent ni Compétences ni schèmes | **Frontière de représentation scientifique** | Observabilité optionnelle par provider ; ne pas créer de neuvième objet ni de cellule Q « schème » |
| **SIM5-F11** | Interfaces RL varient : `reset/step/update/plan/act`, état terminal, replay, modèle probabiliste, politique cible | **Raccord technique à réaliser**, pas nouvel opérateur TL | Ports, types et contrats de ressources adaptés aux méthodes, y compris conséquences terminales |
| **SIM5-F12** | Une action réelle peut modifier l'environnement irréversiblement avant qu'un provider ne retourne une issue | **Risque d'effets externes et de sûreté**, plus critique qu'en lecture passive | Autorité d'action, préconditions, rapprochement après `OUTCOME_INDETERMINATE`, pas de retry ni rollback fictifs |
| **SIM5-F13** | Une table Q/replay mutable partagée crée des versions incompatibles et de faux auteurs d'apprentissage | **Concurrence/provenance** | Détection/refus des mutations incompatibles, snapshots/versions d'activités et attribution correcte |
| **SIM5-F14** | Initiation, Guidage et propagation générationnelle restent structurels ; évaluations conditionnelles sans opérandes complets | **Frontière scientifique contractuelle réelle** | Refuser qualification/validation illégitime ; préparer handlers/providers seulement selon contrat |
| **SIM5-F15** | Une fonction de planification, une Cohorte candidate ou une branche de politique n'est pas une Tradition, ni une filiation reconnue | **Frontière patrimoine/collectif déjà décidée** | Reconnaissance, mémoire et conditions séparées de l'exécution RL |
| **SIM5-F16** | Deux réalisations expérimentales distinctes sont conservées ; les originaux ne sont pas accessibles depuis le seul dépôt | **Réserve de reproductibilité/documentation**, pas contradiction TL | Ne pas fusionner les deux exécutions ; obtenir l'archive et vérifier empreintes avant reproduction |
| **SIM5-F17** | La table de l'état sec/en croissance dans l'étude détaillée comporte un **artefact de formatage** près de la ligne `t=550` : `|+|` fusionne avec la ligne `t=800` | **Reliquat éditorial confirmé** dans le benchmark Markdown, pas anomalie scientifique démontrée | Corriger ultérieurement uniquement le formatage après autorisation, sans changer les valeurs ni éditer les contrats |
| **SIM5-F18** | Aucune confrontation avec un TL scientifiquement exécutable ni évaluation sur plusieurs environnements/graines n'est fournie | **Absence de preuve empirique des bénéfices TL** | Tests contrôlés ultérieurs, avec politique de collecte/évaluation, environnements, budget et incertitudes documentés |

### 9.1. Ce qui est une incohérence réelle, ce qui ne l'est pas

- **Aucune contradiction nouvelle démontrée** entre la théorie des trois entités, les huit objets et le parcours logiciel. Les confusions `reward=Valeur`, `Q=Compétence`, `Dyna simulation=Expérience vécue` sont des **erreurs possibles d'implémentation**, contraires aux distinctions **déjà inscrites** dans le design.
- **Risques techniques réellement plus forts en Décision :** interfaces hétérogènes de politiques, action terminale, politique comportementale vs cible, planification simulée, version d'un environnement/replay mutable, conséquences externes non annulables (SIM5-F03 à F06, F11 à F13).
- **Frontières scientifiques persistantes :** aucune admission, maîtrise, Évaluation–Régulation, reconnaissance de Cohorte, Maître-relais, Cascade ou Tradition scientifiquement démontrée (SIM5-F14/F15). Ce ne sont **pas** des « opérations que l'on peut fabriquer » en choisissant une récompense.
- **Reliquat effectivement localisé :** un défaut de présentation d'une ligne de tableau (SIM5-F17), limité aux documents du benchmark. Il ne justifie ni une correction des chiffres ni une modification des mathématiques et contrats.
- **Réserves déjà préservées :** profil de Cohorte, certains opérateurs de Génération/Cascade et critères de reconnaissance conditionnels ou structurels. Aucun de ces points n'est devenu soluble grâce au protocole RL.

## 10. Comparaison avec les quatre simulations antérieures

Les statuts décrivent **l'évolution de notre compréhension**, non la résolution d'un défaut par le code. Aucun ancien constat n'est déclaré « résolu » par ce cinquième exercice mental.

### 10.1. SIM-001 : F01 à F13

| Constat | Statut après SIM-005 | Apport de Décision |
|---|---|---|
| **F01** | Précisé, ouvert scientifiquement | Maître/Communauté non qualifiés par la présence d'une politique optimale |
| **F02** | Raccord technique renforcé | Pratique mobilisant fonctions `step/update/plan`, ressources séquentielles |
| **F03** | Frontière d'architecture confirmée | Nouveaux algorithmes ne créent pas de nouveaux handlers TLC-FC |
| **F04** | Risque technique renforcé | Tables Q/replay partagés et attribution concurrente |
| **F05** | Précisé | Retour estimé, action et évolution des poids ≠ acquisition TL |
| **F06** | Toujours ouvert | Schèmes de dynamique/retour possibles, Compétence non prouvée |
| **F07** | Toujours ouvert | ER ne se calcule pas depuis reward ni action agreement |
| **F08** | Toujours ouvert | Cohorte, maître relais, Génération, Cascade conditionnels |
| **F09** | Raccord d'orchestration confirmé | Sollicitations et événements d'environnement à coordonner |
| **F10** | Distinction confirmée | Fonction d'audit utile ≠ Artefact reconnu ≠ Tradition |
| **F11** | Risque technique renforcé | Effet d'action extérieure et reprise non annulables par transaction |
| **F12** | Toujours ouvert | Reprise S5 différente d'un système S6 réutilisateur |
| **F13** | Non démontré | Aucun gain TL ni robustesse hors environnement synthétique |

### 10.2. SIM-002 : SIM2-F01 à SIM2-F12

| Constat | Statut après SIM-005 | Apport de Décision |
|---|---|---|
| **SIM2-F01** | Précisé | Q-table, modèle Dyna et activations DQN, observabilité partielle |
| **SIM2-F02** | Renforcé | Régime de données et planification sont causes concurrentes du Guidage |
| **SIM2-F03** | Toujours ouvert | Archive RL séparée ; rien de rejoué depuis le dépôt |
| **SIM2-F04** | Renforcé | Fonction de sonde sur vecteur Q, API typées des politiques |
| **SIM2-F05** | Renforcé | Replay mutable commun et attribution des mises à jour |
| **SIM2-F06** | Confirmé | Activation, cellule Q et schème ne sont pas équivalents |
| **SIM2-F07** | Toujours ouvert | Contrats d'Initiation/Guidage/génération structurels |
| **SIM2-F08** | Toujours ouvert | Pas de sources, poids, seuils ni autorité de validation produits |
| **SIM2-F09** | Renforcé | Distinguer politique collectrice, étapes simulées et actions déployées |
| **SIM2-F10** | Toujours ouvert | Corpus de Pratiques ne prouve pas Tradition |
| **SIM2-F11** | Renforcé | Décision réelle ne se rollback pas toujours |
| **SIM2-F12** | Toujours ouvert | Aucune expérimentation TL comparative |

### 10.3. SIM-003 : SIM3-F01 à SIM3-F14

| Constat | Statut après SIM-005 | Apport de Décision |
|---|---|---|
| **SIM3-F01** | Distinction confirmée | Groupes de politiques et agents RL ≠ Cohortes |
| **SIM3-F02** | Propre au clustering, ouvert | Choisir γ/ε en RL est aussi un choix de méthode, pas une découverte scientifique |
| **SIM3-F03** | Distinction d'identité confirmée | ID de politique/état ≠ identité de Disciple |
| **SIM3-F04** | Renforcé | Pas de signature unique `predict` ; `act/step/plan` selon ressources |
| **SIM3-F05** | Renforcé | Politique optimale d'audit ne doit pas alimenter le fit |
| **SIM3-F06** | Renforcé | Q, reward, action agreement et métriques TL non commensurables |
| **SIM3-F07** | Confirmé | marker change sans TL ; fausse causalité possible |
| **SIM3-F08** | Précisé | Plusieurs contenus coexistent dans tables et modèles de transition |
| **SIM3-F09** | Hors périmètre, non résolu | Les sondes DBSCAN des sources précédentes ne sont pas réexaminées |
| **SIM3-F10** | Confirmé dans le dépôt | Originaux RL distincts, inventoriés mais séparés |
| **SIM3-F11** | Renforcé | R_shared et replay mutable |
| **SIM3-F12** | Toujours ouvert scientifiquement | Handoffs structurels inchangés |
| **SIM3-F13** | Distinction confirmée | Politique, Artefact et Tradition séparés |
| **SIM3-F14** | Non mesuré | Coût de planification Dyna plus élevé non quantifié ici |

### 10.4. SIM-004 : SIM4-F01 à SIM4-F16

| Constat | Statut après SIM-005 | Apport de Décision |
|---|---|---|
| **SIM4-F01** | Distinction confirmée | Politique optimale ou DQN n'est pas Maître scientifique |
| **SIM4-F02** | Spécifique au transfert, non résolu | Équivalent de dépendances explicites : politique, environnement, transitions, versions |
| **SIM4-F03** | Renforcé | Ressources partagées, politique active, identité et attribution |
| **SIM4-F04** | Spécifique à la tokenisation | Aucune équivalence aux tokens ici ; nécessité de ports adaptés |
| **SIM4-F05** | Confirmé dans son principe | Scores/critères propres aux méthodes non directement comparables |
| **SIM4-F06** | Renforcé | Données sous autre politique vs Guidage TL : causalité à isoler |
| **SIM4-F07** | Précisé | Un état non observé puis connu n'est pas automatiquement une découverte de Disciple |
| **SIM4-F08** | Toujours à tester | Politique correcte en huit états ne garantit pas généralisation |
| **SIM4-F09** | Renforcé | Reprendre DQN/replay/optimizer ≠ recharger poids pour simple inference |
| **SIM4-F10** | Renforcé | Concurrence et mutation d'état de modèle empirique ou Q-table |
| **SIM4-F11** | Spécifique au modèle préentraîné | Ici provenance du journal de collecte et simulateur à fixer |
| **SIM4-F12** | Confirmé | Contenus distribués sans identification exhaustive |
| **SIM4-F13** | Toujours ouvert scientifiquement | Opérations TL essentielles non exécutées |
| **SIM4-F14** | Distinction confirmée | Fonction/Artefact/Tradition non interchangeables |
| **SIM4-F15** | Non mesuré | Même journal mais coût Dyna/DQN différent |
| **SIM4-F16** | Référence distincte, même réserve | Benchmark RL sans TL, deux réalisations non à fusionner |

**Bilan de comparaison :** 13 + 12 + 14 + 16 = **55 constats antérieurs** confrontés à SIM-005, **sans en déclarer artificiellement aucun résolu**. Les nouveaux constats SIM5-F01…F18 appartiennent au registre évolutif de conception ; seuls les points réellement confirmés comme manques de design logiciel devront en justifier une modification.


## 11. Tests ciblés à réaliser ultérieurement dans tllib et l'application

**Aucun de ces tests n'est revendiqué comme exécuté.** Ils sont proposés pour vérifier les décisions déjà consolidées à mesure que les APIs et domaines scientifiques deviennent disponibles.

| Priorité | Épreuve future | Condition de rejet |
|---|---|---|
| **P1** | Constituer S5 avec M0/C0 et deux Apôtres candidats ; consulter la qualification sans tout initialiser | Déclarer M0 qualifié parce qu'il « connaît » une politique optimale |
| **P1** | Rattacher une transition `(s,a,r,s',terminal)` et son auteur/collecteur, avec ressources/ports compatibles | Attribuer à D0 l'action choisie par une politique de collecte uniforme externe |
| **P1** | Exposer politiques de collecte, cible, dérivée et d'audit comme références distinctes | Présenter Expected SARSA hors politique comme une trajectoire on-policy |
| **P1** | Exécuter, si un environnement test est autorisé, des mises à jour Dyna puis retrouver origine réelle/simulée | Compter cinq étapes simulées comme cinq récoltes ou cinq Expériences vécues TL |
| **P1** | Vérifier terminalité de `récolter` et état d'environnement modifié après action | Bootstrapping au-delà du terminal, transition en double ou « rollback » de récolte |
| **P1** | Deux participants partagent une Q-table/replay ; l'un modifie pendant la lecture de l'autre | Mauvaise version, écriture concurrente silencieuse, acquisition attribuée aux deux |
| **P1** | Appel `step` sur provider externe interrompu après effet, puis demande de retry | Répétition aveugle d'action, faux `success`, suppression d'un `OUTCOME_INDETERMINATE` |
| **P1** | Test de sémantique objet : `reward`, Q et `policy` exposés comme métriques/moyens classiques | Les transformer automatiquement en Valeurs, Vertus ou Compétences TL |
| **P2** | Contraste marker à dry/mature fixes et indication « état non visité » au préfixe 400 | Présenter la valeur Q initialisée à zéro comme oubli ou acquis avéré |
| **P2** | Consultation des sondes DQN couches cachées et valeurs Q, si provider pertinent | Identifier un neurone comme schème canonique ou promettre une extraction exhaustive |
| **P2** | Évaluation communautaire avec pairs absents, sources manquantes et politiques divergentes | Calculer un score TL depuis l'accord d'action ; simuler un vote universel |
| **P2** | Arrivée D2/D3, Cohorte K0 candidate, transmission de Pratique D1→D2 puis hypothèse de M1 | Promouvoir M1 depuis Q/return, reconnaître une Cohorte depuis un groupe d'agents |
| **P2** | Suspension/reprise de S5 en milieu d'épisode et création indépendante S6 | Reconstituer sans raison tous les Disciples ; confondre replay buffer et Tradition |
| **P2** | Restaurer les originaux de la politique de décision depuis l'archive séparée, vérifier SHA-256 et re-jouer **les deux expériences séparément** | Fusionner les jeux expérimentaux ou produire des chiffres non attribuables |
| **P3** | Quand les opérations TL deviennent exécutables : comparaison de politiques avec/sans TL, collectes compatibles, plusieurs graines/environnements, coûts et incertitudes | Affirmer réduction de biais, coût ou meilleure décision à partir des résultats **sans TL** |

Un essai sur environnement simulé peut être une **preuve d'informatique classique**, mais pas un essai de dynamique TL scientifique sauf si les opérateurs, conditions, sources et objets TL y sont réellement mobilisés. Aucun troisième moteur scientifique Python ne doit être construit à côté du moteur C++20.

## 12. Verdict de SIM-005 — sans complaisance

**Ce qui tient dans la conception.** La famille Décision est représentable sans nouvelle entité ou objet : politiques, fonctions de transition, simulateur, tableaux Q, réseau DQN et replay sont des ressources d'application ; les Maîtres, Disciples, Communautés, objets et relations gardent leurs rôles TL propres. Les cinq responsabilités fonctionnelles du parcours sont déjà définies. La Pratique peut mobiliser plusieurs algorithmes, et les Disciples n'ont pas à être synchronisés sur la même époque ou le même modèle.

**Ce que la simulation révèle de propre à la décision :** le RL relie observation, action, conséquence et futur. Dès que l'action influence l'environnement, l'exécution et sa provenance comptent autant que les poids. Les quatre algorithmes ont ici appris sur **un journal exogène**, donc la simulation ne peut raconter que D0/D1 « ont décidé et subi » les événements. Dyna-Q planifie sur un modèle ; ce ne sont pas de nouvelles interactions réelles. Une récompense est un signal d'objectif du simulateur, pas une Valeur TL ; choisir `argmax Q` n'est pas décider collectivement au nom de la Communauté.

**Ce qui reste réellement incomplet.** L'implémentation du raccord informatique environnement/politiques/données/providers/Pratiques, le contrôle des acteurs autorisés à agir, des états terminaux et des effets externes, la séparation stricte des traces réelles/simulées, la concurrence, la persistance et la reprise. Ce sont des exigences opérationnelles qui découlent **des décisions déjà écrites**, non une raison de réinventer des équations TL. Les domaines scientifiques complets de tllib n'étant pas encore mis en œuvre et validés, l'absence de test réel demeure un obstacle pratique.

**Frontière scientifique, à ne pas masquer.** M0, C0, D0/D1, la Validation et le relais intergénérationnel restent soit non qualifiés, soit subordonnés à des contrats `structural_only` ou `conditionally_executable`. **Aucune acquisition TL, aucune Cohorte reconnue, aucune Génération reconnue, aucune Cascade exécutée, aucune Tradition nouvelle ne sont démontrées**. Même l'accord parfait des politiques RL historiques avec l'optimum de ce petit simulateur ne prouve rien de ces faits.

**Reliquat confirmé et limité.** Un défaut Markdown `|+|` dans la table d'une observation à 550/800 de l'étude détaillée. La chronologie CSV retranscrite séparément n'est pas affectée par cette anomalie de présentation. Le registre SIM5-F17 permet une correction éditoriale ultérieure, sans toucher aux valeurs ni à la science et **sans modification ici**.

**Aucun bénéfice TL démontré.** Le témoin exécuté en 2026 montre l'apprentissage classique de relations entre situations, actions et conséquences, avec des reprises de régularités après le changement du marqueur. Il ne démontre ni efficacité causale du Guidage, ni supériorité de TL, ni réduction de ressources, ni fiabilité dans un environnement réel.

**Verdict final :** **le design fonctionnel pré-implémentation supporte conceptuellement la Décision**, mais **son exécution scientifique et la sûreté de ses effets de bord ne sont pas établies**. Il faut cesser de prendre une configuration valide ou une politique apprise comme preuve de transformation scientifique. Le raccord prioritaire pour la famille Décision est la chaîne **politique identifiée → action autorisée → transition/effet réellement observé ou simulé → provenance → examen scientifique selon contrat**, sans inventer de reconnaissance ni confondre simulation avec réalité.

SIM-005 conserve 40 événements, les 18 constats `SIM5-F01` à `SIM5-F18`, et une relecture des 55 constats antérieurs. Aucune réécriture du design fonctionnel, aucun nouveau contrat, aucun changement de manuscrit ni de code `tllib` n'a été réalisé dans cette étude. **La sixième simulation est réservée à la famille « Apprentissage de représentations ».**
