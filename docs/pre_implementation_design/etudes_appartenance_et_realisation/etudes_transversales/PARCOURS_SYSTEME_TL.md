# Consultation, complément, exécution et continuité — appartenance et réalisation

**Groupe 12, première passe critique — 4 décembre 2026.** Sources de conception : [Constitution](../../conception/parcours_systeme_tl/01_CONSTITUTION.md), [Consultation](../../conception/parcours_systeme_tl/02_CONSULTATION.md), [Complément, exécution et continuité](../../conception/parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md) au commit `e43142e64001e5700c446b736c947675cf59bdf6`. Contrats de référence : snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c` ; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Aucun nouveau domaine ou TLC-FC dénombré ; réemploi des études précédentes. Propositions non normatives, manuscrits non relus directement dans cette passe, aucun test exécuté.

## 1. Une interface fonctionnelle intégrée, pas cinq moteurs

Constituer, Consulter, Compléter, Exécuter et Continuité sont des responsabilités réutilisables et non des étapes exclusives. Elles raccordent les études scientifiques aux usages développeur et participants. Le produit doit exposer les informations et capacités réellement disponibles sans obliger le développeur à recoder les interactions ou à piloter chaque Disciple. Le runtime actuel sait dispatcher des features et providers, pas constituer à lui seul l'ensemble des instances.

| Responsabilité | Mécanisme candidat | Cas limite |
|---|---|---|
| Constituer | Situation identifiable avec associations et conditions, voir fiche Mission | Structure disponible sans opération exécutable. |
| Consulter | Vues de lecture globales, ciblées et historiques, projection/filtrage sur références | Inconnu, absent établi, inaccessible et non pertinent distincts ; aucun calcul scientifique implicite. |
| Compléter | Modification locale contrôlée d'associations, révisions et ressources, provenance et cohérence | Retrait d'usage ne détruit pas l'histoire ni les autres usages. |
| Exécuter | Même mécanisme d'activités pour demande globale, orientée travail ou ciblée | Conditions non réunies, interruption, effets externes indéterminés. |
| Continuer | Retrouver situation et ressources requises pour l'usage, réemploi de la fiche Continuité du groupe 08 | Reprise de calcul, réutilisation Tradition et transmission interne distinctes. |

## 2. Besoins techniques précis à instruire

- Gestion évolutive des références et associations, distincte de FeatureId/ScientificReference. Index et vues par système, travail, participant, CP ou relation, état historique conservé si disponible. Consultation cohérente pendant exécution : dans un modèle local, lire un snapshot de références ou vérifier la révision avant/après lecture ; si changement, réessayer la lecture dans ses limites ou rapporter portée incohérente. Ne pas imposer MVCC, base SQL ou arrêt global. Une vue agrégée n'est pas une évaluation scientifique.
- Résolution des ressources et conditions : examiner disponibilité, type, durée de vie, effets, capacités et autorité, sans supposer que le port provider opaque actuel sait tout faire. Les références externes peuvent rester externes ; un handle n'est pas une copie du modèle. Un registre gelé des algorithmes doit être distingué de l'évolution des participants et activités ; la reconfiguration de providers est un problème d'architecture à traiter explicitement.
- Composition d'activités : demande, conditions, invocation, résultat technique, observation, décision, effet autorisé et preuve sont distincts, non sept champs obligatoires. Si une condition change pendant le calcul, réexaminer au point d'application les dépendances pertinentes. Les activités sans conflit peuvent continuer. Exécution globale doit se concrétiser par des compositions de moyens et initiatives définies ; elle ne doit pas se limiter à un alias de fit() ou demander à l'utilisateur de solliciter chaque acteur. Pas d'algorithme de planification universel inventé.
- Complément : modification cohérente des relations liées, pas de remplacement silencieux de références partagées ; les droits techniques et les habilitations scientifiques sont distincts. Réutiliser les règles R-04–06, ER et Tradition.
- Continuité : le modèle, l'optimiseur, les données et les ressources d'un calcul interrompu peuvent nécessiter capture spécifique. Réutiliser les adaptateurs du groupe 08 ; ne pas imposer tout l'historique ni restauration exacte non démontrable. Une consultation de passé n'exécute rien.

Exemple de test intégré : S0 travaille en classification, D0/D1 partagent une ressource ; le développeur consulte les résultats et ajoute W2 de régression, sans reconstituer S0. Une activité échoue après effet externe possible ; la réconciliation doit précéder toute répétition. Un autre travail indépendant peut continuer. Si une transmission ultérieure est qualifiée, garder l'identité et les relations du relais. Le succès de ce parcours informatique ne prouve pas la formation d'une Tradition. Aucun API/stockage fixé. Revoir les obligations de handoff qui externalisent des opérations indispensables ou ne servent pas l'usage ; concevoir des capacités utiles avec traçabilité.
## Appartenance candidate

| Composant | Contribution |
|---|---|
| 01 Core/API C++ | Gestion des instances et compositions scientifiques, conditions et effets ; pas de classe par responsabilité. |
| 02 Runtime & Providers | Exécution et accès aux ressources, concurrence locale, réconciliation et reprise. |
| 03 Python API & Bindings | Entrées ergonomiques et consultation/composition, mêmes mécanismes que C++. |
| 04 Data & Interoperability | Références/révisions, vues, I/O, ressources et compatibilité, persistance à qualifier. |
| 05 Scientific Conformance | Tests intégrés d'usage, cohérence, refus, reprise, C++/Python et attribution. |
| 06 Performance & Optimization | Index/vues ciblés, éviter copie, mesure des coûts des activités et de la consultation. |
| 07 Build, CI & Distribution | Installation, compatibilité, CI et distribution du parcours supporté. |
| 08 DX & Documentation | Exemples complets de constitution→travaux→continuation, sans séquence imposée. |

Aucune décision définitive de classe, langage, dépendance ou répartition. Réutiliser les fondations et mécanismes des groupes précédents ; revoir les directives si elles ne permettent pas le fonctionnement utile.
