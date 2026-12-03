# Complément, Exécution et Continuité d'un système TL — conception fonctionnelle

**Statut :** conception pré-implémentation consolidée, non normative — 3 décembre 2026.  
**Périmètre :** responsabilités 3 à 5 du parcours `Constituer → Consulter → Compléter → Exécuter → Continuité`.  
**Objet :** fonctionnement intégré d'un système TL déjà constitué, sans définir de nouvelle science, d'API ou de planificateur universel.

## Principe commun

Un système TL peut **évoluer, fonctionner et poursuivre sa Mission** sans nouvelle constitution après chaque travail. `tllib` complète les environnements existants (PyTorch, scikit-learn, TensorFlow, JAX, RL, LLM, World Models, etc.) ; elle n'est ni un algorithme d'entraînement concurrent ni un orchestrateur universel d'applications. Les trois responsabilités sont **liées, mais non séquentielles** :

| Responsabilité | Question fonctionnelle |
| --- | --- |
| **Complément** | Quels éléments et associations existants peuvent être ajoutés, ajustés, retirés ou réorganisés ? |
| **Exécution** | Quelles activités et opérations sont sollicitées ou déclenchées, sous quelles conditions, avec quels résultats ? |
| **Continuité** | Comment le même système poursuit-il ses travaux, relations, acquis et transmissions, pendant et après les activités ou interruptions ? |

Le développeur reste libre d'intervenir à tout moment ; les participants et les mécanismes disponibles peuvent aussi faire évoluer le système selon leurs conditions propres. Le fonctionnement à grande échelle ne doit pas imposer la manipulation manuelle de chaque Disciple, Cohorte ou génération.

## 1. Complément : évolution du système constitué

Le Complément est une **responsabilité de modification et d'association contrôlées** ; il n'est ni une nouvelle Constitution ni une opération scientifique qui garantirait une transformation.

Il couvre, selon leur disponibilité et leurs règles propres :

- **Mission et travaux :** précisions de formulation ou de Portée, nouveaux Problèmes, Finalités, Tâches, modalités et travaux ; réexaminer l'identité/continuité de la Mission si l'entreprise ou sa Portée change substantiellement.
- **Onze éléments classiques :** nouvelles données et sources, ressources, modèles, algorithmes, configurations, critères, mécanismes de modification et évaluations ; les réutiliser sans doublonner le framework du développeur.
- **Participants :** arrivée, départ, association de ressources, désignation ultérieure d'Apôtres par le développeur ou le Maître selon les règles convenues ; accès aux rôles scientifiques uniquement après leurs qualifications propres.
- **Huit objets et relations :** contenus, Pratiques, associations et relations nouveaux ou évolutifs ; aucune attribution automatique d'acquis, de Vertus, de Compétences ou d'autorité scientifique.
- **Collectifs et patrimoine :** Communauté, Cohortes, Cadres pratiques, Artefacts, corpus, références aux Traditions, filiations et branches, si les conditions applicables permettent effectivement ces évolutions.
- **Infrastructure :** providers, capacités informatiques, calcul, environnements, mémoire et stockage ; leurs ajouts ne transforment pas scientifiquement les participants.

**Origine des modifications :** intervention du développeur ; initiative ou proposition d'un Maître, Disciple ou de la Communauté ; effet d'une opération TL effectivement réalisée. Initiative, habilitation, exécution et effet restent distincts.

**Garanties :** conserver les identités et références des instances, les relations de référence, la provenance et l'historique pertinent ; appliquer de façon cohérente les changements liés, gérer les conflits d'accès à une même instance ou ressource partagée et signaler les dépendances devenues incompatibles. Une suppression technique ne doit pas effacer arbitrairement une contribution historique ni constituer une rupture scientifique fictive. Les règles scientifiques d'admission, transformation, reconnaissance et filiation demeurent celles des contrats applicables.

## 2. Exécution : fonctionnement classique et scientifique TL

Exécuter signifie **mobiliser des activités informatiques et les fonctionnalités scientifiques TL réellement disponibles** pour poursuivre la Mission, et non appeler simplement `model.fit()` ou évaluer une équation isolée.

### Formes de sollicitation

| Portée | Usage |
| --- | --- |
| **Globale** | Solliciter le fonctionnement du système dans sa Mission et ses limites, sans commander individuellement chaque participant |
| **Orientée vers un travail** | Réaliser ou poursuivre un ou plusieurs travaux (régression, classification, clustering, génération, représentation, décision, multimodal, etc.) |
| **Ciblée** | Solliciter une Pratique, une activité, un participant, une Cohorte ou une opération scientifique précise |

Ces formes ne sont **pas trois moteurs**, ne spécialisent pas les Disciples par famille de tâche et n'imposent pas un ordre de phases TL. Un système général peut effectuer successivement plusieurs travaux ; un système cadré peut mobiliser plusieurs modalités.

### Mobilisation et résultats

Dans un même système, les demandes explicites du développeur ou des participants et les occasions issues du fonctionnement peuvent converger vers **les mêmes mécanismes enregistrés**. L'application hôte peut fournir appels, événements, ressources et planification. `tllib` n'a pas besoin d'un moteur scientifique parallèle ni d'une boucle de surveillance implicite.

Le fonctionnement réutilise, suivant les cas, les **Maîtres, Disciples, Communautés, huit objets, trente relations, Pratiques, Cadres pratiques, Cohortes, Évaluation–Régulation, rites, mémoire, transmission et autres fonctionnalités** réellement applicables. Un Maître peut guider, un Disciple apprendre ou contribuer et une Communauté intervenir selon leurs fonctions et conditions scientifiques ; aucune intervention n'est remplacée par une simple permission applicative.

Pour chaque activité pertinente, le produit doit pouvoir :

1. Résoudre les identités, références, contexte, ressources et capacités réellement accessibles.
2. Identifier les contrats TLC-FC du **snapshot normatif fixé**, leurs opérandes, préconditions, autorités et éventuels providers explicitement disponibles.
3. Exécuter seulement les fonctionnalités `executable` ou `conditionally_executable` lorsque leurs conditions sont satisfaites ; une fonctionnalité `structural_only` reste représentable mais **n'est pas exécutée scientifiquement**.
4. Composer des opérations uniquement si leurs entrées, sorties et conditions sont compatibles, sans inventer d'opérateur, de seuil, de décision communautaire ou de conversion scientifique.
5. Distinguer activité demandée, opération effectuée, résultat informatique externe, observation, conclusion scientifique, effet autorisé et issue éventuellement indéterminée ; conserver les références et provenances utiles.
6. Appliquer les changements internes autorisés et exposer les résultats, blocages et possibilités de continuation.

Ce parcours décrit des **responsabilités logicielles**, pas six étapes scientifiques nouvelles. Les outils classiques continuent à produire leurs résultats ordinaires ; une modification des poids, une meilleure métrique, un Artefact ou un score ne prouvent ni transformation du Disciple ni développement d'une Tradition.

### Autonomie et contrôle

L'exécution doit pouvoir se poursuivre sur de nombreuses activités, Cohortes ou générations **sans nouvel appel manuel pour chaque participant**, à partir de compositions permises et des moyens réellement fournis. Une génération est une **filiation reconnue**, pas une epoch, un niveau synchronisé ou un compteur forcé.

Le développeur doit pouvoir solliciter, consulter, borner, suspendre/arrêter lorsque c'est techniquement possible, et reprendre des activités dans leur périmètre pertinent (système, travail, activité ou autre périmètre réalisable), sans arrêter nécessairement toute l'application. Les limites de temps et de ressources sont informatiques, non des règles scientifiques TL.

Le runtime natif vérifié possède un `ExecutionContext`, des providers explicites, des contrôles de cancellation et un executor **fourni par l'appelant** ; il ne lance pas lui-même de planificateur permanent. Une annulation ou expiration après effet chez un provider peut laisser `OUTCOME_INDETERMINATE` : réconcilier l'état observable avant toute relance, sans doublons ni faux rollback. Ces garanties doivent être implémentées au-delà des structures déclaratives, pas simplement annoncées par ce design.

## 3. Continuité : poursuivre sans reconstituer

La Continuité comporte deux aspects reliés, non identiques :

- **Informatique :** conserver ou retrouver les états, configurations, ressources, dépendances et moyens nécessaires aux travaux futurs ou à la reprise d'activités.
- **Scientifique TL :** préserver, lorsqu'elles sont établies, les identités, relations, acquis, mémoires, contributions, transmissions et filiations, et permettre leur évolution conforme au sein du système.

| Situation | Comportement attendu |
| --- | --- |
| **Résultat d'un travail obtenu** | Le même système reste disponible ; ses Disciples peuvent poursuivre d'autres travaux sans recommencer la Constitution ou leur Initiation |
| **Nouveau travail ou modalité** | Associer d'autres Pratiques, modèles, sources ou environnements aux participants existants, sans changer automatiquement la Mission ni l'identité du Disciple |
| **Pause ou arrêt d'activité** | Reprendre lorsque les états nécessaires sont récupérables ; une simple lecture d'un ancien résultat n'est pas forcément une reprise exacte du calcul |
| **Application relancée** | Rétablir le système à partir d'une situation cohérente et des dépendances conservées ou accessibles, sans promettre une restauration impossible |
| **Arrivées, Maîtres-relais, Cohortes et générations** | Continuer les relations et transmissions sous leurs conditions propres, avec plusieurs lignées et branches coexistantes |
| **Tradition disponible dans un autre contexte** | Permettre une réutilisation de l'héritage accessible, distincte de la continuation du système et de la transmission scientifique interne |
| **Continuations indépendantes** | Conserver origine et révisions sans déduire automatiquement une Branche, un schisme, une fusion ou une identité de Tradition |

La Tradition est un **héritage vivant** : elle n'est ni un modèle, ni ses poids, ni un Artefact, ni le Livre sacré, ni le paquet de sauvegarde. Le format `.tl` demeure une piste de portabilité étudiée, non une norme de reprise déjà établie. Une exportation réduite aux acquis ne constitue pas nécessairement une sauvegarde suffisante pour reprendre un système complet.

### Conservation et restitution

Conserver ou référencer, selon leur utilité et les supports disponibles, les identités, états scientifiques documentés, activités, relations, configurations, résultats, preuves, modèles et ressources externes, versions et provenances. Certaines informations peuvent relever de la mémoire courante, d'un support temporaire, d'une persistance locale ou du système externe propriétaire. **Aucune duplication systématique des datasets, poids ou états à chaque génération n'est exigée.**

Distinguer : consulter le passé ; poursuivre un système après un travail achevé ; reprendre une activité interrompue ; réutiliser une Tradition dans un autre système. Les exigences de récupération diffèrent. En particulier, les poids seuls peuvent être insuffisants pour restaurer précisément un entraînement avec état d'optimiseur ou environnement mutable.

## 4. Scénario d'intégration

Un système TL général S0 est constitué avec M0, C0 et plusieurs Apôtres, dont D0 et D1. Le développeur fournit des ressources pour une classification ; une Pratique est réalisée et ses résultats classiques sont évalués. Les acquisitions TL ne sont affirmées que lorsque les opérations et preuves correspondantes le permettent.

Un nouveau travail de régression est **ajouté** : D0 peut y participer avec une autre Pratique sans perdre son identité, ses relations ou l'histoire pertinente de ses travaux précédents. Une proposition de Pratique par D1, l'arrivée de D2 ou la création d'une Cohorte relèvent du **Complément** ; leur activité effective relève de l'**Exécution**. Si D1 devient Maître-relais selon les conditions applicables, le système peut accueillir de nouvelles transmissions et filiations sans calendrier générationnel imposé.

Après un résultat, S0 peut **continuer** avec de nouvelles activités, être suspendu puis repris si son état le permet, ou fournir des acquis réutilisables à un autre système. Aucune de ces situations ne crée automatiquement une nouvelle Tradition, une Branche ou un nouveau système. Le développeur peut consulter le courant et l'historique selon [02_CONSULTATION.md](02_CONSULTATION.md).

## Décision de conception et frontières

**Complément, Exécution et Continuité sont consolidés au niveau fonctionnel pré-implémentation.** Le produit doit permettre l'évolution contrôlée du système constitué, une exécution globale/orientée/ciblée par le moteur scientifique unique et la poursuite durable du même système sans intervention manuelle à chaque génération.

**À définir et vérifier à l'implémentation :** APIs C++/Python, organisation des instances, persistance et points de reprise, raccords numériques/providers, orchestration applicative, cohérence/concurrence, conformité des opérations, tests de continuité, coût et bénéfices mesurés. Aucun test d'exécution scientifique n'est prétendu ici ; aucune modification des mathématiques, contrats ou handoffs de `tllib-specs`.

**Études réutilisées :** [Constitution](01_CONSTITUTION.md), [Consultation](02_CONSULTATION.md), [Relations](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Pratique](../objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [Rites et rituels](../RITES_ET_RITUELS_CONCEPTION_PRE_IMPLEMENTATION.md), [Interactions et composition](../INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Cohortes et générations](../structures/README.md), [Tradition et continuité](../TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md). Autorité scientifique : manuscrit, mathématiques, registres et handoffs de `tllib-specs/main` ; produit : `tllib` et son contrat V1.
