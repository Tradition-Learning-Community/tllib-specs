# Robustesse, Équité et observabilité — groupe 06

**Première passe critique — 4 décembre 2026.** [Méthode](../README.md), [design](../../conception/ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md), [Robustesse](ROBUSTESSE.md), [Équité](EQUITE.md), [ER](../evaluation_regulation/README.md).

| Domaine | S | C | E | Total |
|---|---:|---:|---:|---:|
| 20 Robustesse | 12 | 22 | 1 | 35 |
| 21 Équité | 5 | 12 | 1 | 18 |
| Total | 17 | 34 | 2 | 53 |

53 contrats examinés, objectifs, obligations et interdictions; statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Les acceptances et manifestes individuels n'ont pas été intégralement relus. Le produit est inchangé. Aucun test logiciel ou scientifique exécuté.

## 1. Observabilité : une responsabilité transversale, pas un nouvel objet

Le design reprend cinq axes de transformation du manuscrit développé (maîtrise technique, intégrité éthique, intelligence contextuelle, cohérence comportementale, capacité de transmission), distincts des douze traits de Cohorte. Les utiliser pour identifier les observations pertinentes, non comme champs ou scores obligatoires. Le schème reste un contenu représentationnel de travail, éventuellement non accessible. Un probe, une série d'activations, un modèle performant ou un journal d'activité ne suffisent pas à établir un acquis TL. Réutiliser le mécanisme ER de sujet/portée, références d'état et temps, résultats, provenance, opération, conditions, autorité et effets. L'observabilité technique (logs/traces du runtime, métriques de coût) sert au diagnostic logiciel; elle n'est pas l'observation scientifique d'un Disciple.

Proposition de besoins computationnels : accès aux observations de ressources existantes (table, flux, modèle, simulateur, fonctions); regroupement et comparaison de populations/contextes; séries d'observations et vues temporelles; propriétés et protocoles d'épreuve réutilisables; référence à résultats et preuves; export ou consultation de résultats sans collecte intégrale obligatoire. La représentation peut être aussi simple qu'une référence de résultat ou un tableau existant. La trajectoire scientifique requiert des états et espaces compatibles; ne pas générer un espace métrique universel. Instrumenter uniquement ce qui sert au fonctionnement et à la validation. Les mêmes observations alimentent plusieurs examens sans copies ni multiplication de preuves. La mémoire TL, la continuité et le stockage seront traités dans leurs études propres.

## 2. Mutualisations candidates

| Mécanisme | Origine / réemploi |
|---|---|
| Critères et propriétés contextualisés | Principe, Valeur, Vertu, Capacité, Compétence et ER; réutiliser fonctions, prédicats et domaines |
| Protocoles de perturbation/comparaison | Activités, Pratique, état et ressources; isolation explicite, portée et preuves |
| Agrégations et statistiques | ER, Cohorte, graphes; sommes, ratios, min/max, espérance, variance, covariance, KL, produits, gardes |
| Graphes et références | Relations, Cascade, Connaissance structurée; même infrastructure, vues distinctes |
| Contraintes et optimisation | Pratique, Principe, transfert, adaptation et correction; utiliser solveurs/AD du développeur ou moyens éprouvés |
| Sources et pluralité | ER, Maître et Communauté; contributions et décisions sans agrégation obligatoire |
| Observation et effets | Expérience vécue, ER, états et relations; provenance commune, résultats partiels |
| Temps et continuité | Comparaisons longitudinales, trajectoires, dérivées et quadrature si définies; distinguer événements et dynamiques continues |

ROBUSTNESS-028 et FAIRNESS-016 ont la même forme de minimum de trois ratios; la différence de référence de performance (maximum fourni vs maximum sur contextes) doit être conservée. Candidat concret de mutualisation de calcul, pas équivalence des notions. Les métriques ER, Cohorte, Cascade, Robustesse et Équité réemploient aussi les mêmes normes, réductions et spectres. Ne pas construire un moteur numérique ou une classe native par formule.

## 3. Simplifications et révisions proposées

| Directive | Question / piste |
|---|---|
| Rayon structurel 20-002 | L'infimum sur perturbations satisfaisant les critères vaut zéro si p=0 est admissible et les critères tiennent; étudier marge avant défaillance ou épreuve de boule. |
| Transfert 20-012/013 | Le signe peut éloigner de l'adaptation; clarifier intention et étudier interpolation dans un espace compatible. |
| Guidage 20-016/017 | Score pondéré non nécessairement normalisé; distinguer sélection, score et probabilité. |
| Produits de robustesse 20-007/027/035 | Échelles, facteurs négatifs, singularités et sens des mesures à éprouver; pas de bornage arbitraire. |
| R_proc 21-001 | Effet potentiellement inverse de transparence/justice; séparer observables et instruire composition. |
| Correction 21-004 | Domaine et singularité; étudier correction sous contraintes d'un score compatible. |
| Optimisation 21-005/006 | Convention de signe et objectif; utiliser solveur existant avec contraintes explicites. |
| Pluralité 21-007/008/009 | Normalisation, rôle de l'entropie et orientation KL; ne pas transformer les avis en vote automatique. |
| Responsabilité 21-014 | Une trajectoire constante alignée peut donner zéro; distinguer niveau et variation. |

Ces questions sont accompagnées de contre-exemples analytiques et solutions candidates dans les fiches. Le but est de construire les mécanismes réellement utiles et de réviser les directives déficientes lors de la consolidation, non conserver un catalogue d'anomalies comme API. Les contre-exemples sont déductions analytiques, pas des tests d'implémentation. Les deux seuils contractuels stricts (0,75 et 0,6) sont conservés dans leur portée actuelle; leur calibration devra être étudiée, sans en faire des garanties.

## 4. Répartition candidate entre les huit composants

| Composant | Travail |
|---|---|
| 01 Core C++20 & API C++ | Propriétés, conditions et compositions TL, préservation/équité et résultats; réutiliser noyau ER et primitives communes. |
| 02 Runtime & Providers | Protocoles et activités, invocation, capacités et isolation, décisions/effets/réévaluation. |
| 03 Python API & Bindings | Composition des primitives, intégration de méthodes classiques, protocoles et consultation, pas de double moteur. |
| 04 Data & Interoperability | Populations, contextes, distributions, graphes, observations, références, espaces et échanges. |
| 05 Scientific Conformance | Oracles, cas limites, propriétés de préservation, validité des approximations et attribution, comparaison empirique/certification. |
| 06 Performance & Optimization | Calcul stable, réduction et graphe creux, épreuves ciblées, coût des observations et comparaisons, budget. |
| 07 Build, CI & Distribution | Chaîne existante, dépendances facultatives/externes à qualifier. |
| 08 Developer Experience & Documentation | Examens de ressources et TL, pluralité, écart/contextes, perturbations, preuves et limites. |

Candidats externes vérifiés dans leur documentation : [ART](https://adversarial-robustness-toolbox.readthedocs.io/en/main/) (épreuves de modèles), [Fairlearn MetricFrame](https://fairlearn.org/main/api_reference/generated/fairlearn.metrics.MetricFrame.html) (métriques désagrégées), [SciPy minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html) (optimisation), [logsumexp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.logsumexp.html) (calcul stable). Ces outils ne définissent pas la science TL. Des collections, fonctions et opérations standard peuvent suffire aux cas simples. Aucun choix définitif de dépendance ou de langage. Le code existant du produit reste au commit examiné dans entities; voir [inventaire critique](../entities/README.md). Il n'établit pas déjà ces capacités de fonctionnement.

## 5. Validation et suite

Préparer des comparaisons ML classique, apprentissage informé sans TL et TL, à ressources, données, informations et protocoles comparables. Tester perturbations non pertinentes et changements réels, contexte partiellement observé, désaccord de sources, accès aux Pratiques et contributions, conséquences d'une intervention et conservation de la Tradition. Distinguer mesures techniques, manifestations et propriétés scientifiques; aucune revendication de robustesse, équité ou efficacité démontrée.

331 des 694 packages du snapshot sont désormais couverts par la première passe (278+53). C'est une mesure de couverture documentaire, pas un taux d'implémentation ni une obligation de conserver le nombre de contrats. Aucun contrat normatif, code tllib, issue ou milestone modifié. Prochain groupe proposé : les dimensions complémentaires (Temporalité, Mémoire, Contexte, Culture, Identité, Réflexivité, Finalité), puis les autres études du design, avec couverture sans double comptage.
