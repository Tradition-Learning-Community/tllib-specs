# Robustesse, équité et observabilité scientifique TL — conception pré-implémentation (groupe 1)

**Statut :** conception produit préparatoire et non normative — 2 décembre 2026.  
**Périmètre :** robustesse systémique, équité et biais, pluralité des perspectives, manifestations observables des transformations et trajectoires, raccord à Évaluation–Régulation.  
**Produit visé :** `tllib` (moteur scientifique C++20 unique, API C++/Python, runtime et providers explicites).  
**Livraison :** décisions de représentation et de fonctionnement, frontières contractuelles et cas d'acceptation à préparer. **Aucune équation, métrique, condition, API ou fonctionnalité scientifique nouvelle n'est définie ; aucun test exécuté.**

## 1. Autorité et place de cette étude

Le manuscrit *Tradition Learning - main.pdf* conserve l'autorité théorique générale. Le manuscrit développé *TraditionLearning.pdf* apporte ici principalement :

- **§3.17, pages imprimées 439–448 :** robustesse, équité, biais, pluralité des Maîtres, adaptabilité contextuelle, responsabilité, dynamiques et indicateurs du système TL ;
- **chapitre 23, pages imprimées 700–704 :** dimensions mesurables de transformation d'un Disciple et indicateurs observables ;
- **chapitre 24, pages imprimées 705–708 :** indicateurs pour l'IA, suivi des trajectoires et cohortes synthétiques.

Ce document ne reformule pas les mathématiques de ces sections. Les références normatives opérationnelles sont les domaines [20 — Robustesse](../../../maths/20-robustness/robustness.md), [21 — Équité](../../../maths/21-fairness/fairness.md), [18 — Évaluation](../../../maths/18-evaluation/evaluation.md) et [19 — Régulation](../../../maths/19-regulation/regulation.md), leurs registres `registry/domain-progress/` et leurs contrats `handoff/features/TLC-FC-...`. En fonction des examens, utiliser également les domaines [04 — Invariants](../../../maths/04-invariants/invariants.md), [17 — Cascade](../../../maths/17-cascade-transmission/cascade-transmission-system.md), [22 — Temporalité](../../../maths/22-temporality/temporality.md), [23 — Mémoire](../../../maths/23-memory/memory.md), [24 — Contexte](../../../maths/24-context/context.md), [26 — Identité](../../../maths/26-identity/identity.md), [27 — Réflexivité](../../../maths/27-reflexivity/reflexivity.md), [29 — Générations](../../../maths/29-generational-propagation/generational-propagation.md), [34 — Parcours](../../../maths/34-transmission-lifecycle/validation-phase.md) et [35 — Fidélité](../../../maths/35-fidelity-to-invariant-core/fidelity-to-the-invariant-core.md).

Réemployer les décisions existantes plutôt que créer un moteur parallèle :

- [Évaluation–Régulation, IV-01 à IV-10](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md) : sources, provenance, résultats partiels, décision/intervention/effets, temporalité et évaluations des travaux ;
- [Relations, R-01 à R-06](relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Cohortes, Générations et Cascade](structures/README.md), [Dimensions complémentaires](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md) ;
- [Compétence](objects/COMPETENCE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Capacité](objects/CAPACITE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Valeur](objects/VALEUR_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md), [Vertu](objects/VERTU_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md), [Pratique et Expérience vécue](objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md) et [parcours D0](SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md) ;
- [Tradition : développement, transformation et continuité A–B–C](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [apprentissage informé et réemploi numérique](APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md), [Mission](MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md).

**Question propre à ce groupe :** quelles observations et opérations une bibliothèque TL doit-elle rendre disponibles pour examiner robustesse et équité, et comment interpréter leurs résultats **sans confondre** un indicateur technique, une propriété scientifique de Disciple ou une qualité systémique d'une Tradition ?

## 2. Trois niveaux de constat à conserver

| Niveau d'examen | Exemples d'éléments observés | Ce que l'observation ne prouve pas, seule |
| --- | --- | --- |
| **Travail ou ressource technique** | Résultat de régression/classification, résistance d'une prédiction à une perturbation, distribution de sorties, écart entre contextes | Robustesse scientifique du système TL, équité de la transmission ou transformation du Disciple |
| **Instance scientifique TL** | Manifestations de Compétence, relations, Pratique effectivement réalisée, réception d'un Message, évaluations de plusieurs sources | Maîtrise reconnue, Expérience vécue complète ou promotion automatique |
| **Système, Communauté, Branche ou Tradition** | Conservation des invariants, continuité de relations, accès à la transmission, pluralité, adaptations, examens de dérive, régulation | Résilience, équité ou fidélité garanties par l'existence d'un graphe ou d'un journal |

Les mêmes résultats matériels peuvent servir à plusieurs examens **lorsque leurs conditions le permettent**, mais ils ne deviennent pas plusieurs preuves indépendantes par copie. **Une faible RMSE, une moyenne de performances par groupe ou un modèle résistant au bruit ne sont pas des scores TL universels.**

Les propriétés scientifiques ne sont pas de simples étiquettes : `robust=true`, `fair=true`, `transformed=true`, `mature=true` ou `tradition_healthy=true` ne peuvent remplacer les contrats, références, conditions et justifications propres au cas.

## 3. Robustesse systémique : représentation et calculs admissibles

### 3.1. La robustesse est multidimensionnelle, non un unique mécanisme ML

La source considère des aspects **structurel, procédural, contextuel et éthique**, et décrit aussi une expression systémique selon **huit composantes**. La relation complète entre ces deux décompositions **n'est pas construite** (garde `TLC-FC-20-ROBUSTNESS-006`). Les deux définitions de robustesse structurelle (rayon de perturbation et mesure de graphe) demeurent également distinctes (`20-002`, `20-024`).

**RO-01 — Conserver les dimensions et formes de robustesse selon leur contrat.** Une demande d'examen désigne les instances, portée, observations, espaces et contrats concernés ; aucune projection automatique des quatre aspects vers les huit composantes, aucune moyenne inventée et aucun remplacement par une métrique d'apprentissage générique.

**RO-02 — Robustesse sous perturbations explicitement caractérisées.** Un examen conserve les conditions initiales, le type de perturbation, son domaine et les effets observés. La résistance à une perturbation de données, au départ d'un Maître, à une variation de Contexte ou à une divergence entre Branches correspond à des examens potentiellement différents. Un simple test de bruit sur des entrées n'atteste pas la résilience collective.

Les espaces de perturbations, la fidélité, les performances et les opérateurs nécessaires doivent être fournis conformément à la fonctionnalité sollicitée ; ils ne sont pas constitués universellement par tllib.

### 3.2. Contextes, pluralité et continuité

Les examens de transférabilité, d'adaptation fidèle, de cohérence structurelle, de stabilité et de résilience peuvent mobiliser plusieurs systèmes, contextes, périodes, participants ou représentations. Ils doivent rester compatibles avec :

- une Mission ouverte et une population de référence distincte des échantillons ;
- plusieurs Maîtres, Disciples, Communautés, Cohortes, Générations et Branches coexistantes ;
- plusieurs modèles/ressources partagés ou réutilisés ;
- des évolutions asynchrones et des états partiels.

**RO-03 — Réutiliser la provenance et les structures existantes.** Pour chaque examen systémique, garder les références nécessaires vers les instances, graphes, contenus, contextes et observations utilisés, sans créer une copie autonome des 30 relations, des dimensions ou de la Tradition.

**RO-04 — Ne pas transformer les théorèmes en garanties produit.** Une expression conditionnelle ou un théorème sur la résilience n'atteste pas une robustesse réelle sans satisfaction documentée de ses hypothèses. Une dérive ou un changement de modèle n'établit ni fragilité ni résilience de l'héritage à lui seul.

## 4. Équité et biais : responsabilités et limites d'exécution

### 4.1. Ne pas confondre justice de la transmission et parité statistique

Le domaine 21 traite l'**accès**, la **reconnaissance**, les **bénéfices de la transmission**, les **biais** et la **pluralité des perspectives** ; l'équité n'y signifie pas uniformité. Ces questions peuvent être observées au niveau des décisions et relations du système, et pas seulement à partir des sorties de modèles.

Les composantes de biais **statistiques, algorithmiques, culturelles, cognitives et traditionnelles** appartiennent au cadre du domaine 21. Elles ne sont ni cinq nouveaux objets TL ni cinq colonnes obligatoires d'un dossier utilisateur. Les catégories, mesures et conditions non construites par la source restent explicites.

**RO-05 — Examiner les sources de disparités au niveau approprié.** L'identification d'un écart de résultats techniques, d'accès à une Pratique, de traitement d'une candidature ou de reconnaissance d'une contribution doit conserver les populations, catégories ou situations définies pour l'examen. Ni les groupes à étudier ni le jugement de légitimité d'une différence ne sont déduits arbitrairement par tllib.

**RO-06 — Pluralité et évaluations indépendantes.** Plusieurs Maîtres et sources d'appréciation peuvent intervenir sans qu'un Maître soit automatiquement privilégié ni qu'une moyenne représente une décision communautaire. Conserver désaccords, poids réellement fournis, conditions de confiance et provenance ; ne pas fabriquer une agrégation, une autorité ou une validation.

### 4.2. Les calculs disponibles ne sont pas des politiques de correction

Le domaine 21 contient des expressions de biais, de correction, d'optimisation, de pluralité et d'alignement, avec des frontières contractuelles distinctes.

**RO-07 — Mesurer, décider, intervenir, constater séparément.** Une mesure d'écart ou une expression de correction peut contribuer à ER ; elle ne modifie pas automatiquement un modèle, une Pratique, la relation entre participants, les conditions d'accès ou une Tradition. L'évaluation d'une ressource et la correction scientifique d'un système TL doivent conserver leurs compétences et opérations propres.

**RO-08 — Conserver les limites des métriques et seuils source.** Le seuil `0.6` du prédicat contextuel `TLC-FC-21-FAIRNESS-017` et le seuil `0.75` de la fonctionnalité `TLC-FC-20-ROBUSTNESS-034` sont **spécifiques à leurs expressions publiées** ; ce ne sont ni des seuils généraux de justice/robustesse ni des calibrations universelles. Une valeur fournie sous un autre contrat n'en hérite pas.

Les corrections avec dénominateur nul, la normalisation absente, les variables de transparence et justice non opérationnalisées, l'ambiguïté du signe de certaines expressions et l'interprétation du biais résiduel sont **préservées comme telles** ; aucune epsilon-régularisation ou politique d'exclusion automatique n'est introduite.

## 5. Observabilité scientifique des transformations

### 5.1. Distinguer les dimensions mesurées des objets fondamentaux

Le chapitre 23 décrit cinq **axes d'observation de transformation** : **maîtrise technique, intégrité éthique, intelligence contextuelle, cohérence comportementale et capacité de transmission**. Ce sont des perspectives d'examen, **pas cinq objets TL supplémentaires**, pas une décomposition de remplacement des huit objets et pas un schéma public de cinq scores obligatoires.

Le chapitre 24 propose des indicateurs techniques et des outils d'observation de trajectoires (séries temporelles, visualisations, comparaisons, tests de transfert, etc.). Ces outils peuvent rendre une situation observable ; ils **ne construisent pas automatiquement** l'état théorique du Disciple ni la géométrie nécessaire à une dérivée ou une distance scientifique.

**RO-09 — Manifestations et acquis distincts.** Une manifestation de Compétence, une prédiction, une action enregistrée, une réponse à un test ou un artefact sont des observations. Leur qualification comme Compétence, Capacité, Vertu, Valeur, Expérience vécue, transformation scientifique ou reconnaissance dépend de leurs critères et relations propres.

Le **Disciple n'est pas obligatoirement un modèle**, et l'observation peut être numérique, symbolique, relationnelle, issue d'un environnement ou partiellement inaccessible. Les schèmes internes, même distribués, ne deviennent ni une entrée obligatoire ni un score scientifique observable par principe.

### 5.2. Chaîne informationnelle des examens

Réemployer la structure ER (IV-01 à IV-08), avec les responsabilités suivantes **sans nouvel objet scientifique ni modèle de base de données imposé** :

| Information | Rôle dans un examen |
| --- | --- |
| **Sujet et portée** | Instance de Disciple, relation, Communauté, Branche, Tradition, ressource ou travail examiné ; population et contexte utiles |
| **Référence temporelle** | Situation, révision, période, conditions de comparaison et éventuelle trajectoire effectivement définie |
| **Observation et provenance** | Source, protocole, échantillon ou contexte d'obtention, représentation, incertitude ou lacunes accessibles |
| **Opération** | Contrat TLC-FC identifié, statut d'exécution, version/snapshot, opérandes, préconditions et providers concernés |
| **Résultat et portée** | Valeur, verdict contractuel, résultat partiel, indisponibilité ou singularité structurée et ses justifications |
| **Suite éventuelle** | Références vers diagnostic, décision, intervention, réexamen et effets observés, sans effet de bord implicite |

**RO-10 — Trajectoires contextualisées.** Une série de mesures ne devient une trajectoire scientifique dans l'espace des états TL que si les états, mesures, références et opérations nécessaires sont admissibles. Les comparaisons longitudinales conservent la version des conditions examinées et peuvent coexister avec les activités en cours. Horodatages, epochs d'entraînement et profondeur de graphe ne définissent ni les dérivées scientifiques du chapitre 24 ni la progression d'une Génération.

**RO-11 — Résultats incomplets ou contradictoires.** Conserver les avis des Maîtres, pairs, Disciples et Communautés ainsi que leurs contextes et limites ; ne pas créer de `score_total`, moyenne, décision ou preuve de progression en l'absence de contrat d'agrégation applicable. Un résultat technique favorable ne suffit jamais à reconnaître la transformation du Disciple ou le développement de la Tradition.

### 5.3. Lien avec la Mission et la comparaison expérimentale

La Mission conserve sa définition computationnelle et sa Portée. Un résultat de régression sur les prix de parcelles, par exemple, documente d'abord la qualité d'un travail et de ses observations. Il peut contribuer à examiner une Compétence, une régulation ou la robustesse du système **si les contrats et observations supplémentaires le permettent**.

**RO-12 — Observations conjointes, conclusions séparées.** Les protocoles d'expérimentation doivent pouvoir comparer qualité des travaux, robustesse en contexte, écarts entre situations et fonctionnement TL. Les bénéfices espérés (généralisation, robustesse, équité, faible volume de données) restent **des hypothèses à éprouver**, pas des performances démontrées par la création de tllib ou l'existence d'une Tradition.

## 6. Scénario commun : Mission immobilière à Lubumbashi

Un système S0 poursuit une Mission ouverte concernant l'étude de parcelles. M0 mobilise un **Principe de monotonie conditionnelle** du prix en fonction de la superficie, dans son domaine admissible. D0 et D1 réalisent des Pratiques distinctes ou adaptées ; une Communauté C0 participe aux relations et examens applicables. Le modèle de prédiction et les participants sont **distincts**.

| Événement observé | Examen envisagé | Attribution interdite |
| --- | --- | --- |
| Un algorithme prédit de façon stable après suppression d'une valeur aberrante | Test technique de stabilité/robustesse du travail | Robustesse systémique TL ou Compétence de D0 automatiquement démontrée |
| Les observations changent de quartier ou de période | Comparaison contextuelle, test de transfert, éventuelle adaptation d'une Pratique | Nouvelle Mission ou nouvelle Tradition par changement de source |
| Les résultats se dégradent dans une zone de la Portée | Analyse technique locale, examen d'équité adapté si définition du cas disponible | Biais TL caractérisé sans mesure ni contexte |
| M0 et un autre Maître fournissent des appréciations contradictoires | Évaluations multi-sources et pluralité ; preuve de désaccord conservée | Moyenne ou vote automatiquement reconnus |
| D0 montre un comportement reproductible sur plusieurs contextes | Manifestations d'une éventuelle Compétence avec limites de portée | Validation scientifique et statut de Maître-relais automatiques |
| Un nouveau Principe ou une Pratique est proposé(e) par D1 | Transformation et contribution suivies selon étude B | Intégration à la Tradition par présence dans les fichiers |
| Un diagnostic conduit à une correction proposée | Réemploi d'ER et de C2 ; action, autorisation et effets séparés | Correction appliquée par le seul résultat numérique |
| Une cohorte synthétique est utilisée pour explorer des hypothèses | Simulation informatique explicitement qualifiée et distincte d'un système TL réel | Preuve de maturation de Disciples réels ou de résilience d'une Tradition |

Le scénario utilise une régression pour **éprouver les frontières**, sans borner TL aux modèles ML/DL, à une fonction de perte, aux PINNs ou à la contrainte de monotonie.

## 7. Frontières contractuelles vérifiées

L'inventaire du snapshot `tllib-specs/main` consulté contient :

| Domaine | Fonctionnalités | `executable` | `conditionally_executable` | `structural_only` |
| --- | ---: | ---: | ---: | ---: |
| **20 — Robustesse** | 35 | 1 | 22 | 12 |
| **21 — Équité** | 18 | 1 | 12 | 5 |

Ces statuts sont **ceux des contrats publiés**, non une affirmation d'exécution dans le code de `tllib`.

| Contrat représentatif | Ce qui est permis | Limite explicite |
| --- | --- | --- |
| `TLC-FC-20-ROBUSTNESS-001`, `002`, `006`, `024` | Décrire les formes de robustesse et préserver deux ambiguïtés | Aucune correspondance 4↔8 ni définition structurelle unique fabriquée |
| `TLC-FC-20-ROBUSTNESS-027` | Calcul d'adaptabilité à partir d'espérances, distances, fidélité et alignement fournis | Pas d'estimateur, de normalisation ni de correction de signe inventés |
| `TLC-FC-20-ROBUSTNESS-032` | Examen conditionnel de stabilité avec spectre fourni | Pas de point fixe, Jacobien ou preuve universelle construits |
| `TLC-FC-20-ROBUSTNESS-034` | Prédicat du seuil de santé issu de la source | Ne pas en faire une métrique de robustesse générale |
| `TLC-FC-20-ROBUSTNESS-035` | Expression de résilience avec opérandes fournis | Pas de simulation/gradient/norme implicites ; singularités conservées |
| `TLC-FC-21-FAIRNESS-001` | Expression procédurale conditionnelle | Ni catégories ni bornage `[0,1]` inventés |
| `TLC-FC-21-FAIRNESS-004` | Expression conditionnelle de correction de décision | Dénominateur nul = erreur structurée ; pas de mutation implicite |
| `TLC-FC-21-FAIRNESS-008` | Objectif structurel de pluralité des Maîtres | Pas d'`argmax`, de poids ou de choix politique fabriqués |
| `TLC-FC-21-FAIRNESS-012` | Examen de contrainte éthique avec termes fournis | Pas de dérivée/gradient/contrainte par défaut |
| `TLC-FC-21-FAIRNESS-017` | Prédicat strict d'équité contextuelle `> 0.6` | Valeur source non généralisée ni présentée comme calibrée |
| `TLC-FC-21-FAIRNESS-018` | Garde de non-invention scientifique | Pas de politique générale d'équité inférée du domaine |

Des limites transversales doivent rester visibles : mesures non opérationnalisées, normes et projections non construites, facteurs de biais non calibrés, écarts conceptuels entre plusieurs expressions, théorèmes aux hypothèses non établies. **Ne pas corriger la source silencieusement.**

Le chapitre 23 présente **cinq** axes majeurs d'observation ; le chapitre 24 évoque, pour des **cohortes synthétiques**, des profils dans **douze dimensions**. Ce rapprochement n'autorise ni identification automatique des deux décompositions ni création de douze champs scientifiques. La conception des simulateurs de cohortes synthétiques relève du **groupe 2 (composition et simulation)** ; les questions de calibration des observations et seuils seront reprises au **groupe 3**.

## 8. Raccordement à l'architecture réelle de tllib

Le [contrat produit V1](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) et l'[architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) imposent un **moteur scientifique C++20 unique**, les API C++/Python sur le même runtime et des providers explicites. Le snapshot contractuel est épinglé sans lecture normative du dépôt `tllib-specs` au runtime.

| Responsabilité produit | Réemploi visé | Non-décision |
| --- | --- | --- |
| Demander un examen | Runtime/registry, feature ID, contexte d'exécution, providers explicitement résolus | Pas de service parallèle de « scoring TL » |
| Obtenir les opérandes | Ressources du système et fournisseurs compatibles avec le contrat | Pas de constructeur universel de biais, éthique, espace d'états ou géométrie |
| Calculer les expressions permises | Moteur C++20 et bibliothèques numériques éprouvées (BLAS/LAPACK, NumPy, etc.) selon le besoin | Pas de redéveloppement des méthodes générales ou dépendance à PINN/DL |
| Conserver observations et références | Gestion d'instances, activités, preuves et stockage retenu | Pas d'« Observabilité » comme neuvième objet TL ou base centrale imposée |
| Réaliser une intervention | Relations et mécanismes ER existants, publication cohérente et réconciliation externe | Pas de mutation automatique par un calcul |
| Consulter/porter les examens | API C++/Python et périmètre `.tl` si pertinent | Pas de sérialisation, dashboard ou schéma obligatoire figés avant le code |

Ce document ne définit pas de nouvelle API, de type scientifique public, d'instrumentation obligatoire ni de régime de surveillance. Les modalités d'accès, de conservation et de partage des observations restent proportionnées au cas et aux conditions pertinentes ; toute information indisponible ou non admissible doit rester telle quelle.

## 9. Tests d'acceptation à préparer — non exécutés

| Cas | Situation | Attendu |
| --- | --- | --- |
| RO-T01 | Robustesse à quatre composantes puis expression à huit composantes | Représentations distinctes ; aucune conversion implicite |
| RO-T02 | Deux définitions structurelles utilisées | Méthodes et résultats identifiables séparément |
| RO-T03 | Provider de fidélité ou Contexte absent | Indisponibilité scientifique explicite, pas de score fabriqué |
| RO-T04 | Seuil contractuel `20-034` évalué | Résultat limité à son prédicat, sans certification globale |
| RO-T05 | Valeur exactement `0.6` pour `21-017` | Prédicat strict faux, sans ajustement |
| RO-T06 | Expression procédurale `21-001` hors `[0,1]` | Valeur conservée, aucun clamp |
| RO-T07 | Correction `21-004` à dénominateur nul | Erreur structurée, pas d'epsilon implicite |
| RO-T08 | Deux Maîtres expriment des évaluations divergentes | Provenance conservée, pas d'agrégateur ni de reconnaissance fabriqués |
| RO-T09 | Écart technique entre contextes immobiliers | Mesure limitée à sa portée, pas de biais TL qualifié automatiquement |
| RO-T10 | Modèle stable sous perturbation, Disciple non évalué | Aucune Compétence ou transformation scientifique inventée |
| RO-T11 | Série d'epochs disponible sans états TL compatibles | Aucune trajectoire scientifique ni dérivée TL fabriquée |
| RO-T12 | Indicateur d'observation absent | Pas de zéro ni d'évaluation totale supposée |
| RO-T13 | Observation utilisée par plusieurs examens | Origine commune, évaluations distinctes, pas de preuve artificiellement dupliquée |
| RO-T14 | Diagnostic de biais favorable suivi d'une intervention technique | Correction appliquée et effet scientifique constaté séparément |
| RO-T15 | Cohorte virtuelle simulée avec résultats favorables | Aucun Disciple réel, apprentissage TL ni Tradition déclarés par la simulation |
| RO-T16 | Même contrat appelé via C++ et Python | Mêmes préconditions, diagnostics, statuts et calcul scientifique |

Les cas sur des contrats `structural_only` doivent tester l'**absence de fausse exécution** plutôt que produire des nombres attendus.

## 10. Décisions consolidées, limites et suite

| Décision | Orientation de conception |
| --- | --- |
| **RO-01** | Dimensions/expressions de robustesse conservées sans métrique unificatrice inventée |
| **RO-02** | Perturbations, références et effets explicitement contextualisés |
| **RO-03** | Examens systémiques fondés sur les mêmes instances et provenances que Relations/ER |
| **RO-04** | Hypothèses théoriques distinctes des garanties effectivement démontrées |
| **RO-05** | Disparités examinées à leur portée ; catégories et mesures jamais fabriquées |
| **RO-06** | Pluralité des avis sans agrégation ou autorité automatique |
| **RO-07** | Mesure de biais, décision, intervention et effet distincts |
| **RO-08** | Seuils, singularités et limites scientifiques conservés exactement |
| **RO-09** | Manifestations observées distinctes des acquis et propriétés TL |
| **RO-10** | Trajectoires scientifiques conditionnées par leurs espaces et opérandes |
| **RO-11** | Résultats incomplets ou contradictoires conservés sans score total implicite |
| **RO-12** | Observation des résultats des travaux et du système TL conjointement, sans attribution causale automatique |

**Non-décisions :** pas de nouvel objet « indicateur », « métrique », « robustesse » ou « biais » ; pas de quatrième entité ; pas de score global TL, de garantie de robustesse absolue, de discrimination corrigée par principe, de seuil universel, de procédure de conseil/vote, d'estimation implicite des sources d'équité, de schéma de collecte uniforme, ni de simulateur de cohortes dans cette étude.

**Clôture de conception du groupe 1 :** les responsabilités de représentation, calcul conditionnel, observation et examen sont raccordées à la théorie et aux études antérieures. Le travail d'implémentation dépendra des fonctionnalités réelles du snapshot et des interfaces existantes de `tllib` ; la validation scientifique et les bénéfices expérimentaux restent à établir.

**Suite dans le programme de couverture :** groupe 2 — **interactions transversales, composition et simulation** (dont les cohortes synthétiques), puis groupe 3 — **fonctionnement à faibles ressources et calibration**. Le groupe 2 ne devra pas recréer l'ER, la Cascade ou les représentations traitées ici.
