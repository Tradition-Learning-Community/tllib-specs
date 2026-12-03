# Simulation 01 — Estimation immobilière : de la Constitution à la Continuité

> **Nature :** première simulation mentale et documentaire du design pré-implémentation de TL ; non normative, non exécutée.  
> **Date de consignation :** 3 décembre 2026.  
> **Répertoire :** `docs/pre_implementation_design/conception/simulation/`.  
> **Étude :** SIM-001 · scénario immobilier fictif `S0`.  
> **Source de consignation :** simulation complète transmise dans la discussion et dans `Texte collé(3).txt`.  
> **Périmètre :** 30 événements E01–E30, hypothèses H1–H4, 3 entités, 8 objets, 30 types de relations, 7 phases, 7 dimensions et 13 constats F01–F13.  
> **Autorités :** manuscrits scientifiques ; `tllib-specs/main` pour contrats et handoffs ; branche de conception pour décisions préparatoires ; `tllib/main` pour l'existant logiciel.  
> **Statut :** étude documentaire achevée ; constats requalifiés après vérification des trois études fonctionnelles du parcours, aucune correction de code ni de contrat appliquée.
> **Réexamen ciblé :** vérification de `parcours_systeme_tl/01_CONSTITUTION.md`, `02_CONSULTATION.md`, `03_COMPLEMENT_EXECUTION_CONTINUITE.md` (3 décembre 2026) ; correction de leur localisation et de l'interprétation des constats, sans refaire la simulation.

## Pourquoi et comment cette simulation est réalisée

Cette série de simulations sert à éprouver le **fonctionnement transversal de la conception**, sans coder et sans transformer les lacunes scientifiques de certains contrats en inventions logicielles. Elle ne cherche pas à produire une bonne estimation immobilière, mais à observer ce qui arriverait **au développeur**, **à tllib** et **au système TL résultant** lors d'une utilisation réaliste.

**Procédure reproductible pour les prochains exercices :** choisir une Mission et un Problème simples, des participants et des ressources déterminés, puis traverser constitution, consultation, qualification, apprentissage, relations, communauté, contributions, mémoire, transmission, éventuel développement de Tradition et continuation. À chaque événement, noter : (1) les données fournies par le développeur, (2) l'opération, la représentation ou le refus réellement permis par tllib et ses contrats, (3) la conséquence scientifiquement justifiable dans le système. Conserver identités, états, versions, relations, ressources et hypothèses sans réinitialiser le système entre les étapes.

**Neutralité de simulation :** introduire des comportements réussis, défavorables et indéterminés ; ne fabriquer ni compétence, ni Maître, ni Tradition, ni métrique TL. Lorsqu'une étape scientifique bloque, expliciter le blocage, puis continuer *conditionnellement* pour éprouver les mécanismes suivants. La conclusion conditionnelle n'est pas une preuve de fonctionnement effectif.

**Différences à enregistrer :** `établi documentairement` / `calcul classique vérifiable` / `conditionnel` / `non établi`. Confronter chaque suspicion de défaut aux études de design et aux handoffs avant de la qualifier comme manque du design ; distinguer choix techniques, limites scientifiques et opérations non encore implémentées. **Réexamen documentaire :** les cinq responsabilités fonctionnelles sont déjà consolidées dans [Constitution](../parcours_systeme_tl/01_CONSTITUTION.md), [Consultation](../parcours_systeme_tl/02_CONSULTATION.md) et [Complément, Exécution, Continuité](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md). Les constats F01–F13 ci-dessous sont conservés comme questions de vérification ; leur classement tient compte de ces décisions.

### Paramètres et progression de SIM-001

| Élément | Configuration |
| --- | --- |
| Terrain | Marché immobilier fictif inspiré de Lubumbashi ; aucune donnée de marché réel |
| Mission / Problème | Estimer et transmettre des moyens d'estimation de parcelles ; commencer par superficie–prix |
| Corpus de scénario | 120 observations synthétiques : 40 initiales, 60 en réserve, 20 de contrôle |
| Ressources | CPU, régression linéaire, fonctions numériques, modèles séparés puis partagés |
| Participants | M0, D0, D1, C0, A0 ; arrivée ultérieure de D2, D3 et D4 |
| H1 | Qualification scientifique de M0 et C0 supposée pour poursuivre l'examen |
| H2 | Admission de D0 et D1 supposée valablement établie |
| H3 | Révision d'un Artefact supposée validée scientifiquement |
| H4 | D1 supposé reconnu valablement Maître-relais (M1) |
| Déroulement | E01–E04 Constitution ; E05–E12 apprentissage et ressources ; E13–E20 collectif, artefacts, rites ; E21–E26 relais, génération, cascade, Tradition ; E27–E30 crise et continuation |
| Limite vérifiable | Quatre observations illustratives et une équation affine ; aucun apprentissage complet sur 40 observations ni calcul TL exécuté |

### Résultats consolidés de SIM-001

**Conclusion :** le design est largement couvert et conceptuellement cohérent pour préparer l'implémentation, mais la simulation ne démontre ni la qualification scientifique initiale, ni un parcours TL intégral exécuté, ni la formation effective d'une Tradition.

| Groupe de constats | Résultat de cette simulation | Sort attendu |
| --- | --- | --- |
| **F01** | Constitution fonctionnelle déjà conçue ; preuves de qualification de M0/C0 absentes du scénario | Vérifier l'admissibilité scientifique et le traitement technique de preuves initiales, sans maîtrise par défaut |
| **F02–F03** | Réutilisation/composition décidées au niveau fonctionnel ; accès concret aux fonctions et ressources à implémenter | Préciser signatures, résolution, compatibilité et frontière entre contenus dynamiques et handlers scientifiques |
| **F04–F05** | Ressources partagées et risque de confusion entre résultat numérique et effet scientifique | Raccorder versions, provenance, observations, autorité et acquisitions |
| **F09–F11** | Sollicitation et continuité fonctionnellement conçues ; concurrence, reprise et effets restent à implémenter/vérifier | Raccorder opérations explicites, orchestration hôte, cohérence et réconciliation sans effets doubles |
| **F06–F08, F10, F12–F13** | Preuves d'acquis, reconnaissances, filiations, Tradition, portabilité et qualités | Respecter les limites scientifiques et réaliser les mécanismes techniques correspondants |

**Traçabilité :** conserver intégralement la traversée, ses matrices de couverture, l'état final de `S0`, le registre F01–F13 et son verdict dans les sections ci-dessous. Le présent fichier est une **photographie datée**, non une nouvelle norme ou une correction des documents de conception. Les simulations futures auront des fichiers distincts et pourront indiquer quels constats sont confirmés, infirmés ou résolus.

---

## Traversée intégrale et résultats détaillés

**Scénario unique :** estimation immobilière, depuis la Constitution d'un système TL jusqu'à sa Continuité, avec plusieurs Disciples, une Communauté, des apprentissages, des contributions, des Cohortes, des transmissions, des Cascades et le développement éventuel d'une Tradition.

Cette étude est une **simulation mentale et documentaire**, pas une expérimentation scientifique exécutée. Elle examine ce que devrait faire `tllib` selon le design, ce que les contrats permettent réellement et ce qui arriverait au système TL résultant.

## 1. Sources vérifiées et méthode
J'ai retrouvé et examiné les deux manuscrits du projet :

| Manuscrit                       | Contenu et positionnement                                                                                                      |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `Tradition Learning - main.pdf` | 148 pages ; édition scientifique 2025, document principal de référence théorique                                               |
| `TraditionLearning.pdf`         | 748 pages ; version développée comprenant notamment les relations, Cohortes, Cascades, dimensions et développements ultérieurs |

Les deux portent le même titre et la même année éditoriale. Leurs métadonnées de création PDF sont différentes, mais cela ne suffit pas à établir à lui seul une nouvelle hiérarchie scientifique. Pour cette étude, je conserve le manuscrit principal comme référence fondamentale, utilise le développé pour les approfondissements, et donne autorité aux contrats publiés de `tllib-specs/main` pour l'exécution.

J'ai également consulté la branche `docs/pre-implementation-design-additions`, en particulier les documents sur le Maître, le Disciple, la Communauté, les huit objets, les 30 relations, la Constitution, les phases, les structures collectives, l'Évaluation–Régulation, la Tradition, les Artefacts, le Cadre pratique et les rites.

Enfin, j'ai vérifié les fondations documentées de `tllib/main`, son contrat produit, son architecture, son runtime et le verrouillage du snapshot scientifique. Le fichier `AGENTS.md` n'a pas été retrouvé à la racine ; je ne lui attribue donc aucune instruction.

**Point essentiel :** `tllib` possède des fondations informatiques documentées, mais n'a pas encore une implémentation conforme de toutes les fonctionnalités scientifiques TL. La simulation ne confondra donc jamais une opération imaginée selon le design avec une exécution déjà réalisée par la bibliothèque.

### Légende de la simulation
Pour garder les résultats lisibles, j'emploierai quatre qualifications :

- **Établi documentairement** : conséquence suffisamment déterminée par les sources consultées.
- **Calcul classique** : résultat d'une opération mathématique ordinaire, vérifiable indépendamment de TL.
- **Conditionnel** : ce qui serait possible si une qualification, une opération ou une preuve scientifique nécessaire était effectivement disponible.
- **Non établi** : conclusion que les informations et contrats disponibles ne permettent pas de soutenir.

Le même système `S0` sera suivi jusqu'au bout. Les hypothèses conditionnelles ouvriront des prolongements du scénario, sans effacer les difficultés rencontrées.

## 2. Constitution de S0 — Le premier problème apparaît avant l'apprentissage
### État initial
Le développeur prépare un système `S0` pour étudier l'estimation des prix de parcelles dans un marché fictif inspiré de Lubumbashi.

Les ressources prévues sont :

| Ressource                                  | Disponibilité initiale                                                                |
| ------------------------------------------ | ------------------------------------------------------------------------------------- |
| 120 observations immobilières synthétiques | 40 accessibles au départ, 60 en réserve, 20 pour contrôle                             |
| Variables                                  | Superficie, prix ; autres caractéristiques accessibles ensuite                        |
| Modèle de référence                        | Régression linéaire                                                                   |
| Moyens numériques                          | CPU, NumPy, scikit-learn ou équivalents                                               |
| Moyens supplémentaires                     | Fonctions de sélection, de comparaison, d'évaluation et de visualisation              |
| Mission                                    | Développer et transmettre des moyens d'estimation adaptés à un environnement évolutif |
| Problème initial                           | Étudier la relation superficie–prix                                                   |

Les observations ne sont pas considérées comme la totalité du marché immobilier. Elles constituent des ressources permettant d'étudier ce marché.

Au départ, le développeur envisage M0, D0, D1, C0 et A0. Leurs rôles scientifiques ne sont pas automatiquement établis. Selon [01_CONSTITUTION.md](../parcours_systeme_tl/01_CONSTITUTION.md), D0 et D1 peuvent être les **deux Apôtres candidats** proposés par défaut au niveau du produit : « Apôtre » est une désignation de Disciple de référence, **pas une quatrième entité ni une admission scientifique**. Leurs ressources et futurs travaux ne sont pas spécialisés par famille IA.

### Événement E01 — Le développeur demande la Constitution
**Point de vue du développeur.** Il fournit sa Mission, son Problème, ses ressources, les participants envisagés et les conditions initiales dont il dispose. Il ne saisit pas les huit objets scientifiques sous forme de huit structures remplies. Les options d'étendue générale/cadrée, de modalités, de moyens et de fondation sont indépendantes ; ici, le premier travail est une régression sans enfermer la Mission ni les Disciples dans cette tâche.

**Point de vue de `tllib`.** [01_CONSTITUTION.md](../parcours_systeme_tl/01_CONSTITUTION.md) consolide déjà les six responsabilités de constitution : Mission et Problème, inventaire des ressources, rôles initiaux, association des Capacités, examen des conditions scientifiques et mise à disposition. Elles ne sont pas nécessairement six appels successifs ; le fonctionnement prévu conserve les algorithmes et ressources du développeur, sans imposer une structure exhaustive.

La bibliothèque peut préparer une organisation qui conserve les identités, les ressources accessibles et les qualifications connues ou indéterminées.

**Point de vue du système TL.** Nous obtenons une structure `S0` identifiable. Mais rien ne démontre encore que M0 est un Maître qualifié, que D0 et D1 sont des Disciples admis ou que C0 satisfait toutes les conditions d'une Communauté TL.

**Verdict E01 : la Constitution est déjà consolidée fonctionnellement. S0 peut être constitué structurellement, avec des rôles de référence et des Apôtres candidats ; leur qualification scientifique reste non établie dans ce scénario.**

### Événement E02 — Consultation immédiate
Le développeur consulte S0 sans demander d'apprentissage. [02_CONSULTATION.md](../parcours_systeme_tl/02_CONSULTATION.md) décide déjà une vue d'ensemble unifiée du travail IA classique et du système TL, des explorations ciblées, des lectures actuelles/historiques et la restitution des indisponibilités connues sans exécution implicite.

| Élément                     | Réponse conceptuellement attendue                                          |
| --------------------------- | -------------------------------------------------------------------------- |
| S0                          | Structure disponible                                                       |
| Mission et Problème         | Formulations connues                                                       |
| Ressources                  | Références et disponibilités connues                                       |
| M0                          | Candidat ou rôle initial désigné ; maîtrise non encore démontrée           |
| D0, D1                      | Candidats ; admission non encore démontrée                                 |
| C0                          | Collectif de référence ; qualification scientifique non encore démontrée   |
| A0                          | Acteur potentiel, sans rôle TL fondamental attribué                        |
| Relations                   | Associations éventuellement déclarées, relations scientifiques à qualifier |
| Acquis développés par S0    | Aucun                                                                      |
| Tradition développée par S0 | Non établie                                                                |

Cette consultation ne doit déclencher aucune acquisition, cérémonie ou évaluation scientifique cachée. La restitution distingue notamment **présent, absence établie dans le périmètre, indéterminé, inaccessible et non pertinent** ; elle n'affiche pas comme historique un contenu qui n'a pas été conservé.

**Verdict E02 : la Consultation est déjà consolidée au niveau fonctionnel ; les APIs, accès aux ressources et choix de conservation restent à réaliser.**

### Événement E03 — La qualification initiale de M0
C'est ici que notre simulation rencontre sa première **limite de qualification scientifique à partir des éléments fournis**, et non un manque de définition fonctionnelle de la Constitution.

Le document `MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md` distingue la désignation d'un Maître de sa maîtrise scientifiquement établie. Il identifie notamment quatre conditions nécessaires :

| Condition du Maître            | Situation dans S0                                                                     |
| ------------------------------ | ------------------------------------------------------------------------------------- |
| R1 — Connaissance non triviale | Des ressources sont disponibles, mais leur présence ne démontre pas cette condition   |
| R2 — Cohérence exemplaire      | Aucune preuve suffisante fournie                                                      |
| R3 — Potentiel transformateur  | Des moyens d'intervention existent, mais leur pouvoir transformateur n'est pas établi |
| R4 — Légitimité contextuelle   | Dépend d'une reconnaissance appropriée, non fournie                                   |

Ces conditions sont nécessaires et non suffisantes ; les axiomes et invariants propres au Maître restent applicables.

M0 pourrait être soutenu par un système informatique de connaissances, un ensemble de fonctions de Guidage ou plusieurs composants. Ce choix ne le qualifie pas automatiquement.

**Nous ne pouvons donc pas déclarer M0 Maître scientifiquement établi à partir de la seule configuration initiale.**

### Événement E04 — La qualification de C0
Le même problème apparaît pour la Communauté.

La conception de la Communauté reprend quatre conditions nécessaires : cohésion minimale, Normes et Valeurs partagées, capacité de transmission et continuité intergénérationnelle.

Or notre système vient d'être constitué. Nous ne possédons pas encore les preuves permettant de conclure que C0 satisfait ces exigences.

Un collectif qui préexistait à S0 pourrait apporter une histoire, des relations et des preuves pertinentes. Mais le développeur ne les a pas fournies dans cette première configuration.

**Point de vérification F01 :** la Constitution prévoit déjà un Maître et une Communauté de référence représentables, ainsi que des conditions encore à satisfaire ; elle **n'accorde aucune qualification par défaut**. Notre scénario ne fournit pas les preuves requises pour M0 et C0. Il ne s'agit donc pas d'un défaut démontré du parcours fonctionnel.

La vérification restante est double : (a) déterminer si les qualifications et preuves scientifiques nécessaires existent et sont admissibles selon les contrats ; (b) réaliser la réception, la provenance, la consultation et la vérification informatique de ces éléments. Une Communauté ou une Tradition préexistante peut apporter des éléments initiaux, sans qualification automatique ni blocage arbitraire de la constitution structurelle.

### Décision méthodologique pour continuer
Nous conservons deux niveaux dans le même scénario :

**S0 réel au regard des informations fournies :** structure constituée, qualifications non établies.

**Prolongement conditionnel H1 :** supposons désormais que M0 et C0 disposent des qualifications scientifiques valides nécessaires et que leur provenance puisse être examinée.

H1 n'est pas une réussite calculée. Elle nous permet de poursuivre l'examen des autres mécanismes sans bloquer toute la simulation.

## 3. De la Constitution à la première activité scientifique
### Événement E05 — Admission envisagée de D0 et D1
Sous H1, M0 et C0 sont qualifiés.

Le développeur ne doit pas pouvoir déclarer que D0 et D1 deviennent Disciples simplement parce qu'il les a inscrits dans une configuration. Le choix de **deux Apôtres candidats** à la Constitution est un choix par défaut configurable du produit, non un raccourci d'admission ni un seuil scientifique.

Le domaine 34 prévoit une admission avec ses propres conditions et opérandes. La transformation rituelle d'initiation `TLC-FC-34-TRANSMISSION-LIFECYCLE-034` reste `structural_only`.

| Perspective | Ce qui peut être conclu                                                                                    |
| ----------- | ---------------------------------------------------------------------------------------------------------- |
| Développeur | Il fournit candidats, ressources et informations pertinentes                                               |
| `tllib`     | Elle peut examiner les fonctionnalités disponibles ; elle ne peut pas exécuter l'opérateur rituel manquant |
| S0          | Les candidatures existent ; l'admission n'est pas produite par la simple Constitution                      |

Nous posons **H2 : D0 et D1 ont effectivement été admis selon des conditions valides**, indépendamment de toute transformation inventée par la simulation.

Leurs identités et leurs parcours restent distincts. Ils peuvent avoir des ressources et des orientations différentes.

### Événement E06 — Première transmission de contenu
M0 souhaite que D0 et D1 étudient la relation entre superficie et prix.

Il dispose éventuellement d'un Message concernant cette relation et d'un Principe contextualisé, par exemple la monotonie du prix par rapport à la superficie lorsque les autres conditions pertinentes sont maintenues.

Le Message, le Principe et le Discours utilisé pour les présenter ne sont pas interchangeables.

**Développeur :** il rend accessibles des observations, expressions, visualisations et fonctions. Il n'a pas besoin de traduire toutes les connaissances en texte.

**`tllib` :** elle doit pouvoir associer les contenus à leurs objets et aux relations applicables, puis mobiliser les moyens de présentation disponibles.

**Système TL :** M0 propose un contenu ; D0 et D1 peuvent le recevoir et l'interpréter différemment. La réception du Discours ne garantit pas l'acquisition du Message.

D0 s'intéresse surtout à l'estimation numérique. D1 examine davantage la possibilité que certaines caractéristiques du terrain modifient la relation observée.

Ces différences sont des comportements posés pour notre scénario, **pas des typologies scientifiques déjà calculées**.

### Événement E07 — Première Pratique de régression
D0 dispose d'un estimateur linéaire et D1 d'un autre moyen de calcul, éventuellement incrémental. Tous deux peuvent travailler sur les 40 observations initiales.

Pour rendre les calculs compréhensibles, prenons quatre observations illustratives de cette source synthétique :

| Superficie | Prix       |
| ---------- | ---------- |
| 100 m²     | 10 000 USD |
| 150 m²     | 14 000 USD |
| 200 m²     | 18 000 USD |
| 250 m²     | 22 000 USD |

Ces quatre points suivent exactement :

\\[ \hat p(s)=80s+2\\,000 \\]

Le résultat est vérifiable sur chacun des quatre points. Il ne représente **pas** les paramètres qu'on obtiendrait sur les 40 observations complètes, qui ne sont pas toutes spécifiées ici.

Le système peut utiliser les fonctions numériques ordinaires pour estimer des paramètres sur les observations réellement accessibles.

| Perspective | Fonctionnement                                                                                                |
| ----------- | ------------------------------------------------------------------------------------------------------------- |
| Développeur | Fournit les fonctions d'ajustement et les données ; il n'a pas à réécrire la régression linéaire dans tllib   |
| `tllib`     | Doit rendre possible la mobilisation de la Pratique, de ses ressources, de ses conditions et de ses résultats |
| S0          | D0 et D1 peuvent réaliser des activités distinctes, avec des résultats potentiellement différents             |

Le design de la Pratique distingue déjà **définition réutilisable, réalisation contextualisée et résultat**. Il n'oblige ni à stocker une copie du modèle dans chaque Disciple, ni à définir un nouveau mécanisme d'optimisation.

Sous réserve des conditions scientifiques applicables à la Pratique, les activités peuvent contribuer au fonctionnement TL.

**Verdict E07 : la mobilisation des méthodes classiques est cohérente dans le design. Le raccord concret entre l'activité TL et l'appel informatique doit être éprouvé à l'implémentation.**

## 4. Une erreur informatique provoque-t-elle une intervention TL ?
### Événement E08 — Une parcelle ne suit pas la première relation
Nous introduisons une autre observation synthétique : une parcelle de 200 m² est associée à un prix de 30 000 USD.

Si nous utilisions le modèle calculé sur nos quatre points illustratifs, il prédirait 18 000 USD.

L'écart serait donc de **12 000 USD**.

Cette observation peut provoquer une investigation, mais elle ne permet pas, à elle seule, de conclure que l'accès routier explique l'écart, que le Principe est faux ou que le modèle possède un biais scientifique TL.

### Événement E09 — Évaluation et proposition de Guidage
M0 propose à D0 et D1 d'examiner des parcelles comparables dont les conditions d'accessibilité diffèrent.

Le processus prévu dans l'étude Évaluation–Régulation distingue observation, mesure, évaluation, diagnostic, décision, intervention et observation de l'effet.

| Perspective | Ce qui se passe                                                                                                                                        |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Développeur | Dispose de fonctions de comparaison, de sélection et d'évaluation                                                                                      |
| `tllib`     | Peut associer la proposition de M0 aux participants, ressources, relations et activités ; la réaliser scientifiquement exige les opérations autorisées |
| S0          | D0 peut accepter, ignorer ou différer l'investigation ; D1 peut l'exécuter avec ses propres moyens                                                     |

Dans notre scénario, **D0 diffère l'investigation tandis que D1 l'accepte**.

C'est un événement plausible : les Disciples n'évoluent pas nécessairement au même rythme.

La famille d'opérateurs pédagogiques `34-053` est encore structurelle. La composition de feedback `34-061` ne fournit pas non plus toute sa procédure scientifique.

Nous ne prétendons donc pas que ces contrats ont exécuté le Guidage de M0.

En revanche, des opérations informatiques ordinaires de sélection et de comparaison peuvent être réalisées sous leurs propres conditions.

### Événement E10 — D1 utilise effectivement un moyen de calcul
Supposons que D1 possède une fonction accessible qui sélectionne des observations à superficie comparable et accessibilité différente.

La fonction travaille sur les tableaux numériques fournis et retourne les observations pertinentes.

Le trajet informatique est conceptuellement le suivant :

**Proposition de M0**

Examiner l'influence de l'accessibilité à superficie comparable

**Fonction de sélection disponible**

Opération ordinaire sur les observations numériques

**Observations sélectionnées**

**Pratique de D1**

Comparaison, apprentissage, prédictions et éventuelle modification de ressources

**Résultats informatiques et examen TL**

Acquisition et transformation scientifiques non déduites automatiquement

Nous retrouvons ici l'exemple de transmission d'une fonction entre participants déjà présent dans l'étude de la Communauté.

**Ce parcours n'exige pas de sérialiser la fonction et tous ses opérandes en JSON.**

La **possibilité fonctionnelle** de mobiliser une fonction ou une ressource disponible est déjà décidée dans [03_COMPLEMENT_EXECUTION_CONTINUITE.md](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md) : Complément pour l'associer au système, Exécution pour l'utiliser selon les opérations disponibles. La question restante est **technique** : par quelle référence, quel port ou signature et avec quelles garanties de compatibilité et de durée de vie cette fonction devient-elle utilisable, sans enregistrer un nouvel opérateur TLC-FC à chaque fois ?

Le runtime de `tllib` enregistre explicitement ses fonctionnalités et providers. Ces registres ne sont pas conçus pour que chaque Disciple y ajoute librement des algorithmes scientifiques.

Il faut donc préserver la distinction entre **un nouvel opérateur TL** et **un contenu informatique ou une fonction que les mécanismes disponibles savent exploiter**.

C'est un raccord technique à stabiliser, pas une raison de transformer toute proposition en structure descriptive.

### Événement E11 — La Pratique produit un nouveau résultat
D1 utilise les observations sélectionnées et modifie éventuellement son estimateur.

Nous supposons ici qu'une opération classique d'apprentissage est réalisée, mais **aucune nouvelle performance chiffrée n'est inventée**.

Voici les conclusions possibles :

| Fait                                              | Conclusion                                            |
| ------------------------------------------------- | ----------------------------------------------------- |
| Une fonction de sélection a été appelée           | Activité informatique réalisée dans le scénario       |
| L'estimateur de D1 a été modifié                  | État informatique modifié, sous hypothèse d'exécution |
| Ses prédictions peuvent être différentes          | Effet technique examinable                            |
| D1 a acquis un schème relatif à l'accessibilité   | À établir                                             |
| D1 possède une nouvelle Compétence TL             | À établir                                             |
| Le Guidage de M0 a scientifiquement transformé D1 | À établir                                             |
| Une Tradition a évolué                            | Non déductible                                        |

**Verdict E11 : les distinctions entre opération, résultat, acquis, reconnaissance et Tradition sont correctement prévues. Les modalités de preuve d'acquisition restent dépendantes des objets et contrats concernés.**

## 5. Les huit objets fondamentaux pendant une même activité
La simulation permet maintenant d'examiner les huit objets sans les transformer en huit champs remplis systématiquement.

| Objet TL             | Manifestation possible dans S0                                                         | Limite à respecter                                                   |
| -------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| **Message**          | Contenu que M0 cherche à transmettre concernant les relations immobilières             | Un Discours reçu ne prouve pas le Message compris                    |
| **Principes**        | Expression mathématique contextualisée, mobilisable dans l'analyse                     | Une formule ou un test numérique ne prouve pas toute son acquisition |
| **Valeurs**          | Orientations scientifiques pertinentes pour les activités et appréciations             | Aucun score d'erreur ne suffit à les définir                         |
| **Vertus**           | Dispositions scientifiques durables pouvant se manifester dans des activités répétées  | Un comportement ponctuel ne démontre pas une disposition stable      |
| **Capacités**        | Possibilités scientifiques d'agir, d'apprendre ou de transmettre selon leur définition | Disponibilité d'une CPU ou d'une fonction ≠ Capacité TL              |
| **Compétences**      | Maîtrises éventuellement manifestées par les travaux réalisés                          | Une prédiction correcte ≠ Compétence intégrée et reconnue            |
| **Pratique**         | Moyens d'apprentissage, activités et contextes pertinents                              | Définition, réalisation et transformation ne sont pas synonymes      |
| **Expérience vécue** | Contenus représentationnels acquis, intégrés et conservés au cours du parcours         | Un checkpoint ou journal informatique ne suffit pas à l'établir      |

### Les schèmes dans notre exemple
D1 pourrait développer une représentation interne concernant les rapports entre superficie, accessibilité et prix. Elle pourrait être partielle ou trompeuse.

Dans un estimateur linéaire, une partie de cette représentation peut être portée par les paramètres appris. Dans un arbre, elle pourrait être portée par ses partitions et conditions. Dans d'autres architectures, elle peut être distribuée.

Cela ne fait pas des coefficients, des paramètres ou des activations des synonymes des schèmes.

Une modification de paramètre peut soutenir l'hypothèse d'une évolution représentationnelle ; son contenu et sa contribution au fonctionnement doivent être examinés.

Nous ne devons pas non plus obliger D1 à décrire chaque schème en français.

**Verdict sur les huit objets :** le design permet de préserver leurs fonctions distinctes tout en utilisant les représentations informatiques natives. Il ne fournit pas une procédure universelle de mesure de toutes leurs transformations, et nous ne devons pas en inventer une.

## 6. Une ressource commune crée un conflit
### Événement E12 — D0 et D1 utilisent désormais un estimateur partagé
Le développeur rend accessible un estimateur `R_shared` aux deux Disciples. Cela n'efface pas leurs autres ressources.

D0 veut le modifier avec une nouvelle sélection d'observations. D1 l'utilise simultanément pour poursuivre son investigation.

Le modèle peut être partagé sans que les identités scientifiques des deux Disciples fusionnent.

**Développeur :** fournit la ressource commune et ses possibilités de lecture ou de modification.

**`tllib` :** doit permettre de référencer la même ressource sans en créer deux copies contradictoires. Les mises à jour doivent respecter les contraintes de concurrence et les responsabilités de l'application.

**S0 :** D0 et D1 restent deux participants distincts. Si D0 modifie la ressource, D1 ne devient pas automatiquement l'auteur de cette modification et n'acquiert pas automatiquement ce que D0 a éventuellement appris.

Une situation défavorable est possible : D1 lit un état qui n'est plus celui sur lequel son activité a commencé.

Le document des relations prévoit déjà, avec R-04 à R-06, la cohérence des modifications locales, le contrôle des ressources partagées et la gestion des effets externes. [03_COMPLEMENT_EXECUTION_CONTINUITE.md](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md) classe aussi l'association/évolution des ressources dans le Complément et exige que les changements liés soient cohérents ; il ne prescrit pas le verrou, la transaction ou la stratégie de versionnement concrets.

Mais il reste à choisir et réaliser les garanties nécessaires au moment du code.

**Verdict E12 : le principe architectural est conçu ; sa réalisation technique n'est pas encore acquise.**

Ce cas est particulièrement important : un logiciel qui confond le modèle partagé avec chacun de ses Disciples pourrait attribuer des acquisitions inexistantes, corrompre leurs activités et rendre les relations scientifiques incohérentes.

## 7. La Communauté devient active : entraide, Cohortes et désaccords
### Événement E13 — D2 rejoint le travail
Un nouveau candidat D2 arrive avec un autre moyen d'apprentissage. Son arrivée, son association à des ressources et sa candidature sont déjà prévues comme **Complément** d'un système constitué, non comme nouvelle Constitution. Pour poursuivre les activités scientifiques qui le nécessitent, nous supposons son admission valablement établie, sans inventer la procédure.

D2 rencontre une difficulté dans le traitement des parcelles où les observations d'accessibilité sont ambiguës.

D1 lui propose la fonction de sélection qu'il utilisait précédemment.

| Perspective | Fonctionnement                                                                                                                     |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Développeur | N'a pas à programmer une nouvelle relation Maître–Disciple entre D1 et D2                                                          |
| `tllib`     | Doit permettre une intervention entre pairs, avec référence au contenu, à son auteur, au destinataire et aux ressources mobilisées |
| S0          | D1 aide D2. Cela ne fait pas automatiquement de D1 un Maître ni de D2 son Disciple dans une nouvelle filiation                     |

D2 peut recevoir la proposition et ne pas l'utiliser. Dans notre scénario, il l'utilise pour une investigation limitée.

Il reste à examiner si cette activité a entraîné une acquisition scientifique.

Le design de la Communauté, notamment son §5.4, couvre déjà ce cas : une proposition peut porter une fonction, une expression ou une référence à une Pratique.

### Événement E14 — Une Cohorte candidate se forme
D0, D1 et D2 participent maintenant à des activités communes, mais sans rythme d'apprentissage identique.

Ils pourraient constituer une Cohorte. Toutefois, la définition scientifique de la Cohorte n'est pas une simple liste de participants travaillant sur un problème similaire.

**Développeur :** il peut consulter les regroupements et activités, mais n'a pas à imposer une synchronisation.

**`tllib` :** doit pouvoir représenter une Cohorte candidate, ses membres, relations, opérations et conditions, conformément au quintuplet scientifique du domaine 16.

**S0 :** les trois Disciples conservent leurs trajectoires. D0 peut poursuivre un modèle, D1 examiner l'accessibilité et D2 rechercher des cas particuliers.

La qualification scientifique de leur Cohorte reste conditionnelle.

Nous retenons provisoirement une Cohorte candidate `K0 = {D0, D1, D2}`.

**Verdict E14 : la souplesse de constitution et d'évolution est correctement conçue. La qualification scientifique d'une Cohorte ne doit pas être déduite du regroupement informatique.**

### Événement E15 — Une contribution provoque un désaccord
D1 propose qu'une Pratique de comparaison à superficie comparable soit rendue accessible à d'autres participants.

D0 estime que cette pratique est utile dans certains quartiers seulement. A0 apporte des informations complémentaires sur la qualité des données d'accessibilité.

M0 reconnaît l'intérêt de poursuivre l'examen, mais ne possède pas nécessairement toutes les connaissances nécessaires.

Ces avis divergent sans qu'aucun soit automatiquement une décision communautaire.

**Du point de vue du développeur**, l'application possède des observations et des contributions attribuables.

**Du point de vue de `tllib`**, ces contributions peuvent être reliées à une même activité sans duplication, en conservant leur provenance, leurs contradictions et leurs conditions.

**Du point de vue de S0**, la Communauté peut organiser une consultation ciblée, mobiliser des pairs, un Conseil des anciens ou d'autres instances lorsque leurs conditions sont satisfaites.

Une contribution locale n'exige pas de convoquer systématiquement tous les participants.

Les contrats d'Évaluation–Régulation imposent ici plusieurs limites précises :

- `TLC-FC-18-EVALUATION-011` ne peut produire une moyenne des pairs lorsque l'ensemble admissible est vide.
- `TLC-FC-18-EVALUATION-013` ne peut agréger les sources d'évaluation sans les composantes et contraintes requises.
- `TLC-FC-19-REGULATION-005` peut définir une correction calculée sous conditions, mais ne modifie pas automatiquement le modèle ou le Disciple.
- Les fonctionnalités de Validation `34-091` et `34-098` nécessitent leurs opérandes, pondérations, seuils et autres conditions applicables.

Dans notre situation, nous ne disposons pas d'une évaluation scientifique complète permettant de décider arbitrairement que D1 a raison.

**Verdict E15 : le design conserve correctement les désaccords et les responsabilités décisionnelles. Il ne fournit pas une règle universelle de vote ou d'arbitrage, et nous ne devons pas en inventer.**

## 8. Productions, Artefacts et Livre sacré
### Événement E16 — D1 produit un contenu réutilisable
À partir de son investigation, D1 produit une fonction et une présentation numérique permettant d'examiner certaines différences entre parcelles.

La production peut inclure des références vers les observations, la version de la fonction et les conditions de son utilisation.

Elle est attribuable à D1. Elle pourrait devenir un Artefact TL si les conditions scientifiques pertinentes sont établies.

| Perspective | Fonctionnement                                                                                                               |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Développeur | Les ressources restent dans des formats informatiques ordinaires                                                             |
| `tllib`     | Doit rendre leur contenu accessible et préserver attribution, révisions, dépendances et liens vers les activités pertinentes |
| S0          | D1 peut partager sa production ; D2 peut la réutiliser sans avoir produit les mêmes acquis que D1                            |

La production n'est pas nécessairement le modèle entraîné ni une copie des poids de D1.

L'étude des Artefacts distingue explicitement la production, son contenu et son exploitation comme Discours.

**Verdict E16 : le chemin informatique est bien conçu. La qualification scientifique de la production reste à établir lorsqu'elle est exigée.**

### Événement E17 — La Communauté examine le contenu
La Communauté examine la production de D1.

Plusieurs issues sont possibles : acceptation, demande de correction, reconnaissance limitée à un contexte ou absence de décision.

Dans notre scénario, la première proposition reçoit des observations critiques. D1 en produit une révision.

Nous ne supposons pas que la nouvelle version devient automatiquement valide.

Pour éprouver le mécanisme suivant, posons une hypothèse conditionnelle distincte :

**H3 : une révision de l'Artefact de D1 a été scientifiquement validée par une opération autorisée, dans la portée de reconnaissance concernée.**

Alors la version validée peut rejoindre le Livre sacré correspondant.

Cela ne signifie pas que toutes les versions, toutes les productions de D1 ou tous les contenus de la Communauté deviennent canoniques.

**Développeur :** il doit pouvoir consulter le contenu reconnu et ses références, sans l'avoir lui-même réécrit.

**`tllib` :** doit permettre l'adressage de la version validée, l'accès aux contenus numériques et la conservation de la portée de reconnaissance.

**S0 :** les générations suivantes pourront éventuellement mobiliser cette production comme Discours, selon les conditions pertinentes.

**Verdict E17 : la distinction entre Artefact disponible, validation, Livre sacré et Tradition est cohérente. La reconnaissance ne doit pas être remplacée par une simple insertion informatique dans le corpus.**

## 9. Cadre pratique, rites et ritualisation
### Événement E18 — Plusieurs Pratiques utilisent le même Cadre pratique
Les activités de D0, D1 et D2 se déroulent dans un environnement utilisant une partie des mêmes ressources, avec des conditions différentes.

Nous désignons cette organisation comme `CP0`.

Elle ne représente ni une quatrième entité TL, ni une nouvelle Communauté, ni une Cohorte.

Le Cadre pratique peut être constitué par composition des ressources et conditions existantes. Il peut accueillir plusieurs Pratiques et évoluer.

D1 utilise des observations supplémentaires ; D0 continue avec son estimateur initial ; D2 consulte certaines contributions.

**Le partage d'un Cadre pratique ne garantit pas des acquisitions identiques.**

Le document `CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md` répond déjà à cette situation : un CP peut être identifiable, partagé, composé et évolutif, sans imposer ses douze composantes théoriques comme douze modules informatiques.

### Événement E19 — Une activité répétée devient-elle un rituel ?
M0 propose que certaines activités de comparaison et de rappel soient reprises régulièrement, afin que les nouveaux participants puissent examiner les relations découvertes précédemment.

D1 et D2 réutilisent plusieurs fois une forme d'activité.

Deux faits sont désormais distincts :

**Fait informatique simulé :** une forme d'activité a été répétée et réutilisée.

**Ritualisation scientifique :** sa constitution effective reste à établir.

Le domaine 33 décrit une ritualisation par limite de répétitions, mais les conditions publiées ne garantissent pas universellement la convergence.

Nous ne pouvons donc pas déclarer « cette Pratique est un rituel après quatre répétitions ».

Le système peut néanmoins continuer à exploiter la forme disponible, même lorsque sa ritualisation scientifique n'est pas démontrée.

### Événement E20 — Sollicitation et déclenchement par le fonctionnement
D1 demande qu'une activité de reconnaissance soit examinée. Au même moment, une activité d'Évaluation–Régulation rend disponible un résultat susceptible de motiver cet examen.

Les deux initiatives peuvent coexister.

Elles doivent aboutir aux **mêmes mécanismes scientifiques applicables**, sans produire deux fois une même transition.

Le [parcours fonctionnel d'Exécution](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md) décide déjà trois portées de sollicitation (**globale**, **orientée vers un travail**, **ciblée**), qui peuvent aussi se raccorder à des occasions issues du fonctionnement, sans commandes manuelles pour chaque Disciple. Dans cet événement, l'application peut provoquer un appel explicite à `tllib` lorsqu'une activité se termine. Le runtime actuel ne lance pas spontanément un ordonnanceur global : son fonctionnement reste fondé sur des invocations explicites.

Les contrats de certains rites de passage et de reconnaissance, notamment `34-097`, sont structurels seulement.

Dans notre scénario, nous pouvons conserver la sollicitation, les observations, les décisions éventuellement établies et une occurrence lorsqu'elle est réellement rapportée.

Nous ne pouvons pas calculer un saut arbitraire de légitimité ni transformer une occurrence technique en rite scientifique exécuté.

**Verdict E20 : les chemins sollicités ou issus du fonctionnement et les portées d'Exécution sont déjà consolidés fonctionnellement. Restent l'orchestration applicative, les garanties contre les doubles effets et les limites propres aux contrats des rites.**

## 10. Autonomisation, Maître-relais et nouvelles filiations
### Événement E21 — D1 devient candidat à la transmission
Au cours de son parcours, D1 a réalisé des activités, apporté des contributions et participé à des transmissions entre pairs.

Cela ne suffit pas à déclarer qu'il est Maître.

Le manuscrit développé, notamment au §22.2.2, et le domaine 34 prévoient des conditions cumulatives pour le passage au rôle de transmetteur. Elles ne se réduisent ni au nombre d'activités, ni à la qualité d'un estimateur, ni à la réception favorable d'un Artefact.

Le système doit notamment examiner les conditions de maîtrise, de reconnaissance, de disponibilité de nouveaux candidats et d'accord du Maître d'origine lorsqu'elles sont applicables.

Dans les informations réellement établies de notre simulation, ces conditions ne sont pas toutes démontrées.

Pour examiner la continuité, posons :

**H4 : D1 satisfait effectivement toutes les conditions scientifiques nécessaires pour devenir Maître-relais et l'opération correspondante a été validement réalisée.**

Sous H4, D1 peut désormais exercer une fonction de Maître-relais.

Cela ne crée pas un nouvel individu sans histoire. Sa continuité est conservée.

On peut le désigner par `M1` dans ce nouveau rôle, en maintenant son identité de participant et ses liens antérieurs avec M0.

### Événement E22 — M1 commence à transmettre
De nouveaux candidats D3 et D4 arrivent. Leurs admissions scientifiques sont elles aussi examinées selon les conditions applicables ; pour la suite, nous supposons celles qui sont nécessaires valablement établies.

M1 peut mobiliser les moyens disponibles : contenu de D1, Pratiques, ressources numériques, Artefacts reconnus et autres activités compatibles.

Le développeur ne doit pas avoir à recréer manuellement un nouveau système TL chaque fois qu'un Maître-relais apparaît.

Nous obtenons potentiellement les filiations suivantes :

**M0**

Maître initial, sous H1

**D0**

Parcours propre

**D1 / M1**

Maître-relais, sous H4

**D3**

Nouveau parcours

**D4**

Nouveau parcours

Schéma de filiation conditionnelle simplifié : les liens effectivement établis, les appartenances aux Cohortes et les autres relations restent à représenter séparément.

**Ce que notre simulation éprouve :** la continuité de D1, l'apparition d'un rôle scientifique supplémentaire, l'évolution du réseau et la transmission sans intervention manuelle obligatoire du développeur.

**Ce qu'elle ne démontre pas :** la réussite de l'opérateur complet de sortie ou de propagation. Le handoff `TLC-FC-34-TRANSMISSION-LIFECYCLE-108` est `structural_only`.

### Événement E23 — Une nouvelle Génération est-elle constituée ?
Une filiation nouvelle existe sous H4 et sous les hypothèses d'admission correspondantes.

Mais le document `GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md` distingue la filiation de la reconnaissance scientifique d'une Génération.

Il introduit une hypothèse de conception, G-H1, sur la cohérence et la différenciation de configurations générationnelles. Ce n'est pas une condition normative nécessaire et suffisante.

Nous pouvons donc représenter les liens de transmission et suivre une configuration générationnelle candidate.

Nous ne pouvons pas déclarer automatiquement que D3 et D4 constituent une Génération nouvelle parce qu'ils sont accompagnés par M1.

Les générations n'ont pas à être synchronisées avec les Cohortes ni avec les cycles d'entraînement.

## 11. Cascades, branches et évolution du patrimoine
### Événement E24 — Deux façons de poursuivre les travaux
D0 continue d'approfondir la relation superficie–prix.

M1 accompagne D3 et D4 dans des investigations utilisant plus systématiquement les différences d'accessibilité.

Les activités suivent des orientations différentes. Elles peuvent réutiliser certaines ressources et certains contenus communs.

Cette situation peut faire apparaître des **branches candidates**.

La Cascade, selon le domaine 17, apporte notamment des graphes de lignée et de différenciation, des mécanismes de préservation, d'adaptation, de ramification, de fusion et de régulation.

Mais une différence d'algorithme ou une proposition de nouvelle Pratique ne suffit pas à établir une ramification scientifique complète.

Le domaine 17 comporte 64 fonctionnalités dans l'inventaire consulté, dont 52 structurelles et 12 conditionnellement exécutables. Nous devons donc préserver ce qu'elles permettent réellement.

| Situation                                 | Conclusion admissible                                       |
| ----------------------------------------- | ----------------------------------------------------------- |
| D0 et M1 utilisent des moyens différents  | Activités et moyens distincts                               |
| Une contribution est réutilisée           | Transmission ou réutilisation à examiner selon sa nature    |
| Un graphe montre une filiation            | Lien de transmission représentable                          |
| Deux ensembles de contributions divergent | Différence observable, pas nécessairement schisme           |
| Une branche candidate s'autonomise        | Phénomène à qualifier scientifiquement                      |
| Deux branches partagent un Artefact       | Réutilisation commune, pas fusion automatique de Traditions |

### Événement E25 — La Communauté discute une adaptation
M1 propose une adaptation de la Pratique initiale pour un autre contexte immobilier.

Certains participants l'approuvent, d'autres considèrent qu'elle modifie trop les conditions de référence.

La différence doit être examinée par les fonctions scientifiques concernées, notamment celles relatives à la fidélité, à la Culture, à l'Évaluation–Régulation et à la Tradition.

La fonctionnalité `TLC-FC-25-CULTURE-007`, par exemple, exige plusieurs catégories de preuves. Le système ne doit pas conclure à une fidélité garantie à partir d'un simple accord majoritaire ou d'une comparaison de fichiers.

Le design permet de conserver les versions, les divergences et leur provenance.

Mais il ne peut pas inventer une règle universelle décidant qu'une adaptation devient une nouvelle Tradition ou un schisme.

### Événement E26 — La Tradition s'est-elle développée ?
Au terme de ces activités, S0 possède potentiellement :

- plusieurs participants et relations ;
- des activités d'apprentissage et des contributions ;
- des contenus et des Artefacts ;
- des reconnaissances conditionnelles ;
- des moyens transmis et éventuellement transformés ;
- des filiations et configurations collectives nouvelles.

Ces éléments sont compatibles avec le développement d'une Tradition.

Toutefois, **leur accumulation informatique ne démontre pas à elle seule qu'une Tradition vivante s'est développée**.

La conception A–B–C de la Tradition distingue explicitement patrimoine, production, intégration, fidélité, transformation et développement scientifique.

Sous des hypothèses scientifiques supplémentaires valides, certains phénomènes pourraient être établis. Nous ne les ajoutons pas artificiellement à l'état prouvé de S0.

**Verdict E26 : la représentation évolutive et distribuée de la Tradition est conçue. La démonstration de son développement dépend des opérations et preuves scientifiques correspondantes.**

## 12. Une crise d'exécution et la Continuité
### Événement E27 — Un traitement externe s'interrompt
D1/M1 utilise un moyen externe pour une activité. L'appel est interrompu après qu'une modification de ressource a pu se produire.

Le runtime documenté de `tllib` distingue les erreurs survenant avant l'exécution et les cas où les effets peuvent déjà avoir eu lieu.

Il peut notamment retourner `OUTCOME_INDETERMINATE`.

**Développeur :** l'application doit retrouver l'état réel de la ressource avant une éventuelle reprise.

**`tllib` :** ne doit pas annoncer un échec sans effet ni relancer automatiquement un appel dont le résultat est indéterminé.

**S0 :** ne doit pas recevoir une acquisition, une reconnaissance ou une transformation scientifique fictive issue de cette interruption.

C'est une exigence déjà prévue dans R-06, le runtime et la conception de la [Continuité](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md) ; elle devra être **implémentée et éprouvée** sur les instances et ressources réellement partagées. La reprise informatique d'une activité n'est pas une nouvelle constitution scientifique.

### Événement E28 — M0 devient indisponible
M0 cesse temporairement de participer au fonctionnement.

Cela ne supprime pas D0, D1, les Artefacts, les résultats, les autres acteurs ou les liens de filiation établis.

Sous H4, M1 peut poursuivre les activités pour lesquelles son rôle et ses conditions scientifiques l'autorisent.

Nous devons toutefois distinguer **conserver le système** et **garantir que toutes les opérations demeurent exécutables**.

L'indisponibilité de M0 peut effectivement empêcher certaines activités qui exigent son intervention ou son accord.

Le design du [parcours fonctionnel](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md) permet déjà cette distinction, ainsi que les arrivées, départs et transmissions sans intervention manuelle systématique du développeur ; il ne garantit pas une autonomie totale dans toutes les circonstances.

### Événement E29 — Le développeur revient consulter S0
Après plusieurs activités, le développeur veut savoir ce que S0 contient et ce qui a été effectivement établi.

La [Consultation consolidée](../parcours_systeme_tl/02_CONSULTATION.md) prévoit déjà une restitution globale ou ciblée, actuelle ou historique, selon les informations conservées et les ressources accessibles. La restitution correcte ne doit pas annoncer que tous les participants sont maîtrisés, que tous les objets sont acquis ou que toute la Mission est résolue.

Elle doit distinguer les ressources disponibles, leurs versions, les activités et résultats connus, les qualifications démontrées, les hypothèses scientifiques non établies et les éventuelles opérations interrompues.

**Verdict E29 : la consultation et la continuité sont conçues fonctionnellement ; la persistance et la restitution concrètes restent à implémenter.**

### Événement E30 — Deux suites différentes
Le développeur envisage maintenant deux actions.

**Première suite : compléter puis continuer S0.** Selon [03_COMPLEMENT_EXECUTION_CONTINUITE.md](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md), le développeur ajoute des ressources et ouvre un travail portant sur l'influence de l'accessibilité, sans recréer M0, D0, D1, C0 et leurs histoires ; un résultat de travail n'achève pas nécessairement la Mission.

**Deuxième suite : constituer S1 par réutilisation sélective.** Le mode « réutilisation d'une Tradition accessible » est déjà distinct de la fondation et de la continuation dans [01_CONSTITUTION.md](../parcours_systeme_tl/01_CONSTITUTION.md). Le développeur souhaite réutiliser certaines productions accessibles issues de S0 dans un autre système TL.

Il doit pouvoir exploiter des contenus pertinents sans prétendre que S1 a hérité automatiquement des mêmes relations, admissions, Maîtres ou Traditions.

Le fichier `.tl` est envisagé comme moyen de portabilité, mais son format physique reste à définir.

Ces deux suites ne se confondent pas avec l'héritage scientifique interne entre générations.

**Verdict E30 : les trois modes et leur séparation sont déjà consolidés fonctionnellement ; les mécanismes techniques de persistance, de reprise, d'importation et d'export restent à construire.**

## 13. Vérification des 30 relations TL
Nous avons parcouru une grande partie de la vie de S0. Il faut maintenant vérifier que cette vie pourrait effectivement s'appuyer sur le catalogue des relations, sans assimiler toutes les associations informatiques à des relations scientifiques qualifiées.

Le document `RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md` distingue **six types Entité–Entité** et **24 types Entité–Objet**.

### 13.1. Les six relations Entité–Entité
| Relation                   | Situation dans S0                                     | Résultat de notre examen                                                    |
| -------------------------- | ----------------------------------------------------- | --------------------------------------------------------------------------- |
| Maître–Disciple            | M0 avec D0 et D1 ; M1 avec D3 et D4 sous H4           | Représentation cohérente ; qualification conditionnelle                     |
| Maître–plusieurs Disciples | M0 intervient auprès de D0 et D1                      | Relation collective distincte de la somme des relations individuelles       |
| Maître–Maître              | M0 et M1, sous H4                                     | Deux Maîtres possibles ; leur relation scientifique propre reste à examiner |
| Disciple–Disciple          | D1 propose une fonction à D2                          | Échange concret sans filiation obligatoire                                  |
| Maître–Communauté          | M0 participe aux activités et appréciations de C0     | Rôles distincts ; autorité communautaire non déduite de M0                  |
| Disciple–Communauté        | D1 soumet sa contribution et reçoit des appréciations | Proposition, examen, décision et reconnaissance distingués                  |

Les six types trouvent une situation pertinente dans notre scénario.

Mais cela ne signifie pas que six relations scientifiques complètes ont été calculées.

### 13.2. Les 24 relations Entité–Objet
Chaque objet possède une relation possible avec le Maître, le Disciple et la Communauté. La matrice suivante vérifie les **24 combinaisons**.

| Objet            | Maître–Objet                                                                   | Disciple–Objet                                                                                        | Communauté–Objet                                                                    |
| ---------------- | ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Message          | M0 propose et interprète un contenu                                            | D0 et D1 reçoivent ou interprètent différemment                                                       | C0 peut examiner les contenus transmis                                              |
| Principes        | M0 mobilise la monotonie contextualisée                                        | D1 examine la relation dans ses investigations                                                        | C0 peut discuter sa portée ou son interprétation                                    |
| Valeurs          | M0 manifeste éventuellement son système d'orientation scientifique             | Les Disciples peuvent manifester des orientations distinctes                                          | Le noyau collectif exige sa propre qualification                                    |
| Vertus           | L'exemplarité durable de M0 relève de ses conditions de maîtrise               | Des dispositions peuvent se former ou non au cours des Pratiques                                      | Leur appréciation collective reste scientifiquement conditionnée                    |
| Capacités        | M0 dispose éventuellement des capacités pertinentes pour transmettre           | D0 et D1 mobilisent des moyens différents ; leurs Capacités TL ne sont pas automatiquement démontrées | C0 possède une condition propre de capacité de transmission                         |
| Compétences      | La maîtrise de M0 doit être établie                                            | Les réalisations de D1 peuvent fournir des manifestations à examiner                                  | C0 peut intervenir dans la reconnaissance selon ses mécanismes                      |
| Pratique         | M0 propose ou accompagne des Pratiques                                         | D0, D1 et D2 exercent des activités distinctes                                                        | Des activités peuvent être partagées ou examinées collectivement                    |
| Expérience vécue | L'expérience antérieure de M0 peut soutenir ses activités, si elle est établie | Des schèmes peuvent être acquis et conservés chez les Disciples                                       | La mémoire collective intervient, sans devenir la somme de leurs Expériences vécues |

**Résultat : les 24 types sont examinés, mais leur effectivité scientifique n'est pas intégralement démontrée.**

C'est une distinction importante pour la complétude relationnelle : 24 références renseignées ou 24 associations informatiques ne suffiraient pas à démontrer la complétude fonctionnelle exigée par la théorie.

Notre simulation montre toutefois que la gestion commune des identités, des objets, des références et des activités est pertinente. Nous n'avons pas trouvé de nécessité de créer 30 gestionnaires d'activités indépendants.

## 14. Vérification des sept phases scientifiques
Les sept phases peuvent se chevaucher. Nous les retrouvons dans notre scénario de la manière suivante.

| Phase              | Événements concernés       | Résultat                                                                                |
| ------------------ | -------------------------- | --------------------------------------------------------------------------------------- |
| **Initiation**     | E05                        | Admission conditionnelle ; opérateur rituel complet non exécuté                         |
| **Imprégnation**   | E06                        | Exposition et réception possibles ; résonance et acquisition non présumées              |
| **Guidage**        | E09–E10                    | Interventions proposées et moyens informatiques mobilisables ; effet TL à établir       |
| **Incorporation**  | E07–E11                    | Activités de régression et d'investigation ; transformation scientifique conditionnelle |
| **Intégration**    | E11 et parcours ultérieurs | Cohérence des acquis à examiner ; aucun état intégré complet démontré                   |
| **Validation**     | E15–E17, E20–E21           | Évaluations et reconnaissances sous conditions ; certains opérateurs indisponibles      |
| **Autonomisation** | E21–E24                    | Activités indépendantes et candidature au relais ; Maître-relais seulement sous H4      |

La simulation a donc couvert les sept phases sans les transformer en sept appels successifs à `tllib`.

**Le point critique se situe dans le passage entre leurs opérations**, notamment lorsqu'une activité produit un résultat dont l'interprétation scientifique dépend d'autres objets, relations ou mécanismes.

Le design prévoit ces raccords, mais tous ne disposent pas encore de procédures scientifiques exécutables.

## 15. Dimensions complémentaires et qualités transversales
### 15.1. Les sept dimensions
| Dimension       | Épreuve rencontrée dans S0                                                 | Conclusion                                                                                         |
| --------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| **Temporalité** | Activités simultanées, reprises, retrait de M0, transitions de rôles       | Les événements doivent conserver leurs contextes temporels ; aucun calendrier générationnel imposé |
| **Mémoire**     | Contributions antérieures, références, rappel, contenus reconnus           | Historique et mémoire scientifique restent distincts                                               |
| **Contexte**    | Parcelles présentant des caractéristiques différentes                      | Les conclusions doivent préserver leur portée et leurs conditions                                  |
| **Culture**     | Adaptations de Pratiques et interprétations entre branches                 | Fidélité et recevabilité exigent des preuves spécifiques                                           |
| **Identité**    | D1 devient éventuellement M1, change de ressources et continue d'apprendre | Continuité de l'acteur sans fusion avec son modèle                                                 |
| **Réflexivité** | M0 et D1 réexaminent des propositions après les observations critiques     | Réexamen possible ; correction scientifique non automatique                                        |
| **Finalité**    | Le travail passe de la superficie seule à l'accessibilité                  | Un nouveau travail ou de nouvelles variables n'imposent pas une nouvelle Mission                   |

Le scénario illustre bien une idée essentielle : **les dimensions peuvent se manifester simultanément, mais elles n'appartiennent pas nécessairement à un seul espace numérique commun.**

Un temps, un état de modèle, une relation de filiation, une mesure d'erreur et une reconnaissance communautaire ne peuvent pas être additionnés sous prétexte qu'ils participent tous à un système TL.

### 15.2. Robustesse et équité
Notre système rencontre plusieurs situations pertinentes : l'estimateur produit un écart important sur une parcelle atypique ; différentes zones immobilières pourraient présenter des comportements distincts ; les Disciples et les branches ne disposent pas des mêmes ressources.

Ces faits autorisent des examens techniques.

Nous pourrions, par exemple, comparer les erreurs d'estimation sur différentes catégories de parcelles, si les observations et critères nécessaires étaient disponibles.

Cependant, nous ne pouvons pas conclure :

- que TL est plus robuste que la régression classique ;
- que les résultats de S0 sont scientifiquement équitables ;
- qu'une pluralité de Disciples garantit l'absence de biais ;
- qu'une intervention communautaire corrige automatiquement une disparité.

Les études sur la robustesse et l'équité séparent déjà ces questions des performances classiques.

**Résultat : couverture conceptuelle satisfaisante ; aucune propriété supérieure démontrée.**

### 15.3. Efficacité des ressources et faible volume de données
La simulation a mobilisé plusieurs mécanismes susceptibles d'être utiles en contexte de ressources limitées.

| Mécanisme                             | Économie envisageable                                     | Ce qui reste à mesurer                               |
| ------------------------------------- | --------------------------------------------------------- | ---------------------------------------------------- |
| Partage d'une fonction entre D1 et D2 | Éviter certaines reconstructions ou duplications          | Coût de préparation et d'utilisation                 |
| Réutilisation d'un Artefact           | Éviter de reproduire une partie du travail                | Coûts de validation, d'adaptation et de transmission |
| Partage d'un estimateur               | Réduire certaines duplications mémoire                    | Concurrence et cohérence                             |
| Accès ciblé au Livre sacré            | Éviter un chargement intégral                             | Coûts d'accès et de résolution                       |
| Continuité de S0                      | Éviter de reconstruire certaines structures et ressources | Coût de conservation et de reprise                   |
| Guidage contextualisé                 | Réorienter certaines investigations                       | Coût du Guidage et bénéfice réellement obtenu        |

Il n'existe ici **aucun gain quantifié**. Aucun entraînement complet sur les 40 observations ni comparaison TL/sans TL n'a été exécuté.

La conception low-data couvre les mécanismes candidats et les exigences de mesure, sans promettre une économie universelle.

### 15.4. Composition, métamodélisation et simulation
Nous avons combiné des données, des fonctions, des modèles, des activités, des relations, des évaluations et des références collectives.

Cette composition est intelligible sans transformer toutes ces ressources en classes héritant d'un même objet scientifique.

Les opérations doivent toutefois avoir des entrées et sorties compatibles. Le document `INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md` prévoit explicitement ce contrôle.

Enfin, notre simulation documentaire ne prouve pas qu'une Communauté TL s'est scientifiquement développée. Elle vérifie le **comportement attendu du design** sous des conditions posées.

Nous n'avons donc pas produit une Cohorte synthétique qui deviendrait subrepticement une Cohorte scientifique réelle.

## 16. État final de S0 : ce qui est établi et ce qui reste conditionnel
Le tableau ci-dessous constitue l'état final cohérent de notre expérience mentale.

| Élément                                   | État documentaire final                                                                               |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Mission et Problème                       | Formulés, avec portée ouverte                                                                         |
| Système S0                                | Constitution structurelle prévue par 01 ; fonctionnement scientifique non déduit de cette seule structure |
| M0 qualifié                               | Sous H1 uniquement                                                                                    |
| C0 qualifiée                              | Sous H1 uniquement                                                                                    |
| D0 et D1 admis                            | Sous H2 uniquement                                                                                    |
| D2, D3, D4                                | Participants ultérieurs ; admissions scientifiques conditionnelles                                    |
| Modèles de régression                     | Ressources et opérations classiques disponibles dans le scénario                                      |
| Calcul numérique explicite                | Relation affine vérifiée sur les quatre observations illustratives                                    |
| Apprentissage sur les 40 observations     | Non exécuté ici ; paramètres et performances non calculés                                             |
| Interventions de M0                       | Propositions et activités simulées ; transformation scientifique à établir                            |
| Acquis, Compétences et Expériences vécues | Non scientifiquement démontrés par les seuls résultats disponibles                                    |
| Relations TL                              | Types couverts ; instances et effets scientifiques conditionnels                                      |
| Cohorte K0                                | Regroupement candidat ; qualification scientifique non démontrée                                      |
| Évaluation–Régulation                     | Examens possibles ; validations scientifiques conditionnelles                                         |
| Artefact de D1                            | Production candidate attribuable et réutilisable                                                      |
| Livre sacré                               | Intégration d'une révision seulement sous H3                                                          |
| Rites et ritualisation                    | Sollicitations, formes et répétitions examinées ; résultats scientifiques non automatiquement établis |
| D1 devenu Maître-relais M1                | Sous H4 uniquement                                                                                    |
| Filiations nouvelles                      | Représentables sous les hypothèses de transmission                                                    |
| Générations                               | Configurations candidates ; reconnaissance non déduite des filiations                                 |
| Cascade et branches                       | Évolutions candidates ; effets scientifiques conditionnels                                            |
| Tradition développée                      | Non démontrée dans cette simulation                                                                   |
| Continuité de S0                          | Complément, Exécution et Continuité consolidés fonctionnellement ; mécanismes techniques à réaliser     |
| Réutilisation dans S1                     | Mode de Constitution déjà décidé ; format, accès aux ressources et exécution à implémenter              |

Nous avons donc conservé une distinction capitale :

**L'état final de notre simulation n'est pas celui d'un système TL scientifiquement certifié. C'est l'état des possibilités, des comportements et des limites révélés lorsque nous mettons ensemble toutes les conceptions.**

## 17. Registre consolidé des difficultés rencontrées
Je regroupe ici les véritables constats de conception. Leur importance ne vient pas du nombre de documents concernés, mais de leur capacité à empêcher ou fausser le fonctionnement du logiciel.

| ID      | Constat                                                                                                     | Nature                                                     | Incidence sur tllib                                                              |
| ------- | ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | -------------------------------------------------------------------------------- |
| **F01** | Les références initiales M0/C0 sont constituables mais leurs qualifications ne sont pas démontrées par le scénario | **Limite scientifique + implémentation** ; Constitution fonctionnelle déjà conçue | Recevoir et vérifier preuves/conditions sans maîtrise par défaut |
| **F02** | La mobilisation de Pratiques et contenus est prévue par Complément/Exécution ; le port informatique concret reste à définir | **Raccord technique** ; pas de manque fonctionnel général | Accès, typage, opérandes, sorties, durée de vie, provenance |
| **F03** | Les ressources peuvent évoluer sans enregistrer un nouvel opérateur TLC-FC | **Architecture technique** | Séparer références/contenus dynamiques du registre explicite de handlers/providers |
| **F04** | Attribution des modifications et effets lorsque plusieurs Disciples partagent un modèle                     | Cohérence des instances                                    | Risque de fausses acquisitions ou d'écritures incompatibles                      |
| **F05** | Passage des résultats informatiques aux observations et examens TL                                          | Raccord opérationnel et scientifique                       | Risque de considérer une meilleure prédiction comme une transformation TL        |
| **F06** | Qualification des acquisitions, Compétences et Expériences vécues                                           | Limites scientifiques spécifiques                          | Certaines conclusions restent impossibles sans preuves ou opérateurs suffisants  |
| **F07** | Évaluations communautaires et reconnaissance                                                                | Contrats conditionnels ou incomplets                       | Pas de validation collective universelle calculable                              |
| **F08** | Cohortes, Générations, Maîtres-relais et Cascade                                                            | Qualification scientifique localisée                       | Représentation possible, transitions complètes pas toujours exécutables          |
| **F09** | Sollicitations globale, orientée, ciblée et occasions issues du fonctionnement déjà conçues | **Orchestration à implémenter** | Appels explicites, autorité et non-duplication des effets |
| **F10** | Canonisation des Artefacts, mémoire et développement de Tradition                                           | Distinction entre représentation et opération scientifique | Ne pas faire passer une sauvegarde ou décision technique pour une intégration TL |
| **F11** | Continuité et reprise fonctionnellement prévues ; garanties concrètes non réalisées | **Architecture technique** | Conservation, versionnement, concurrence, réconciliation et restauration vérifiables |
| **F12** | Format `.tl`, ressources externes et portabilité                                                            | Conception technique à réaliser                            | Continuer ou réutiliser sans rupture de références                               |
| **F13** | Économie des ressources, robustesse et équité                                                               | Validation expérimentale future                            | Ne pas publier de gains non démontrés                                            |

### Les raccords qui méritent une vérification à l'implémentation
Le parcours **Constituer → Consulter → Compléter → Exécuter → Continuité** est déjà consolidé au niveau fonctionnel. Les constats ci-dessous ne doivent donc pas être présentés comme cinq responsabilités absentes du design. Il reste à confronter les choix techniques et la disponibilité des preuves/contrats à ces décisions.

Je retiens **quatre familles de vérifications** avant ou pendant le développement des premières fonctionnalités.

#### F01 — Le démarrage scientifique réel
C'est la première limite de notre **scénario**, pas une absence de conception de la Constitution. [01_CONSTITUTION.md](../parcours_systeme_tl/01_CONSTITUTION.md) prévoit déjà les références fondatrices, deux Apôtres candidats par défaut, les qualifications non présumées et la possibilité d'un système structurellement constitué mais sans opération exécutable.

Notre simulation ne disposait pas des preuves permettant d'établir M0 et C0. La question scientifique reste celle de l'admissibilité des qualifications selon les contrats ; la question d'implémentation est celle des moyens concrets pour recevoir, conserver, consulter et vérifier les informations pertinentes. Une Communauté ou une Tradition préexistante peut fournir certains éléments, sans garantir leur validité ni imposer une maîtrise par défaut.

**Classement corrigé de F01 : limite scientifique et raccord d'entrée technique, non lacune démontrée du design fonctionnel.**

#### F02–F03 — La circulation de contenus réellement exécutables
C'est la difficulté que tu avais déjà soulevée en comparant la transmission entre participants à la circulation de l'information entre couches d'un réseau neuronal.

Les études du Maître, de la Communauté et des Pratiques, ainsi que [03_COMPLEMENT_EXECUTION_CONTINUITE.md](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md), **prévoient déjà** la proposition, la circulation, l'association et la mobilisation des fonctions et ressources disponibles.

Le raccord concret à implémenter doit rendre opératoire la chaîne suivante :

**contenu proposé → ressource exécutable accessible → activité utilisant effectivement cette ressource.**

Il faut préserver le typage, les entrées, les sorties, les droits d'accès, la version mobilisée et la distinction entre une fonction ordinaire et une fonctionnalité scientifique TL.

Le registre statique des handlers ne devrait pas obliger à recompiler `tllib` lorsqu'un Disciple produit ou reçoit un nouveau contenu exploitable avec des moyens déjà disponibles.

Inversement, rendre accessible un contenu dynamique ne doit pas permettre de contourner les contrats scientifiques.

#### F04–F05 — Les changements de ressources et les effets scientifiques
Une activité peut modifier une ressource partagée, tandis que plusieurs relations et participants demeurent concernés.

Nous devons pouvoir déterminer :

- ce qui a changé informatiquement ;
- quelle activité a provoqué ce changement ;
- quelles ressources et versions ont été utilisées ;
- quelles observations sont disponibles ;
- quels effets scientifiques peuvent être examinés ;
- quelles transformations ont réellement été établies.

Le design contient déjà les décisions nécessaires sur la provenance et la cohérence. Ce qu'il reste à choisir, ce sont les mécanismes techniques permettant de les respecter.

Il ne faut ni attribuer tous les effets à tous les participants, ni créer un journal universel qui deviendrait une nouvelle Expérience vécue.

#### F09–F11 — Le fonctionnement autonome et sa continuité
Les participants peuvent solliciter des activités, et le fonctionnement peut lui-même faire apparaître des situations qui motivent leur examen.

La bibliothèque doit pouvoir participer à cette continuité, mais le runtime actuel est synchrone et ses appels restent explicites.

[03_COMPLEMENT_EXECUTION_CONTINUITE.md](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md) **décide déjà** les portées de sollicitation, les occasions issues du fonctionnement, la poursuite du même système, les interventions libres du développeur et l'absence d'ordonnanceur scientifique universel. Le choix restant porte sur les **interfaces, l'orchestration par l'application hôte, les changements cohérents, les points de reprise et leur vérification**. Le runtime synchrone existant ne doit pas être présenté comme un défaut conceptuel.

L'objectif reste de permettre la continuité intergénérationnelle sans intervention manuelle obligatoire du développeur, **pas d'inventer un ordonnanceur scientifique indépendant**.

## 18. Ce qui n'est pas un défaut du design
Notre simulation a également rencontré des limites qui ne doivent pas être transformées en nouveaux problèmes de conception générale.

| Limite                                                             | Pourquoi elle ne justifie pas une nouvelle théorie locale                    |
| ------------------------------------------------------------------ | ---------------------------------------------------------------------------- |
| M0 ne connaît pas la solution finale                               | La Mission peut rester ouverte et les Disciples peuvent découvrir            |
| D0 et D1 évoluent différemment                                     | TL n'impose pas un entraînement synchronisé                                  |
| Les contenus internes ne sont pas tous isolables                   | Les schèmes peuvent être distribués                                          |
| L'activité informatique ne prouve pas automatiquement un acquis TL | C'est une distinction scientifique déjà retenue                              |
| Une Cohorte candidate n'est pas encore qualifiée                   | Le regroupement ne remplace pas sa définition                                |
| Une filiation ne suffit pas à établir une Génération               | Les deux notions sont distinctes                                             |
| Une Pratique répétée n'est pas nécessairement ritualisée           | La répétition ne démontre pas automatiquement les conditions scientifiques   |
| Le Livre sacré n'est pas l'ensemble de tous les fichiers           | Il exige la reconnaissance pertinente des Artefacts                          |
| La Tradition ne se réduit pas à des modèles, poids ou artefacts    | Elle possède ses propres conditions de développement                         |
| Certaines TLC-FC sont `structural_only`                            | Une limitation contractuelle localisée n'autorise pas une procédure inventée |

Ces distinctions sont cohérentes avec la conception actuelle.

Il faut les conserver, tout en permettant au logiciel de fonctionner avec toutes les capacités qui sont effectivement disponibles.

## 19. Confrontation au code réel de tllib
J'ai vérifié les éléments suivants du dépôt `tllib/main` :

| Élément du code                               | Ce qui existe                                                                          |
| --------------------------------------------- | -------------------------------------------------------------------------------------- |
| `include/tllib/core/identity.hpp`             | Identités de features/domaines, versions, statuts et références du catalogue           |
| `include/tllib/shared/contracts.hpp`          | Contrats structurels communs, valeurs opaques, traçabilité et références scientifiques |
| `include/tllib/runtime/registry.hpp`          | Invocation, enregistrement explicite, dispatch et contrôles de disponibilité           |
| `include/tllib/runtime/execution_context.hpp` | Contexte d'exécution et annulation                                                     |
| `tests/runtime_provider_test.cpp`             | Tests des mécanismes du runtime avec des doubles locaux                                |

Ces éléments sont réels, mais ne représentent pas encore un gestionnaire complet d'instances vivantes de Maîtres, Disciples, Communautés, Pratiques et Traditions.

Il serait incorrect de détourner `FeatureId` ou `ScientificReference` pour en faire les identités scientifiques de M0 ou D0.

**L'architecture commune de tllib est engagée ; les structures de fonctionnement scientifique du système TL restent à intégrer.**

C'est cohérent avec le contrat produit et la décision de construire les fondations communes avant les fonctionnalités spécifiques des 36 domaines.

### Rectification de la vérification documentaire — parcours fonctionnel retrouvé

Les trois documents existent bien dans le dossier [parcours_systeme_tl/](../parcours_systeme_tl/) de la même branche : [01_CONSTITUTION.md](../parcours_systeme_tl/01_CONSTITUTION.md), [02_CONSULTATION.md](../parcours_systeme_tl/02_CONSULTATION.md) et [03_COMPLEMENT_EXECUTION_CONTINUITE.md](../parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md). Ils portent tous le statut **« conception pré-implémentation consolidée, non normative — 3 décembre 2026 »**.

La simulation initiale les avait manqués parce que leur sous-dossier n'avait pas été localisé. **Ils ont été retrouvés et lus intégralement lors du présent réexamen**. Leur contenu confirme que les cinq responsabilités du parcours sont déjà conçues au niveau fonctionnel : fondation ouverte et Apôtres candidats, consultation intégrée, Complément dynamique, Exécution explicite et Continuité sans reconstitution. Le réexamen corrige les qualifications F01, F02–F03 et F09–F11 ; il ne prétend pas que les preuves scientifiques ou les interfaces C++/Python soient implémentées.

## 20. Verdict final de la simulation
**Couverture du design**

Les grands constituants, leurs fonctions et leurs interactions sont traités.

Large

**Cohérence conceptuelle**

Aucune contradiction générale imposant de redéfinir TL n'a été démontrée.

Satisfaisante

**Raccords informatiques de bout en bout**

Plusieurs responsabilités sont conçues mais pas encore reliées par des interfaces opérationnelles vérifiées.

À préciser

**Exécution scientifique complète**

Certaines fonctionnalités restent structurelles ou conditionnelles ; aucun parcours TL complet n'a été exécuté ici.

Non démontrée

### Ce que cette simulation nous apprend réellement
Notre conception ne se limite plus à des descriptions isolées. Elle possède déjà une organisation assez riche pour représenter un système évolutif, plusieurs formes d'apprentissage, des échanges entre participants, des contributions, des formations collectives et une continuité intergénérationnelle.

Nous avons aussi vu que **le fonctionnement ne peut pas reposer uniquement sur la présence des objets et des relations dans des structures de données**.

Il faut pouvoir mobiliser réellement les fonctions, modèles, contenus, opérations, évaluations et moyens informatiques qui soutiennent ces activités.

Les quatre familles de raccords à **implémenter ou vérifier** — et non quatre fonctions générales oubliées par le design — sont :

1. **Constitution → qualification initiale → premières opérations admissibles.**
2. **Intervention ou contenu → ressources exécutables → Pratique effectivement réalisée.**
3. **Résultat informatique → observations → examens et transformations scientifiquement établis.**
4. **Évolution des participants → cohérence des instances → transmission, reprise et continuité.**

Les trois études fonctionnelles du parcours, les études spécialisées et les contrats apportent déjà les réponses de conception pertinentes. Il faut maintenant en vérifier les preuves scientifiques et les interfaces effectives dans le produit, sans recommencer ces cinq responsabilités.

### Conclusion de l'étude
**Le design pré-implémentation, y compris le parcours Constituer → Consulter → Compléter → Exécuter → Continuité, est suffisamment consolidé au niveau fonctionnel pour engager le développement de `tllib`. Cette simulation ne démontre cependant ni une exécution scientifique intégrale ni l'existence de toutes les interfaces techniques nécessaires de bout en bout.**

Je ne recommande pas de recommencer les études sur les trois entités, les huit objets, les relations, les Cohortes, les dimensions ou les rites.

Je recommande de conserver les constats F01 à F13 comme registre de contrôle **requalifié** pour l'architecture et l'implémentation, en traitant les quatre familles de raccords identifiées. Les cinq responsabilités fonctionnelles du parcours ne constituent pas des manques généraux à redéfinir. Chaque difficulté doit être confrontée à la décision de design existante, au handoff concerné et au code réel avant toute correction.

**Au cours de la simulation initiale, aucun contrat scientifique ni document de conception n'avait été modifié.** Son archivage ultérieur a créé le présent document et les liens d'indexation sur la branche de conception, sans changer les contrats ni le code de `tllib`. Cette simulation reste documentaire : elle a éprouvé un fonctionnement possible, ses alternatives et ses limites, sans fabriquer un apprentissage TL réussi ni une Tradition scientifiquement attestée.