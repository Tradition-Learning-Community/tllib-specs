# Évaluation et régulation TL — conception pré-implémentation transversale (partie IV)

**Statut :** conception produit consolidée, préparatoire et non normative.  
**Date :** 1er décembre 2026.  
**Produit visé :** `tllib`, moteur scientifique C++20 unique, API C++/Python, runtime et providers explicites.  
**Périmètre :** évaluation multidimensionnelle, sources et décisions, régulation, temporalité, preuves, résultats des travaux IA et efficacité au regard d'une Mission.  
**Réalisations :** aucune nouvelle équation, aucun contrat scientifique modifié, aucune opération de `tllib` implémentée ou exécutée dans cette étude.

## 1. Autorité scientifique et continuité de la conception

Le manuscrit *Tradition Learning - main.pdf* conserve l'autorité théorique générale. Le manuscrit développé *TraditionLearning.pdf*, **partie IV, `3.16 (pp. 427–438)** définit le système scientifique conjoint Évaluation–Régulation (ER) ; son **`3.17 (pp. 439–449)** traite de la robustesse et de l'équité, qui restent des domaines scientifiques distincts.

Dans `tllib-specs`, les références contractuelles sont :
- [Évaluation — domaine 18](../../../../maths/18-evaluation/evaluation.md) et [inventaire](../../../../registry/domain-progress/evaluation/feature-inventory.yaml) ;
- [Régulation — domaine 19](../../../../maths/19-regulation/regulation.md) et [inventaire](../../../../registry/domain-progress/regulation/feature-inventory.yaml) ;
- [Robustesse — domaine 20](../../../../maths/20-robustness/robustness.md), [Équité — domaine 21](../../../../maths/21-fairness/fairness.md), [Temporalité — domaine 22](../../../../maths/22-temporality/temporality.md) et [Mémoire — domaine 23](../../../../maths/23-memory/memory.md) ;
- [Validation du parcours — domaine 34](../../../../maths/34-transmission-lifecycle/validation-phase.md), lorsque la reconnaissance scientifique du Disciple est en jeu ;
- les `handoff/features/TLC-FC-18-EVALUATION-*` et `TLC-FC-19-REGULATION-*` correspondants.

Les décisions préexistantes de conception sont réutilisées, en particulier [Mission et Portée](../MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md), [Mission — représentation unifiée](../MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md), [Parcours de D0](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [30 relations — partie II](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), les [objets](../objects/README.md) et les [structures collectives — partie III](../structures/README.md). Les documents de conception **ne réécrivent pas** les mathématiques ni les conditions des contrats.

La présente partie IV vise quatre questions : **qu'évaluer**, **comment passer des mesures aux décisions**, **comment réguler sans mutation automatique**, **comment suivre ces processus dans un système TL vivant et relier leurs effets à la Mission**.

## 2. Deux évaluations liées, mais non interchangeables

L'**évaluation du travail IA** (par exemple le onzième élément d'un travail de régression) examine les résultats d'une procédure, d'un modèle ou d'un système de décision selon des critères adaptés : erreurs de prédiction, généralisation, calibration, stabilité, coûts, comportement sur des contextes différents.

L'**évaluation scientifique TL** appartient au système ER : progression du Disciple, fonctionnement des relations, Cohortes, Communauté, transmission, régulation et propriétés systémiques, suivant leurs formulations et conditions propres.

Les mêmes observations peuvent soutenir les deux examens. L'évaluation du modèle est donc **pertinente pour TL**, mais elle ne devient pas automatiquement une métrique TL. Dans le [parcours D0](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), l'erreur d'un estimateur fournit expressément un élément d'évaluation possible **sans prouver** la Validation, la maturation ou l'Autonomisation du Disciple.

Une troisième question relève du **protocole expérimental** : quels effets utiles pour la Mission sont réellement attribuables à l'organisation scientifique TL, relativement à des travaux comparables sans TL ? Un modèle performant n'atteste pas que TL a fonctionné ; un TL correctement constitué ou évalué ne garantit pas un modèle performant ; les deux résultats doivent pouvoir être examinés conjointement.

| Observation | Conclusion autorisée par elle seule | Conclusion non autorisée par elle seule |
|---|---|---|
| RMSE faible sur un ensemble de contrôle | Résultat technique sur ce protocole et cette population observée | Compétence ou maîtrise TL reconnue ; validité sur toute la Portée `P` |
| Respect de la monotonie sur un domaine testé | Conformité empirique du comportement à la propriété examinée, dans ce domaine | Intégration scientifique du Principe par D0 |
| Correction informatique appliquée | Ressource, paramètre ou configuration modifié | Régulation TL efficace ou Disciple transformé |
| Évaluation ER exécutée | Résultat produit dans les conditions du contrat sollicité | Validation communautaire ou succès de la Mission |
| Amélioration après intervention | Différence temporelle constatée | Effet causal de TL démontré sans comparateurs |

Ces frontières concernent aussi les modèles partagés, les systèmes multimodaux, la simulation et les tâches non supervisées : **une unité d'apprentissage Disciple n'est pas nécessairement un modèle IA**.

## 3. Anatomie scientifique de ER : ce qui existe déjà

Le manuscrit (§3.16.2) définit le douze-uplet :

\[
\mathcal{ER}=(\mathcal M,\mathcal E,\mathcal R,\mathcal A,\mathcal S,\mathcal T,\mathcal C,\mathcal I,\mathcal P,\mathcal V,\mathcal D,\mathcal F).
\]

| Composante | Portée scientifique |
|---|---|
| `M` | Métriques technique, contextuelle, éthique et réflexive |
| `E` | Évaluation multisource : Maître, pairs, soi-même, Communauté |
| `R` | Correction, adaptation, réconciliation |
| `A` | Pondération, fusion et confiance |
| `S` | Zones, transitions, alertes et seuils |
| `T` | Typologies adaptatives des Disciples, contextes et évaluations |
| `C` | Contexte de Cohorte, Communauté et temporalité |
| `I` | Interfaces d'intégration, flux et cohérence |
| `P` | Production, Validation et intégration |
| `V` | Cadre de Valeurs, équité et bienveillance |
| `D` | Diagnostic, intervention et ajustement |
| `F` | Circulation de l'information, feedback et apprentissage |

Ces douze composantes ne sont **ni douze nouveaux objets TL ni douze modules C++ à imposer**. Les conditions de validité du manuscrit comprennent cohérence dimensionnelle, fiabilité des sources, réactivité, confiance, transparence et bienveillance. Le domaine de validité est contextualisé par Disciple, temps et contexte.

Les quatre espaces de métriques de progression ne doivent pas être ramenés à un unique score librement inventé. Les quatre zones ER (§3.16.3 : émergence, structuration, intégration, maîtrise) sont différentes des **trois caractérisations de design** Initié, Apprenti, Accompli, et des **sept phases** de formation TL.

L'ER du manuscrit distingue six fonctions : diagnostic, régulation, légitimation, apprentissage par retour d'information, justice et mémoire. L'évaluation ER peut intervenir pendant plusieurs phases et dans la vie communautaire ; **elle ne remplace pas la phase Validation** ni ses conditions propres d'agrégation, de légitimité et de reconnaissance.

## 4. Sujets d'évaluation : périmètres sans évaluateur universel

Une demande d'évaluation doit identifier **son sujet réel**, le contrat scientifique applicable et les références dont il a besoin. Cette capacité d'adressage est une proposition de design, non une famille de métriques ajoutée au manuscrit.

| Sujet et échelle | Exemples de questions et de preuves à examiner | Limite |
|---|---|---|
| Disciple D0 | Progression, Compétences manifestées, adaptation, réflexivité | Un résultat de `predict()` ne vaut pas maturation |
| Maître M0 | Guidage, interventions et propriétés pertinentes de son rôle | M0 peut ignorer la solution de la Mission |
| Objet TL donné | Application ou manifestation d'un Principe, d'une Compétence, d'une Pratique, etc. | Chaque objet conserve sa propre anatomie scientifique |
| Relation M0–D0 ou D0–Pratique | Fonctionnement, continuité et transformations du rapport | Connexion enregistrée ≠ relation scientifiquement démontrée |
| Cohorte K0 | Collaboration, cohésion, diversité, résilience selon les formulations disponibles | Moyenne des Disciples ≠ mesure universelle de Cohorte |
| Communauté C0 | Évaluation, mémoire, légitimation et régulation communautaires | Présence de C0 ≠ jury constitué ni source communautaire calculable |
| Cascade, filiation et Génération | Transmissions, continuités, ruptures et contributions | Une profondeur de graphe ≠ génération scientifiquement reconnue |
| Système TL | Mesures systémiques et efficacité scientifique sous conditions | Graphe connecté ≠ système ER complet ou sain |
| Travail informatique lié à la Mission | Qualité des modèles, décisions, calculs et résultats | Évaluation du travail ≠ score scientifique TL |

Une demande générique `evaluate(system)` qui calculerait un score universel de TL est écartée. En revanche, l'application doit pouvoir **identifier, consulter et comparer** des évaluations hétérogènes sans en effacer la portée.

## 5. Ce qui circule entre observation, mesure, évaluation et décision

**Décision de design IV-01 — provenance.** Une même intervention ou observation peut être référencée par plusieurs évaluations, relations et travaux, conformément à la [partie II](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), **sans duplication de son autorité ni de ses résultats**.

Pour une demande particulière, préserver au minimum les responsabilités informationnelles suivantes, sans imposer de schéma public prématuré :

1. sujet, identité d'instance et contexte de système ;
2. période, instant, historique ou révision des informations effectivement examinées ;
3. observations et résultats techniques utilisés, avec leur provenance et leur domaine ;
4. source d'évaluation (Maître, pairs, soi-même, Communauté) lorsque pertinente ;
5. identifiant de fonctionnalité TLC-FC, snapshot de contrat, opérandes et références de providers ;
6. résultat obtenu **ou indisponibilité explicite**, et justification de sa portée ;
7. référence vers le diagnostic, la décision et l'intervention éventuels, séparés de l'évaluation.

Ces informations se répartissent entre gestionnaire du système, activités, preuves, opérations et objets concernés ; **ER ne possède pas de copies parallèles des Disciples et des 30 relations**.

### 5.1. Résultat partiel et sources contradictoires

Dans le manuscrit, `E_mentor`, `E_peers`, `E_self` et `E_community` sont des sources complémentaires ; l'agrégation totale possède ses propres coefficients, contraintes et préconditions. Les contrats actuels exigent notamment :

- `TLC-FC-18-EVALUATION-011` : sélection des pairs selon les prédicats fournis ; si `P_d(t)` est vide, **pas de moyenne inventée** ;
- `TLC-FC-18-EVALUATION-013` : agrégation seulement avec les quatre sources et contraintes effectivement satisfaites ; **pas** de renormalisation des poids ou remplacement de `E_community` par zéro ;
- `TLC-FC-18-EVALUATION-019` : l'évaluation communautaire est annoncée par la théorie sans formule source propre complète ;
- `TLC-FC-18-EVALUATION-020` : `M_r` est nécessaire à l'indice intégré, mais sa famille de métriques n'est pas construite dans le chapitre.

**Décision IV-02 — résultats partiels.** M0, D1 et D0 peuvent fournir des appréciations divergentes ; les conserver avec leurs conditions. L'absence d'agrégation totale valide n'efface pas les observations disponibles et ne justifie pas une conclusion intégrée.

La fiabilité, le quorum, les seuils, les pondérations, les critères d'admissibilité et l'autorité scientifique d'une décision ne sont **jamais déduits d'un simple nombre de contributions**.

### 5.2. Du résultat à la décision

Distinguer opérationnellement : **observation ; mesure contractuelle ; évaluation ; diagnostic ; décision par un mécanisme ou un participant habilité ; intervention ; observation de l'effet**. Cette distinction de responsabilités n'ajoute pas sept phases TL.

Une note, un diagnostic ou un `delta` calculé ne constitue pas une décision de Validation. Les conditions de la phase Validation du Disciple et celles de régulation restent scientifiquement distinctes, même lorsqu'elles exploitent certaines informations communes.

**Instance et activité.** Conseil des anciens, jury et assemblée sont des instances communautaires, non des alias de l'ER. Un participant peut conseiller ou contribuer à une Pratique sans ER ; une instance peut exploiter les évaluations, puis décider dans sa portée. Référencer l'auteur et l'instance lorsque connus ; ne pas imputer un avis individuel à toute la Communauté. Voir [Communauté, §5.4](../entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md). Une mesure ne déclenche pas automatiquement une décision, et la connaissance partielle ne permet pas de compléter une agrégation scientifique.

## 6. Régulation distribuée : calculer, intervenir et constater séparément

Le manuscrit (§3.16.5–3.16.7) définit une régulation distribuée par correction, adaptation et réconciliation ; il comporte autocorrection collective, feedback à 360 degrés, systèmes dynamiques et conditions de réactivité.

**Décision IV-03 — pas de mutation automatique.** Une opération de régulation ne peut modifier les objets, participants, ressources ou relations simplement parce qu'elle produit un résultat numérique. La fonctionnalité [TLC-FC-19-REGULATION-005](../../../../handoff/features/TLC-FC-19-REGULATION-005/contract.json) calcule une correction guidée `Delta X_i` sous conditions, **sans modifier l'état**.

Les modifications effectives passent par des opérations explicitement autorisées, avec contexte, décisions, identité des éléments affectés et vérification des préconditions contractuelles. Il faut distinguer :
- **calculer un résultat de régulation** ;
- **autoriser une intervention** selon les conditions scientifiques et la responsabilité de décision applicable ;
- **exécuter l'intervention** sur les moyens concernés ;
- **constater l'effet réel** lors d'observations ultérieures.

**Décision IV-04 — cohérence et concurrence.** Réutiliser la gestion des instances conçue en partie II : préparer les changements locaux justifiés, éviter leur publication partielle incohérente, contrôler les modifications concurrentes et préserver l'historique. Une intervention portant sur D1 ne doit pas bloquer D0 et D2 lorsque leurs dépendances sont indépendantes.

Les effets externes des modèles et des providers ne sont pas couverts par une transaction locale universelle. Un résultat `OUTCOME_INDETERMINATE` doit conserver une possibilité de réconciliation, sans répétition aveugle.

L'intervention peut concerner une Pratique, un Guidage, un Message, une relation, une Cohorte ou une ressource partagée **selon les mécanismes applicables** ; elle ne propage pas automatiquement ses effets aux autres relations scientifiques.

## 7. Temporalité, réévaluation et mémoire

La [temporalité multi-échelle](../../../../maths/22-temporality/temporality.md) distingue les échelles **micro, méso, macro, méta**. Elles ne prescrivent ni périodes d'exécution informatique, ni évaluations simultanées ni calendrier global par génération.

**Décision IV-05 — demandes indépendantes.** L'application peut solliciter ER à la demande, à la suite d'observations ou selon une organisation temporelle externe. Les contrats vérifient ce qui est scientifiquement exécutable. Le runtime actuel permet un `Executor` fourni par l'appelant et **n'impose aucun ordonnanceur ou pool de threads global**.

**Décision IV-06 — contexte temporel explicite.** Une évaluation tardive conserve les références à la situation, au temps scientifique pertinent et à la révision des informations utilisées. Une évaluation antérieure ne devient pas automatiquement la représentation actuelle de D0 ; un nouveau travail peut se poursuivre pendant son calcul.

**Décision IV-07 — pas de calcul temporel inventé.** Les opérateurs ER contiennent des dérivées, intégrales, seuils évolutifs et trajectoires ; leur calcul requiert les opérandes et providers contractuels. Les horodatages ordinaires ne suffisent pas à construire les opérateurs du domaine 22, dont plusieurs constructions demeurent non résolues.

**Décision IV-08 — historique ≠ mémoire TL.** Conserver évaluations, interventions et résultats est une responsabilité d'audit et de continuation ; les intégrer à la **mémoire scientifique** ou à l'**Expérience vécue** nécessite leurs conditions TL propres. La mémoire héréditaire du domaine 23 n'est pas la somme naïve des journaux informatiques.

Les trajectoires peuvent rester simultanées, se croiser, bifurquer et être reprises par des Maîtres-relais sans que les Générations soient assimilées à des cycles synchronisés d'entraînement.

## 8. Étude concrète : Mission immobilière, fonction affine et trois Disciples

### 8.1. Une Mission ouverte, sa Portée et ses travaux

Les études de Mission distinguent **Entreprise/Horizon `E`**, **Portée `P`** (population visée), **formulation**, **modèles mathématiques compatibles** et **réalisations obtenues**. Pour l'illustration immobilière, `P` est la population des parcelles du périmètre défini à Lubumbashi, **pas** une table de superficies ni le dataset.

Le travail de régression vise à estimer le prix `y` depuis des variables observables. Une relation de travail possible est :

\[
\widehat y(x)=ax+b,\qquad a,b\text{ encore à déterminer}.
\]

Cette famille est une **formulation d'un travail possible**, pas une solution complète connue de la Mission, ni le modèle que toute tâche TL doit employer.

L'[exercice des six familles immobilières](../EXERCICES_PARCELLES_SIX_FAMILLES_11_ELEMENTS.md) utilise une base **hypothétique de 10 000 parcelles** avec superficie, localisation, accès, services, usage, topographie, prix observé et date. Il n'a exécuté aucun modèle et ne prouve aucun gain TL. Le [parcours numérique de D0](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md) utilise une **autre** expérience simplifiée `ŷ=wx` avec SGD : les deux ne sont pas à fusionner en un protocole prétendument exécuté.

### 8.2. Principe P1 — monotonie conditionnelle

L'[étude du Principe individuel](../objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md) propose, dans son domaine admissible, à autres caractéristiques `z` comparables :

\[
S_2\geq S_1\quad\Longrightarrow\quad
\widehat y(S_2,z)\geq\widehat y(S_1,z).
\]

Pour une relation affine différentiable par rapport à la superficie `S`, une conséquence locale est `∂ŷ/∂S=a≥0` ; **`a>0` constituerait une hypothèse plus forte**. P1 est conditionnel au domaine et à la pertinence de la propriété ; il ne doit pas être imposé à toute situation immobilière ni à toute régression.

P1 peut guider un Disciple dans ses travaux, mais sa simple écriture ou la conformité d'un modèle **n'établit ni compréhension, ni Compétence, ni Valeur, ni Vertu** chez lui.

### 8.3. D0, D1 et D2 : plusieurs Pratiques, modèles non confondus avec les Disciples

| Unité d'apprentissage | Pratique illustrée | Évaluation du travail informatique | Examen TL éventuellement pertinent |
|---|---|---|---|
| D0 | Estimation affine par descente de gradient | Erreur, pente, stabilité, généralisation | Réalisation de la Pratique, Principe P1, manifestations de Compétence |
| D1 | Estimation affine par moindres carrés | Erreur, propriétés de la solution et des résidus | Acquis de D1, adaptation, relation M0–D1 |
| D2 | Régression robuste ou autre méthode appropriée | Résistance à certaines perturbations, erreurs par secteur | Analyse contextuelle, Guidage, stabilité révisable éventuelle |

Une régression affine et des moindres carrés ne sont pas deux **familles de modèles** obligatoirement distinctes. Un Disciple est une **unité d'apprentissage**, pas un modèle ; un Disciple peut mobiliser plusieurs ressources et plusieurs Disciples peuvent partager une même ressource.

### 8.4. Trois situations différentes pour ER

**Situation A — faible erreur, violation de P1.** Un modèle possède un bon RMSE sur le test considéré mais `a<0` dans un domaine où P1 est applicable : résultat technique favorable sur une métrique ; violation de la propriété testée. Examiner Pratique, contexte, qualité des données, choix du modèle, Guidage et manifestations des acquis **sans attribuer automatiquement à D0 une incapacité ou une Vertu défaillante**.

**Situation B — P1 respecté, erreurs de prix importantes.** `a≥0`, mais prédictions insuffisantes par quartier : le Principe est compatible avec la relation examinée, mais le modèle ou les informations peuvent être inadéquats. La régulation peut envisager d'autres variables, Pratiques ou observations **sans inventer une transformation TL**.

**Situation C — robustesse obtenue par méthode imposée.** D2 obtient une bonne stabilité avec une méthode fournie par M0. C'est un effet informatique ; il ne prouve pas que D2 possède une Compétence autonome de choix de méthode ou une Vertu de stabilité révisable.

Ces situations permettent d'instruire des évaluations TL **lorsque des contrats pertinents disposent des opérandes requis**, pas de calculer arbitrairement `I_progression` depuis RMSE ou monotonie.

### 8.5. Les cinq contre-épreuves de régression des objets TL

Les études [Capacités](../objects/CAPACITE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Compétences](../objects/COMPETENCE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Valeurs](../objects/VALEUR_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md) et [Vertus](../objects/VERTU_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md) emploient cinq **contre-épreuves analytiques**, distinctes des six familles immobilières :

| Exercice | Référence de travail | Observation IA exploitable | Question pour TL |
|---|---|---|---|
| P1 | `f(x)=2x+1` | Préservation de l'ordre pertinent | Manifestation de Compétence d'ordre dans la Portée considérée |
| P2 | `f(x)=3x²` pour `x≥0` | Restitution de courbure | Compétence de restitution d'une structure non linéaire |
| P3 | `f(d,q)=5+2d+3q` | Contributions additives | Capacité de distinguer les influences pertinentes |
| P4 | `f(x)=2x+1`, observation `(5,50)` supposée aberrante | Stabilité face à une perturbation non représentative | Conservation justifiée, et éventuelles manifestations de stabilité révisable |
| P5 | `f(x)=2` si `x<5`, `8` sinon | Reconnaissance d'une vraie rupture | Révision justifiée et distinction d'un changement réel |

Les **Valeurs Val1–Val5** et **Vertus Vt1–Vt4** proposées dans ces études restent des **repères candidats de laboratoire, non des objets TL validés chez D0**. P4 et P5 confrontent deux exigences : résister à une observation parasite et accepter une évolution réelle. L'adoption de Theil–Sen ou d'un arbre par prescription n'est pas une preuve automatique d'une disposition intégrée.

Ces contre-épreuves servent à sélectionner les observations et les questions pertinentes ; **elles ne fournissent aucune métrique ER supplémentaire**.

### 8.6. Extension aux six familles de travaux IA

La [base des six exercices sans TL](../EXERCICES_PARCELLES_SIX_FAMILLES_11_ELEMENTS.md) fournit des évaluations classiques différentes : régression (MAE, RMSE et résidus), classification (confusion, précision, rappel et sous-groupes), clustering (inertie, silhouette), génération (plausibilité, diversité, mémorisation), représentation (variance et reconstruction), politique de décision (retour cumulé et robustesse dans un simulateur).

La même règle de raccordement s'applique à chaque famille : **résultat du travail → observation référençable → examen TL sous contrat**, sans imposer à l'évaluation scientifique TL un paradigme, une métrique technique universelle, une architecture ou un type de modèle.

## 9. Relier la régulation au résultat concret de la Mission

Une bonne qualité scientifique interne de TL n'est pas une preuve de la réussite du travail informatique, et réciproquement. Pour éviter la « pirogue bien construite qui ne traverse pas », la conception doit permettre d'examiner ensemble :

- les **phénomènes TL réellement établis** (acquis, relations, interventions, transmissions et régulations) ;
- les **résultats des travaux** associés à la Mission et leur validité sur la Portée `P` ;
- les **différences attribuables** à l'usage de TL, si un protocole expérimental le permet.

**Décision IV-09 — résultats de Mission référencés.** Un résultat ML, une prédiction, un protocole et ses mesures peuvent être rattachés par référence aux travaux et activités TL. `tllib` n'a pas à devenir une plateforme complète d'entraînement ni à intégrer RMSE comme treizième composante du système ER.

Pour mesurer les apports éventuels de TL, prévoir des comparaisons contrôlées : apprentissage classique, apprentissage informé par P1 **sans TL**, et système TL mobilisant P1 dans le cadre de ses relations et opérations conformes. Conserver des conditions comparables pour les données, la disponibilité des connaissances, les ressources, les budgets, les répartitions d'entraînement/test, les répétitions et les contextes. Une amélioration due à une contrainte de monotonie ne doit pas être attribuée automatiquement à TL.

Un écart de performance avant/après intervention constitue une observation, **pas une preuve causale**. Aucune supériorité de TL en généralisation, faible volume de données, biais ou robustesse n'est considérée ici comme démontrée.

## 10. Raccordement au produit tllib

Réutiliser les responsabilités de [gestion par système](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md) : identités et références d'instances, provenance commune, opérations ciblées, cohérence locale, révisions et conditions de concurrence. Le gestionnaire ne possède ni un second moteur TL, ni les poids et datasets des ressources, ni une copie de tous les résultats ER.

Les fondations du produit concernées sont :
- [Contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) et [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) ;
- `include/tllib/core/identity.hpp` : `FeatureId` / `DomainId` identifient les fonctionnalités, **pas** les instances de Disciples ;
- `include/tllib/shared/contracts.hpp` : références scientifiques documentaires, valeurs opaques, traçabilité et enveloppes ;
- `include/tllib/runtime/registry.hpp` et `include/tllib/runtime/execution_context.hpp` : invocation de fonctionnalités, diagnostics, annulation, délais, exécuteur fourni par l'appelant ;
- `include/tllib/providers/provider.hpp` : fournisseurs externes explicites et contrôle des effets.

**Décision IV-10 — ER via les contrats TLC-FC.** Le runtime sollicite les fonctionnalités **effectivement implémentées** et dont les conditions sont satisfaites. Un contrat `structural_only` ne devient pas exécutable parce que le système possède des observations, une liste d'évaluateurs ou un modèle déjà entraîné. Les dépendances **scientifiques** déclarées entre fonctionnalités ne doivent pas être converties en appels runtime cachés.

Les états d'exécution et résultats techniques ne constituent pas des qualifications scientifiques supplémentaires. Une demande peut être refusée faute de provider, d'opérandes, de seuils ou de preuves, sans invalider la constitution structurelle du système TL.

Les API C++ et Python doivent exposer les mêmes comportements du moteur scientifique C++20, sans seconde implémentation scientifique Python.

## 11. Frontières contractuelles et anomalies préservées

À la date de cette étude, les inventaires de `tllib-specs/main` décrivent :

| Domaine | Total | `executable` | `conditionally_executable` | `structural_only` |
|---|---:|---:|---:|---:|
| 18 — Évaluation | 20 | 1 | 17 | 2 |
| 19 — Régulation | 20 | 0 | 14 | 6 |
| 20 — Robustesse | 35 | 1 | 22 | 12 |
| 21 — Équité | 18 | 1 | 12 | 5 |

**Ces statuts sont contractuels, pas un inventaire d'implémentations scientifiques déjà conformes dans `tllib`.**

Garde-fous prioritaires :
- `E_community` est annoncé sans formule source complète ; `TLC-FC-18-EVALUATION-019` ne doit pas inventer cette source.
- `M_r` figure dans `I_progression` sans famille complète de métriques ; `TLC-FC-18-EVALUATION-020` interdit de la supprimer pour calculer l'indice.
- L'évaluation par les pairs sur `P_d(t)=∅` ne produit aucune moyenne inventée (`TLC-FC-18-EVALUATION-011`).
- L'agrégation multisource n'invente ni pondérations ni valeurs communautaires (`TLC-FC-18-EVALUATION-013`).
- Le calcul de `ΔX_i` est distinct de la mutation (`TLC-FC-19-REGULATION-005`).
- L'expression `dW_f/dt` présente une ambiguïté dimensionnelle entre terme scalaire et matrice ; **pas** de broadcasting ou de correction arbitraire (`TLC-FC-19-REGULATION-007`).
- Le théorème de stabilité comporte une incompatibilité de signe conservée par `TLC-FC-19-REGULATION-016` ; aucune convergence n'est certifiée sans hypothèses et preuves adéquates (`TLC-FC-19-REGULATION-012`, `014` et `020`).
- Le domaine 22 comporte des constructions temporelles incomplètes ; pas de distance ou d'opérateur temporel universel inventé.

Les chapitres de Robustesse (§3.17 et domaine 20) et d'Équité (domaine 21) sont à articuler avec ER **sans les réduire** à ses métriques ni déclarer leurs bénéfices démontrés.

## 12. Tests à préparer avant codage scientifique (non exécutés)

| Référence de test | Scénario | Résultat attendu |
|---|---|---|
| ER-T01 | RMSE du modèle D0 disponible | Trace rattachable au travail ; aucune promotion scientifique automatique |
| ER-T02 | Modèle affine avec `a<0` dans le domaine P1 | Violation de P1 examinable ; aucune conclusion automatique sur la Compétence de D0 |
| ER-T03 | `a≥0` mais généralisation faible | Distinction conformité à P1 / qualité prédictive |
| ER-T04 | Méthode robuste prescrite à D2 | Résultat informatique sans attribution automatique d'une Vertu |
| ER-T05 | M0 et D1 divergent sur D0 | Observations conservées sans fusion arbitraire |
| ER-T06 | `E_community` manquante | Agrégation totale indisponible ; évaluations partielles préservées |
| ER-T07 | Pairs admissibles absents | Erreur structurée ; aucune moyenne sur ensemble vide |
| ER-T08 | `M_r` absent | Indice intégré non calculé en supprimant la composante |
| ER-T09 | Régulation calcule `ΔX_i` | Aucun changement automatique de Disciple, modèle ou relation |
| ER-T10 | Évaluation portant sur une révision passée | Résultat historiquement rattaché ; état courant non écrasé |
| ER-T11 | Deux Disciples évalués à des moments différents | Pas de synchronisation globale imposée |
| ER-T12 | Deux modifications locales interdépendantes | Publication cohérente ou aucune publication partielle réussie |
| ER-T13 | Provider externe avec résultat indéterminé | Réconciliation possible ; pas de répétition aveugle |
| ER-T14 | Demande de preuve de convergence depuis seul descripteur | Pas de certification scientifique inventée |
| ER-T15 | Même RMSE dans une condition IA et une condition TL | Comparaison possible sans attribution automatique de gain TL |
| ER-T16 | Comparaison ML/IML/TL avec informations ou budgets différents | Différences de conditions visibles ; aucune revendication causale infondée |
| ER-T17 | Effets de régulation et traces conservés sur une Cascade | Consultation historique sans génération ni mémoire TL automatiques |
| ER-T18 | Demande de métrique scientifique sans opérandes/providers | Diagnostic de manque ; aucune valeur par défaut fabriquée |

Des tests informatiques classiques de gestion d'instances et d'interopérabilité C++/Python sont complémentaires aux **oracles de conformité scientifique propres à chaque TLC-FC**.

## 13. Décisions et non-décisions de la partie IV

| Décision | Orientation consolidée |
|---|---|
| **IV-01** | Articuler observations et évaluations IA avec ER sans les confondre |
| **IV-02** | Exiger sujet, contexte, provenance et contrat explicites pour une évaluation |
| **IV-03** | Conserver observations et appréciations partielles sans agrégation fictive |
| **IV-04** | Distinguer mesure, évaluation, diagnostic, décision, intervention et effets |
| **IV-05** | Calculer les régulations autorisées sans mutation automatique de l'état |
| **IV-06** | Réutiliser la cohérence locale et les références d'instances de la partie II |
| **IV-07** | Permettre évaluations et régulations décalées ou collectives sans ordonnanceur TL universel |
| **IV-08** | Distinguer historique technique, temporalité scientifique et mémoire TL |
| **IV-09** | Rattacher les résultats des travaux à la Mission, et préparer des tests comparatifs ML/IML/TL |
| **IV-10** | Exécuter exclusivement les TLC-FC réellement implémentées avec leurs préconditions et providers |

Ces références sont **des décisions de conception produit**, pas des identifiants TLC-FC, des lois TL ou des preuves de conformité.

**Non-décisions explicites :** pas de nouvelle métrique de qualité globale TL ; pas de barème 0–100 ; pas de conversion RMSE → Compétence/Vertu ; pas de seuil, quorum, cadence ou autorité scientifique inventés ; pas de correspondance automatique entre quatre zones ER, trois niveaux de Disciple et sept phases ; pas d'ordonnanceur universel ; pas d'event sourcing ou de base de données imposés ; pas de modification des mathématiques ; pas de revendication expérimentale de performance.

## 14. Conclusion et suite de produit

L'évaluation et la régulation doivent permettre à un système TL **d'observer son fonctionnement scientifique, de diagnostiquer ses difficultés, d'intervenir dans les limites de ses contrats et d'examiner les effets réels**. Les évaluations des travaux IA constituent des sources d'observation possibles, non un substitut à l'ER.

Cette architecture reste compatible avec une Mission ouverte, plusieurs Disciples et Pratiques, des modèles éventuellement partagés, des Cohortes, des Cascades et des Générations coexistantes. La réussite d'un travail informatique et le développement d'une Tradition restent distincts, tout en étant **expérimentalement articulables**.

La prochaine action de produit consiste à **raccorder progressivement** le gestionnaire d'instances, la provenance des évaluations et les opérations des domaines 18–19 aux fondations existantes de `tllib`, après examen du code pertinent et des contrats, puis à exécuter les tests structurels et scientifiques disponibles. Cette étude ne prétend pas que ces capacités sont déjà implémentées ou validées.
