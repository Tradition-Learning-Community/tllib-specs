# Fonctionnement intégré et parcours développeur

**Statut : spécification de réalisation, lot 3 — consolidation de réalisation ; orientations adoptées pour la conception.** Snapshot scientifique de référence : `07439babd59c657354e3200ed24c55e2e3eeb72c`. Les règles du contrat applicable, ses entrées/sorties, erreurs et acceptances exactes, préparées par le mainteneur/C05 dans la carte de réalisation, priment sur les exemples et pistes de réalisation. Les formulations de conception ne deviennent pas des normes scientifiques par leur présence ici. Les noms d'opérations sont fonctionnels, non des signatures publiques adoptées ; interfaces et choix d'ABI au lot 4. Aucun test logiciel ou effet scientifique constaté par cette rédaction.

MR01–07 ; PD02–12 ; V01–07. La bibliothèque offre des responsabilités d'utilisation, non une chronologie scientifique obligatoire. [CONSTITUTION](CONSTITUTION.md), [TRANSMISSION](TRANSMISSION.md), [COLLECTIVES](COLLECTIVES.md) et [TRADITION](TRADITION.md) définissent les comportements scientifiques et compositions ; les fondations et mécanismes communs en fournissent les moyens réutilisables, les ressources hôte apportant les capacités externes explicites. Le moteur scientifique C++20 et les surfaces C++/Python sont communs ; API concrètes au lot 4.

## 1. Cinq responsabilités, une situation vivante

| Responsabilité | Entrées logiques et comportement | Sortie et limites |
|---|---|---|
| Constituer | Mission/Problème, ressources, rôles initiaux, Capacités, conditions et mode d'origine ; suivre CONSTITUTION | Situation identifiable et rapport des limites ou informations indispensables manquantes ; aucune science exécutée implicitement. |
| Consulter | Référence de système, portée globale/ciblée, situation courante ou historique, sujet et accès autorisés | Vue progressive, références et observations disponibles, conclusions avec portée, conditions/manques visibles. Lecture sans effet. |
| Compléter | Situation, proposition de modification, ressources/contenus/acteurs/relations ou travail, contexte/autorité et révisions | Changements admissibles publiés de façon cohérente, refus/conflits ou réexamen ; identités et histoire préservées. |
| Exécuter | Sollicitation globale/orientée/ciblée, ressources/capacités et conditions scientifiques applicables, contexte d'exécution | Activités/résultats attribués, effets constatés ou incertitudes, conclusions et suites permises ; pas de qualification automatique. |
| Continuité | Même système ou autre usage explicite, état/références, dépendances de capture/restitution | Situation poursuivie/consultable, reprise précise si justifiée, ou réemploi distinct d'une Tradition ; limites selon TRADITION. |

Les opérations peuvent être répétées, entrelacées ou mobilisées indépendamment : consultation pendant le travail si vue cohérente, complément lorsque nécessaire, travaux et activités simultanés si garanties. La continuité n'est pas une sixième phase ni uniquement un export final ; elle traverse les activités et l'évolution du système. Une application peut utiliser plusieurs TL et Traditions ; ne pas administrer tout son cycle.

## 2. Consultation utile sans exécution

Vue d'ensemble : Mission, Portée, travaux, participants, ressources/capacités, résultats, activités et difficultés. Exploration ciblée : onze éléments IA, entités et huit objets, trente types de relations et instances réelles, Cohortes, générations, cascades, branches, CP, Pratiques, phases, rites, contributions, corpus, Traditions, observations et révisions. La vue indique source, portée, révision et disponibilité lorsqu'utile. Ne pas lister systématiquement toutes les instances ou tous les poids. Accéder aux ressources classiques par référence/vue autorisée, non copie physique. Une ressource inaccessible, un contenu inconnu, une absence établie et une conclusion non établie doivent rester distincts. Distinguer aussi un élément non pertinent pour la portée demandée, sans en faire un état scientifique.

Afficher les opérations possibles et dépendances connues sans les exécuter. Préflight et disponibilité informative ne garantissent pas applicabilité au moment de l'appel ; revalidation requise. La consultation peut se faire pendant les activités si une vue cohérente est disponible, sans imposer leur suspension. Une consultation ne consomme pas tacitement un flux, ne mobilise pas implicitement une Pratique, n'attribue aucune maîtrise et n'exécute aucun provider à la simple lecture d'un paquet. Un historique incomplet n'est pas une trajectoire complète. Exposer ce qui est observé, pas une visibilité fictive sur la boîte noire.

## 3. Complément et autonomie

Les modifications concernent Mission/Problème/travaux, ressources et onze éléments IA, participants, objets et relations, collectifs/patrimoine, infrastructures et conditions. Utiliser MODEL, RESOURCES, EXAMINATION et ACTIVITIES : résoudre les références, préparer l'évolution et les dépendances, examiner les conditions et l'autorité, publier ou signaler manque/conflit. Initiative du développeur, d'un Maître, d'un Disciple, de la Communauté ou conséquence d'une opération : proposition et habilitation sont distinctes. Les ressources et rôles initiaux ne figent pas le système. Le retrait de participation n'efface pas les résultats historiques. Reconfigurer une ressource ne qualifie pas une transformation de Disciple.

Une sollicitation globale peut poursuivre les travaux dans la Mission à partir des compositions disponibles ; une sollicitation orientée porte un ou plusieurs travaux ; une sollicitation ciblée porte une Pratique, activité, participant, Cohorte ou opération. Toutes utilisent la même frontière de capacités et de conditions. Les participants peuvent initier des travaux si leurs règles le permettent ; aucune obligation de coder manuellement chaque acte/génération, aucune stratégie d'ordonnancement scientifique universelle ou priorisation automatique inventée. Si aucune suite admissible n'est disponible, rendre explicites les dépendances et limites ; un budget ou une annulation technique ne vaut pas fin scientifique de Mission. Le développeur peut borner, suspendre ou arrêter les activités dans un périmètre réalisable, puis les poursuivre selon les points de reprise disponibles (ACTIVITIES, TRADITION) ; aucune préemption ni mise en pause universelle d'un backend n'est promise.

## 4. Sept compositions : enchaînement de responsabilités, pas sept moteurs

| Composition source | Mobilisation intégrée | Résultat discriminant |
|---|---|---|
| MR01 Constitution et complément | CONSTITUTION → MODEL/RESOURCES → EXAMINATION/ACTIVITIES | Situation et références évolutives, limites exposées ; registry gelé inchangé. |
| MR02 Travail et transmission | TRANSMISSION → ACTIVITIES/RESOURCES/NUMERICS → observations/examen/effets | Résultat technique et effets scientifiques séparés ; occurrence commune, relations distinctes. |
| MR03 Examen et intervention | EXAMINATION + observations valides HISTORY → calcul/recherche → décision/activité → réexamen | Correction proposée, appliquée et constatée distinctes ; règles et portée conservées. |
| MR04 Mémoire, Tradition et filiation | HISTORY → TRANSMISSION/COLLECTIVES/TRADITION → conditions/observations/reconnaissance | Acquis et filiations établis selon preuves, non par provenance technique. |
| MR05 Capture et réutilisation | TRADITION → PC39–41 + ressources natives/effets | Usages différents, dépendances et reprise explicites, lecture sans activation. |
| MR06 Cohérence locale | ACTIVITIES PC34 avec révisions MODEL et conditions EXAMINATION | Publication interne indivisible ou refus/réexamen ; callbacks hors verrou et pas de transaction distribuée. |
| MR07 Effets externes | RESOURCES PC27 → ACTIVITIES PC35 → inspection explicite | Issue indéterminée préservée ; pas de réessai sans garantie ; compensation = nouvelle activité. |

Une dépendance de données, un appel de provider, une condition scientifique et une dépendance de compilation sont distincts. Les boucles de feedback et les cycles de références ne justifient pas une dépendance d'includes cyclique. Les calculs purs indépendants ne nécessitent pas la constitution de toute la situation ni de workflow. Une opération structurelle reste conservation/refus, une conditionnelle requiert ses opérandes/providers/conditions exacts, une exécutable réalise le modèle spécifié, pas la totalité de l'apprentissage. L'autorité scientifique reste dans les contrats ; ne pas inventer de résultat pour rendre un parcours complet.

## 5. Dimensions transversales et intégration

Les mécanismes de temporalité, mémoire, contexte, culture, identité, réflexivité, finalité, invariants et dynamiques traversent les opérations ; ni nouveaux objets ni moteurs par dimension. Préserver leurs représentations, conditions et différences (HISTORY, MODEL, EXAMINATION, REPRESENTATIONS). Une identité administrative ≠ identité émergente ; temps civil/technique ≠ temps scientifique ; contexte ≠ simple vecteur global ; réflexivité ≠ log ; finalité d'un travail ≠ Mission ; culture et héritage ne se déduisent pas d'une ressource.

L'étude d'intégration propose des représentations multiples, produits fibrés et couplages : réutiliser signatures, références à bases/versions, opérateurs et composition. Un produit fibré fini sur clés communes est exact dans le modèle d'ensembles défini par les applications, non preuve de géométrie générale. Des sorties de dimension égale ne sont pas nécessairement comparables. État et métamodèle enrichi ne sont pas soustractibles par défaut ; pas de tour de métamodèles, champ F_total ou score d'harmonie universel obligatoire. Les sous-systèmes définis peuvent fonctionner indépendamment ; une simulation précise son état initial, paramètres, hypothèses, modèle et événements. Isoler effets réels et simulés (PC37), réutiliser solveurs, PettingZoo/RLlib ou autres environnements hôte seulement s'ils correspondent au travail, ne pas assimiler agent à Disciple. Une exécution simulée ne crée pas de relation réelle.

## 6. Six familles : exigences discriminantes issues des simulations

Les six simulations sont documentaires, 230 événements et 93 identifiants de constats, non 93 défauts indépendants. Les benchmarks historiques sont sans TL. Ne pas refaire six moteurs ni convertir 230 événements en features. Exploiter les constats pour les tests d'intégration et mesures du lot 5.

| Famille et scénario | Travail classique réutilisable | Cas de réception spécifique |
|---|---|---|
| SIM-001 Régression | Estimateur, fonctions, données, critères et solveurs existants | Fondation sans qualifications fictives ; Pratique → résultat → observation → examen/effet, conflit de ressource partagée, contribution et reprise. |
| SIM-002 Classification | Modèles sur images, sources et évaluateurs | Marqueur trompeur et changement de distribution : pas d'attribution causale au Guidage sans comparaison ; observations internes partielles, pas de schèmes exhaustifs. |
| SIM-003 Clustering | K-Means, MiniBatch, GMM, DBSCAN | Pas de labels ni predict obligatoires, k prescrit ≠ nombre découvert, labels arbitraires, audit indépendant, cluster ≠ Cohorte. Conserver SIM3-F09 comme reliquat DBSCAN à vérifier. |
| SIM-004 Génération | Modèle préentraîné Qwen2.5-0.5B, tokenizer et LoRA hypothétiques | Base/tokenizer/adaptateurs et compatibilité, activation et reprise, contamination train/test, oubli possible ; pas de transfert d'acquis par copie de poids. Benchmark historique différent du transfert. |
| SIM-005 Politique de décision | Q-Learning, Expected SARSA, Dyna-Q, DQN et environnement | Reward ≠ Valeur ; argmax Q ≠ décision communautaire ; journal exogène ≠ décisions de Disciples, planification simulée ≠ interaction réelle ; effets non annulables et états terminaux selon backend. |
| SIM-006 Représentations | PCA, IncrementalPCA, NMF, autoencodeur et contrastif | Deux sorties 4D peuvent être incompatibles ; base/révision, alignement, invariance recherchée par augmentation, reconstruction ≠ utilité aval, pas d'identification exhaustive des schèmes. |

Les six études n'établissent ni chaîne scientifique complète, ni gains TL, ni relais/Tradition effectivement reconnus. Ne pas attribuer une amélioration du témoin historique à TL. Pour évaluer un apport, réutiliser mêmes ressources et mécanismes hôte entre comparateur B (informé sans TL) et C (avec TL), mesurer coût complet et portée selon SEARCH. Les résultats expérimentaux et oracles seront traités au lot 5.

## 7. Parcours de réception intégrée V01–07

| Parcours source | Critères minimaux de l'intégration |
|---|---|
| V01 Fondation et complément (MR01) | Constitution minimale, limites explicites, ajout de participant/ressource, pas d'admission ou maîtrise automatique. |
| V02 Régression informée (MR02/03) | Modèle natif, Principes et moyens définis, calcul/activité attribuée, examen et effet autorisé ; score ≠ Compétence. |
| V03 Mission ouverte, génération/décision (MR01/02/03) | Exploration sans solution connue, aucune cible inventée ni modèle déclaré acteur. |
| V04 Relais et Cohortes évolutives (MR02/04) | Conditions de transmission et reconnaissance propres, quatre preuves selon contrat, coexistence, retrait local. |
| V05 Régulation et effets externes (MR03/06/07) | Réponse invalide après effet possible, conserver ancien résultat et incertitude ; inspection et réexamen avant publication. |
| V06 Simulation/comparaison frugale (MR03/04/05) | Isolation, ressources/moyens comparables, budget égal vs coût pour qualité comparable, aucun effet réel présumé. |
| V07 Consultation historique/continuation/réemploi (MR04/05) | Reprise exacte distincte de lecture ; dépendances/manques, identités et provenance conservées ; pas de transfert de qualification. |

Cas de continuité transversal à V01–03/V04/V07 : un système constitué réalise un premier travail, puis accueille un autre travail, un participant ou un relais autorisé ; les identités, relations et acquis établis restent accessibles, sans recommencer l'Initiation. Une interruption locale ne réinitialise pas le système ; la reprise dépend des moyens et de la réconciliation nécessaires.

Ces critères reprennent les parcours de l'architecture intégrée, pas des acceptances nouvelles. Les gates G6, épreuves E, cas précis du snapshot et preuves natives/Python seront reliés aux interfaces et au programme. Le produit n'est pas « fonctionnellement livré » tant que ces comportements et les obligations applicables n'ont pas été réellement réalisés et vérifiés. Distinguer quatre niveaux de justification : constitution structurelle, opération exécutable, apprentissage constaté, développement de Tradition.

## Les deux plans de fonctionnement et leur exploitation

Un System possède une situation TL, mais tllib n'est ni cette situation ni l'application hôte. Le core/state/numeric fournissent les moyens communs ; les domaines déterminent les opérations et conditions ; le runtime assure la conduite et les effets ; les interfaces publiques exposent les cinq responsabilités. La bibliothèque doit permettre les activités scientifiques prévues sans obliger l'hôte à écrire une nouvelle implémentation TL pour chaque participant, pratique, rite ou génération. L'hôte fournit ses ressources et contrôle son application ; les participants exercent leurs responsabilités dans les limites des contrats, des moyens et des autorités réellement établis.

Pour une activité donnée, le moteur résout les références et la portée, examine les conditions applicables, mobilise les moyens autorisés, distingue réponse technique, observation, qualification et effets, puis publie les changements admissibles ou les limites. Ce sont des responsabilités composables et non un ordre global imposé. Une action autonome n'est ni un thread autonome ni une autorisation de lire toute ressource ; aucune initiative inventée, propagation automatique ou planification imposée. Les opérations locales sans état vivant restent utilisables quand leur contrat le permet.

Les scénarios de contribution C++ et Python peuvent être préparés sur des interfaces convenues ; leurs doubles de test ne prouvent que le comportement de façade, et aucun scénario (par exemple plusieurs participants, itérations et artefacts) n'établit une Tradition sans preuves scientifiques. Les parcours V01–07 restent le contrôle intégré des mécanismes réellement disponibles, et les cas détaillés d'EPREUVES sont les contre-épreuves de conception à sélectionner avant intégration.

## Sources de réalisation et de vérification

- [01_CONSTITUTION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/parcours_systeme_tl/01_CONSTITUTION.md)
- [02_CONSULTATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/parcours_systeme_tl/02_CONSULTATION.md)
- [03_COMPLEMENT_EXECUTION_CONTINUITE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md)
- [INTERACTIONS_COMPOSITION_SIMULATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/etudes_transversales/INTERACTIONS_COMPOSITION_SIMULATION.md)
- [README.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/README.md)
- [01_SIMULATION_INTEGRALE_IMMOBILIERE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/01_SIMULATION_INTEGRALE_IMMOBILIERE.md)
- [02_SIMULATION_INTEGRALE_CLASSIFICATION_IMAGES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/02_SIMULATION_INTEGRALE_CLASSIFICATION_IMAGES.md)
- [03_SIMULATION_INTEGRALE_CLUSTERING.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/03_SIMULATION_INTEGRALE_CLUSTERING.md)
- [04_SIMULATION_INTEGRALE_GENERATION_TRANSFERT_LEARNING.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/04_SIMULATION_INTEGRALE_GENERATION_TRANSFERT_LEARNING.md)
- [05_SIMULATION_INTEGRALE_DECISION_POLITIQUE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/05_SIMULATION_INTEGRALE_DECISION_POLITIQUE.md)
- [06_SIMULATION_INTEGRALE_APPRENTISSAGE_REPRESENTATIONS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/06_SIMULATION_INTEGRALE_APPRENTISSAGE_REPRESENTATIONS.md)
- [COMPOSITIONS_ET_DECISIONS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/COMPOSITIONS_ET_DECISIONS.md)
- [PARCOURS_ET_VALIDATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/PARCOURS_ET_VALIDATION.md)
