# Cascade de transmission — formalisation mathématique et computationnelle pour `tllib`

**Projet :** Tradition Learning Community — étude de pré-implémentation.  
**Date :** 1 décembre 2026.  
**Statut :** conception non normative fondée sur les mathématiques existantes ; aucune réécriture du manuscrit, des contrats ou de `tllib`.  
**Périmètre :** système de transmission en cascade du chapitre 3.15 de *TraditionLearning.pdf*, pages imprimées 417–423, et du domaine scientifique 17. Ce chapitre constitue avec le chapitre 3.14 (Cohortes et typologies) la **partie III — Collective Dynamics**.  
**Exécution :** aucune opération scientifique ni test de conformité exécuté par ce document.

## 0. Références, limites et séparation des responsabilités

1. **Théorie :** *TraditionLearning.pdf*, §§3.15.1–3.15.10, et *Tradition Learning - main.pdf* pour les entités, objets et fondements. Le manuscrit étendu contient le développement détaillé de la Cascade.
2. **Mathématiques :** [`maths/17-cascade-transmission/cascade-transmission-system.md`](../../../../maths/17-cascade-transmission/cascade-transmission-system.md) ; dépendances vers les domaines [16 — Cohorte](../../../../maths/16-cohort/cohort.md), [18 — Évaluation](../../../../maths/18-evaluation/evaluation.md), [19 — Régulation](../../../../maths/19-regulation/regulation.md), [22 — Temporalité](../../../../maths/22-temporality/temporality.md), [23 — Mémoire](../../../../maths/23-memory/memory.md) et [29 — Propagation générationnelle](../../../../maths/29-generational-propagation/generational-propagation.md).
3. **Registre et handoffs :** [inventaire de 64 fonctionnalités du domaine 17](../../../../registry/domain-progress/cascade-transmission/feature-inventory.yaml), [registre de progression](../../../../registry/domain-progress/cascade-transmission/domain-status.yaml) et `handoff/features/TLC-FC-17-CASCADE-TRANSMISSION-...`. L'inventaire consulté distingue **0 fonctionnalité directement exécutable, 12 conditionnellement exécutables et 52 structurelles seulement**.
4. **Design voisin :** [Cohorte](COHORTE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Génération](GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Entités](../entities/README.md), [Huit objets](../objects/README.md).
5. **Produit :** `tllib` : [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md), [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md), [fondations](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/FOUNDATION-BEFORE-DOMAINS.md).

Les paragraphes marqués **CT-D** sont des propositions de design et ne deviennent pas de nouveaux axiomes. Toute formule doit être exécutée uniquement dans le cadre du handoff qui la qualifie.

## 1. Objet et portée scientifique de la Cascade

Le manuscrit définit la **Cascade de transmission** comme le mécanisme par lequel un contenu vivant — notamment Message, Pratique ou Valeur — traverse des générations successives de Maîtres et Disciples, en préservant un noyau invariant tout en permettant des adaptations contextuelles.

La Cascade **n'est pas** :
- une quatrième entité ou un neuvième objet scientifique ;
- une simple collection de Cohortes, un graphe seul, une pipeline d'entraînement ou un ordonnanceur d'epochs ;
- une succession obligatoire de Maîtres-relays créée à chaque itération ;
- une copie identique des paramètres d'un modèle ;
- la **Génération** elle-même : celle-ci concerne des appartenances générationnelles, tandis que la Cascade décrit des mécanismes de propagation et de préservation.

**CT-D1 — Garder la Cascade comme système scientifique composite**, distinct des acteurs, ressources numériques, Cohortes, Générations, Traditions et applications. Une Tradition est l'héritage vivant ; la Cascade est un mécanisme contribuant à sa transmission, son adaptation et sa continuité.

## 2. Anatomie mathématique : le 12-uplet

La théorie pose :

\[
\mathcal{TC}=(\mathcal G_L,\mathcal G_D,\mathcal F,\mathcal P,\mathcal R,\mathcal C,\mathcal A,\mathcal S,\mathcal M,\mathcal E,\mathcal T,\mathcal V).
\]

| Symbole source | Rôle scientifique | Responsabilité de représentation candidate |
| --- | --- | --- |
| \(\mathcal G_L\) | Graphe historique et temporel des relations Maître–Disciple | Références de participants, arcs de filiation et données temporelles admissibles |
| \(\mathcal G_D\) | Graphe des affinités et divergences doctrinales entre branches | Graphe distinct et références de contenus/branches |
| \(\mathcal F\) | Fonction de filiation | Référence de fonction et de son domaine, sans mesure inventée |
| \(\mathcal P\) | Processus de préservation | Références aux invariants et mécanismes admissibles |
| \(\mathcal R\) | Système de régulation | Références vers les évaluations, corrections et contrats pertinents |
| \(\mathcal C\) | Conseil des anciens (validation/arbitrage) | Références aux participants ou instances habilités et à leur légitimité |
| \(\mathcal A\) | Architecture d'adaptation | Références aux conditions et mécanismes d'adaptation |
| \(\mathcal S\) | Spectre des seuils critiques | Paramètres scientifiquement fournis, jamais valeurs par défaut inventées |
| \(\mathcal M\) | Mécanismes de mesures | Références de métriques, opérandes, méthodes et preuves |
| \(\mathcal E\) | Environnement socioculturel / contexte | Références aux contextes pertinents, sans réduire l'environnement à un dataset |
| \(\mathcal T\) | Temporalité multi-échelle : cycles, rythmes, époques | Cadre temporel prévu, non assimilé au calendrier ou au nombre d'epochs ML |
| \(\mathcal V\) | Espace des Valeurs fondatrices | Références aux instances de Valeurs et à leur portée TL |

**CT-D2 — Préserver l'identité de chaque composante.** En particulier, \(\mathcal C\) désigne ici le conseil des anciens, **pas** une Cohorte ; \(\mathcal M\) est la mesure, **pas** le Maître. \(\mathcal F\) et \(\mathcal R\) sont réutilisés par le manuscrit avec différentes significations selon l'équation : une implémentation doit désambiguïser ces noms sans réinterpréter les mathématiques.

La constitution initiale du système TL ne requiert pas que toutes les composantes soient calculables ou fournies. La présence de références structurelles ne démontre ni la qualification scientifique de la Cascade ni sa possibilité d'exécution.

## 3. Les cinq axiomes conservés (§3.15.3)

Le chapitre expose :
1. **Conservation de l'essentiel dynamique** : maintien sous conditions du noyau invariant, de sa mesure minimale et de sa distance admissible ;
2. **Adaptation nécessaire guidée** : évolution contextuelle du contenu/du graphe doctrinal en relation avec le conseil et les Valeurs ;
3. **Autorégulation collective distribuée** : contributions de l'autorégulation, des pairs, des anciens, de la Communauté et de l'environnement ;
4. **Transmission fidèle et créative** : tension entre fidélité, créativité et adaptation ;
5. **Légitimité dynamique** : légitimité fondée sur l'héritage, la compétence et la reconnaissance.

**CT-D3 — Ces axiomes ne doivent pas être transformés en cinq booléens cochables sans preuves.** Plusieurs équations font intervenir des fonctions, seuils et structures non entièrement construits. Le moteur doit distinguer obligations représentables, prédicats réellement exécutables avec providers et propositions scientifiques non évaluables dans le snapshot.

## 4. Structures mathématiques (§3.15.4)

Le domaine 17 donne notamment :

\[
\mathcal G_L=(V_L,E_L,w_L,t_L), \qquad
\mathcal G_D=(V_D,E_D,w_D,\varphi_D).
\]

Il utilise également l'espace de filiations, une métrique composite, la superposition des graphes de lignée, doctrinal et de Valeurs, des communautés multicritères, ponts adaptatifs et isolants dynamiques.

**CT-D4 — Ne pas fusionner les graphes.** Le graphe de transmission et le graphe doctrinal ne décrivent pas les mêmes relations. Les communautés de graphe au sens algorithmique ne sont pas automatiquement les entités Communauté TL ; une classe de modularité n'est pas automatiquement une Cohorte ou une Génération.

**CT-D5 — Conserver séparément :** filiation historique, appartenance générationnelle (design transversal en cours), affinités doctrinales, interactions de Cohortes, qualité de transmission et données de temporalité. La simple présence d'un arc n'autorise pas une transmission scientifique.

## 5. Quatre familles d'opérateurs (§3.15.5)

| Opérateur source | Ce qu'il étudie | Limite à respecter |
| --- | --- | --- |
| **Ramification** \(\mathcal B\) | Apparition d'une branche sous les conditions scientifiques du domaine | Une divergence de profil ou un nouveau Maître ne crée pas automatiquement une branche |
| **Fusion** \(\mathcal F\) | Rapprochement et recomposition entre branches ou communautés de graphe | La signature ne définit pas un protocole de merge informatique ni de fusion de Traditions |
| **Préservation** \(\mathcal P\) | Projection vers le noyau invariant et adaptations admissibles | Ne pas prétendre préserver le noyau à partir d'un simple hash ou identifiant constant |
| **Régulation** \(\mathcal R\) | Corrections des graphes et contenus selon les résultats d'observation | Ne pas inventer un contrôleur ni des lois de mise à jour |

Leurs **signatures**, domaines de définition, conditions, invariants et réservations sont ceux des `TLC-FC-17-...` et de la source mathématique. Les fonctions ne sont pas interchangeables avec une API de gestion de graphe.

## 6. Préservation, adaptation et contrôle (§3.15.6)

Le chapitre présente :
- un noyau invariant dynamique \(\mathcal N_{\mathrm{inv}}(t)\) ;
- une enveloppe d'adaptation \(\mathcal E_{\mathrm{adapt}}(t)\) et sa frontière critique ;
- le conseil des anciens, des rituels adaptatifs de transmission et l'autosurveillance collective.

Ces notions doivent être reliées aux **instances des huit objets** lorsqu'elles sont pertinentes, sans les réduire à des métadonnées uniformes, ni confondre la Tradition vivante avec une représentation informatique unique.

**CT-D6 — Distinguer quatre faits :** proposition d'une adaptation ; réalisation effective d'une opération ; transformation scientifique observée ; intégration d'une contribution à la Tradition. Aucune de ces situations ne prouve seule la formation d'une nouvelle Génération ni la préservation du noyau invariant.

**CT-D7 — Ne pas confondre validation de transmetteur et reconnaissance générationnelle.** La transitivité est contrôlée : un Disciple ne peut devenir émetteur qualifié par simple présence dans une lignée ; les conditions du domaine 29 et de la validation communautaire restent applicables.

## 7. Théorèmes, dynamique et métriques (§§3.15.7–3.15.9)

**Trois théorèmes formulés par le manuscrit :**
1. conservation de l'essentiel dynamique sous conditions ;
2. équilibre fidélité–adaptation–création sous hypothèses d'optimisation ;
3. résilience adaptative sous hypothèses spectrales et de perturbation.

Les **énoncés et esquisses de preuve sont conservés dans leurs sources**, y compris leurs limitations, et ne sont ni redémontrés ni proclamés vérifiés par un test logiciel.

Le système dynamique couple l'évolution du graphe de lignée, du graphe doctrinal, d'une variable de fidélité, des contenus locaux des participants et des proportions de population. La source propose plusieurs attracteurs (orthodoxie vivante stable, hétérodoxie créative contrôlée, schisme constructif établi, orthodoxie sclérosée, hétérodoxie destructive). Les valeurs numériques d'attracteurs données dans le manuscrit ne sont pas des seuils universels automatiquement valides pour toutes les applications.

Six métriques de santé de la Cascade sont définies ou décrites :
- cohérence doctrinale dynamique ;
- diversité adaptative et créative ;
- résilience systémique ;
- efficacité intégrale de transmission ;
- vitalité de la Tradition ;
- impact collectif et social.

**CT-D8 — Métriques et dynamique ne sont pas des résultats par défaut.** Même une métrique qualifiée `conditionally_executable` requiert les entrées, providers et validations définis par son handoff. Les dérivées de graphes, les distances doctrinales, les opérateurs stochastiques, les seuils et les dénominateurs invalides doivent recevoir un diagnostic, non une valeur inventée.

## 8. Articulation avec Cohortes, Générations, Entités et Objets

| Contexte | Responsabilité de la Cascade | Ce qui reste distinct |
| --- | --- | --- |
| Maître et Disciple | Transmission et éventuelle reconnaissance comme transmetteur | Identité et qualification scientifiques des acteurs |
| Communauté | Validation, mémoire et régulation si les conditions sont établies | Communauté TL distincte du conseil ou d'un cluster de graphe |
| Cohorte | Effets de relations entre pairs et interactions collectives | Quintuplet \(D,R,\circ,\sim,G\) et ses propres métriques |
| Génération | Propagation, transformations, héritages et relations intergénérationnelles | Critère transversal d'appartenance non donné par la profondeur de filiation |
| Huit objets | Contenus pouvant être transmis, préservés, corrigés ou transformés | Identités, sémantiques et opérations scientifiques propres |
| Tradition | Continuité d'un héritage vivant et transmissible | Pas d'assimilation à un modèle, une solution ou des poids |
| Mission et Problème | Contexte computationnel dans lequel la transmission peut contribuer | La Mission peut rester ouverte et le Maître ignorer la solution |

Une Cascade peut avoir plusieurs branches et Cohortes, avec des générations qui se recouvrent. Des transmissions et contributions croisées ne constituent pas en elles-mêmes une fusion, une qualification de Maître-relais ou l'émergence d'une Génération.

## 9. Représentation computationnelle de travail

**CT-D9 — Représentation incrémentale, non API prescrite.** Une structure logique de Cascade peut référencer :

| Famille de références | Rôle informatique |
| --- | --- |
| Identité de Cascade, système TL, Tradition et provenance du snapshot | Suivi et reproductibilité structurelle |
| Graphes distincts de lignée et de doctrine | Arcs, poids et contexte à granularité appropriée |
| Entités, Cohortes, Générations et branches liées | Relations typées, éventuellement partiellement connues |
| Instances scientifiques des huit objets | Identité de contenu, relations, provenance |
| Noyau invariant et espace d'adaptation | Références scientifiques pertinentes, non calculabilité présumée |
| Évaluations, validations, corrections et contributions | Historique et preuves |
| Capacités/providers/opérandes | Conditions d'exécution explicites |
| Métriques et diagnostics | Résultats qualifiés, erreurs et limites |
| Révisions et mémoire | Continuité des faits et réexamen des interprétations |

Illustration **strictement structurelle** :

~~~yaml
cascade:
  ref: CT0
  tl_system_ref: TL0
  tradition_ref: T0
  lineage_graph_ref: null
  doctrinal_graph_ref: null
  filiation_function_ref: null
  preservation_ref: null
  regulation_ref: null
  elders_council_ref: null
  adaptation_ref: null
  threshold_spectrum_ref: null
  metrics_ref: null
  environment_ref: null
  temporality_ref: null
  foundational_values_ref: null
  cohort_refs: [K1, K2]
  generation_refs: [G1, G2]
  evidence_refs: []
~~~

Cette illustration **ne satisfait pas** le 12-uplet qualifié : les `null` signifient seulement « référence non encore établie ». Les références de Cohortes et Générations sont des associations de design et **pas** de nouvelles composantes du 12-uplet théorique.

Aucun besoin de dupliquer les modèles, ressources et tenseurs dans la Cascade. Les dépendances de calcul restent explicites ; le moteur scientifique de référence reste C++20, exposé par les API C++ et Python.

## 10. Statut exact des fonctionnalités du domaine 17

Le registre contient **64 fonctionnalités** :
- **0 `executable`** : aucun calcul du domaine 17 ne peut être présumé autonome et directement autorisé ;
- **12 `conditionally_executable`** : notamment évaluateurs conditionnels de légitimité, de poids, de préservation et de certaines métriques ;
- **52 `structural_only`** : notamment descripteurs, signatures d'opérateurs, garde-fous et systèmes dynamiques non construits.

Exemples de références à vérifier dans les handoffs :
- `TLC-FC-17-CASCADE-TRANSMISSION-001` — descripteur du système et de la transitivité contrôlée ;
- `015` — descripteur de graphe temporel de lignée ;
- `017` — descripteur de graphe doctrinal ;
- `022`, `024`, `026`, `029` — signatures et frontières des opérateurs ;
- `031`–`038` — noyau, enveloppe, conseil et contrôle ;
- `045`–`051` — dynamique couplée, attracteurs et gardes ;
- `052`–`063` — métriques et garde-fous associés.

Ce registre est une **spécification d'implémentation**, et non la preuve que des fonctions C++ sont présentes et conformes dans `tllib`.

## 11. Réservations scientifiques à ne pas corriger arbitrairement

La [section 9 du domaine 17](../../../../maths/17-cascade-transmission/cascade-transmission-system.md) conserve notamment :
- le conflit de rôles des symboles \(\mathcal F\) et \(\mathcal R\) ;
- l'usage de calculs différentiels sur un graphe doctrinal dont l'espace vectoriel n'est pas défini ;
- les ambiguïtés de type tensoriel de la métrique de l'espace de filiations ;
- des fonctions, projections, distances, mesures, opérateurs, seuils et coefficients non construits ;
- des bornes et preuves esquissées sans toutes les hypothèses nécessaires.

**CT-D10 — Ne pas transformer une formule en exécution en remplissant silencieusement ses lacunes.** Les possibilités restent : conservation comme descripteur structurel, exécution conditionnelle avec providers scientifiquement autorisés, ou diagnostic de capacité non disponible.

## 12. Contre-épreuves et tests proposés (non exécutés)

| Réf. | Scénario | Attendu |
| --- | --- | --- |
| CT-T01 | Cascade partiellement renseignée à la constitution | Représentation possible ; aucune exécution scientifique prétendue |
| CT-T02 | `lineage_graph_ref` présent, `doctrinal_graph_ref` absent | Absence connue ; pas de graphe doctrinal fabriqué |
| CT-T03 | D0 apprend sans satisfaire les seuils de transmetteur | Aucune promotion automatique comme Maître |
| CT-T04 | D0 qualifié comme Maître-relais | Aucune Génération ou Cohorte créée automatiquement |
| CT-T05 | Nouvelle branche proposée sans conditions d'admissibilité | Aucune ramification scientifique attestée |
| CT-T06 | Fusion demandée par simple fusion de deux listes | Pas de fusion scientifique prétendue |
| CT-T07 | Adaptation technique sans preuve de transformation TL | Aucun noyau préservé ni Tradition évoluée automatiquement |
| CT-T08 | Même Mission mais contenu transformé | Préservation de la Mission ; preuves sur contenus évaluées séparément |
| CT-T09 | Branches différentes associées à une même Génération candidate | Pas de contradiction déduite de la seule généalogie |
| CT-T10 | Cohortes chevauchantes et plusieurs Maîtres | Graphes, Cohortes et rôles distincts |
| CT-T11 | Métrique exigeant un provider indisponible | Diagnostic explicite, sans valeur fictive |
| CT-T12 | Dénominateur nul ou fonction doctrinale indéfinie | Respect des gardes du handoff ; aucune valeur fabriquée |
| CT-T13 | Descripteur `structural_only` demandé comme simulateur | Non-exécution et diagnostic conformes |
| CT-T14 | Variation dans les paramètres d'un modèle | Aucune mutation scientifique TL présumée |
| CT-T15 | Nouvelles preuves modifiant l'interprétation d'une branche | Conservation des preuves et révision traçable |
| CT-T16 | Une application contient plusieurs systèmes TL/Traditions | Pas de confusion ni assimilation entre leurs cascades |

**Ces tests sont proposés, non exécutés.** Chaque implémentation future doit se rattacher à des obligations `TLC-FC-17-...` identifiées, aux conventions C++20, aux providers explicites et à des preuves de conformité observables.

## 13. Décisions et suite

**Retenu pour la conception :**
- **CT-D1 à CT-D2 :** la Cascade est un système scientifique composite avec 12 composantes distinctes.
- **CT-D3 :** les cinq axiomes restent ceux de la théorie, pas de nouveaux flags.
- **CT-D4 à CT-D5 :** graphe de lignée, graphe doctrinal, affiliations et relations de Cohorte ou de Génération ne sont pas substituables.
- **CT-D6 à CT-D7 :** distinguer modification, transformation, intégration et qualification de transmetteur.
- **CT-D8 :** dynamique et métriques soumises au niveau d'exécution réel des handoffs.
- **CT-D9 :** représentation logique incrémentale, sans imposer d'API ou d'anatomie complète à l'appelant.
- **CT-D10 :** réservations scientifiques conservées, pas de corrections arbitraires.

**À qualifier ultérieurement dans `tllib` :** limites d'exécution des 64 features, types et références partagés existants, schémas de graphes/résultats réellement réutilisables, correspondance avec les 17 features Cohorte et les 28 features Propagation générationnelle, tests de conformité C++/Python. Ce travail n'exige pas de rouvrir les définitions des trois entités et huit objets.
