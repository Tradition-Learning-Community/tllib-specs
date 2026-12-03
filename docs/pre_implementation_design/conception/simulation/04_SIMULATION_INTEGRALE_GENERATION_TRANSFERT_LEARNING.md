# SIM-004 — Génération avec transfert learning d'un modèle préentraîné : simulation intégrale TL

> **Étude :** SIM-004 — famille 4/6 « Génération ». **Système :** S4, indépendant des S0, S2 et S3 antérieurs. **Date :** 3 décembre 2026.  
> **Nature :** simulation mentale/documentaire de conception, non normative ; **aucun entraînement du modèle préentraîné ou opérateur scientifique TL n'a été exécuté dans cette étude**.  
> **Branche :** `docs/pre-implementation-design-additions` ; classement avec [SIM-001](01_SIMULATION_INTEGRALE_IMMOBILIERE.md), [SIM-002](02_SIMULATION_INTEGRALE_CLASSIFICATION_IMAGES.md), [SIM-003](03_SIMULATION_INTEGRALE_CLUSTERING.md).  
> **Originalité de SIM-004 :** utiliser **un véritable modèle causal externe préentraîné**, puis examiner l'adaptation de deux ressources par transfert learning, la génération, le contrôle des représentations et la vie TL qui pourrait les mobiliser.  
> **Frontière :** poids préentraînés ≠ Maître ≠ Message ≠ Compétence ≠ héritage intergénérationnel ≠ Tradition.

## 1. Objet, protocole et autorités

### 1.1. Question et méthode

Une application possède un modèle génératif préentraîné. Elle veut l'adapter à des données d'un nouveau domaine, tout en mobilisant tllib pour constituer S4 et permettre, **sous les conditions scientifiques TL**, interventions, transformations, contributions, transmission, collectif, Générations, Cascades et Continuité. À chaque événement, la simulation distingue :

- **D — développeur/application hôte :** modèle préentraîné, stockage, tokenizer, ressources, données, pratique d'entraînement, optimiseur, interfaces, contrôle d'inférence.
- **L — tllib, selon design et contrat réels :** références, participants, objets, relations, opérations TLC-FC disponibles, contrôle des conditions, providers explicites, erreurs et continuation.
- **S — système TL résultant :** rôles scientifiques, contenus, activités, schèmes et acquis éventuels, décisions, filiations, Communauté, Tradition éventuelle.

L'étude utilise les statuts **[R]** source ou mesure vérifiée sans TL ; **[C]** événement de scénario, non exécuté ; **[Hn]** condition scientifique supposée uniquement pour visiter la suite ; **[N]** conclusion non établie ; **[CALC]** calcul informatique ordinaire explicité sans nouveau résultat scientifique TL. **Aucun événement [C] ou [H] n'est à présenter comme test réellement passé.**

Le système ne doit pas réussir par décret. On y provoque des difficultés réalistes : décalage de distribution après les 400 premières séquences, contexte cible absent, incompatibilité de tokenisation, adapters différents, ressource de base partagée, concurrence, échec de chargement, sauvegarde incomplète, risque d'oubli, rupture de provenance et reconnaissance scientifique manquante.

### 1.2. Sources vérifiées

**Théorie :** manuscrits du projet `Tradition Learning - main.pdf` (148 p.) et `TraditionLearning.pdf` (748 p.). Leur contenu établit Maître, Disciple, Communauté, huit objets, relations, phases, dynamique collective et Tradition. Aucune nouvelle équation TL n'est ajoutée.

**Référence historique sans TL :**
- [Étude expérimentale complète 04_generation](../../benchmarks/sans_tl/04_generation/ETUDE_DETAILLEE.md).
- [Chronologie de 55 états, cinq modèles et 11 checkpoints](../../benchmarks/sans_tl/04_generation/CHRONOLOGIE_COMPLETE.md).
- [Inventaire SHA-256 des originaux et checkpoints](../../benchmarks/sans_tl/04_generation/FICHIERS_ORIGINAUX_SHA256.md).
- [Avis général sur la conservation séparée des originaux](../../benchmarks/sans_tl/README.md).

**Conception consolidée :** [Constitution](../parcours_systeme_tl/01_CONSTITUTION.md), [Consultation](../parcours_systeme_tl/02_CONSULTATION.md), [Complément, Exécution, Continuité](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md), [Maître](../entities/MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Disciple](../entities/DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Communauté](../entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Pratique et Expérience vécue](../objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [30 relations](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Évaluation–Régulation](../evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [phases](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [Cohorte](../structures/COHORTE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Génération](../structures/GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Cascade](../structures/CASCADE_TRANSMISSION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Tradition et réutilisation](../TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [composition](../INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), Cadre pratique, rites, dimensions, robustesse et faibles ressources.

**Autorité contractuelle :** `tllib-specs/main`, notamment les manifestes des features `TLC-FC-34-TRANSMISSION-LIFECYCLE-034/053/061/091/098/108`, `TLC-FC-18-EVALUATION-011/013`, `TLC-FC-19-REGULATION-005`, `TLC-FC-16-COHORT-001`, `TLC-FC-25-CULTURE-007`. Lire leurs `contract.json` pour les opérandes et interdits ; voir la table de statuts plus bas.

**Produit réel :** `tllib/main` : `README.md`, `docs/v1/PRODUCT-CONTRACT.md`, `ARCHITECTURE.md`, `FOUNDATION-BEFORE-DOMAINS.md`, `NATIVE-RUNTIME-PROVIDERS.md`, runtime C++20, providers explicites, interfaces C++/Python. V1 scientifique **non annoncée** ; les handlers scientifiques de domaines ne sont pas encore globalement implémentés.

**Ressource technique externe vérifiée :**
- [Qwen2.5-0.5B — modèle de base causal](https://huggingface.co/Qwen/Qwen2.5-0.5B), [fiche officielle Qwen](https://qwenlm.github.io/blog/qwen2.5-llm/) : modèle réellement publié, préentraînement préalable, environ **0,49 milliard de paramètres**, architecture transformer (24 couches), licence Apache-2.0. Il s'agit de la variante **base**, pas `Qwen2.5-0.5B-Instruct` ; le modèle base n'est pas un chatbot final.
- [Hugging Face PEFT / LoRA](https://huggingface.co/docs/transformers/peft), [API LoRA](https://huggingface.co/docs/peft/package_reference/lora) : possibilité de ne modifier que les adaptateurs tout en gelant la base ; sauvegarde des paramètres adaptateurs distincte des poids de base, et plusieurs adaptateurs potentiellement associés à une base. Ce sont des **mécanismes ML ordinaires**, non des opérateurs TL.

**Important :** la fiche publique établit **l'existence** de ce modèle, mais ni sa disponibilité locale, ni un numéro de révision téléchargé, ni son checksum, ni une carte de GPU opérationnelle dans S4. Aucun modèle Qwen, adaptateur LoRA ou tokenizer n'a été téléchargé ou entraîné ici. Nous ne présentons aucune prédiction Qwen comme observée.

### 1.3. L'expérience historique de génération **n'est pas une expérience de transfert learning**

L'étude `04_generation` a réellement entraîné **sans TL** cinq méthodes sur **3 200** séquences synthétiques de quatre éléments : `ANIMAL → LIEU → COULEUR → ACTION` ; **600** séquences de vérification distinctes et huit contextes contrôlés. Parmi les méthodes : unigramme, bigramme, trigramme, 4-gramme, petit réseau de prochaine unité (embeddings 8, couche cachée 16, sortie 11 tokens). **Aucun de ces modèles n'était notre Qwen2.5 préentraîné** et l'étude ne mesure aucune adaptation LoRA.

Les règles synthétiques donnent généralement `dort` dans la maison, `grimpe` pour le chat au jardin et `court` pour le chien au jardin, avec exceptions probabilistes. **Pendant les 400 premiers exemples**, la couleur accompagne l'animal (chat/bleu, chien/rouge) ; après, elle cesse d'indiquer l'animal. Le contexte `chat,jardin,rouge` était donc absent au départ. Le 4-gramme historique en vient à lui attribuer, dans ses propres contrôles, 83,0 % (t=560), 89,4 % (800), 87,0 % (3 200) pour `grimpe` parmi les trois actions ; ces nombres **ne sont pas les sorties de S4 ni de Qwen**.

| Mesure d'effet couleur, **sans TL** | t=400 | t=800 | t=3 200 |
|---|---:|---:|---:|
| Bigramme | 0,430629 | 0,215596 | 0,036890 |
| Trigramme | 0,447775 | 0,219177 | 0,033491 |
| 4-gramme | 0,578056 | 0,024795 | 0,013396 |
| Petit réseau | 0,182974 | 0,013652 | 0,007076 |

Les chiffres décrivent l'effet de la couleur sur les distributions d'action des **modèles historiques**, et ne sont ni des comptes de schèmes ni des bénéfices du transfert learning. Les fichiers originaux, scripts, 11 checkpoints neuronaux et résultats bruts sont **décrits** par un inventaire ; ils ne sont pas récupérables depuis les seuls Markdown du dépôt de conception.

### 1.4. Décisions de scénario : le transfert réel est informatique et explicite

**Mission S4 :** développer et transmettre des moyens de génération et d'adaptation de séquences conditionnelles dans un domaine évolutif, en préservant le sens des sources et les limites de l'apprentissage. Mission ouverte ; le Maître ne présume pas connaître toutes les solutions. **Premier Problème :** adapter un générateur causal préentraîné à la production de l'ACTION à partir d'ANIMAL/LIEU/COULEUR, avec changement de distribution et vérification de la dépendance à la couleur.

**Modèle source B [R comme référence externe, C comme ressource à charger] :** `Qwen/Qwen2.5-0.5B`, variante base, tokenizer `T_B` associé. En utilisation réelle, le développeur doit pinner la révision exacte, les fichiers de configuration et de tokenizer, l'identité/empreinte des poids, la licence et les compatibilités de versions. Ces détails **ne sont pas observés dans la simulation**.

**Corpus cible [R comme structure documentaire, C comme ressource S4] :** 3 200 exemples d'apprentissage synthétiques et 600 vérifications indépendantes provenant du protocole `04_generation` ; aucun échantillon de vérification n'est inséré dans le fine-tuning. Pour Qwen, les quatre éléments peuvent être formatés par l'application, par exemple :
`Animal : chat | Lieu : jardin | Couleur : rouge | Action :` → complétion souhaitée `grimpe`.
Il s'agit d'une **transformation de format proposée**, pas de nouvelles données observées, et elle doit conserver les exemples, les cibles et les séparations des originaux. Les probabilités sur `grimpe`, `court`, `dort` nécessitent de tenir compte des **séquences de tokens du tokenizer B** : il est faux de supposer que chaque mot est exactement un token Qwen.

**Transfert numérique prévu, pas exécuté :** base B partagée **en lecture seule** ; D0 mobilise une première adaptation LoRA `A0` sur la tranche initiale, puis éventuellement la poursuit après t=400 ; D1 commence par consulter B non adapté, puis peut développer une **adaptation séparée `A1`** à partir de B avec des exemples du régime élargi. Les adaptations ne partagent pas un état mutable sans contrôle. Le corpus et les capacités matérielles sont ceux **du développeur**, pas des Capacités TL du Maître ou des Disciples. Le modèle d'origine, les deux adaptateurs et un modèle fusionné éventuel sont des **ressources**.

**Observation du produit :** S4 peut être structurellement représenté même si le téléchargement, l'allocation GPU, la quantification, le fine-tuning ou la génération échouent ; rien ne justifie alors de déclarer une Pratique scientifique achevée.

### 1.5. Participants et hypothèses

- **M0** Maître de référence candidat, sans assimilation à Qwen ni présomption d'omnipotence.
- **C0** Communauté de référence candidate, distincte d'une équipe de modèles.
- **D0, D1** deux Apôtres candidats : le choix par défaut produit est configurable, et « Apôtre » ne constitue pas une quatrième entité scientifique. Les adaptations `A0` et `A1` ne sont ni leurs identités ni des qualifications.
- **A_ext** acteur extérieur éventuel fournissant documentation et corpus, **non quatrième entité fondamentale**.
- **D2, D3** participants entrants plus tard sous conditions propres ; une autre ressource de modèle peut être associée au même Disciple, et B peut soutenir plusieurs participants.

**H1 :** M0/C0 sont qualifiés scientifiquement dans les conditions applicables, bien que leur preuve ne figure pas dans la configuration.  
**H2 :** D0/D1 sont admis scientifiquement, non déduit du statut d'Apôtre.  
**H3 :** l'application a effectivement chargé B/T_B et exécuté les appels classiques adéquats (adaptateurs, génération et validation) avec versions vérifiées. **Les sorties et scores restent inconnus dans ce document.**  
**H4 :** D2/D3 sont admis si une relation de Disciple l'exige.  
**H5 :** une version d'Artefact reçoit une reconnaissance scientifique applicable (pas un simple commit de fichier).  
**H6 :** D1 devient Maître-relais seulement si toutes les conditions pertinentes sont réellement satisfaites.

**État initial réellement établi par la simulation :** ressources conceptuelles et sources documentaires ; S4 pas encore constitué, M0/C0 non qualifiés, D0/D1 candidats, aucun acquis TL, aucune génération de Tradition. Les hypothèses H1–H6 ne sont **jamais** des résultats prouvés.

## 2. Traversée I — Fondation et préparation du transfert

### E01 — Le développeur propose S4 [C]

**D :** fournit Mission, Problème, accès au modèle de base externe B, ressources de calcul possibles, séquences cibles et deux Apôtres candidats. **L :** applique la Constitution déjà consolidée (six responsabilités) ; n'exige ni saisie intégrale de l'anatomie du Maître ni instanciation de huit objets remplis. **S :** S4 structurellement constituable et consultable, **pas** scientifiquement opérationnel. **Décision :** ni B ni ses auteurs ne deviennent automatiquement Maître.

### E02 — Première Consultation, avant téléchargement [C]

**D :** veut savoir ce qui est disponible. **L :** doit distinguer référence de B connue, poids effectivement accessibles, tokenizer, GPU, modèle chargé, qualifications, acquis et événements ; une ressource annoncée mais inaccessible n'est pas un contenu chargé. **S :** M0/C0 et D0/D1 représentés, mais qualifications non établies. **Décision :** Constitution/Consultation conçues ; ne pas produire « système prêt » sur la seule déclaration d'un modèle.

### E03 — Qualification de M0 et C0 [C,H1]

**D :** fournit références vers données, fonctions et éventuellement historique d'une communauté préexistante, sans preuves suffisantes des conditions de maîtrise de M0 et de qualification de C0. **L :** préserve les conditions scientifiques propres (connaissance non triviale, exemplarité, pouvoir transformateur, légitimité ; cohésion, valeurs partagées, capacité de transmission et continuité collective). **S :** elles ne sont pas démontrées. **Décision :** continuer **uniquement sous H1** ; défaut de preuves initiales, pas nouveau défaut fonctionnel de Constitution.

### E04 — Les Apôtres candidats ne sont pas des modèles clonés [C,H2]

**D :** associe éventuellement B/T_B à D0 et D1. **L :** `34-034` est `structural_only` : aucune Initiation scientifiquement exécutée ici. **S :** D0/D1 scientifiquement admis seulement sous H2. **Décision :** même poids initiaux n'impliquent ni même identité ni même Expérience vécue, et « initialisé à partir de B » ne signifie pas « initié ».

### E05 — Identification technique du modèle et de son tokenizer [C,H3]

**D :** requiert révision exacte et fichiers associés : poids B, config, tokenizer, vocabulaire, licence, dépendances, compatibilité du framework. **L :** conserve références et contrats d'accès ; n'invente aucune connexion réseau ou découverte de modèles par le runtime. **S :** aucun effet scientifique. **Décision :** un adaptateur sans version exacte de base et tokenizer est **une dépendance informatique incomplète**, pas une Tradition incomplète.

### E06 — Budget de calcul et première impossibilité possible [C]

**D :** l'application dispose conceptuellement de CPU et, éventuellement, d'un GPU ; disponibilité, mémoire et débit n'ont pas été mesurés. Un chargement ou un entraînement complet peut échouer par manque de mémoire. **L :** doit exposer ressource/provider indisponible sans fausse exécution et sans changer les Capacités scientifiques. **S :** un Disciple ne devient pas incapable scientifiquement par identité à cause d'un échec CUDA. **Décision :** LoRA réduit les paramètres entraînés, mais n'élimine ni coût du modèle B ni mémoire d'activation ni besoins GPU ; aucun nombre de Go garanti n'est inventé.

### E07 — Tokenisation : les mots cibles peuvent être fragmentés [C]

**D :** prépare `Animal : chat | Lieu : jardin | Couleur : rouge | Action :` et les suites `grimpe/court/dort`, en utilisant **T_B** ; vérifie leur segmentation, y compris espaces et ponctuation. **L :** un contenu numérique peut circuler sans être converti en dictionnaire TL ; n'ajoute pas un objet fondamental « tokenizer ». **S :** recevoir des IDs de tokens n'est ni compréhension d'un Message ni acquisition. **Décision :** le protocole d'évaluation doit scorer **la séquence complète** de tokens de chaque réponse, pas « le logit du token grimpe » présumé unique.

### E08 — Préparer le transfert sans contamination [C]

**D :** sépare les 3 200 séquences cibles des 600 vérifications ; la tranche 1–400 a la corrélation couleur/animal, les 401–3 200 comportent des combinaisons nouvelles. Les huit contextes contrôlés restent des sondes, non des exemples à ajouter après avoir regardé leurs résultats. **L :** conserve identité et usage des sources ; ne transforme pas un contrôle en acquis TL. **S :** premier problème « comprendre le nouveau domaine » non résolu. **Décision :** leakage, mélange train/test et contamination par les sondes ruinent un verdict de transfert, même si aucune règle TL n'est enfreinte.

### E09 — Définition de Pratique : adapter B n'est pas transmettre une Tradition [C]

**D :** définit entraînement causal standard avec une représentation prompt/complétion, une perte ordinaire de prédiction des tokens à compléter, optimizer/scheduler et paramètres LoRA configurables. Ces éléments appartiennent aux moyens informatiques de Pratique ; tllib ne doit pas les inventer. **L :** distingue définition réutilisable, adaptation à D0, réalisation effective, résultats et éventuelles opérations scientifiques TL ; conserve les références. **S :** aucune Compétence démontrée par le choix d'optimizer. **Décision :** la connaissance générale contenue dans les paramètres B peut soutenir le calcul mais n'est ni un objet Tradition ni un Message scientifiquement transmis.

### E10 — Lancement de l'adaptation de D0 sur 400 séquences [C,H3]

**D :** souhaite entraîner **A0** en ne modifiant que les paramètres LoRA, B restant gelé ; masquage de la partie prompt et comportement exact de l'objectif doivent être fixés pour une exécution reproductible. **L :** sous H3, associe Pratique/résultats et provenance, sans devenir le framework PyTorch. **S :** les représentations de D0 pourraient évoluer sous ses conditions scientifiques ; ni l'existence ni le contenu de cette transformation TL ne sont établis. **Décision :** « adapter entraîné » et « Disciple transformé » restent deux assertions distinctes.

### E11 — Générer avant et après le transfert : même entrée, même protocole [C]

**D :** compare B gelé et B+A0 sur **les mêmes** contextes et paramètres d'inférence (déterministe ou graine/stratégie explicitée) ; la sortie libre peut comporter une action valide, un autre mot, plusieurs mots ou du texte supplémentaire. **L :** peut référencer les sorties réelles sous H3 ; n'en déduit pas que le Disciple a découvert la bonne règle. **S :** production textuelle possible, sans acquisition nouvelle à chaque génération. **Décision :** sortie générée ≠ schème ≠ Message TL ≠ Artefact canonisé.

### E12 — Probabilité d'une action sur plusieurs tokens [CALC méthodologique]

**D :** pour comparer `grimpe`, `court` et `dort`, calcule avec T_B la log-vraisemblance conditionnelle **de l'intégralité de chaque chaîne de réponse** (avec délimiteur de fin défini et traitement cohérent des longueurs). L'application peut ensuite normaliser **trois scores comparables** pour des sondes ciblées ; ces probabilités conditionnelles restreintes ne sont **pas** la probabilité globale que toute génération libre soit correcte. **L :** garde protocole, entrées et sorties, sans fabriquer métrique TL. **S :** aucun savoir reconnu à partir de l'équation ordinaire du modèle. **Décision :** les TV distances historiques du réseau 11 tokens ne sont **pas directement comparables** aux logits Qwen sur un vocabulaire subword différent.

### E13 — Source préentraînée et premier contexte absent [C,R]

**D :** examine la combinaison `chat,jardin,rouge`, absente des 400 premiers exemples du protocole. La présence d'un modèle B préentraîné n'implique pas qu'il ait appris **ce protocole synthétique particulier** ; il peut générer un texte plausible sans représenter la règle attendue. **L :** conserve le statut « hors préfixe initial » et ne déduit aucune invention de D0. **S :** généralisation possible, erreur possible, incertitude possible — aucun score constaté. **Décision :** transférabilité, connaissance préalable du monde et correspondance au domaine sont des questions différentes.

### E14 — D1 examine B gelé avant d'apprendre [C]

**D :** D1 utilise d'abord B sans adaptateur pour connaître le comportement de référence ; sa Pratique peut plus tard entraîner un adapter distinct A1 sur des données du régime élargi. **L :** consultation/Exécution de l'application selon les moyens, sans admission ni transformation automatique. **S :** D1 n'a pas acquis un schème parce que B renvoie un token. **Décision :** utiliser un modèle préentraîné comme **inférence seule** n'est pas un fine-tuning du modèle ; la première comparaison distingue réutilisation de B et transfert par adaptation de paramètres.


## 3. Traversée II — Biais de source, adaptation et changement des observations

### E15 — L'ancien benchmark apporte un témoin, pas les sorties de Qwen [R,C]

**D :** à 400 exemples, le témoin sans TL montre un contraste de couleur 0,182974 pour son petit réseau et 0,578056 pour son 4-gramme ; les contextes incomplets n'ont pas tous été observés. **L :** peut référencer ces chiffres comme source historique externe, mais pas les affecter à D0 ni comparer directement les paramètres du réseau 11 tokens à B. **S :** ni « biais acquis par D0 » ni Compétence TL prouvés. **Résultat :** une matrice expérimentale mixant de petits n-grammes et un modèle B à 0,49B doit préserver architecture, tâches, budget, tokenisation et statut des preuves.

### E16 — Proposition de M0 : évaluer les combinaisons absentes [C,H1]

**D :** M0 obtient les résultats accessibles, sans révélation magique de la règle du générateur. Il peut proposer de comparer les continuations de mêmes animal et lieu lorsque seule la couleur change. **L :** conserve auteur, destinataire, Message/Discours, fonction de sonde éventuelle et relation applicable ; `34-053` ne réalise pas automatiquement un opérateur pédagogique. **S :** un Maître sous H1 peut proposer sans connaître la solution finale ; émission ≠ réception ≠ compréhension. **Résultat :** le modèle de base B n'est pas le Maître et n'enseigne pas spontanément par les seules prédictions.

### E17 — Réponses divergentes des deux Apôtres [C,H2]

**D :** D0 accepte de tester des paires contrastives ; D1 considère d'abord prioritaire de mesurer le comportement de B sur les 600 vérifications tenues à part. **L :** ne synchronise pas les sept phases ni les activités ; conserve les sollicitations explicites. **S :** accepter ou refuser n'implique ni Vertu scientifique ni nouvel état normatif inventé. **Résultat :** le même contenu peut être reçu et mobilisé différemment par deux Disciples.

### E18 — Fonction contrastive partagée comme ressource, pas comme nouveau TCL-FC [C]

**D :** fournit une fonction ordinaire de création de paires : pour chaque (animal, lieu), permuter seulement la couleur ; scorer les **chaînes complètes d'action** avec le tokenizer et l'adaptateur actif. **L :** peut référencer la fonction, l'examiner selon la Pratique et les ressources, mobiliser le provider autorisé ; ne crée pas un nouvel opérateur scientifique à chaque callback et ne dépose pas un tenseur en JSON par obligation. **S :** une nouvelle sonde est disponible, pas une acquisition scientifique transférée entre participants. **Résultat :** signature de fonction, permissions, allocation de buffers, révision de B et adapter actif doivent être des informations techniques explicites.

### E19 — Changement de régime à la 401e observation [R,C]

**D :** la couleur cesse d'être corrélée à l'animal dans le générateur de référence, et les combinaisons manquantes deviennent possibles. **L :** le Complément rend disponibles de nouvelles sources sans recréer S4 ; provenance et ordre des segments sont essentiels. **S :** D0 peut conserver des représentations antérieures et D1 rencontrer de nouveaux contextes ; aucune reclassification scientifique automatique de leur expérience. **Résultat :** changement des données et influence du Guidage sont deux causes possibles **distinctes**.

### E20 — D0 continue l'adaptation A0 sur le régime élargi [C,H3]

**D :** peut entraîner de nouveau A0 sur les 401–3 200 sous un protocole décidé par l'application, avec éventuelle reprise de quelques exemples anciens ; le choix de la proportion de répétition est une hyperparamétrisation **non fixée ici**. **L :** conserve version initiale et nouvelle version d'A0, ressources et événements ; ne change pas automatiquement les objets TL. **S :** changements informatiques possibles ; apprentissage TL, oubli de schèmes ou maturation restent non démontrés. **Résultat :** aucune baisse garantie de l'association couleur n'est produite par notre simulation.

### E21 — D1 démarre une autre adaptation A1 depuis la même base B [C,H3]

**D :** utilise la même base gelée B et le même tokenizer, mais crée **un autre adapter** sur le régime élargi, avec un protocole propre et explicite. A1 n'est **pas** une continuation d'A0 : c'est une seconde adaptation, éventuellement à données ou budgets différents. **L :** référence deux ressources dépendantes du même B, sans déduire deux traditions ou deux catégories de Disciples. **S :** D1 possède son activité propre ; les transformations de D0 ne sont pas attribuées à D1. **Résultat :** comparaison D0/D1 **non causale** tant que tailles et distributions des corpus, budgets, graines et objectifs ne sont pas contrôlés.

### E22 — Choisir l'adaptateur actif est un changement technique vérifiable [C]

**D :** l'application exécute B seul, B+A0, B+A1 dans des sessions contrôlées. Les adaptateurs LoRA peuvent être activés/désactivés, mais la validité dépend de leur version, des cibles de couches et du chargement effectif. **L :** doit pouvoir conserver quelle ressource/quel adapter était actif pour **chaque** sortie, ainsi que l'ordre des opérations ; le registre de features TLC-FC n'est pas une registry automatique de modèles. **S :** aucune transformation du Disciple lors d'un simple appel `set_adapter`. **Résultat :** si l'adaptateur actif est mal identifié, toutes les observations attribuées à D0 ou D1 deviennent douteuses.

### E23 — Évaluer une tâche de génération, pas seulement une probabilité de token [C]

**D :** distingue le taux de complétions valides dans {`dort`, `grimpe`, `court`}, les probabilités conditionnelles sur les trois réponses, la qualité sur huit contextes, les combinaisons inédites, la stabilité aux couleurs, les continuations libres et éventuellement les erreurs de format. **L :** reçoit chaque mesure avec provenance et définition ; aucune somme magique « score TL » n'est autorisée. **S :** une amélioration de complétion ne garantit ni maîtrise de D0 ni fidélité d'une Tradition. **Résultat :** la génération libre peut retourner une réponse hors vocabulaire, alors qu'une distribution restreinte sur trois actions peut sembler excellente.

### E24 — Comparer sur la vérification indépendante, jamais l'entraîner en secret [C]

**D :** garde les 600 séquences de vérification distinctes des 3 200 séquences d'apprentissage, et les huit contextes-sondes comme contrôles fixes. Un modèle préentraîné peut cependant avoir été exposé à d'autres textes similaires pendant son préentraînement : leur identité et celle du jeu cible doivent être documentées au mieux, sans certitude inventée. **L :** préserve statut « audit, pas entraînement », prompts, tokenizer et révisions. **S :** aucun effet TL prouvé. **Résultat :** adapter A0 sur les 600 contrôles ou choisir systématiquement la meilleure version à partir de ces contrôles rendrait la comparaison biaisée.

### E25 — Risque d'oubli, transfert négatif et contraintes matérielles [C,H3]

**D :** l'adaptation à des séquences de quatre champs peut réduire certaines performances sur des requêtes générales du modèle B ou, inversement, n'améliorer que le format cible sans transférer utilement des abstractions. Il faudrait donc observer **le domaine cible, des tâches sources tenues à part et les coûts**. Aucun chiffre n'est disponible ici. **L :** peut référencer différentes évaluations et conditions, sans que « oubli catastrophique » ou « transfert réussi » soient des états scientifiques TL calculés par défaut. **S :** aucun schème n'est déclaré disparu parce qu'un score baisse. **Résultat :** LoRA peut réduire le nombre de paramètres modifiés ; elle **ne garantit pas** préservation générale, absence de négative transfer ou économie totale.

### E26 — Les schèmes peuvent rester distribués dans B et ses adaptations [C]

**D :** avec accès autorisé, peut mesurer embeddings, activations, attention, sorties ou variations de sensibilités ; l'architecture B comporte plusieurs couches et une tokenisation propre. **L :** référence les sondes et leurs supports ; ne décide pas qu'une tête d'attention, un adapter ou un paramètre constitue automatiquement un schème. **S :** le contenu « lieu/action », « animal/action », « couleur corrélée » peut être représenté, partiellement conservé, recombiné ou trompeur ; sa forme exacte n'est pas établie par une simple prédiction. **Résultat :** accès optionnel aux représentations **sans ontologie de neuf objets** ni prétention d'extraction exhaustive.

### E27 — Une génération ne modifie normalement pas les paramètres [C]

**D :** effectue une production autorégressive sous mode inférence, puis demande une nouvelle génération avec le même adapter et la même configuration. Le contexte/KV cache peut changer temporairement ; les poids de B et de l'adapter n'ont pas été entraînés par cette seule génération. **L :** une émission de texte peut être résultat de Pratique ou Discours selon contexte applicable, mais n'est pas automatiquement un Message acquis, un Rite ou une transformation de D0. **S :** output nouveau ≠ nouveau schème acquis. **Résultat :** distinguer **inférence temporaire, adaptation persistante du modèle et transformation scientifique TL**.

## 4. Traversée III — Vie communautaire et réutilisation de moyens

### E28 — D2 entre dans S4 et reçoit une ressource de génération [C,H4]

**D :** ajoute un candidat D2 et lui rend B accessible, éventuellement B+A1 sous autorisations, pour examiner les nouvelles combinaisons. **L :** Complément de S4, non nouvelle Constitution ; admission scientifique non déduite d'un chargement d'adapter. **S :** D2 scientifique uniquement sous H4 ; aucune génération supplémentaire de Tradition. **Résultat :** un même B peut soutenir plusieurs participants avec des parcours distincts ; « un modèle = un Disciple » échoue ici.

### E29 — D1 transmet à D2 une Pratique et une fonction de sonde [C,H4]

**D :** fournit format d'entrée, fonction contrastive, références B/T_B et méthode d'évaluation, sans lui céder automatiquement les fichiers d'adaptateur ou les droits d'exécution. **L :** doit permettre transmission du contenu réellement disponible en conservant dépendances et provenance ; un Disciple aide un autre sans devenir automatiquement son Maître. **S :** D2 pourrait utiliser la Pratique mais ne reçoit ni Expérience vécue ni Compétences de D1 de façon automatique. **Résultat :** transfert de **moyens informatiques** distinct de transmission scientifique des acquis TL.

### E30 — Dépendances : un adaptateur isolé ne reconstruit pas un modèle utilisable [C]

**D :** D2 reçoit les fichiers de l'adapter A1, **sans** accès à la révision exacte de B/T_B. Il ne peut pas raisonnablement reproduire les sorties attendues : configuration et poids de base doivent être récupérés/validés. **L :** référence des dépendances manquantes et retourne une indisponibilité appropriée, sans inventer la base à partir de l'adapter. **S :** pas de Pratique effectuée, pas d'échec scientifique personnel imputable à D2. **Résultat :** point de rupture **spécifique au transfert learning**, que SIM-001–003 avaient peu sollicité.

### E31 — Le partage mutable et la fusion d'adaptateurs [C]

**D :** un opérateur tente de fusionner A0 dans une copie de B, puis de réutiliser la même instance comme « base » pour A1. Cela change les conditions expérimentales et la provenance ; si la fusion ou la quantification est incomplète, elle peut produire une ressource incompatible. **L :** doit préserver l'immuabilité déclarée de B, empêcher ou détecter les modifications incompatibles, et distinguer fusion technique de contribution ou de Tradition ; aucun « merge des Traditions » n'en découle. **S :** D0/D1 restent distincts et leurs acquis ne fusionnent pas. **Résultat :** vérifier versionnement, graphe de dépendances et éventuels tests d'équivalence avant/après fusion ; ne pas supposer une addition associative de connaissances.



### E32 — Communauté et Cohorte candidate : deux adaptateurs ne font pas deux générations [C,H1,H4]

**D :** propose une activité commune entre D0, D1, D2 et un candidat D3 mobilisant éventuellement un autre jeu de ressources. **L :** peut représenter le collectif de travail candidat, ses membres et activités ; `TLC-FC-16-COHORT-001` est `structural_only` et ses réserves théoriques sont préservées. **S :** K0 demeure une **Cohorte candidate**, distincte d'une Communauté et de tous les clusters de paramètres ; les modèles B+A0 et B+A1 ne forment ni une Cohorte ni deux Générations scientifiques. **Résultat :** l'identité de participants ne dérive pas du hash d'un adapter.

### E33 — Désaccord sur l'adaptation « meilleure » [C,H1]

**D :** D0 privilégie la régularité de sortie sur les contextes cibles ; D1 invoque le comportement hors domaine et la fidélité aux contextes non modifiés ; D2 réclame la provenance complète de l'adaptateur. **L :** organise des contributions/évaluations pertinentes selon les autorités applicables, non un vote magique ni une somme de scores incompatibles ; `18-011/013`, `34-091/098` imposent leurs opérandes/contraintes. **S :** divergences et preuves partielles conservées, pas de Validation communautaire scientifiquement achevée. **Résultat :** « le modèle génère bien » n'est pas une décision de la Communauté TL.

### E34 — Une contribution devient un Artefact candidat [C]

**D :** D1 produit une fonction de comparaison des complétions avec son protocole, incluant segmentation des cibles, versions B/T_B/A1, licence, données de référence et limites. Elle peut être publiée comme ressource informatique. **L :** distingue contenu, auteur, provenance, révisions, dépendances et éventuelle reconnaissance ; le fichier de poids A1 n'est pas, à lui seul, un Livre sacré. **S :** contribution attribuable ; aucune Compétence ni Patrimoine reconnu n'est automatiquement obtenu. **Résultat :** l'utilité d'un outil ne qualifie pas son statut scientifique.

### E35 — Livre sacré, Cadre pratique et rites : l'intégration reste conditionnelle [H5,C]

**D :** une instance compétente examine une révision de la contribution ; une activité de sondage est répétée à chaque contrôle. **L :** peut référencer un Artefact validé **uniquement sous H5** ; Cadre pratique regroupe moyens/conditions des Pratiques sans devenir une quatrième entité ; répétitions n'impliquent pas ritualisation scientifique. L'Exécution du parcours prévoit sollicitations globales, orientées, ciblées et issues du fonctionnement, sans ordonnanceur global permanent. **S :** la version pourrait entrer dans un corpus reconnu sous H5, mais aucune Tradition n'est produite par un simple dépôt de fichiers. **Résultat :** « adapter entraîné », « Artefact reconnu », « rite réalisé » et « Tradition développée » doivent rester séparés.

### E36 — D1 devient candidat Maître-relais [C,H6]

**D :** observe des propositions autonomes de D1 et une fonction partageable, mais ne possède pas toutes les preuves de sa maîtrise scientifique. **L :** `34-108` est `structural_only` ; la promotion ne peut être calculée à partir de loss ou de perplexité. **S :** D1 peut travailler de façon autonome sans être Maître ; sous **H6 seulement**, D1 peut exercer aussi comme M1, même acteur scientifique, rôle supplémentaire. **Résultat :** une adaptation performante de B ne crée pas son transmetteur TL.

### E37 — Transmission conditionnelle à D3 et filiation [H4,H6]

**D :** fournit B/T_B et, si disponibles et autorisées, une Pratique, une fonction et une contribution reconnue à D3 ; D3 peut choisir une architecture/ressource différente, sans obliger M1 à connaître toutes ses réponses. **L :** conserve les relations et la filiation M0→D1/M1→D3 sous conditions scientifiques ; l'apparition d'une nouvelle Génération n'est pas déduite d'un numéro de version ni d'une phase de fine-tuning. **S :** nouvelle relation de transmission candidate, mais ni Génération qualifiée ni schème reçu automatiquement. **Résultat :** **héritage TL interne ≠ modèle source préentraîné ≠ adapter reçu**.

### E38 — Cascade, branches et éventuel développement de Tradition [H5,H6]

**D :** deux trajectoires techniques coexistent : D0 poursuit A0 ; M1/D3 peuvent utiliser B+A1 ou une adaptation ultérieure. **L :** distingue graphe de ressources (base→adaptateurs), graphe de filiation scientifique et éventuelles branches de Tradition. Les contrats de Cascade et fidélité culturelle restent soumis à leurs conditions ; `25-007` exige quatre catégories de preuves externes. **S :** sous H5/H6, héritages et contributions peuvent être examinés ; **aucune Tradition vivante n'a été démontrée**. **Résultat :** « branche LoRA » n'est pas automatiquement une branche de Tradition, même si plusieurs générations de fichiers existent.

### E39 — Reprise après incident : checkpoint partiel et effet indéterminé [C]

**D :** un entraînement d'A0 est interrompu après écriture partielle du checkpoint adapter ou modification externe. Un fichier de poids seul ne suffit pas nécessairement à reprendre exactement : version B/T_B, état de l'optimiseur, scheduler, RNG, position de lecture du dataset et configuration du fine-tuning peuvent manquer. **L :** le runtime actuel distingue annulation avant callback et `OUTCOME_INDETERMINATE` après effet éventuel ; aucun retry/rollback universel. **S :** aucune Pratique considérée comme achevée, aucun acquis TL nouveau ni double rite ne résulte de l'incident. **Résultat :** **réutiliser un adapter pour inférence**, **reproduire exactement un entraînement** et **continuer scientifiquement S4** imposent des états différents.

### E40 — S4 continue ; un autre système S5 peut mobiliser les ressources, pas hériter automatiquement de la Tradition [C]

**D :** consulte S4 après le travail initial, complète ses données ou propose un autre travail de génération, sans reconstruire M0/C0/Apôtres ; peut aussi constituer un **S5** utilisant une ressource B+A1 ou une Tradition réellement accessible, selon le mode de constitution choisi. **L :** distingue complément de S4, reprise d'activité, continuation de S4, usage externe des poids/adapters et **réutilisation scientifique d'une Tradition** ; `.tl` n'est pas encore un format normatif de restauration. **S :** continuité des identités/relations scientifiquement établies de S4, sans que S5 hérite automatiquement de D0/D1, des qualifications de M0/C0 ou de leur Expérience vécue. **Résultat :** toute la chaîne de conception reste intelligible ; **l'exécution TL de bout en bout demeure non démontrée**.

## 5. État final du système S4 — sans promotion artificielle

| Élément | Statut final strict |
|---|---|
| Mission et Problème | [C] définis ; tâche initiale de génération conditionnelle |
| Modèle source B | [R] modèle préentraîné externe existe ; [N] aucune version chargée/vérifiée localement |
| Tokenizer T_B et version des poids | [C] dépendances identifiées ; [N] checksum/révision non acquis ici |
| Dataset 3 200 / vérification 600 | [R] protocole historique sans TL ; [C] réutilisation cible proposée |
| S4 constitué | [C] structure représentable, non créée par un test tllib |
| M0, C0 | [N] qualifications non établies ; H1 |
| D0, D1 | [C] Apôtres candidats ; [H2] admissions supposées |
| D2, D3 | [C] candidats entrants ; [H4] admissions supposées |
| A0 / A1 | [C] adaptations distinctes de B ; [H3] entraînement classique supposé ; **aucuns poids adaptés réels générés** |
| Sorties Qwen B / B+A0 / B+A1 | [N] aucune sortie ni score de génération calculé |
| Résultats du benchmark 04_generation | [R] exécutés **sans TL, sans Qwen et sans transfert learning** |
| Message, Principes, Valeurs, Vertus | [C] objets et relations pertinents ; aucune qualification scientifique fabriquée |
| Capacités, Compétences, Expérience vécue | [N] pas de transformation scientifique attestée par un adapter |
| Schèmes représentationnels | [N] supports possibles, pas d'inventaire exhaustif |
| Contribution de D1 et Artefact | [C] ressource candidate ; [H5] reconnaissance supposée seulement |
| Évaluation–Régulation communautaire | [N] pas d'opération complète avec toutes les preuves produites |
| Cohorte K0, Générations et Cascade | [C] configurations candidates ; qualifications sous H4/H6, non démontrées |
| M1 | [H6] Maître-relais conditionnel, jamais promu depuis un score ML |
| Tradition | [N] pas de Tradition scientifique développée ou reconnue |
| Reprise de S4 et usage S5 | [C] modes fonctionnels conçus, réalisation technique non testée |
| Gain d'efficacité ou de qualité du transfert | [N] **aucune mesure Qwen/LoRA exécutée, aucun bénéfice TL établi** |

**Position scientifique :** un modèle préentraîné contient des représentations acquises dans une histoire d'entraînement informatique antérieure à S4 ; **cela ne donne pas automatiquement à D0 une Expérience vécue au titre d'un parcours TL qu'il n'a pas eu**. Sous H3, un adapter pourrait modifier les fonctions du modèle ; l'acquisition scientifique du Disciple reste une question séparée.



## 6. Couverture scientifique : trois entités, huit objets, trente relations

La couverture signifie « une situation et une frontière ont été examinées », **pas** « cette relation ou cet objet scientifique a été exécuté, démontré ou validé ».

### 6.1. Les huit objets fondamentaux dans le transfert learning

| Objet TL | Manifestation éventuelle dans S4 | Ce que l'on ne peut pas conclure |
|---|---|---|
| **Message** | M0 propose de vérifier l'effet de la couleur ; son Discours pourrait utiliser exemples et fonction contrastive | Prompt, tokens, poids transmis et Message compris ne sont pas la même chose |
| **Principes** | M0/D1 peuvent discuter des relations pertinentes des séquences et de leurs conditions | Corrélation couleur–animal ou règle de décodage ne devient pas automatiquement Principe TL vrai |
| **Valeurs** | Orientations scientifiques et exigences de recevabilité des pratiques | Une préférence pour BLEU/ROUGE, une loss ou un choix de licence ne constituent pas directement une Valeur TL |
| **Vertus** | Dispositions éventuellement manifestées dans un parcours d'examen et de correction | Choisir LoRA, corriger un prompt ou accepter une critique une fois ne prouve pas une Vertu acquise |
| **Capacités** | Possibilités scientifiques d'agir, transmettre et se transformer selon les qualifications | Taille GPU, nombre de couches ou disponibilité d'A1 ne sont pas des Capacités TL par identité |
| **Compétences** | Maîtrise éventuelle de l'interprétation et de l'usage des Pratiques | Générer l'action attendue ou réduire la perplexité ne démontre aucune Compétence TL |
| **Pratique** | Réutilisation de B, adaptation LoRA, sondes, comparaison, examen des sorties et corpus | Fonction `train()` ou `generate()` ≠ transformation scientifique automatiquement accomplie |
| **Expérience vécue** | Contenus représentationnels acquis/intégrés/conservés au cours du parcours du Disciple, s'ils sont effectivement établis | Les poids préentraînés de B, l'adapter A0, un état de KV-cache ou un journal ne constituent pas par défaut l'Expérience vécue de D0 |

Les schèmes peuvent concerner structures de séquence, associations animal–lieu–action, couleur trompeuse, abstractions préexistantes, adaptations distribuées et relations entre contextes. Leur contenu n'est pas une « neuvième colonne TL » et **le même adaptateur ne garantit pas le même schème scientifiquement acquis par deux Disciples**.

### 6.2. Six types de relations Entité–Entité, examinés

| Type exact | Épisode | Résultat et limite |
|---|---|---|
| **Maître–Disciple** | M0→D0/D1 E16–E18, M1→D3 sous H6 | Les qualifications/admissions sont H1/H2/H4/H6, non prouvées |
| **Maître–plusieurs Disciples** | Une même proposition M0 pour D0 et D1 | Composition scientifique collective propre, pas somme de deux M–D ni une Cohorte automatiquement constituée |
| **Maître–Maître** | M0 et D1/M1 sous H6 | Relation candidate après reconnaissance de M1, distincte de la compatibilité de deux adapters |
| **Disciple–Disciple** | D1 transmet une fonction à D2 E29 | Assistance entre pairs ≠ filiation, ni transfert direct de Compétence |
| **Maître–Communauté** | M0 contribue à l'examen de C0 | Avis du Maître ≠ décision valide par défaut |
| **Disciple–Communauté** | D1 propose une contribution E33–E35 | Proposition, validation et reconnaissance restent des activités distinctes |

### 6.3. Les 24 relations Entité–Objet (huit objets × trois entités)

| Objet | Maître–Objet | Disciple–Objet | Communauté–Objet |
|---|---|---|---|
| Message | M0 propose une investigation | D0/D1 reçoivent/écartent/examinent | C0 peut discuter les contenus/propositions |
| Principes | M0 peut guider une hypothèse de portée limitée | D0/D1 examinent les contre-exemples | C0 peut examiner leur portée sans inventer de Principe |
| Valeurs | Orientations scientifiques de M0 à établir | Orientations des Disciples à établir | Normes et Valeurs partagées exigent leurs conditions propres |
| Vertus | Exemplarité requise de M0 non prouvée | Comportements d'examen ≠ dispositions acquises | Appréciations collectives conditionnelles |
| Capacités | Maîtrise/transmission propres à M0 | Modèles, CPU et adapters ne déterminent pas automatiquement les Capacités | Capacité collective de transmission distincte du nombre d'adapters |
| Compétences | Maîtrise de M0 non issue des poids B | Génération valide ≠ Compétence scientifique reconnue | Reconnaissance n'est pas le vote d'un benchmark |
| Pratique | M0 propose/guide une Pratique possible | D0/D1 réalisent hypothétiquement des activités différentes | Pratiques partagées, évaluées ou coordonnées si autorisé |
| Expérience vécue | Acquis antérieurs de M0 seulement si établis | B, A0, A1 et KV-cache ne suffisent pas à l'Expérience vécue | Mémoire collective distincte d'une collection d'adapters |

**Total : six + vingt-quatre = trente types.** La documentation n'établit pas **trente instances scientifiquement actives** dans S4. Une relation Entité–Objet conserve ses compositions spécifiques et ne se réduit pas à un pointeur dans une table.

## 7. Sept phases scientifiques, sept dimensions et autres mécanismes

### 7.1. Les sept phases, sans alignement sur les epochs de fine-tuning

| Phase TL | Épisodes qui la mettent à l'épreuve | État scientifiquement justifiable |
|---|---|---|
| **Initiation** | E03–E04 | Candidats et admission seulement sous H1/H2 ; `34-034 structural_only` |
| **Imprégnation** | E07–E17 | Exposition aux données/Discours possible ; réception assimilée et résonance non démontrées |
| **Guidage** | E16–E18 | Proposition acceptée/ignorée ; `34-053` ne fournit pas de Guidage causal exécuté |
| **Incorporation** | E09–E27 | Adaptation LoRA et Pratiques classiques possibles sous H3 ; transformation TL distincte |
| **Intégration** | E25–E31 | Cohérence/maintien éventuel de contenus, mais aucune Expérience vécue scientifiquement intégrée prouvée |
| **Validation** | E32–E35 | Observations, délibérations et corpus conditionnel H5 ; pas de Validation scientifique calculée |
| **Autonomisation** | E36–E38 | D1 peut proposer des Pratiques ; statut M1 seulement H6 ; Génération/Cascade non obtenues |

Un nombre d'epochs, un checkpoint adapter, un rang LoRA, les étapes 400/3 200 et les multiples générations de tokens **ne sont pas des phases, Cohortes ou Générations TL**.

### 7.2. Sept dimensions complémentaires

| Dimension | Épreuve propre au transfert | Limite |
|---|---|---|
| **Temporalité** | Préhistoire de B avant S4, versions A0/A1, segments 1–400 puis 401–3 200, reprises | Trois temps distincts : préentraînement du modèle, activités S4, filiation scientifique |
| **Mémoire** | Checkpoint B, adapter, optimizer, provenance et historique ; mémoire collective séparée | Une collection de `.safetensors` ne constitue pas la Mémoire TL ni la Tradition |
| **Contexte** | Changement couleur/animal, format du prompt, mode de décodage, domaine source/cible | Une adaptation valide localement ne prouve pas fidélité ou robustesse hors domaine |
| **Culture** | Fidélité des contributions et adaptation du patrimoine sous une autorité pertinente | Comparer cosine de poids, BLEU ou perplexité ne prouve pas la fidélité culturelle TL |
| **Identité** | D1 reste même Disciple avec B, A1 et, éventuellement, rôle M1 | Changer d'adapter ou d'identifiant de checkpoint ne crée pas une autre identité scientifique |
| **Réflexivité** | Examen par D1/M0 de l'effet couleur et des biais du protocole | Une baisse de loss n'est pas une Réflexivité scientifique automatique |
| **Finalité** | Mission ouverte ; même modèle supportant plusieurs travaux de génération | Nouveau modèle, adaptation ou langue de sortie n'imposent pas une nouvelle Mission |

### 7.3. Structures et qualités transversales

| Élément | Épreuve | Résultat et risque |
|---|---|---|
| **Cohorte** | K0 regroupe D0/D1/D2/D3 candidats | Adapter partagé ≠ Cohorte ; condition scientifique indépendante |
| **Communauté** | Désaccords sur les évaluations ; décision habilitée | Aucune validation automatique sur perte/perplexité/score |
| **Cadre pratique** | B, T_B, données, fonctions, environnement CPU/GPU et conditions de Pratique | Contexte composé ; pas nouvelle entité ni classe scientifique universelle |
| **Rites et ritualisation** | Évaluations répétées ; sollicitations issues d'activités | Refaire `generate()` à chaque checkpoint ne devient pas rituel par répétition |
| **Artefact et Livre sacré** | Fonction avec protocole/version/adaptateurs | Dépôt technique ≠ reconnaissance ; H5 seulement |
| **Génération** | M1→D3 sous H6 | Filiation ≠ promotion scientifiquement exécutée ni « génération 2 » des checkpoints |
| **Cascade et branches** | A0 et A1 coexistent, M1 transmet à D3 sous conditions | Branche d'adaptateurs ≠ branche de Tradition, fusion de poids ≠ fusion de Traditions |
| **Tradition** | Contribution et transmission éventuelles | Pas de Tradition prouvée par stockage de B/A0/A1 |
| **Interopérabilité** | Tokenizer, modèles gelés, adapters, buffers, PyTorch ↔ C++ | Risques de formats, version, durée de vie, absence de provider et mismatch |
| **Concurrence** | B partagé, adaptateurs modifiés, fusion/copie | Risque d'état mutable ou adapter actif erroné, fausse attribution d'acquis |
| **Robustesse / biais** | Couleur trompeuse, contextes absents, décodage libre | Aucun gain démontré ; un modèle adapté peut rester fragile |
| **Équité** | Plusieurs origines de textes et distributions ; garanties de licence/provenance | Pas d'équité ou neutralité démontrée sans protocole adapté |
| **Efficacité / faible données** | Transfert B, LoRA, reuse, coûts initiaux et contrôle | Mémoire des gradients réduite selon PEFT, **mais coût global TL non mesuré** |
| **Continuité** | Reprise après interruption, compléments de S4 et usage S5 | Reproduire un entraînement ≠ recharger un adapter pour inférence ≠ poursuivre S4 |
| **Composition** | Base+adapter+tokenizer+protocole+résultats+relations | Dépendances explicites, ne pas sommer des objets scientifiques distincts |

## 8. Contrats scientifiques : ce qu'ils permettent réellement

Statuts ci-dessous vérifiés dans les `manifest.json` des handoffs de `tllib-specs/main` ; leur existence ne signifie **pas** qu'un handler de domaine correspondant est actuellement implémenté et testé dans tllib.

| Handoff TLC-FC | Statut d'exécution | Conséquence pour S4 |
|---|---|---|
| `34-TRANSMISSION-LIFECYCLE-034` | `structural_only` | Initiation conservée, transition scientifique non exécutée |
| `34-TRANSMISSION-LIFECYCLE-053` | `structural_only` | Famille d'opérateurs pédagogiques représentable, procédure concrète non inventée |
| `34-TRANSMISSION-LIFECYCLE-061` | `structural_only` | Feedback causal avec noyau externe non construit, aucune causalité de Guidage déduite |
| `34-TRANSMISSION-LIFECYCLE-091` | `conditionally_executable` | Validation exige évaluateurs, poids, sources et paramètres requis ; aucune note fabriquée |
| `34-TRANSMISSION-LIFECYCLE-098` | `conditionally_executable` | Validation finale soumise aux deux seuils applicables ; pas de seuil choisi pour l'exemple |
| `34-TRANSMISSION-LIFECYCLE-108` | `structural_only` | Propagation intergénérationnelle non produite par présence d'un adapter ou d'une copie |
| `18-EVALUATION-011` | `conditionally_executable` | Moyenne des pairs seulement si ensemble admissible non vide ; pas de zéro substitué |
| `18-EVALUATION-013` | `conditionally_executable` | Agrégation multisource nécessite quatre sources/contraintes ; ne pas mélanger loss et métriques TL |
| `19-REGULATION-005` | `conditionally_executable` | Calcule un delta uniquement sous conditions ; **n'actualise pas des poids Qwen par lui-même** |
| `16-COHORT-001` | `structural_only` | Profil de Cohorte réservé, pas de cohésion scientifique inférée d'un groupe de models |
| `25-CULTURE-007` | `conditionally_executable` | Fidélité exige quatre catégories de preuves externes, non comparaison de checkpoints |

**Frontière de réalisabilité :** S4 ne possède ni toutes les preuves initiales ni les opérations scientifiques exécutables pour devenir un système TL complet. Un modèle causal adaptatif ordinaire peut fonctionner sans la science TL ; l'inverse — une initiation, une Validation ou une transmission scientifiques obtenues par simple chargement de modèle — serait faux. Cette réserve est déjà connue dans les contrats ; il ne faut pas la corriger en inventant des équations.



## 9. Registre propre à SIM-004 : problèmes, incohérences, reliquats

| ID | Constat et conséquence dans S4 | Qualification **après vérification** | Suite minimale justifiée |
|---|---|---|---|
| **SIM4-F01** | Assimiler le **modèle préentraîné** à M0 ou les poids reçus à une Tradition ferait naître un faux Maître et une fausse filiation | **Risque de contresens scientifique**, pas contradiction du design actuel | Vérifier les types d'entités et objets dans les APIs et la documentation |
| **SIM4-F02** | Un adapter LoRA seul ne permet pas toujours de reconstruire un modèle : dépendance à la bonne base B, au tokenizer T_B, à la config et à la version | **Raccord technique critique** | Résoudre graphe des dépendances, revisions, empreintes, licences et compatibilités |
| **SIM4-F03** | Le base model peut être partagé tandis que deux adaptations A0/A1 restent indépendantes et peuvent être activées successivement | **Identité/attribution/concurrence** | Tester activation d'adapter par invocation, immuabilité de B, isolation des mutants et traçabilité des sorties |
| **SIM4-F04** | Une action cible peut occuper plusieurs sub-tokens : un seul logit ne constitue pas la probabilité d'une action écrite | **Erreur de protocole de génération** | Scorer les séquences complètes, définir le traitement du délimiteur, des longueurs et des formats |
| **SIM4-F05** | Comparer directement les probabilités du vieux réseau 11 tokens aux logits Qwen/BPE serait invalide | **Incommensurabilité des sorties et historiques** | Standardiser les évaluations sur le même domaine et documenter les protocoles ; ne pas recycler les scores sans TL |
| **SIM4-F06** | Le changement de distribution après 400 exemples peut expliquer un changement de comportement même sans Guidage TL | **Risque de fausse causalité** | Séparer effet du corpus, fine-tuning, base préentraînée et effet de l'organisation TL par contrôles appropriés |
| **SIM4-F07** | L'exemple `chat,jardin,rouge` est absent au début ; sa génération ultérieure peut venir du préentraînement, d'une régularité déjà présente, de l'adaptation ou du hasard du décodage | **Attribution d'acquis non démontrée** | Comparer B, B+A0/B+A1, contextes vus/inédits, sorties contrôlées et historique de données |
| **SIM4-F08** | Une amélioration dans le domaine cible peut coexister avec un transfert négatif ou une dégradation hors domaine | **Risque empirique non mesuré** | Évaluer données cibles et tests de rétention hors domaine, sans inventer « oubli » ou « gain » |
| **SIM4-F09** | Checkpoint d'adapter pour inférence ≠ état complet permettant **reprise exacte de l'entraînement** | **Persistance technique**, déjà prévue dans la conception de la Continuité | Conserver/référencer optimizer, scheduler, RNG, étape, itérateur de données, versions et état externe selon usage |
| **SIM4-F10** | Fusion d'adapter, quantification ou changement de base peut altérer un modèle partagé et toutes les comparaisons | **Cohérence/interopérabilité** | Versionner états, isoler copies, contrôler compatibilité, prévenir ou réconcilier mutations externes |
| **SIM4-F11** | La provenance, la licence et la configuration exacte du modèle préentraîné n'ont **pas** été fixées dans un artefact téléchargé | **Réserve d'entrée du scénario**, pas défaut de TL | Exiger informations réelles lors d'un essai pratique et ne pas prétendre connaître le checkpoint utilisé |
| **SIM4-F12** | Les schèmes peuvent être distribués dans B et dans l'effet de A0/A1 ; ni un poids LoRA ni une activation ne les inventorie | **Frontière d'observation scientifique**, déjà reconnue | Accès sélectif aux sondes/états si disponibles, sans convertir les poids en objets TL |
| **SIM4-F13** | Aucun apprentissage TL, Initiation, Guidage causal, Validation, Maître-relais ou Cascade scientifiquement exécuté n'est établi | **Limite de contrats et preuves**, non simplement « manque d'API » | Exposer les conditions non satisfaites, ne jamais transformer les H1–H6 en réussites |
| **SIM4-F14** | Une fonction de comparaison, un adapter ou un dépôt d'objets n'est pas une contribution reconnue, un Livre sacré ou une Tradition vivante | **Frontière patrimoine/relations**, correctement conçue | Conserver attribution, décisions, preuves et portée de reconnaissance séparées |
| **SIM4-F15** | La mémoire utilisée par un adapter LoRA peut être moindre qu'un fine-tuning intégral, mais l'ensemble B/activation/contrôles/stockage a un coût réel | **Performance/efficacité non prouvées** | Instrumenter mémoire, durée, CPU/GPU, données, évaluation, sauvegarde, coût d'intervention ; aucun gain TL proclamé |
| **SIM4-F16** | Le benchmark `04_generation` n'a **aucun modèle préentraîné Qwen ni transfert LoRA**, et les originaux/checkpoints sont conservés hors des seuls Markdown du dépôt | **Limite de référence/reproduction** | Ne pas baptiser l'ancien benchmark « transfert learning » ; acquérir les originaux et exécuter un protocole distinct pour mesurer |

### 9.1. Ce qui constitue vraiment un problème de conception

**Aucune contradiction générale nouvelle démontrée** entre les trois entités, huit objets et trente relations. Les cinq responsabilités fonctionnelles `Constituer → Consulter → Compléter → Exécuter → Continuité` existent déjà. Les études du Maître, Disciple, Pratique, Tradition et composition couvrent expressément l'indépendance entre identités scientifiques, modèle, ressources, Pratiques et héritage. **Une interface Python qui confondrait B et M0 serait un bug de conception/implémentation de l'interface, pas la preuve d'une équation TL fausse.**

**Risques techniques réellement aggravés par le transfert** : dépendances du modèle source et tokenizer (F02), sélection d'adaptateur actif sur base partagée (F03), adaptation/hypothèses d'évaluation à une autre tokenisation (F04–F05), sources d'acquisition (F07), reprise des états d'optimisation (F09), fusion et versionnement (F10).

**Frontière scientifique toujours sévère** : les contrats structurels ne suffisent pas à produire les transformations désirées (F13), et les autres contrats conditionnels exigent des opérandes et providers réels. L'existence du modèle Qwen et de LoRA ne change rien aux conditions de Maîtrise, Initiation, Guidage, acquis, Communauté, Génération et Tradition.

**Reliquats documentaires** : aucun défaut de contenu normatif nouvellement localisé dans la théorie ou les mathématiques. Les scripts et checkpoints du benchmark sans TL sont référencés mais non inspectables depuis le dépôt ; l'absence de téléchargement effectif de Qwen dans cette étude est **une limitation honnêtement déclarée du scénario**, pas une anomalie de ses modèles publiés.

## 10. Confrontation complète à SIM-001, SIM-002 et SIM-003

### 10.1. Les 13 constats de SIM-001

| Constat | Statut dans SIM-004 | Apport du transfert |
|---|---|---|
| **F01** M0/C0 | **Précisé ; non résolu scientifiquement** | B préentraîné ne dispense d'aucune qualification des rôles |
| **F02** contenu → Pratique | **Confirmé comme raccord technique à tester** | Fonction contrastive, tokenizer et adaptateur doivent être réellement invocables |
| **F03** contenu dynamique vs registry TL | **Confirmé comme frontière d'architecture** | Charger un nouvel adapter ne doit pas créer une feature TLC-FC normative |
| **F04** ressources partagées | **Renforcé** | Base B immuable, deux adaptateurs actifs/mutables selon invocation |
| **F05** résultat informatique vs acquis | **Renforcé** | Sortie générée et réduction de loss ne prouvent aucune transformation TL |
| **F06** acquisition/Expérience vécue | **Toujours ouvert** | Préentraînement et schèmes du modèle externe ne sont pas d'emblée les acquis de D0 |
| **F07** validation communautaire | **Toujours ouvert** | Les mesures de génération ne fournissent pas les évaluateurs/poids et conditions requis |
| **F08** Cohortes/Générations/relais | **Toujours ouvert** | « Version 2 d'adapter » ≠ Génération ; M1 seulement H6 |
| **F09** sollicitations et orchestration | **Implémentation restante** | Adapter chargé/sollicitation ciblée, interventions et effets à contrôler |
| **F10** patrimoine et Tradition | **Précisé** | Modèle de base, adapter, Artefact et Tradition ont quatre statuts différents |
| **F11** persistance/reprise | **Renforcé** | Poids d'adapter seuls insuffisants pour reprise exacte d'entraînement |
| **F12** portabilité `.tl` | **Toujours ouvert** | Package modèle, reprise S4 et réutilisation scientifique dans S5 ne sont pas équivalents |
| **F13** robustesse/biais/coûts | **Non démontré** | Coûts LoRA et bénéfices TL ne peuvent être inférés d'une fiche de modèle |

### 10.2. Les 12 constats de SIM-002

| Constat | Statut après SIM-004 | Apport nouveau |
|---|---|---|
| **SIM2-F01** observation des schèmes | **Précisé** | Base préentraînée et adaptateurs possèdent des supports représentationnels différents |
| **SIM2-F02** fausse attribution causale | **Renforcé** | Effet corpus + source préentraînée + adapter + intervention TL, au moins quatre facteurs à séparer |
| **SIM2-F03** archive du benchmark | **Toujours ouvert dans le dépôt** | Origines historiques 04_generation pareillement conservées séparément |
| **SIM2-F04** transfert de fonction | **Renforcé** | Tokénisation, base, adapters et protocole sont des dépendances supplémentaires |
| **SIM2-F05** partage de ressources | **Renforcé** | Base partagée et changement d'adapter actif peuvent fausser les sorties |
| **SIM2-F06** poids/sondes ≠ schèmes | **Confirmé** | Paramètres LoRA/embeddings/activations ne deviennent pas des unités TL |
| **SIM2-F07** contrats structurels | **Toujours ouvert scientifiquement** | Aucune opération scientifique TL rendue exécutable par le modèle externe |
| **SIM2-F08** preuves d'évaluation | **Toujours ouvert** | Perplexité/validité de sortie ne remplacent pas sources d'évaluation et reconnaissance |
| **SIM2-F09** provenance/temps | **Renforcé** | Histoire du préentraînement externe distincte des événements D0/D1 |
| **SIM2-F10** artefact/Tradition | **Confirmé comme distinction** | Un adapter peut être utile et portable sans être Tradition |
| **SIM2-F11** provider/reprise | **Renforcé** | Optimizer/scheduler/RNG et état externe nécessaire après interruption |
| **SIM2-F12** pas de bénéfice TL mesuré | **Toujours ouvert** | Modèle réel existant mais **aucune** adaptation réellement exécutée |

### 10.3. Les 14 constats de SIM-003

| Constat | Statut après SIM-004 | Différence propre à la génération |
|---|---|---|
| **SIM3-F01** clusters ≠ Cohortes | **Préservé** | Clusters d'adapters ou lots de séquences ne deviennent pas Cohortes TL |
| **SIM3-F02** nombre de groupes prescrit | **Sans équivalent direct** | Ici la cible est une complétion conditionnelle, mais un nombre d'actions imposé reste un choix de protocole |
| **SIM3-F03** labels de clusters arbitraires | **Sans équivalent direct** | Un ID d'adapter reste technique, pas l'identité scientifique du Disciple |
| **SIM3-F04** API de modèles hétérogènes | **Renforcé** | Base causal LM, tokenizer BPE, adapters PEFT et scores de réponses diffèrent du `predict` classique |
| **SIM3-F05** labels d'audit | **Précisé** | Vérification indépendante et sondes ne doivent pas contaminer la Pratique d'entraînement |
| **SIM3-F06** mesures incompatibles | **Renforcé** | Perplexité, logprobs, complétion valide, loss et mesures TL ne se somment pas librement |
| **SIM3-F07** dérive source vs effet TL | **Confirmé** | Changement après 400 exemples demeure une cause explicative concurrente |
| **SIM3-F08** observabilité des organisations | **Précisé** | Effets préexistants dans B et adaptations A0/A1 difficiles à isoler |
| **SIM3-F09** sonde DBSCAN | **Hors périmètre, non résolu** | SIM-004 ne vérifie pas les originaux DBSCAN et ne prétend pas effacer l'ancienne réserve |
| **SIM3-F10** originaux séparés | **Confirmé dans le dépôt** | Corpus 04_generation/checkpoints décrits hors des seuls Markdown |
| **SIM3-F11** concurrence/attribution | **Renforcé** | Partage B, activation d'adapter, fusion et état mutable externe |
| **SIM3-F12** limites des contrats | **Toujours ouvert scientifiquement** | Conditions TL inchangées même si LoRA est exécutable par PyTorch |
| **SIM3-F13** patrimoine/Tradition | **Renforcé** | Modèles/poids/adapters ne sont pas Traditions par leur seule origine |
| **SIM3-F14** coûts et bénéfices | **Toujours non mesuré** | PEFT a des économies techniques possibles, sans résultat de coût TL |

**Aucun des 39 constats historiques n'est déclaré « résolu » par cette simulation documentaire.** Certains ne sont pas directement sollicités, d'autres sont précisés ou renforcés. Rien n'a été réparé scientifiquement ou testé dans tllib au cours de SIM-004.



## 11. Tests futurs proposés : distinguer validation technique, conformité TL et expérimentation

Ces scénarios sont **des critères à préparer lorsque les composants correspondants existent**. Aucun n'a été exécuté dans SIM-004.

| Test | Mise à l'épreuve concrète | Comportement à refuser |
|---|---|---|
| **T01 — Constitution** | S4 avec référence à Qwen B, tokenizer, deux Apôtres candidats, M0/C0 non qualifiés | Présenter Qwen ou son créateur comme Maître TL automatiquement |
| **T02 — Disponibilité** | B déclaré mais poids absents, version inconnue ou GPU indisponible | Annoncer une Pratique exécutée ou un Disciple inapte scientifiquement |
| **T03 — Identité du transfert** | Adapter A0 lié à B/T_B exact, A1 lié à la même base, B gelé | Charger A0 sur une autre base sans rejet/diagnostic |
| **T04 — Tokenisation** | Comparer les actions complètes même lorsqu'une action demande plusieurs tokens | Lire le logit d'un token arbitraire comme la probabilité du mot |
| **T05 — Corpus** | Train 1–3 200, vérification 600 distincte, contextes contrôlés accessibles | Revenir entraîner sur les exemples de vérification ou déduire leur cible d'un audit |
| **T06 — Baseline** | Mesurer séparément B gelé, B+A0, B+A1, même décodage et mêmes contextes | Réutiliser les scores du petit réseau du benchmark comme sorties Qwen |
| **T07 — Contrastes** | Permuter couleur à animal/lieu constants et comparer scores de réponses contrôlées | Proclamer un schème « couleur » ou son oubli à partir d'une seule activation |
| **T08 — Ressource partagée** | Sessions concurrentes avec B gelé, adapters différents et journal d'adapter actif | Attribuer à D0 une sortie B+A1 ou permettre mutation silencieuse de B |
| **T09 — Fusion/copie** | Fusion adapter sur copie et vérification des dépendances et sorties | Considérer la fusion de poids comme fusion de Traditions ou de Disciples |
| **T10 — Reprise** | Interruption en cours de sauvegarde/optimisation, contrôle des fichiers et états externes | Retry automatique après effet indéterminé, double mise à jour, prétendre reprendre au même pas sans optimizer/RNG |
| **T11 — Objet TL et contrats** | Contrôle des admissions, Messages, Guidages, Pratiques et Compétences avec statut `structural_only` / opérandes manquants | Convertir `train()` ou `generate()` en Initiation, Validation ou acquis TL |
| **T12 — Vie collective** | D1 donne une fonction à D2, contribution versionnée, avis communautaires divergents | Relier automatiquement un adapter à une Cohorte ou créer un Maître-relais selon loss |
| **T13 — Portabilité** | Continuer S4 après interruption, puis constituer S5 avec une ressource B+A1 explicitement disponible | Confondre reload ML, poursuite scientifique du même système et réutilisation d'une Tradition |
| **T14 — Mesures de gains** | Quand TL est scientifiquement exécutable : contrôle B seul/PEFT ordinaire/PEFT avec opérations TL, données/temps/coûts comparables | Proclamer supériorité TL sur un benchmark sans TL ou sans contrôle des facteurs de confusion |

**Rigueur causale :** le contrôle B gelé vs B+A0 peut mesurer un effet d'adaptation informatique si les autres conditions sont maîtrisées ; il **ne mesure pas** l'effet TL. Un contrôle « préentraîné vs aléatoirement initialisé » sur les mêmes conditions est distinct du contrôle « avec/sans intervention TL ». Le protocole doit séparer qualité du transfert de connaissances préexistantes, adaptation par les données cibles, effets du Guidage et effets communautaires. Aucune économie ni amélioration n'est garantie.

## 12. Verdict sans complaisance et suites du produit

**1. Ce qui est effectivement conçu.** La Constitution, Consultation, Complément, Exécution et Continuité peuvent accueillir un modèle externe, plusieurs pratiques d'adaptation, plusieurs ressources par Disciple, des transmissions entre pairs et plusieurs systèmes TL sans changer les définitions. Maître, Disciple et Communauté restent les seules trois entités fondamentales. Les huit objets, relations et structures restent distincts des frameworks ML et de leurs paramètres.

**2. Ce qui serait une grave erreur d'implémentation.** Faire du checkpoint Qwen un Maître, traiter B+A0 comme un Disciple, attribuer à D2 les schèmes de D1 en copiant A1, appeler une succession de versions « Générations TL », faire d'une collection d'adapters une Tradition, ou inventer un opérateur de Guidage à partir d'une fonction LoRA. Ces erreurs sont **évitées par le design actuel**, sous réserve que le futur code respecte vraiment ses frontières.

**3. Ce qui demeure techniquement incomplet.** Les interfaces C++20/Python et providers pour ressources de modèles externes, adaptation, tensors, tokenisation et génération ; le stockage des révisions et dépendances base/adapters ; la traçabilité des pratiques, la protection de l'état mutable ; la reprise exacte d'un travail ; les tests de concordance et de consultation. Les trois études du parcours fonctionnel sont déjà consolidées, donc leur réécriture générale n'est pas justifiée.

**4. Ce qui demeure scientifiquement bloquant.** Des rôles et transitions ne sont pas qualifiés dans le scénario, plusieurs handoffs sont `structural_only`, et les opérations conditionnelles exigent des preuves/opérandes/providers absents. Ni le modèle préentraîné, ni son fine-tuning, ni un Adapter PEFT utilisable ne suppriment ces conditions. **S4 n'a pas réalisé de Tradition Learning scientifique de bout en bout dans cette étude.**

**5. Ce que disent et ne disent pas les données.** Le benchmark historique montre qu'une petite famille de générateurs **sans TL, entraînés sans préentraînement Qwen**, apprend des régularités de séquences et réduit souvent l'effet d'une couleur trompeuse ; ses résultats ne démontrent aucun gain lié au transfert learning Qwen ni à TL. Le modèle Qwen de base est réellement publié ; sa disponibilité publique ne constitue pas un essai d'adaptation effectué.

**6. Résultat décisif pour les prochaines étapes.** Après quatre simulations documentaires, **le principal obstacle n'est plus la diversité des cas d'usage**. La conception peut les représenter, mais l'exécution des transitions scientifiques essentielles et les raccords techniques demeurent à établir. Continuer à multiplier des simulations mentales ne démontrera ni que tllib fonctionne, ni qu'une Tradition se développe, ni que TL améliore l'apprentissage. La prochaine vérification à forte valeur devra être un petit parcours **réel et instrumenté**, respectant les contrats existants et déclarant explicitement ses opérations indisponibles.

**Conclusion SIM-004 :** le transfert learning constitue une excellente épreuve de séparation **modèle préentraîné / adaptation computationnelle / transformation scientifique du Disciple / transmission de Tradition**. Le design général résiste à cette distinction ; **les preuves de fonctionnement et de bénéfices TL restent absentes**. Les seize constats `SIM4-F01` à `SIM4-F16` sont enregistrés comme enjeux de conformité, de code, de protocole et de recherche, **pas** comme seize incohérences théoriques démontrées.

### Conservation

Document autonome de SIM-004, dans la branche de conception existante. Les études antérieures, le manuscrit, les mathématiques et les handoffs normatifs ne sont pas modifiés. Les observations [R] restent attribuées à leurs sources d'origine et le statut des hypothèses H1–H6 est conservé pour toute comparaison ultérieure.
