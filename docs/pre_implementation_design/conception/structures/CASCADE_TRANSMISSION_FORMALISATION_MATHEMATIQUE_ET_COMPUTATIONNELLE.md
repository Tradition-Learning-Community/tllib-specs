# Cascade de transmission — conception pré-implémentation pour `tllib`

**Statut :** note de design non normative, 1er décembre 2026. Aucun code ni test scientifique modifié ou exécuté.  
**Périmètre :** ce que la Cascade apporte **au-delà** des études [Cohorte](COHORTE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md) et [Génération](GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md).  
**Autorité :** *TraditionLearning.pdf*, chapitre 3.15, et [domaine scientifique 17](../../../../maths/17-cascade-transmission/cascade-transmission-system.md). Les équations, axiomes, théorèmes, seuils et métriques restent dans cette source et ses handoffs, sans recopies ni corrections ici.

## 1. Rôle propre de la Cascade

La Cohorte structure les relations entre Disciples ; l'étude Génération prépare la représentation d'appartenances dans la continuité d'une Tradition. **La Cascade traite le mécanisme par lequel un contenu vivant se transmet, se ramifie, se préserve, s'adapte et se régule** entre acteurs et branches. Elle ne se confond ni avec la Tradition, ni avec une lignée, ni avec un pipeline d'entraînement.

La référence mathématique définit un **12-uplet** :
`(graphe de lignée, graphe doctrinal, filiation, préservation, régulation, conseil des anciens, adaptation, seuils critiques, mesures, environnement, temporalité, Valeurs fondatrices)`.

**Décision de design CT-1 :** conserver les références vers ces composantes sans obliger le développeur à les renseigner toutes lors de la constitution du système. Un descriptif partiel n'est pas une Cascade scientifiquement qualifiée.

## 2. Éléments propres à représenter dans tllib

| Mécanisme | Responsabilité computationnelle envisagée | Ne pas inférer |
| --- | --- | --- |
| **Graphe doctrinal** | Représenter séparément les affinités et divergences entre branches, en plus du graphe de filiation déjà étudié | Une proximité de graphe ne signifie pas même Cohorte, Génération ou Tradition |
| **Ramification** | Référencer une proposition de branche, sa provenance, ses contenus et les preuves d'admissibilité disponibles | Nouveau Maître ou nouvelle Pratique ≠ branche validée |
| **Fusion** | Conserver les branches concernées, les relations, décisions et éléments de justification | Réunion informatique de listes ≠ fusion scientifique |
| **Préservation et adaptation** | Relier contenus transmis, noyau invariant, enveloppe d'adaptation, évolutions et preuves de fidélité | Une copie de poids ou un hash identique ≠ continuité scientifique |
| **Régulation collective** | Rattacher observations et évaluations aux corrections de contenus et relations | Une correction déclarée ≠ résultat scientifiquement constaté |
| **Conseil des anciens et légitimité** | Conserver les acteurs ou instances concernés et les références aux décisions applicables | Une liste de membres ≠ validation légitime |
| **Dynamique couplée** | Distinguer représentations des équations, opérandes et capacités d'exécution | Aucun simulateur autonome sans contrat exécutable |
| **Métriques de santé** | Associer résultats, sources, préconditions, providers et diagnostics aux six métriques de la théorie | Aucun score ni seuil par défaut |

**Raccord communautaire.** Réutiliser la conception du [Conseil des anciens dans la Communauté, §5.3](../entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md) pour les consultations, la légitimité et les décisions. La Cascade référence l'instance concernée et les actes pertinents pour la préservation, l'adaptation, les divergences et l'accompagnement des relais ; elle ne constitue pas un second conseil ni une autorité automatique sur toutes les branches. Le [parcours de transmission secondaire](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md) précise le passage au Maître-relais. Les supports hérités peuvent faciliter une nouvelle Cascade sans que leur transfert constitue à lui seul une nouvelle filiation.

La [conception opérationnelle des instances, §5.4](../entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md) complète ce raccord : consultations ciblées, soutien entre générations sans nouvelle filiation, références aux acteurs, moyens et décisions du Conseil. Le feature `TLC-FC-17-CASCADE-TRANSMISSION-036` demeure structurel ; une consultation enregistrée ou réalisée n'est pas son exécution scientifique.

**CT-2 — Préserver les distinctions scientifiques.** Les deux graphes ont des rôles différents ; la filiation ne détermine pas l'appartenance générationnelle ; la qualification d'un Disciple comme transmetteur reste soumise aux contrats existants. Une ramification n'est pas automatiquement une nouvelle Génération.

**CT-3 — Réutiliser plutôt que dupliquer.** Les identités Maître/Disciple/Communauté, instances des huit objets, Cohortes, Générations, références de Mission, acquis et relations restent portées par les structures communes du système TL. La Cascade ne conserve que les liens et données qui lui sont propres.

## 3. Frontière entre représentation et exécution

Le [registre du domaine 17](../../../../registry/domain-progress/cascade-transmission/feature-inventory.yaml) comporte **64 fonctionnalités** : **52 `structural_only`**, **12 `conditionally_executable`**, **0 `executable`** directement.

La source décrit cinq axiomes, quatre familles d'opérateurs (ramification, fusion, préservation, régulation), trois théorèmes, un système dynamique couplé et six métriques de santé. **Ce catalogue scientifique ne correspond pas à autant de fonctions déjà exécutables.** Il faut consulter le handoff `TLC-FC-17-CASCADE-TRANSMISSION-...` concerné avant chaque réalisation.

Pour `tllib`, appliquer la séparation suivante :
- **structurel** : conserver identité, références, contraintes, provenance et lacunes connues ;
- **conditionnel** : exécuter uniquement si les opérandes, préconditions et providers explicitement requis sont disponibles ;
- **scientifiquement non construit** : ne pas fabriquer d'opérateur ou de valeur pour combler l'absence de définition.

La source signale notamment des symboles surchargés, des dérivées et opérations sur graphes non construites, et des distances, projections ou seuils non définis. Ces réservations sont à conserver, non à résoudre implicitement en C++.

## 4. Représentation minimale à intégrer à la fondation existante

Au niveau conceptuel, il suffit de prévoir les **références typées et traçables** suivantes, sans créer une nouvelle API obligatoire :

| Références | Utilité |
| --- | --- |
| Système TL, Tradition, snapshot contractuel | Portée et provenance |
| Graphe de lignée / graphe doctrinal distincts | Structure de propagation et de divergence |
| Branches, opérations de ramification et de fusion | Évolution observable des relations |
| Noyau, adaptations, évaluations et décisions | Conservation et transformation justifiables |
| Conseil et mécanismes de régulation | Autorité et provenance des interventions |
| Opérandes, providers, métriques, diagnostics | Exécution conditionnelle ou absence explicitée |
| Historique des transmissions et modifications | Mémoire et réexamen sans effacer l'origine |

La sérialisation et les types C++/Python définitifs dépendront du code réel et des contrats partagés de `tllib`. **Il n'est pas nécessaire de dupliquer les données déjà représentées par les études Cohorte, Génération, Entités et Objets.**

## 5. Vérifications ciblées à prévoir (non exécutées)

| Cas | Attendu |
| --- | --- |
| Une filiation existe sans graphe doctrinal disponible | Représentation partielle, aucun graphe doctrinal inventé |
| D0 devient Maître-relais | Aucune branche ou Génération créée automatiquement |
| Une branche diverge sans preuve d'admissibilité | Ramification non déclarée scientifiquement accomplie |
| Deux branches fusionnent leurs identifiants informatiques | Aucune fusion scientifique inférée |
| Une transformation de contenu est observée sans preuve de préservation | Ne pas attester le maintien du noyau invariant |
| Un mécanisme `structural_only` est demandé à l'exécution | Diagnostic conforme au handoff, aucun faux calcul |
| Une métrique conditionnelle manque d'opérandes ou de provider | Résultat indisponible, pas de score fabriqué |
| Cohortes et générations se chevauchent dans une Cascade | Affiliations et graphes restent distincts |

## 6. Décision et limite actuelle

**À retenir :** la Cascade apporte principalement **le graphe doctrinal, les opérations de ramification et fusion, les mécanismes de préservation/adaptation et de régulation collective**, ainsi que leur articulation dans le système dynamique prévu par la théorie.

**À ne pas redocumenter :** définitions détaillées des Entités et Objets, quintuplet de Cohorte, reconnaissance générationnelle, équations complètes des opérateurs, démonstrations et métriques déjà publiées.

**À qualifier au moment de l'implémentation :** réemploi des types, graphes, contrats et providers réellement présents dans `tllib` ; couverture feature par feature des handoffs du domaine 17 ; tests C++/Python correspondants. Cette note n'autorise pas à transformer un descripteur théorique en algorithme scientifique non spécifié.
