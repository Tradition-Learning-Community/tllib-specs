# Génération et propagation générationnelle — appartenance et réalisation

**Première passe critique, groupe 04 — 4 décembre 2026.** Design au commit `5f164e22cb71c192a01cad082f652ed55f3c6e9e`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Sources : [design](../../conception/structures/GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/29-generational-propagation/generational-propagation.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/generational-propagation/catalog.json), 28 contract.json (objectifs de toutes les opérations, lecture ciblée des contraintes) et statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode](../README.md), [entités](../entities/README.md), [objets](../objects/README.md), [relations](../relations/RELATIONS_30.md). Les manuscrits ne sont pas relus intégralement dans cette passe; les références théoriques sont celles des études de conception et des fichiers mathématiques examinés. Les propositions sont à valider, non des modifications des contrats.

## 1. Travail à réaliser

Distinguer appartenance générationnelle, filiation, reconnaissance du transmetteur, Cohorte, branche, École et Tradition. Le design G-D1–G-D8 propose des configurations contextualisées, parfois recouvrantes, dans la continuité d'une Tradition; il ne définit pas un opérateur universel de reconnaissance automatique. La filiation est un fait de transmission, pas la profondeur d'un arbre ni le numéro d'une epoch. Une Mission peut rester inchangée, alors que ses contenus et formes de transmission évoluent.

Une réalisation opérationnelle peut commencer par représenter et consulter les affiliations et filiations connues, puis exploiter des règles d'examen explicites et contextualisées quand elles existent. Pas besoin d'attendre la découverte automatique de générations pour transmettre entre participants. La déclaration, l'observation et la qualification ne sont pas identiques. Un même participant peut contribuer à des configurations distinctes; aucune partition exclusive imposée.

## 2. Déclinaisons utiles

| Besoin | Réalisation candidate | Limites et vérifications |
|---|---|---|
| Appartenance et coexistence | Associations plusieurs-à-plusieurs entre participants, Tradition et configurations; référence aux preuves et révisions | Réutiliser gestion d'instances et relations. Pas d'intervalle obligatoire, pas d'ordre total; les noms G1/G2 ne sont pas une mesure. |
| Filiation et graphe G_t | Vue orientée des transmetteurs reconnus, arcs de formation, qualité dans [0,1]; multi-prédécesseurs | Ne pas dupliquer l'identité des acteurs; le graphe peut omettre des Disciples. Distinguer G_t, graphe temporel de lignée G_L et graphe doctrinal. |
| Reconnaissance secondaire T3 | Composition de prédicats : agrégation Compétences, Vertu de transmission, comparaison Valeurs, mesure Pratique, fidélité; preuves sociales | Réutiliser fonctions, normes, comparateurs, règles de conjonction; opérandes et seuils contextualisés; qualification communautaire distincte, pas de passage automatique par score. |
| Mutation constructive/destructive, enveloppe | Prédicats sur distance, amélioration, Valeur, contexte et seuils fournis | Comparaisons et logique ordinaires; 006 contient AND AND (OR), ne pas la remplacer. Une mutation peut ne satisfaire aucun des deux prédicats. Pas de J automatiquement importé du domaine 28. |
| Qualité de réplication | Réduction sur noyau fini explicitement fourni, poids, écarts et décroissance; vérification des dénominateurs | 009 conserve cardinal et facteur temporel; utiliser calcul vectoriel ou somme. Si noyau continu, une quadrature avec mesure choisie peut être étudiée comme autre réalisation, pas réparation implicite de 009. |
| Érosion et correction | Exponentielle sur modèle défini, opérateur de correction fourni et contrôle des deux inégalités | La projection et distance requièrent des espaces comparables; comparer avant/après, pas un algorithme universel de correction. |
| Densité, reproduction, classification | Comptage des sommets/arcs pertinents, ratio avec garde et comparaison à 1 | Calcul simple. Dénominateur de densité suppose convention de graphe orienté sans boucle ni parallèles pour interprétation [0,1]; clarifier projection, ne pas changer 020. Reproduction compte nouveaux transmetteurs distincts, pas nombre de sessions. |
| Taux critique et diversification | Variance/espérance fournies, fonction f, maximum de distances et comparaison | Pas de garantie d'immortalité ou extinction à partir du ratio. École et branche restent distinctes. |
| Évolution de contenus sur lignée | Mise à jour par événements de transmission et, si modèle numérique défini, opérateurs de voisinage, mentor, bruit et contexte | Réutiliser dynamique de Cascade-047; mêmes termes visibles ne prouvent pas identité des contrats. Pas de bruit imposé. |

### 2.1 Des solutions raisonnables même avant définition complète

L'appartenance générationnelle peut être gérée par références et examen des contributions, propriétés et relations de transmission, sans réduire les huit objets à huit nombres. Une procédure de comparaison peut composer les vérifications propres aux objets, conserver les preuves et désaccords, puis accepter une décision de l'autorité applicable. Des méthodes de clustering ou de détection de ruptures (scikit-learn ou autre outil externe) peuvent aider à proposer des configurations à partir d'observables définis; une partition numérique n'est pas une preuve de Génération. Étudier ensuite les propriétés nécessaires à la reconnaissance et les tests qui les rendent défendables. Ne pas créer un algorithme obligatoire d'appartenance en se basant uniquement sur la profondeur de filiation.

Le taux Q_rep a un comportement à examiner: si chaque delta=0, les poids tous égaux à 1 et lambda>0, Q_rep(t)=exp(-lambda t), donc la qualité diminue malgré une réplication exacte. Distinguer perte de fidélité et vieillissement éventuel; proposer une révision de la directive si la décroissance ne sert pas le comportement recherché. Le d utilisé comme constante de génération dans une loi d'érosion dépend de Q_rep(t) : une approximation par intervalles avec d constant localement est une piste, avec erreur et hypothèses à examiner, pas équivalence à l'expression source. Le ratio R(t) n'établit pas à lui seul le devenir d'une Tradition.

Exemple de test analytique proposé : trois transmetteurs reconnus et trois arcs distincts sans boucle (M0->M1, M0->M2, M1->M2), densité 3/(3×2)=0,5; M2 a deux prédécesseurs. La densité ne prouve aucune appartenance générationnelle. Avec trois transmetteurs à t et deux nouveaux transmetteurs distincts sur l'intervalle, R=2/3, classification source déclin. Ne pas déduire cessation d'une Tradition, ni nouvelle Génération de ces deux qualifications. Aucun test effectué.

## 3. Contrats (28)

Préfixe TLC-FC-29-GENERATIONAL-PROPAGATION-. S=structural_only, E=executable, C=conditionally_executable.

| IDs | Statuts | Travail |
|---|---|---|
| 001 | C | Prédicat T3, conditions et termes fournis |
| 002–004 | S | Preuves sociales; équation de variation; terme stochastique non généré |
| 005–007 | C | Prédicats mutation constructive/destructive et enveloppe |
| 008 | S | Identité source-locale dJ/dx |
| 009 | C | Réduction Q_rep sur noyau fini |
| 010–011 | E | Gardes cardinal non nul et delta_x_max non nul |
| 012–013 | S | Facteur exp(-lambda t), approximation d'érosion |
| 014 | C | Calcul d à partir des opérandes |
| 015 | S | Incohérence d variable/constant |
| 016 | C | Deux inégalités strictes du résultat correctif |
| 017–019 | S | Pas d'algorithme R_correctif; efficacité fournie; propriété de G_t |
| 020 | E | Densité, cardinal >=2 |
| 021 | S | Connexité faible/forte non tranchée |
| 022–023 | E | Ratio reproduction, garde et comparaison à 1 |
| 024 | C | R_c, valeurs finales fournies |
| 025 | S | Affirmation probabiliste non opérationnelle |
| 026 | C | Maximum de distances < delta_rupture |
| 027–028 | S | Écoles/diversité et frontières de providers |

Total 14 S/5 E/9 C. Les gardes 010–011 sont des validations ordinaires réutilisables; ne pas les transformer en services métier séparés simplement parce qu'elles portent des FeatureId. Les prédicats 005–007, 016, 026 et le seuil 001 se composent de fonctions communes; préserver leurs logiques et domaines propres. Les contrats n'établissent pas de service transversal de reconnaissance générationnelle; le produit doit couvrir le besoin en s'appuyant sur le design. Proposer les évolutions nécessaires au moment de la consolidation, pas un nouveau catalogue de descripteurs.

## 4. Appartenance et dépendances

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Affiliations, identité, filiations, conditions TL de transmission et adaptation; compositions scientifiques des ratios et prédicats; mutualiser gardes et références. |
| 02 Runtime | Examiner et exécuter activités de transmission, solliciter termes externes, gérer effets, qualification et continuité sans scheduler par génération. |
| 03 Python | Manipulation des configurations, consultation des preuves, composition des propriétés, analyses externes; pas de moteur natif dupliqué. |
| 04 Data | Graphes orientés et vues, temps, références aux contenus, données numériques, provenance des observations et espaces comparables. |
| 05 Conformance | Gardes, prédicats exacts, affiliations distinctes, multi-filiation, test du noyau fini, évolution et limites des approximations. |
| 06 Performance | Coût des parcours, index temporels, agrégats sur noyau et évaluations répétées; pas de recalcul global par événement sans besoin. |
| 07 Build | Réutiliser chaîne native/Python; outils de graphe et estimation optionnels. |
| 08 DX | Exemples de relais, coexistence de générations, branches, affiliation révisable, distinction propagation et reconnaissance. |

Dépendances de design : entités et huit objets, relations, Cohorte, Cascade, Tradition, mémoire/temps, évaluation-régulation et transmission secondaire (domaine 34 à traiter ultérieurement). Ne pas transformer une relation documentaire en prérequis de compilation. Cas : deux lignées et une configuration commune, M2 multi-prédécesseurs, départ, temps nul, écart nul, delta_max=0, noyau continu, R=1, correction qui améliore une seule des deux conditions, mutation ni constructive ni destructive. Aucun test réalisé.
