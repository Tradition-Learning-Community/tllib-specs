# Dérive et correction — appartenance et réalisation

**Première passe critique, groupe 08 — 4 décembre 2026.** [Design A–B–C](../../conception/TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `9e1577b128a88714b2341d66be2b9c51e9e9ed8c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/32-drift-and-correction/stability-drift-and-correction.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/drift-and-correction/catalog.json), 18 contract.json examinés par objectifs (interdictions également consultées pour EXPANSION-001–015); statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Les manuscrits ne sont pas relus directement dans cette passe. Les solutions sont candidates, les contre-exemples analytiques ne sont pas des tests exécutés. Pas de modification normative.

## 1. Fonctionnement à obtenir

Examiner la stabilité, l'évolution, les dérives, les conditions de rupture et les propositions de réforme/reset sans assimiler variation à dérive. Réutiliser les mêmes observations, références, activités, états, conditions et mécanismes ER. Un changement de Pratique, une baisse d'accuracy et une dérive de Tradition sont différents. Le diagnostic de criticité ne redéfinit pas le noyau invariant (04). Le reset est un candidat scientifique, non restauration de sauvegarde ou changement automatique de Mission.

| Besoin | Réalisation candidate | Limites |
|---|---|---|
| Criticité d'éléments | Agrégats de présence par branche/époque, dépendances, résistance, reconnaissance et épreuve de suppression | Cinq mesures doivent être définies et comparables; absence ne vaut pas zéro |
| Suppression simulée | Vue isolée de dépendances et expérience contrôlée sur un moyen défini; comparer résultats et propriétés | Aucun retrait réel du noyau ni preuve de perte irréversible à partir d'une ablation locale |
| Répétition/cristallisation | Exponentielle et compteur d'activités pertinentes, observations de variation | Répétition de fit n'est pas incorporation; ne pas déclencher écriture automatiquement |
| Dérive/dogmatisation | Ratios, mesures comparées à référence et observations contextuelles | Ne pas réduire stabilité à immobilité ni inventer borne |
| Rupture | Conjonction des quatre conditions source sur données/propriétés fournies | Aucun seuil ni classificateur de quatre schismes séparés; distinguer branche et rupture |
| Réforme et reset | Propositions, conditions, autorité, interventions et constats; comparer noyau et vitalité | Pas de machine à états ni générateur automatique de nouvel état |

## 2. Pistes et contre-épreuves

La moyenne de cinq composantes de kappa ne garantit pas leur normalisation. Par exemple, quatre valeurs 1 et une valeur 6 donnent kappa=2. Ce calcul n'est pas une mesure valable d'essentialité par défaut. Définir des observables compatibles ou conserver des diagnostics séparés; le seuil de 003 n'est pas l'autorité du noyau. Une analyse d'ablation pourrait utiliser un graphe de dépendances, des tests de propriétés ou une expérience dans un environnement isolé, à partir d'un protocole et des ressources disponibles. La perte de performance après ablation ne prouve pas perte d'identité; examiner réversibilité, attribution et effets. Ne pas demander une suppression réelle irréversible.

L'incorporation 005 est une exponentielle saturante lorsque I_max et lambda sont positifs et n>=0; ces paramètres demandent sens et données. La pression d'écriture 006 exige coefficients et unités compatibles. Pour l'expression 008, une absence de variation peut rendre Delta_dog=1 même lorsqu'une propriété doit rester parfaitement stable. Comparer ce qui est adaptable et ce qui doit être préservé, réutiliser propriétés et Contexte. Les ratios 008–010 sont sensibles aux références nulles et aux échelles; conserver résultats bruts selon contrats. Ne pas créer une mesure de joie ou un indice d'enquête arbitraire.

La rupture 011 est le ET des quatre conditions. Trois conditions vraies et une fausse ne suffisent pas. Une valeur de frontière égale au seuil n'est pas un dépassement strict. Une classification issue d'un clustering ou de deux fichiers divergents n'établit pas une rupture. Les autres voies conceptuelles de schisme restent à instruire; ne pas supprimer les origines d'une branche.

Reset 014 : comparer la projection au noyau d'origine, l'augmentation de vitalité et la diminution de bureaucratie. 015 compare à l'état courant et impose continuité/vitalité. Ces deux références doivent rester distinctes. Exemple de modèle vectoriel 1D : projection d'origine 1, courante 2, candidate 1. Le candidat est exactement égal à l'origine mais son indice de continuité relatif à l'état courant vaut 0,5. Le verdict dépend des seuils et autres conditions fournis. Si projection courante=0, le ratio est indéfini, même si candidat=0; ne pas ajouter epsilon. Lorsque le besoin réel est une comparaison de propriétés, une autre réalisation définie peut être instruite, avec révision explicite. Aucun reset automatique. La métrique de rituel rejetée par 017 ne doit pas devenir une fonction de calcul; supprimer cette obligation de calcul (déjà interdite) de toute architecture cible et examiner la conservation d'une trace documentaire hors API.

## 3. Contrats (TLC-FC-32-DRIFT-AND-CORRECTION-)

| IDs | Statut | Travail |
|---|---|---|
| 001–003 | C | Moyenne, résistance, diagnostic strict |
| 004 | S | Suppression simulée non construite |
| 005 | E | Exponentielle incorporation |
| 006 | C | Pression via sigma fourni |
| 007 | S | Réserve unités/calibration |
| 008 | C | Dogmatisation brute |
| 009 | E | Rigidité brute, gardes |
| 010–011 | C | Intensité et conjonction de rupture |
| 012–013 | S | Schismes et cycle réforme non opérationnels |
| 014–015 | C | Conditions reset, continuité et vitalité |
| 016 | E | Rejet dénominateur nul |
| 017–018 | S | Métrique invalide et frontières |

6 S/9 C/3 E. 016 est une garde, pas un moteur scientifique; regrouper avec 015 lors de l'étude de révision. Les 004/007/012/013/017 sont des limites/problèmes de conception, pas des fonctionnalités utilisateur à multiplier. Examiner les conditions et modèles utiles au produit, garder traçabilité de leur révision. 018 conserve 04, 35 compagnon seulement et non substitution aux invariants. Aucune révision normative ici.

## 4. Appartenance

01 Core/API : compositions scientifiques de diagnostic, prédicats de rupture/reset et conditions de préservation, réutiliser ER/relations; 02 Runtime : interventions, simulation isolée selon moyens, décisions/effets et reprise; 03 Python : fournir observations, modèles et fonctions d'examen, composer outils externes; 04 Data : références d'états, temps, graphes de dépendance, mesures et unités, accès avant/après; 05 Conformance : oracles de ratios, gardes, critères ET, preuves d'attribution, révision d'anomalies; 06 Performance : épreuves d'ablation ciblées, agrégats incrémentaux, coût d'observations; 07 Build : pipeline commun et outils optionnels justifiés; 08 DX : exemples d'adaptation vs dérive, correction, reset vs restauration. Dépendances : invariants 04, ER, Mémoire/Contexte, Tradition, Cascade, branches et Mission, Fidélité comme compagnon. Cas futurs : composante inconnue, référence nulle, 3/4 critères de rupture, preuve absente, effet externe indéterminé, reset proche origine éloigné courant. Aucun test exécuté.
