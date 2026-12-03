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
