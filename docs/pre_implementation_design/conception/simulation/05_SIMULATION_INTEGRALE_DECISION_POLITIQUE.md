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

