# Lot 1.4 — Activités, relations, interactions, transmission et compositions

**Deuxième passe — chantier 01, 4 décembre 2026.** [Méthode](../METHODE_ET_ORIENTATIONS.md), [1.1](01_CONSTITUTION_IDENTITES_INSTANCES_STRUCTURES.md), [1.2](02_REPRESENTATIONS_MATHEMATIQUES_EXPRESSIONS_FONCTIONS_OPERATEURS.md), [1.3](03_RESSOURCES_DONNEES_MODELES_ALGORITHMES_INTEROPERABILITE.md), [matrice](04_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md).

Entrées : 48 fiches ciblées des douze groupes, cinq documents de conception, trois lots antérieurs au commit `065b851d65358ffde7be76b6317a81e22a53c001`, 12 handoffs et 7 fichiers registry au snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, 9 fichiers du produit `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Lecture ciblée, pas de nouvelle mathématique ni test exécuté. Les arbitrages sont candidats.

## 1. Continuité : faire fonctionner les mécanismes déjà dégagés

| Résultat réutilisé | Usage dans 1.4 |
|---|---|
| AF11-01–04 | Résoudre les acteurs, objets, relations et collectifs ; associations contextualisées ; provenance commune sans fusion des identités |
| AF11-05/06 | Compléter les structures pendant le fonctionnement ; distinguer instances vivantes et catalogue d'opérations |
| AF12-01–04 | Représenter et composer fonctions, conditions et opérateurs compatibles ; distinguer fonction pure et activité avec effets |
| AF12-05–07 | Réemployer calculs et résultats valides ; isoler blocages ; éviter duplication |
| AF13-01–05 | Accès aux sources, moyens, capacités et représentations ; calcul local ou invocation externe selon besoin |
| AF13-06–08 | Durée de vie, partage mutable, coûts, réconciliation et dépendances de continuité |

Le besoin nouveau n'est pas un quatrième ensemble indépendant de primitives : il est de mobiliser ces mécanismes dans des opérations TL concrètes. R-01–06, IC-09–15 et RR-24–38 du design servent de continuité. Aucun moteur distinct pour les 30 relations, les 7 phases, les Rites ou les générations.

## 2. Unité de travail : distinguer relation, activité, opération et effet

| Besoin | Exemples convergents | Réalisation commune candidate |
|---|---|---|
| Relation durable | Maître–Disciple, Disciple–Principe, Communauté–Objet | Instance/références/conditions du 1.1 ; propriétés et vues adaptées |
| Initiative ou sollicitation | Demande d'examen, proposition de Pratique, intervention d'un pair | Acheminer vers capacité ou composition pertinente |
| Activité | Exposition, Pratique, examen, transmission, correction | Mobiliser les opérations disponibles avec participants, contexte, ressources |
| Opération de calcul | Norme, prédiction, projection, agrégat | Fonction/port approprié des 1.2–1.3 |
| Résultat/observation | Sortie d'un modèle, constat de réception, performance, propriété | Conservation selon usage, attribution et version |
| Effet scientifique | Admission, modification d'association, acquis reconnu, filiation | Appliquer uniquement les règles et conditions scientifiques propres |
| Contribution | Production, proposition, découverte ou reformulation | Attribution et disponibilité ; examen/intégration distincts |

**AF14-01 — Mutualiser la mobilisation d'activités sans imposer une activité persistante à chaque calcul.** Les responsabilités demande, résolution, examen des conditions, invocation, observation, conclusion, effet et preuve ne sont ni huit étapes fixes ni huit champs obligatoires. Un calcul pur peut se faire directement ; une interaction suivie mérite identité de référence et provenance (AF11). Une proposition n'est pas un ordre, une opération réussie n'est pas une transformation. Une activité peut être réalisée en dehors de tllib puis observée/rapportée selon conditions : ne pas exiger que tout travail externe passe par le dispatcher ; ne pas accepter un compte rendu comme preuve automatique.

## 3. Les relations : une activité de référence, plusieurs effets distincts

Le design R-03 demande une provenance commune lorsqu'une même activité mobilise plusieurs relations. Les 30 relations (six Entité–Entité, vingt-quatre Entité–Objet) ont des compositions distinctes. AF11-04 interdit de les réduire à une arête binaire universelle. On peut partager résolution, navigation et accès aux observations ; préserver les conditions, rôles, attribution, cardinalité et continuité de chacune.

Exemple transversal déjà présent dans la fiche Relations : M0 fournit à D0 un Principe de monotonie et une Pratique de régression mobilisant Ridge. Une activité de guidage/exercice peut mobiliser M–D, M–Principe, M–Pratique, D–Principe, D–Pratique. Elle ne doit pas lancer cinq entraînements ni enregistrer cinq copies du résultat. Un résultat numérique et son contexte peuvent être référencés une seule fois. Les examens de la transmission du Principe, de l'actualisation d'une Capacité et de la Compétence conservent leurs conditions. Si l'une des qualifications échoue, les constats indépendants restent exploitables ; un ensemble d'effets indivisibles ne doit pas être publié partiellement.

**AF14-02 — Distinguer provenance commune, résultats réutilisables et effets propres aux relations.** Un lien déclaré, une relation scientifiquement qualifiée et une intervention effective sont distincts. Ne pas créer une classe/handler obligatoire par relation ni déduire toutes les relations d'un événement. Ne pas réduire M–plusieurs D à la somme de M–D ni confondre collectif, Cohorte et génération. La responsabilité de relation vivante du 1.1 dépasse les handoffs RELATIONS-002/004, qui ne conservent que des déclarations. Instruire leur révision/déplacement documentaire et les opérations vivantes explicitement définies dans le design, sans prétendre évaluer leurs équations non construites.

## 4. Compositions : ne pas confondre assemblage, calcul et succession d'effets

| Forme | Usages | Garantie |
|---|---|---|
| Composition de données/références | Cadre pratique, corpus, rôles et paramètres | Pas d'exécution par assemblage |
| Composition mathématique | Feedback, projections, prédicats, RHS | Signature, domaine, ordre et conditions de calcul (AF12) |
| Composition d'activités | Guidage, exercice, examen, régulation, Rites | Dépendances locales, résultats/effets, conditions à chaque étape pertinente |
| Répétition et adaptation | Imprégnation, Pratique, ritualisation, maturation | Répéter selon forme et conditions ; pas de critère de fin inventé |
| Interactions collectives | Apprentissage entre pairs, Communauté, Cascade | Coordination et pluralité d'initiatives ; pas de somme ou consensus automatique |

**AF14-03 — Composer les opérations existantes par leurs dépendances et conditions, pas par un graphe global obligatoire.** Une suite simple d'appels suffit dans beaucoup de cas ; un graphe de prérequis fini peut servir un curriculum ; des boucles locales de feedback peuvent être nécessaires. Un DAG n'est pas la représentation universelle de TL, ni une interdiction de répétition. Partager résultats compatibles, distinguer composabilité mathématique et coordination d'effets. Une combinaison de fonctions à sorties numériques compatibles n'autorise pas une somme de gestes, décisions ou appels mutateurs. La composition ne rend pas exécutable une opération seulement structurelle ; on peut développer séparément une composition concrète utile et proposer une révision. Pas de F_total, RitualEngine, TransmissionEngine ni langage de workflow universel imposé.

Le feedback du Disciple, le Guidage (TRL-061) et ER mobilisent une composition de fonctions/observations et parfois un noyau temporel. Réutiliser AF12-04/05 et AF13 ; ne pas construire quatre chaînes parallèles de feedback. Vérifier les termes compatibles ; le retour d'un calcul n'est pas nécessairement une intervention. TRL-064 conserve une inégalité sous hypothèse d'existence de L ; elle n'est ni critère universel d'arrêt ni preuve de convergence de toute boucle. Régulation et Réflexivité partagent observation/examen/proposition/intervention ; le lot 1.5 précisera les conditions et conclusions.

## 5. Fonctionnement autonome : une exécution globale n'est pas un entraînement global

Le design prévoit sollicitation globale, orientée et ciblée, ainsi qu'initiative du développeur, du Maître, du Disciple, de la Communauté ou réaction à une opération. RR-29–34 impose la même voie d'examen et distingue initiative/habilitation/effet. Un système peut poursuivre des travaux sans appel manuel du développeur pour chaque activité ou génération, à partir des capacités, conditions et compositions effectivement définies.

**AF14-04 — Unifier les voies de mobilisation, permettre la poursuite locale sans imposer un ordonnanceur scientifique universel.** Une demande ciblée et une occasion résultant du fonctionnement peuvent solliciter la même opération ; elles ne confèrent pas des autorisations différentes. Si elles concernent le même effet indivisible, empêcher sa double publication, sans supprimer une répétition scientifique légitime. Autoriser plusieurs activités indépendantes, conditions locales et décisions contextualisées. Pour une demande globale, tllib doit pouvoir poursuivre les compositions disponibles, sélectionner ou proposer des travaux selon mécanismes définis, rendre explicites les dépendances ou l'absence de nouvelle activité admissible. Ne pas inventer un planificateur optimal, un événement automatique pour chaque champ ou une règle TL de priorité. L'hôte peut fournir un executor ; le noyau peut composer des appels synchrones. Les choix d'orchestration technique et de limites (temps, coût, nombre d'opérations) restent à qualifier. Distinguer limite informatique, attente d'information, conclusion scientifique et arrêt autorisé. La Mission ouverte ne requiert pas une solution cible.

### Contre-épreuve de parcours

Dans S0, M0 accompagne D0 et D1. D0 propose une nouvelle Pratique ; D1 poursuit une autre activité. Un examen de D0 révèle une propriété violée et permet une proposition corrective. Une intervention externe échoue après effet possible : les opérations dépendant de cette ressource sont suspendues ou réconciliées, D1 continue si réellement indépendant. Une nouvelle Cohorte ou un relais peut apparaître plus tard sous conditions, sans redémarrer S0. L'exécution globale ne doit ni forcer D0 et D1 à la même étape ni bloquer tout S0 à cause de la seule intervention. Cet exemple n'impose pas un automate ou une stratégie scientifique.

## 6. Transmission, phases, Rites, maturation et filiation

Les huit fiches du cycle montrent des responsabilités qui composent les mêmes moyens, pas sept runtimes.

| Usage | Ce qui est réutilisé | Spécificité à préserver |
|---|---|---|
| Initiation | Identité, examen, sollicitation, décision et publication | Reconnaissance réciproque, admission et conditions |
| Imprégnation | Accès aux sources, exposition, observations et histoire | Exposition ≠ instruction individualisée ≠ acquisition |
| Guidage | Fonctions, interventions, relations, feedback | Autorité et portée, cible non obligatoire |
| Incorporation | Pratiques, observations, réemploi, correction | Actualisation et intériorisation distinctes du retour technique |
| Intégration | Propriétés, synthèse, relations et examen | Alignement/cohérence de l'unité, pas agrégat inventé |
| Validation | Évaluateurs, preuves et décision | Légitimation, pas score ML suffisant |
| Autonomisation | Comparaisons, initiative, activités et reconnaissance | Autonomie distincte de transmission habilitée |
| Transmission secondaire | Relations, contributions, conditions et filiation | Reconnaissance du relais, continuité de son identité, fidélité |

**AF14-05 — Préserver les parcours scientifiques sans les transformer en pipeline logiciel rigide.** Les quatre grandes étapes, sept phases et six états de l'automate sont des descriptions distinctes, non une bijection ; TRL-004 interdit de compléter les transitions manquantes. Exploiter les relations et transitions explicitement définies, notamment le retour après échec d'épreuve, et les activités permises localement. Pas de compteur global de génération ni d'avancement synchronisé. Un Disciple peut agir, contribuer et évoluer dans son contexte sans qu'un appel manuel à chaque phase soit exigé. Ne pas assimiler toutes activités à une phase unique. Les Rites et voies de maturation réemploient sollicitation, conditions, activités, relations et effets ; une forme peut être composée/réutilisée, pas un algorithme scientifique inventé. Une répétition réussie n'établit pas la ritualisation.

### Arbitrage à instruire : TRL-036 et le graphe G_t

Handoff et registry constatent que la cérémonie insère le Disciple dans G_t tandis que le domaine 29 définit ses sommets comme des transmetteurs reconnus. La dépendance est scientifique, non runtime dans le registry. Les lots 1.1/1.3 distinguent déjà admission, association, qualification et ressources ; inutile de créer un graphe intermédiaire scientifique. Candidat : publier l'inscription et les relations d'admission réellement justifiées ; construire la vue G_t selon les conditions de transmetteur reconnu et ne l'actualiser qu'à leur satisfaction. Cela résout le besoin produit sans promotion fictive, mais ne résout pas la contradiction des sources : soumettre explicitement la correction de la directive d'insertion à l'autorité compétente. Ne pas traiter cette piste comme conforme à TRL-036 actuel. Distinguer en outre G_t des graphes de Cohorte, relations et lignée lorsque leur sémantique diffère (AF11/12).

FIDELITY-017 exige quatre preuves cumulatives : capacité au-dessus du seuil fourni, validation communautaire, aspirant disponible, accord explicite du Maître d'origine. Calculer la conjonction des preuves disponibles, pas la reconnaissance par défaut ni un workflow de vote. Distinguer éligibilité, reconnaissance, rite/investiture selon contrat applicable, transmission et effets de filiation. Ne pas ajouter une cinquième condition à la formule. CASCADE-036 ne définit que la signature du Conseil des anciens ; le produit peut mobiliser une consultation fournie et tracer ses réponses, sans quorum/majorité universels. Le Maître-relais conserve identité, relations antérieures et histoire ; nouveaux liens de transmission sous conditions, plusieurs branches coexistantes.

## 7. Cohérence des modifications et effets externes

Le design R-04 exige publication cohérente des modifications internes indivisibles. R-05 exige indépendance des travaux sans conflit ; R-06 distingue effets externes. AF13-06 montre qu'un verrou par capability ne couvre pas les alias d'un même modèle.

**AF14-06 — Définir la portée des effets, vérifier la cohérence au point d'application et réconcilier les effets externes.** Préparer les changements internes nécessaires, vérifier les références et conditions pertinentes, publier ensemble les effets qui sont indivisibles. Si un résultat dépend d'une révision qui a changé entre observation et application, réexaminer les conditions plutôt que l'appliquer aveuglément. Les techniques candidates sont modification locale préparée et commit court, ou contrôle optimiste de versions ; pas de choix de stockage, de verrou ou de transaction distribué. Un travail indépendant peut conserver ses résultats. Eviter de garder un verrou interne pendant un callback ; l'effet externe n'est pas automatiquement annulé par un refus du commit local.

| Situation | Traitement à prévoir |
|---|---|
| Condition absente avant invocation | Refus explicite ou attente selon capacité ; pas d'effet annoncé |
| Calcul réussi, mais condition scientifique non satisfaite | Résultat conservable ; effet concerné non publié |
| Modification interne indivisible échouée | Aucun succès local complet visible |
| Externe modifié puis exception ou sortie invalide | Issue/effet à vérifier selon garanties ; pas de rollback fictif |
| Annulation avant appel | Aucun appel externe lancé |
| Annulation après appel potentiellement effectif | Réconciliation avant retry ; pas de préemption fictive |
| Deux initiatives sur même transition | Vérifier l'effet déjà réalisé et conditions courantes ; éviter doublon |
| Deux activités sur ressources indépendantes | Poursuite possible sans verrou global |

Un identifiant de corrélation n'est pas une clé d'idempotence garantie par un fournisseur. Une relance n'est sûre que si l'absence d'effet, l'idempotence réelle ou la réconciliation est établie. Une compensation, lorsqu'elle existe, est une nouvelle opération avec conditions et effets ; pas annulation universelle. Les garanties dépendent du type d'opération et de la ressource. Le runtime actuel signale notamment OUTCOME_INDETERMINATE sur exception ou annulation/expiration après callback ; une sortie invalide est une erreur distincte et n'implique pas absence d'effet. Le futur travail doit couvrir ce dernier cas sans modifier silencieusement les codes actuels.

## 8. Simulation, frugalité et apports transversaux

**AF14-07 — Réemployer les compositions et isoler les scénarios sans confondre simulations et réalité.** IC-11–15, Robustesse et Autonomisation : une simulation mobilise les modèles, ressources et fonctions du 1.2/1.3 avec hypothèses définies. Deux variantes issues du même état de référence peuvent partager supports immuables, mais doivent isoler les états mutables nécessaires et conserver leurs hypothèses. Ne pas créer des Maîtres, Cohortes ou ruptures réels par simulation. Pas de moteur de simulation scientifique parallèle ; utiliser solveurs disponibles. Le contrefactuel d'autonomie peut être étudié sur scénarios explicitement définis, pas inféré d'une seule trajectoire.

**AF14-08 — Éviter le travail dupliqué sans supprimer les actes scientifiques utiles.** Réutiliser les observations, calculs et ressources valides ; regrouper les accès compatibles et éviter cinq invocations identiques pour cinq relations concernées. Une invocation pure coûte C : une fois plutôt que k fois évite théoriquement (k−1)C hors coût de coordination, seulement si les entrées, versions et garanties sont identiques. Un acte de transmission vers plusieurs Disciples peut nécessiter des réceptions et examens distincts. Une Pratique répétée peut constituer le travail scientifique recherché ; ne pas la court-circuiter par cache. L'équité concerne aussi l'accès et les occasions de participation, non un partage uniforme de temps machine ; les travaux indépendants ne devraient pas être bloqués sans raison technique. Robustesse et Fidélité influencent conditions de préservation, récupération et transmission. Low Data oriente le réemploi des acquis, accès ciblé, formes réutilisables et choix d'interventions pertinentes ; pas d'optimiseur universel d'interventions. Mesurer le coût complet (calcul, attente, observations, coordination, effets externes, réconciliation), et la qualité/fidélité. Aucun gain mesuré.

## 9. Existant produit et travail restant

FeatureRegistry/ProviderRegistry et ExecutionContext sont des briques vérifiées. Le registre est gelé, contrôle dépendances techniques acycliques, dispatch, handlers et providers explicites ; les appels sont synchrones, sans threads/pool/scheduler implicites. Les flags concurrent_safe et FEATURE_BUSY/PROVIDER_BUSY protègent les slots concernés, pas les instances ou ressources mutables aliasées. L'executor est fourni par l'appelant. Le contexte vérifie cancellation/deadline avant et après appels ; il n'interrompt pas un callback bloquant. Les tests sources contrôlent notamment absence/incompatibilité provider, validation, annulation et erreur indéterminée ; aucun test de publication atomique de relations vivantes ni d'exécution globale TL n'a été constaté dans le périmètre lu.

Réutiliser ce socle, sans assimiler dépendance de feature au graphe des acteurs ou aux compositions dynamiques. Le registre gelé et son graphe acyclique de dépendances techniques peuvent coexister avec un cycle scientifique de feedback : ne pas enregistrer le cycle comme dépendance de compilation mutuelle. Les activités et instances évoluent sans reconstruire ce registre. Les handlers scientifiques ne doivent pas devenir un moteur général de workflow caché.

## 10. Sortie cumulative

Besoins candidats nouveaux : mobilisation et suivi des activités ; coordination des compositions et conditions ; initiative/autorité et poursuite locale ; publication cohérente des effets ; réconciliation ; isolation des simulations. Ils réutilisent les identités, calculs et ressources des lots 1.1–1.3, pas de nouveaux modules arrêtés. Les huit décisions AF14-01–08 sont reliées aux cas de la matrice.

1.5 doit partir des observations, conditions, conclusions et effets ici distingués : évaluation, régulation, preuve, optimisation et non-promotion automatique. 1.6 doit consolider révisions, historiques, observations, conservation des effets et reprises, sans inventer des états scientifiques. Chantiers 2–4 : qualifier composition simple, contextes, gestion locale d'effets et ressources, réemploi du runtime, alternatives de réconciliation et tests. Chantiers 5–7 : responsabilités, architecture et programme. Aucune nouvelle classe, API, dépendance ou révision normative n'a été décidée. Prochain lot : 1.5.
