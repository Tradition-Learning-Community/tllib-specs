# Institutionnalisation — appartenance et réalisation

**Première passe critique, groupe 08 — 4 décembre 2026.** [Design A–B–C](../../conception/TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `9e1577b128a88714b2341d66be2b9c51e9e9ed8c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/31-institutionalization/institutionalization.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/institutionalization/catalog.json), 37 contract.json examinés par objectifs (interdictions également consultées pour EXPANSION-001–015); statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Les manuscrits ne sont pas relus directement dans cette passe. Les solutions sont candidates, les contre-exemples analytiques ne sont pas des tests exécutés. Pas de modification normative.

## 1. Fonctionnement à obtenir

L'institutionnalisation organise la stabilisation et la transmission de contenus, Pratiques, règles, rôles et curricula, tout en examinant les risques de rigidité/capture. Ne pas créer un système administratif global ni de quatrième entité. Canon, corpus, Livre sacré, règles et Tradition sont distincts. Les rôles institutionnels ouverts ne remplacent pas Maître/Disciple/Communauté; leurs responsabilités et conditions sont contextualisées. Les termes source de dogme/orthodoxie concernent les propriétés de la Tradition; ils n'autorisent pas un classificateur universel de personnes ni une exclusion automatique.

| Besoin | Réalisation candidate | Limite |
|---|---|---|
| Codification de Message | Transformation vers une expression, fonction ou texte; comparer propriétés du noyau; éventuellement optimisation sur ensemble défini | Texte de référence facultatif non construit dans l'objectif actuel; pas de codeur universel |
| Pratique codifiée | Référence à procédure, séquence d'actions ou graphe de dépendances; grammaire si nécessaire et fournie | Ne pas transformer toute Pratique en séquence fixe |
| Curriculum | DAG de jalons/prérequis et objectifs référencés, parcours permis | Réutiliser algorithmes de graphe et activités; pas de phases/générations synchronisées |
| Canon | Filtre de candidats sur authenticité et seuil fournis; décision et intégration distinctes | Authenticité non déduite d'un hash, d'un score modèle ou d'une signature seule |
| Propriétés essentielles | Référence aux invariants, projection et distance définies; maximum de violations ou constats distincts | Gardes d'ensemble vide et compatibilité; ne pas assimiler diagnostic et exclusion |
| Rôles | Associations acteurs/rôles, conditions sur Compétences, Valeurs, Vertus, décisions et preuves | Pas de nouvel IAM scientifique arbitraire ni rôle imposé à tous |
| Rigidité et autorité | Comptages, taux, agrégation et Gini si domaine valide | Réutiliser statistiques et ER; concentration n'est pas une preuve de capture |
| Réforme | Examiner une proposition sur conditions et effets, puis intervention autorisée | Pas d'algorithme de réforme universel ni déclenchement sur un seul indice |

## 2. Réalisations et simplifications

Un DAG de prérequis peut être représenté par collections de relations et soumis à détection de cycle, parcours topologique et consultation des jalons disponibles. Réutiliser algorithmes standard (p. ex. NetworkX pour vue Python ou Boost.Graph selon architecture). Un prérequis peut conditionner une activité spécifique, sans imposer à tous les Disciples le même parcours. Les objectifs sur huit dimensions ne sont pas huit scores obligatoires. Mesures de réussite et temps de maîtrise exigent protocoles de population et reconnaissance.

Pour la codification, si le besoin est de préserver une propriété, une transformation fournie et un test de cette propriété peuvent être plus simples que l'argmin de 001. Pour un ensemble fini de candidats, comparer l'objectif lorsqu'il est défini, ou filtrer ceux qui satisfont des contraintes pertinentes. Sans texte de référence, ne pas lui substituer zéro; proposer un objectif distinct ou une contrainte selon l'usage. Le fait de réduire les variations ne suffit pas à prouver une rigidification; observer le comportement dans plusieurs contextes.

Le calcul G_A est un Gini sur valeurs d'autorité fournies. Sous hypothèses d'autorités non négatives et somme positive, en triant a_1<=...<=a_n, on obtient G_A=(sum_i (2i-n-1)*a_i)/(n*sum_i a_i), équivalent à la double somme publiée. Cette réalisation évite O(n²) paires, O(n log n) par tri. Exemple [0,1] donne 0,5, [1,1] donne 0. Comparer à oracle double somme; ne pas utiliser cette formule pour des valeurs non comparables ou pour qualifier scientifiquement l'autorité. Si besoin réel = simple comparaison de contributions et décisions, pas de Gini obligatoire.

B=N_rules/tau_adapt : la signification du dénominateur est déterminante. Avec taux d'adaptation positif, moins d'adaptation => B plus grand; avec délai, le comportement est inverse. Ne pas réutiliser automatiquement le produit de vitesses de 24; définir le besoin (fréquence, durée, charge), les unités et l'orientation. T_ref logarithmique requiert domaine valide et loi de croissance justifiée. Il ne doit pas programmer un calendrier de réforme par défaut. H_inst peut être négatif si B>B_max; ne pas clipper. Un indice de santé favorable n'est pas une preuve de bon fonctionnement.

Réformer en réutilisant ER : proposer un changement de règle, activité ou cadre, comparer B' et G_A' aux valeurs antérieures, examiner la préservation du noyau avec la référence d'origine, décider et observer les effets. Les trois contraintes ne construisent pas une solution. Des modifications discrètes et évaluations locales peuvent être opérationnelles indépendamment du calcul de période.

## 3. Contrats (TLC-FC-31-INSTITUTIONALIZATION-)

| IDs | Statut | Travail |
|---|---|---|
| 001–006 | S | Codification, contradiction texte référence, variation, Pratique, DAG, mesures |
| 007 | C | Filtre canon strict |
| 008–009 | S | Authenticité et référence invariants |
| 010 | C | Max de distances projetées |
| 011 | S | Gardes et limites |
| 012–013 | C | Prédicats stricts de déviation; 013 n'est pas verdict complet |
| 014–019 | S | Persistance après correction, exclusion, rôles, mapping et conditions |
| 020–021 | C | Produit scalaire >= et distance <= fournis |
| 022–024 | S | Diversité, ratio bureaucratie et conflit de convention 24 |
| 025 | C | Gini |
| 026–028 | S | Gardes, échecs et réforme comme contraintes |
| 029–030 | C | Deux diminutions strictes et préservation <= |
| 031 | S | Réforme périodique qualitative |
| 032 | C | T_ref brut |
| 033 | S | Loi de croissance absente |
| 034 | C | Santé brute |
| 035 | S | Gardes et plage non garantie |
| 036 | C | Seuil strict |
| 037 | S | Frontières de dépendances |

25 S/12 C/0 E. Le statut structurel du DAG ne signifie pas qu'un DAG est difficile à construire; il manque des règles scientifiques de composition. Les gardes et déclarations doivent être examinées pour leur utilité, plutôt que 37 classes/services. La réforme doit réutiliser ER et les relations. Le statut 31-037 confirme 04/29, 24 non résolu, pas 30, runtime vide et huit contrats partagés; distinguer cela des dépendances techniques communes.

## 4. Appartenance

01 Core/API : conditions et compositions de codification, rôles, canon et réforme, réutiliser références et prédicats; 02 Runtime : activités et modifications cohérentes, décisions et effets; 03 Python : composition de représentations, fonctions de codification et outils externes; 04 Data : séquences, graphes, règles, références, valeurs et preuves; 05 Conformance : DAG, filtre strict, oracles Gini et gardes, conditions de réforme, persistance distincte; 06 Performance : tri plutôt que double somme, graphes et index, réduire recalcul; 07 Build : outils spécialisés facultatifs selon besoin; 08 DX : exemples de curriculum flexible, canon, rôles et réforme. Dépendances : objets, relations, 29, 04, Contexte (question), ER, Tradition, Fidélité, Artefacts et Cadre pratique à approfondir. Tests : cycle, canon vide, authenticité absente, seuil exact, autorité totale nulle, T_ref hors domaine, B'>=B, préservation absente, modification sans décision. Aucun test réalisé.
