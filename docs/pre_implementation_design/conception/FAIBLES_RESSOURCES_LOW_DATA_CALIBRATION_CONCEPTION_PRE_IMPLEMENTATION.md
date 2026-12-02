# Fonctionnement à faibles ressources, low-data et calibration TL — conception pré-implémentation (groupe 3)

**Statut :** étude de conception non normative, soumise à revue ; aucun nouveau contrat, objet fondamental, seuil scientifique ou algorithme TL n'est introduit.  
**Produit :** tllib, moteur scientifique C++20 unique, API C++/Python, runtime et providers explicites.  
**Date :** 2 décembre 2026.  
**Périmètre :** chapitres 12–13 (pp. 558–574) et 25 (pp. 709–713) du manuscrit développé ; articulation avec les études précédentes, le domaine 33 et les ressources informatiques.

## 1. Autorité, sources et continuité

- Manuscrit développé `TraditionLearning.pdf` (748 pages PDF, pagination imprimée décalée d'une page) : §12.1.1–12.1.4, §13.1.1–13.1.4, §13.2.1–13.2.2 et §25.2–25.9.
- Manuscrit `Tradition Learning - main.pdf` (148 pages) : §2.4–2.5, §3.1.1, §3.9.1, §3.20.1 et discussion des axiomes communautaires ; l'objectif low-data et la nécessité de calibration y précèdent le développement architectural détaillé.
- [Mathématiques du domaine 33](../../../maths/33-low-data-architecture/architectural-principles-for-low-data-environments.md), [catalogue des handoffs](../../../handoff/domains/low-data-architecture/catalog.json), [gel scientifique](../../../reports/handoff/low-data-architecture/scientific-freeze.md), [statuts individuels](../../../registry/domain-finalization/low-data-architecture/feature-status.yaml), [questions à arbitrer](../../../registry/domain-progress/low-data-architecture/decision-required.yaml). La source mathématique lue sur main a le blob 06bf42f0adfb98be51afe83bb4d0ca8e8f28177d, identique à celui du gel.
- [Constitution et frontières](CONSTITUTION_ET_FRONTIERES.md), [apprentissage informé](APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md), [Tradition A–B–C](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [robustesse et observabilité](ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md), [composition et simulation](INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md).
- [tllib : README](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/README.md), [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PRODUCT-CONTRACT.md), [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARCHITECTURE.md), [fondations avant domaines](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/FOUNDATION-BEFORE-DOMAINS.md), [runtime natif](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/NATIVE-RUNTIME-PROVIDERS.md).

Snapshot de conception étudié : 940f3457077f97d2d6c5fa15943cc0417170af3a. Les contrats de main, et non les propositions de ce document, déterminent les obligations exécutables. La comparaison a porté sur les sources pertinentes et des contrats représentatifs, pas sur une nouvelle validation exhaustive des 694 packages.

## 2. Problème de conception : où se situe la frugalité ?

TL vise à apprendre sans dépendre principalement de masses de données. Cela n'interdit pas de grandes ressources, ne définit pas un seuil universel de low-data, et n'impose ni un Maître déjà en possession de la solution ni une Tradition préexistante. Une Mission reste ouverte ; un système peut être constitué avant que le noyau d'une Tradition soit connu. La frugalité concerne l'organisation et l'exploitation des contenus transmis autant que les observations et les moyens informatiques.

| Ressource ou contrainte | Ce qui doit rester distinct | Conséquence de conception |
| --- | --- | --- |
| Données | Quantité, qualité, couverture, annotations, observations indépendantes, accès | Inventorier les sources réellement accessibles ; ne pas confondre absence d'annotation et absence de toute information |
| Connaissances et transmission | Principes, Message, autres objets, Discours, démonstrations et acquis | Exploiter les contenus disponibles par les relations et opérations TL autorisées |
| Calcul | CPU, GPU, temps, mémoire, transferts, énergie, disponibilité | Mobiliser le backend compatible et mesurer le coût réel, pas un score scientifique |
| Supports et continuité | Supports scientifiques identifiés et représentation numérique, sauvegardes, provenance | Préserver la possibilité de reprise et les conditions de transmission ; pas de confusion entre copie de fichiers et redondance scientifique |
| Acteurs et contexte | Disponibilité des Maîtres, activités des Disciples, participation communautaire, contexte | Traiter la disponibilité et l'exécution des opérations au cas par cas |
| Calibration | Paramètres scientifiques, données d'estimation, incertitude et domaine de validité | Ne pas remplacer l'inconnu par une valeur arbitraire ni par une mesure de performance IA |

**LD-01 — Universalité.** Low-data est une situation et un objectif de fonctionnement, pas une condition constitutive supplémentaire. La réduction de données ne dispense pas de la Mission, des rôles, des relations ou des conditions scientifiques pertinentes.

**LD-02 — Budgets distincts.** Les limites de données, de calcul, de temps et d'accès sont des contraintes d'exécution ou d'expérience selon leur nature. Elles n'identifient pas les Capacités scientifiques du Disciple ni les limites théoriques de transmission du Maître. Une opération admissible scientifiquement peut rester indisponible matériellement.

## 3. Noyau minimal, générativité et compression

Le §12.1.1 et les définitions de §13.2.1 placent le noyau minimal dans le noyau invariant, avec compacité, mémorabilité, générativité et robustesse. La compression et les formes mémorables de §13.2.2 visent la conservation et la reconstruction de contenus, pas seulement une réduction de stockage.

### 3.1. Ce que la bibliothèque doit pouvoir exploiter

- Un noyau invariant identifié avec sa portée, son autorité, ses versions, les contenus et relations qui le constituent ; un noyau minimal proposé, lorsque le système en dispose.
- Les références aux formes de représentation et aux opérateurs effectivement disponibles, aux éléments qu'ils représentent et aux résultats de reconstruction ou d'évaluation.
- Les transformations de représentation distinctes des transformations scientifiques (étude B) ; les examens de fidélité et les décisions de régulation appropriées.
- Des représentations compactes (par exemple opérateur mathématique, programme, graphe ou modèle) lorsque les conditions le permettent. Un opérateur compact peut porter un contenu transmissible, mais la qualification de son rôle dépend de son usage scientifique, pas de son format.

**LD-03 — Fondation ouverte.** Ne pas exiger un noyau minimal au moment de toute constitution TL ; représenter une proposition, une qualification ou une absence de noyau selon les contrats applicables. La Tradition se développe ; un noyau supposé ne devient pas invariant par déclaration du développeur.

**LD-04 — Compacité sans confusion.** Dimension, cardinalité, taille en octets et complexité du calcul ne sont pas interchangeables. Les usages mixtes de N_min et N_inv ne justifient pas de choisir un espace commun universel. Les contraintes de compacité sont traitées seulement suivant leurs préconditions.

**LD-05 — Générativité sans solveur inventé.** La relation existentielle des générateurs et le coût J_sel non défini ne fournissent pas une procédure de sélection optimale. Une reconstruction concrète requiert un opérateur disponible et autorisé ; sa réussite sur un échantillon ne démontre pas la générativité globale.

**LD-06 — Deux compressions distinctes.** La compression scientifique des noyaux et la codification en formes mémorables préservent les signatures et occurrences de la source. Quantification, pruning, distillation, compression de fichiers, factorisation ou encodage latent sont des possibilités informatiques, à mesurer séparément. Ne pas supposer une inverse à une compression non injective, ni assimiler fidélité scientifique à un écart de poids ou à une distance arbitraire.

## 4. Transmission, pratique, mémoire et amplification

Le §12.1.2 place le Maître comme support primaire ; §12.1.3–12.1.4 insistent sur pratique, répétition, ritualisation et mémoire. §13.1.2–13.1.4 et §13.2 décrivent redondance, amplification, correction et résistance au bruit. L'objectif produit est d'exploiter ces mécanismes lorsqu'ils sont effectivement constitués et spécifiés, même avec peu d'observations.

| Mécanisme | Exploitation proposée dans tllib | Frontière à conserver |
| --- | --- | --- |
| Maître comme support | Références aux contenus, capacités de transmission, activités, disponibilités et preuves | Un modèle préentraîné, une documentation ou un expert externe ne devient pas Maître par sa seule richesse informationnelle |
| Pratique répétée | Activités contextualisées, observations successives, traces de changement, mémoire et évaluation | Répéter les mêmes exemples ou faire des epochs n'est pas automatiquement une nouvelle Expérience vécue |
| Formes mémorables et rituel | Supports réutilisables, opérations d'ancrage et de rappel qualifiées, conservation de leurs relations | Un scheduler, un cache ou une routine répétée n'est pas automatiquement un rituel scientifique |
| Maîtres-relais et cascade | Transmission et filiation reconnues, recours aux structures existantes et à leurs conditions | Une probabilité favorable ou une copie de modèle ne constitue pas un Maître-relais |
| Redondance | Identifier quels supports portent quels éléments, tester disponibilité et reconstruction | Copies issues de la même source ne présument pas indépendance, ni pluralité |
| Amplification | Examiner exemplarity, activité collective et transmission selon les opérandes disponibles | Ne pas multiplier artificiellement les données, les preuves ou les acquis |
| Correction et bruit | Relier perturbations, observations, évaluations, décisions et interventions effectives | Un filtre numérique, une moyenne, une projection ou un débruitage ne constitue pas par défaut une correction scientifique |

**LD-07 — Exploitation sélective des ressources.** Le développeur apporte des sources, des capacités et des conditions ; les participants peuvent acquérir, produire et transmettre de nouveaux contenus. Les opérations de transmission et de transformation sélectionnées doivent rester rattachées aux huit objets et aux relations scientifiques existantes. Ne pas imposer une recette fixe de huit étapes, de huit entrées ou d'un modèle unique.

**LD-08 — Pratique et mémoire.** Réutiliser les études [Pratique et Expérience vécue](objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md) et [dimensions complémentaires](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md). Conserver l'identité de l'activité et les observations utiles plutôt que dupliquer par défaut tous les tenseurs. La limite de ritualisation n'est pas garantie par des incréments décroissants.

**LD-09 — Continuité et redondance.** Réutiliser l'étude A–B–C pour la portabilité, la provenance et la reprise. Une restauration informatique réussie n'est ni une reconstruction générative démontrée, ni la continuité scientifique automatiquement reconnue. La perte d'un support peut rendre certaines activités impossibles tout en laissant d'autres accessibles.

**LD-10 — Bruit et pluralité.** Préserver l'indépendance comme hypothèse explicite avant la relation de réduction de variance ; ne pas normaliser silencieusement les proportions chevauchantes de H_dist. Réutiliser l'Évaluation–Régulation et les examens du groupe 1. Aucun mécanisme universel de suppression du biais ne découle de la redondance.

## 5. Raccordement aux 32 handoffs du domaine 33

Le gel scientifique recense 163 objets *occurrence-scoped* de registre (pas 163 objets fondamentaux TL), 64 relations scientifiques de source, 146 frontières provider/non résolues et 17 groupes de collisions de symboles. Il fixe 32 fonctionnalités : 21 conditionnellement exécutables, 11 structurelles, aucune inconditionnellement exécutable.

Les numéros ci-dessous sont les suffixes exacts de TLC-FC-33-LOW-DATA-ARCHITECTURE-NNN, consultables dans le catalogue. S = structural_only ; C = conditionally_executable. Le statut C ne promet ni calcul complet ni disponibilité d'un provider : le contrat individuel et ses tests déterminent l'opération autorisée.

| Fonctionnalités | Statuts | Responsabilité de conception |
| --- | --- | --- |
| 001–003 | S, S, S | Descripteur de source, structure mixte des noyaux, générativité existentielle |
| 004–008 | C, C, C, C, S | Compacité, encodage/rappel, perturbation, relation L_comp, frontière J_sel |
| 009–013 | S, S, C, C, C | Formes mémorables, inverse E, triplet Q_comp, fidélité et densité sémantique |
| 014–017 | C, C, C, C | Densité d'incorporation, capacité de transmission et Q_rep, exposition, éligibilité/probabilité de relais |
| 018–021 | S, C, C, C | Accumulation/limite de ritualisation, similarité/perte, efficacité mnésique, ancrage et rappel |
| 022–024 | C, S, C | Robustesse aux pertes de supports, redondance/H_dist, qualité de reconstruction |
| 025–027 | C, C, S | Amplification par exemplarité et Communauté, R_eff et amplification en cascade |
| 028–032 | C, C, C, S, S | Loi du bruit, hypothèse d'indépendance, filtre, correction et collision, contraction/résistance globale |

Exemples d'exigences examinées dans les contrats individuels : 004 refuse l'identification dimension/cardinalité ; 007 n'autorise pas l'invention de C, de la projection ou de la norme ; 012 ne suppose pas d'inverse ; 017 ne construit ni seuil de maturité ni simulateur de transition ; 021 ne clippe pas une probabilité non qualifiée ; 025 conserve l'approximation ; 029 exige l'indépendance ; 032 ne construit ni algorithme de reconstruction ni preuve de résistance globale.

**LD-11 — Autorité par occurrence.** Même symbole ne signifie pas même objet (C compression/correction, lambda, sigma, kappa, etc.). Le rapprochement fonctionnel avec les autres études est une composition candidate, non une dépendance scientifique confirmée. Le lien 33→04 reste non résolu ; aucune autre dépendance scientifique ou runtime ne doit être ajoutée à ce domaine par cette étude.

**LD-12 — Dispatch conditionnel.** Respecter les opérations et statuts du handoff : enregistrer un handler réel seulement pour ce qu'il peut exécuter ; préserver les relations structurelles sans les appeler comme des calculs. Fournir un provider uniquement lorsqu'une capability explicitement autorisée et ses contrats existent. Ne pas inventer une API scientifique pour rendre exécutables des frontières ouvertes.

## 6. Calibration scientifique : huit paramètres structurels du chapitre 25

Le chapitre 25 distingue les paramètres structurants d'une Tradition ou Communauté, et leurs indicateurs et possibilités d'ajustement. Ils ne sont pas tous des nombres libres à optimiser, et plusieurs ne sont observables que sur une trajectoire ou un ensemble de participants. Les pistes ci-dessous sont des raccordements de conception, non des identifications d'opérateurs ni des formules nouvelles.

| Paramètre du manuscrit | Indices du manuscrit | Raccord candidat / précaution |
| --- | --- | --- |
| Intensité de Mission (§25.2) | Engagement, rétention, attraction, cohésion | Mission/Finalité et traces d'engagement ; pas de poids de loss automatique |
| Densité communautaire (§25.3) | Interactions, liens, clustering, entraide | Réseau de relations, Communauté et temporalité ; préserver le sens des liens |
| Pression environnementale (§25.4) | Menaces, opportunités, changements, concurrence | Contexte et perturbations ; variable observée, pas nécessairement contrôlable |
| Taux d'adaptation (§25.5) | Fréquence, amplitude, délai de réponse, innovations reconnues | Transformations, fidélité et régulation ; distinguer changement périphérique et noyau |
| Niveau de résistance (§25.6) | Seuil de rupture, récupération, survie | Robustesse et continuité ; l'échec d'un test matériel ne suffit pas |
| Taux de reproduction (§25.7) | Transmetteurs reconnus, temps de génération, réussite | Filiation et transmission ; distinguer R du R_eff du domaine 33 sans contrat d'identité |
| Sensibilité aux seuils (§25.8) | Zone de transition, fluctuations, probabilité de transition | Dynamique, bifurcations, ER ; aucune valeur par défaut ni transition simulée imposée |
| Temps de maturation (§25.9) | Durée du parcours, variance, âge d'accès à maîtrise | Temporalité et parcours, reconnaissance de maîtrise ; epochs ≠ maturation |

Le manuscrit court cite également les seuils et bornes du Maître, du Disciple et de la Communauté. Le domaine 33 présente ses propres besoins (seuils de compacité/rappel/qualité/relais, coefficients de croissance, reconstruction, bruit, etc.). Leurs valeurs, unités et domaines peuvent manquer ; le rapprochement des huit paramètres ci-dessus ne fournit pas ces données.

### 6.1. Modalités de traitement dans le produit

| Nature | Comportement de conception |
| --- | --- |
| Constante ou contrainte explicitement fixée par le contrat | Préserver la valeur ou condition normative ; ne pas l'ajuster librement |
| Paramètre défini et fourni pour un contexte | Vérifier les préconditions, provenance et domaine d'application ; transmettre au calcul autorisé |
| Paramètre empiriquement estimable | Accepter le résultat d'une méthode qualifiée et des observations pertinentes ; ne pas présumer identifiabilité |
| Quantité ou opérateur non défini | Préserver la frontière et l'impossibilité de calcul scientifique ; une hypothèse de simulation reste une hypothèse |
| Option d'un algorithme externe | Conserver sa nature technique, même si elle affecte la performance ; pas de promotion scientifique automatique |

**LD-13 — Provenance de calibration.** Conserver, par les représentations et métadonnées de provenance déjà étudiées, la référence de la quantité et son occurrence, source/contrat, portée (système, Tradition, contexte, période), unité/type si défini, méthode, observations, version et limites. Les estimations, intervalles d'incertitude ou résultats de sensibilité ne sont utilisés que s'ils existent et sont pertinents ; ne pas créer un schéma obligatoire universel.

**LD-14 — Pas de calibration automatique par défaut.** Le chapitre 25 ne définit pas de fonction de coût globale, de jeu de données de calibration ni de solveur universel. Une valeur peut être apportée par le développeur ou résulter d'un examen/estimation admissible ; la bibliothèque ne la légitime pas automatiquement. Distinguer apprentissage des paramètres d'un modèle, calibration scientifique et décision de régulation.

**LD-15 — Évolution et faible identifiabilité.** Un changement de contexte ou de paramètre doit préserver la provenance des résultats antérieurs. Si les données ne distinguent pas deux effets, garder l'incertitude ou l'indétermination au lieu de choisir un coefficient plausible. Une estimation ne vaut que sur sa portée ; éviter la fuite des données de test vers la calibration.

## 7. Application informatique frugale : raccord au socle réel

Le code natif [ExecutionContext](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/execution_context.hpp) porte annulation et deadline ; [ProviderRegistry](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/providers/provider.hpp) impose identités, contrats et validateurs, et gère les indisponibilités. Le [test runtime/providers](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/tests/runtime_provider_test.cpp) couvre des fixtures, pas la science low-data. Le [contrat Arrays/Numerics](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARRAYS-NUMERICS-CONTRACT.md) exige des preuves pour les choix de backend et d'interopérabilité.

**LD-16 — Stratégies numériques optionnelles.** Réutiliser calcul par lots ou incrémental, représentations creuses, accès différé, partage de vues et accélérateurs seulement si l'opération, l'ownership, les contrats, le device et la précision le permettent. Une stratégie moins coûteuse n'est admissible que si les exigences de conformité restent satisfaites. Ne pas imposer une dépendance GPU, un backend d'entraînement, un format de tenseur ou une copie mémoire systématique.

**LD-17 — Disponibilité et interruption.** Les contraintes matérielles peuvent limiter les activités exécutables à un moment donné ; le runtime existant permet annulation, délai et erreurs de provider. N'ajouter ni ordonnanceur distribué universel, ni relance silencieuse, ni changement implicite de méthode. Une opération interrompue ne doit pas être rapportée comme transformation réussie ; les effets externes et la reprise suivent les décisions IC et ER.

**LD-18 — Pas de deuxième moteur.** Utiliser C++20 pour les opérations scientifiques définies et le runtime commun pour les appels explicites. Les outils Python, bibliothèques de calcul et modèles externes ne sont pas des implémentations scientifiques parallèles. Tout besoin de nouvelle primitive commune doit passer par les gates du produit et une preuve de nécessité.

## 8. Cas fil rouge : apprendre avec peu d'observations sur les parcelles

L'[expérience de régression sans TL](../benchmarks/sans_tl/01_regression/ETUDE_DETAILLEE.md) met en évidence la confusion initiale entre R (route) et P (indice indirect) : pendant 300 observations, P=R ; le générateur synthétique contient une interaction A·R et aucun effet propre de P. L'observation reste synthétique, et sa règle n'est pas une vérité immobilière réelle.

Exemple de constitution et d'exploitation à éprouver, sans nouvelle règle TL :

1. Mission et problème : estimer le prix sur des situations de parcelles, avec une portée comprenant des configurations encore non observées. Le Maître ne doit pas nécessairement connaître le générateur.
2. Ressources disponibles : quelques observations, éventuels renseignements sur l'accès, méthodes de régression et de pratique/évaluation, contextes distincts. Ne pas donner au système TL la formule cachée si le comparateur ne dispose pas d'information équivalente, sauf bras expérimental déclaré.
3. Des Disciples peuvent exploiter des méthodes différentes et observer des effets différents ; Maître et Communauté peuvent, selon leurs capacités, transmettre des contenus et examiner les contradictions. Une règle générale proposée ou une connaissance apportée n'est pas un acquis individuel constaté.
4. Une activité ciblée peut confronter les cas où R et P divergent, si cette ressource existe ; l'Évaluation–Régulation distingue les résultats techniques, l'évolution d'une représentation et l'examen des transformations scientifiques. Aucune opération de sélection de données TL n'est inventée.
5. Si un contenu génératif a été constitué et reconnu, il peut être porté par une représentation compacte et réutilisé dans les conditions prévues. Un autre Disciple peut pratiquer, reconstruire et proposer une correction ; un résultat favorable n'établit pas seul une transmission fidèle.
6. Si les informations permettant de dissocier R et P n'existent nulle part, conserver la limite d'identification. TL ne crée pas une information absente par simple répétition ou pluralité d'algorithmes.

**LD-19 — Utilisation du faible volume.** Les activités peuvent mobiliser une connaissance structurante, une démonstration, une pratique, un autre participant ou un environnement, sans réduire TL à l'ajout de features. Le bénéfice attendu est une meilleure exploitation d'informations pertinentes et de l'héritage, pas la promesse d'obtenir toute solution à partir de n'importe quel petit échantillon.

## 9. Expérimentation : démontrer les gains, ne pas les décréter

Réutiliser les [six familles sans TL](../benchmarks/sans_tl/README.md) comme références d'apprentissage et le [protocole CPU/GPU](../benchmarks/ressources_cpu_gpu/README.md) pour la mesure des ressources. Le [résultat initial CPU](../benchmarks/ressources_cpu_gpu/RESULTATS_INITIAUX.md) rapporte sur trois graines, pour un MLP sans TL, des médianes d'entraînement de 0,1676 s (1 600 exemples) et 4,3983 s (32 768 exemples), RMSE test de 0,872 et 0,875 kUSD fictifs. Aucun GPU, pic mémoire ou énergie n'a été mesuré ; le JSON brut n'est pas publié dans le dépôt. Ces chiffres ne sont pas des mesures de tllib et ne démontrent aucun effet TL.

| Comparaison à préparer | Contrôle et résultat attendu |
| --- | --- |
| Efficacité en données | Budgets d'observations progressivement réduits, mêmes splits de test, graines appariées ; courbes de performance et dispersion |
| Apport de connaissances | Comparer modèle sans information, modèle informé sans TL, système TL utilisant une information comparable ; rendre explicite son coût, sa source et son accès |
| Apport d'un mécanisme TL | Lorsque les contrats sont effectivement exécutables, comparaison avec et sans le mécanisme en conservant les conditions pertinentes ; ne pas appeler TL un bras incomplet non constitué |
| Continuité et perte | Perte d'un support, reconstruction et reprise selon le contexte ; distinguer résultat informatique et examen scientifique |
| Calcul et interop | CPU/GPU appariés quand disponibles, coûts de transfert, durée, mémoire mesurée, versions et précision ; évaluer le coût de l'ensemble Maître/Disciples/Communauté, pas uniquement celui du modèle final |
| Calibration | Estimation/validation séparées, variation contextuelle, sensibilité et échecs d'identification ; ne pas choisir les seuils sur le test |

**LD-20 — Mesures séparées.** Les métriques de tâche, coûts de calcul, volumes d'informations et mesures scientifiques admissibles restent distincts. Rapporter aussi le coût des ressources héritées, des providers, des activités de Maître et de Communauté, et des données synthétiques lorsqu'elles sont utilisées. Le fait d'utiliser peu de données locales ne signifie pas que l'ensemble du système a été formé sans données massives. Les comparaisons de faibles ressources doivent annoncer les informations disponibles, l'unité de comparaison et la qualité exigée, sans inventer un score TL agrégé.

## 10. Cas d'acceptation à préparer

Ces cas de design complètent, sans les remplacer, les acceptance.json normatifs. Aucun n'est annoncé exécuté par cette étude.

| ID | Situation | Attendu |
| --- | --- | --- |
| LD-T01 | Constitution sans noyau connu, ou avec nombreuses observations | Pas de rejet au seul motif du volume ou de l'absence du noyau proposé |
| LD-T02 | Noyau minimal proposé mais structure mixte non qualifiée | Pas de conversion automatique en vecteur/ensemble universel |
| LD-T03 | Taille numérique faible et cardinalité inconnue | Pas de conclusion sur la compacité scientifique |
| LD-T04 | J_sel non défini ou inverse absent | Pas de sélection optimale ni de reconstruction simulée comme fait |
| LD-T05 | Dénominateur nul, opérande absent, dimension incompatible | Respect du comportement prévu par le contrat ; aucun résultat scientifique fictif |
| LD-T06 | Forme compacte ou fichier compressé | Qualification indépendante de la fidélité et de la taille en octets |
| LD-T07 | Reprises répétées des mêmes données | Ne pas compter automatiquement plusieurs expériences ou preuves indépendantes |
| LD-T08 | Incréments décroissants sans convergence démontrée | Aucune ritualisation déclarée par extrapolation |
| LD-T09 | Deux supports dérivés de la même source | Pas d'indépendance présumée ni réduction de variance automatique |
| LD-T10 | p_s chevauchants ou quantité d'entropie non définie | Pas de normalisation/clipping silencieux |
| LD-T11 | Perte d'un support, fragments disponibles | Examen conditionnel de reconstruction ; distinction sauvegarde / héritage |
| LD-T12 | Probabilité de relais calculable mais maturité non reconnue | Aucune promotion automatique |
| LD-T13 | Symboles C, lambda ou R rencontrés dans plusieurs expressions | Références par occurrence ; pas de fusion de sémantique |
| LD-T14 | Valeur scientifique manquante ou provenance incompatible | Ne pas employer une valeur par défaut ou un hyperparamètre ML |
| LD-T15 | Estimation contextuelle puis contexte différent | Résultats antérieurs préservés ; validité réexaminée |
| LD-T16 | Provider indisponible / annulation / délai | Erreur ou non-exécution conforme au runtime ; pas de réussite scientifique |
| LD-T17 | Optimisation mémoire ou backend différent | Vérifier conformité, ownership, précision et coût avant adoption |
| LD-T18 | Données où P=R et aucune information discriminante disponible | Limite d'identification conservée |
| LD-T19 | Évaluation appariée low-data avec et sans TL | Budget, information, coût, performance et preuves distingués |
| LD-T20 | Contrat structurel 032 et simulation favorable | Aucun théorème ni stabilisateur universel déclaré démontré |

## 11. Questions résiduelles et suite vers l'implémentation

- Les six décisions ouvertes LDA-DEC-001 à 006 demeurent intactes : liaison 33→04, structure des noyaux, J_sel, convergence, normalisation H_dist et reconstruction/résistance globale.
- La disponibilité d'une définition normative, d'une méthode de mesure, des unités et des valeurs des paramètres du chapitre 25 doit être vérifiée au niveau de chaque contrat concerné. Ce document n'est pas un catalogue exhaustif de calibration des 36 domaines.
- La sélection du noyau, les reconstructeurs, la correction collective, les conditions quantitatives de stabilité et la preuve des gains low-data exigent encore adjudications scientifiques et/ou expériences. Pas de dépendance fictive ni de nouveau domaine de calibration.
- Le moteur, les providers et les tests de fondation existent ; la mise en œuvre des fonctionnalités du domaine 33 et les benchmarks TL restent à faire et à valider.

**Résultat de conception :** le fonctionnement à faibles ressources est organisé autour de la transmission, la générativité, la pratique, la continuité et la régulation déjà étudiées, avec une exploitation informatique mesurable des ressources et une calibration traçable. Les vingt décisions LD sont des orientations préparatoires. Elles clôturent le groupe 3 au niveau documentaire, pas la conformité ni la démonstration expérimentale. La prochaine étape est une vérification finale ciblée de couverture et la traduction des décisions en architecture concrète de tllib, sans ouvrir une seconde théorie ni réécrire les handoffs.
