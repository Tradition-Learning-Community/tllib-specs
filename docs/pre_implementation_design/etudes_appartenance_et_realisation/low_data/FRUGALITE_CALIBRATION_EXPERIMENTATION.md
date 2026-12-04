# Frugalité computationnelle, calibration et expérimentation — appartenance et réalisation

**Groupe 11, première passe critique — 4 décembre 2026.** [Design LD-01–20](../../conception/FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md), [apprentissage informé](../../conception/APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md), [réemploi des recherches](../../conception/REEMPLOI_TRAVAUX_APPRENTISSAGE_EFFICACE_FAIBLES_RESSOURCES.md), branche au commit `2bbc8c36770802e8ab29e51c6da861909dc0eec5`. [Mathématiques du domaine 33](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/33-low-data-architecture/architectural-principles-for-low-data-environments.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/low-data-architecture/catalog.json), [index produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Objectifs, obligations et interdictions des 32 contrats consultés; opérations de 007/012/017/024/029/030 examinées plus précisément. Manuscrits et articles originaux non relus directement; les études de design sont la base de cette passe. Aucun test exécuté; propositions computationnelles non normatives.

## 1. Distinguer les coûts

Une réduction du nombre d'observations, d'annotations, de mises à jour, de paramètres entraînés ou de secondes n'implique pas les autres. Le modèle initial, les connaissances héritées, les travaux des Maîtres, les interventions communautaires, les providers, les transferts et la sélection ont des coûts. Réutiliser moyens numériques et instrumentation existants, sans nouveau score scientifique global. Les gains sont hypothèses à mesurer. Low Data n'est pas condition de constitution, ni mode obligatoire.

| Besoin | Réalisation candidate |
|---|---|
| Ressources partagées | Références stables et ownership explicite, vues sans copie lorsque compatibles; ne pas multiplier modèles/datasets par rôle. |
| Réutilisation de résultats | Index par sujet/activité/révision et conditions de validité; cache réservé aux calculs appropriés, pas d'omission automatique d'acte scientifique ou effet externe. |
| Calcul local/incrémental | Réductions, graphes creux, récurrences, chargement à la demande, mise à jour ciblée; respecter exactitude et conditions scientifiques. |
| Budget | Mesurer temps, mémoire, accès, volume d'observations, coûts externes; limites techniques explicitement choisies, pas de quota scientifique universel. |
| Concurrence | Coordination locale et versions, hôte/executor, annulation et réconciliation; pas de scheduler par phase. |
| Continuité | Références et capture cohérente, états natifs des ressources, déduplication selon contenu; préserver provenance et dépendances. |

**Bilan de coût** : à qualité comparable et unité additive définie, coût TL = coût classique - travail évité + surcoût. Le design donne un exemple fictif 1000-400+150=750. Pour un investissement initial supplémentaire I et économie nette constante s>0 par travail ultérieur comparable, il faut n*s>=I pour compenser cet investissement; modèle comptable simplifié, non formule TL. Exemple I=600, s=150, égalité après quatre travaux, gain cumulé à partir du cinquième. Si s<=0, aucune amortisation selon ce modèle. Comptabiliser le coût des ressources héritées et la durée de validité des acquis. Ne pas additionner secondes, joules, bytes et dollars dans un même score.

## 2. Existant réel et limites

Lecture directe [ExecutionContext](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/execution_context.hpp), [ArrayView](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/core/array_view.hpp), [Arrays-Numerics](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARRAYS-NUMERICS-CONTRACT.md); registre et shared contracts relus au groupe 10. Le contexte porte annulation, deadline, executor fourni par l'appelant et options; after_external_call signale OUTCOME_INDETERMINATE en cas d'annulation/délai après appel externe. Ce n'est pas un gestionnaire de budgets de données/énergie ni un ordonnanceur. ArrayView est CPU-only non propriétaire, rank 1/2, int32/float64; les vues mutables non contiguës sont refusées. Ne pas lui attribuer un support GPU/DLPack ou n-dimensions déjà opérationnel. Le contrat exige inventaire #250, tests #251–252, décision de backend #253 sur preuve et benchmark. La couverture de 694 packages dans les études ne clôt pas cet inventaire détaillé. Les gains de zéro copie ne sont possibles que si dtype, layout, alignement, durée de vie et mutabilité compatibles; sinon refus ou copie explicite. Aucune dépendance NumPy/PyTorch obligatoire dans le cœur C++.

Un coût élevé peut provenir de l'organisation TL elle-même; instrumenter les appels/providers et opérations pertinentes, comparer travail réellement évité, vérifier que les propriétés et preuves restent disponibles. Ne pas supprimer un examen scientifique sous prétexte de performance. Un cache de résultat ne dispense pas d'une intervention autorisée. Les besoins d'accès aux ressources et de provenance doivent être confrontés aux études de parcours; ne pas étendre arbitrairement les payloads du registre.

## 3. Calibration scientifique (raccord chapitre 25 du design)

| Paramètre de source | Observation/examen candidat |
|---|---|
| Intensité de Mission | Engagement, rétention, cohésion et attraction, portée et contexte. |
| Densité communautaire | Relations pertinentes, interactions et entraide; pas seulement taille. |
| Pression environnementale | Observations contextuelles, perturbations et effets. |
| Taux d'adaptation | Fréquences/amplitudes/délais d'interventions et innovations reconnues. |
| Résistance | Épreuves, récupération et conditions de continuité. |
| Reproduction | Transmetteurs reconnus, filiations et durées; R_eff distinct. |
| Sensibilité aux seuils | Variations autour de conditions définies, incertitude et observations. |
| Temps de maturation | Temps scientifique, parcours et reconnaissance; non compteur d'epochs. |

Distinguer constante normative, valeur fournie contextualisée, quantité estimable et quantité non définie. Ne pas créer un calibrateur global ni huit hyperparamètres obligatoires. Pour un modèle identifié, réutiliser optimisation/statistiques existantes et protocoles séparant calibration et validation. Une valeur peut être faiblement identifiable avec peu de données. Exemple : si un observable ne dépend que du produit a*b, connaître ce produit ne distingue pas (a,b) de (2a,b/2) pour valeurs compatibles; ne pas choisir arbitrairement un couple. Une analyse de sensibilité, intervalle ou résultat d'estimation reste rattaché au modèle, méthode et observations, pas une légitimation automatique. Les paramètres de modèle ML et les paramètres scientifiques ont des fonctions différentes. Pas de valeurs ou seuils inventés ici.

## 4. Expérimenter avant de revendiquer un gain

La conception rapporte les benchmarks sans TL suivants (résultats cités du design; artefacts et exécutions originaux non réexaminés dans cette passe) : REG-001 Kaggle 32768 observations/150 mises à jour, cinq graines appariées, médianes CPU 6,025861 s, GPU T4 0,320552 s, RMSE 0,875169337 / 0,875169814. Rapport de durée environ 18,8 sur cette charge, qualité quasiment égale. Budget 2 s, trois graines : 53/931 mises à jour et RMSE 2,076738 / 0,793921 (CPU/GPU). L'énergie n'a pas été mesurée. Ces essais ne montrent aucun gain propre à TL; ne pas extrapoler à petites charges ou autres modèles. Réutiliser les protocoles et six familles de référence sans TL.

| Bras | Fonction |
|---|---|
| A Classique sans TL | Référence optimisée et protocole explicite. |
| B Informé/efficace sans TL | Même accès à l'information et mêmes méthodes de réemploi que C lorsqu'applicables. |
| C TL fonctionnel | Mêmes moyens disponibles, opérations TL réelles et conditions/provenance scientifiques distinctes. |

Le contraste B–C est indispensable pour isoler l'apport supplémentaire des mécanismes TL. Si ressources, modèle ou informations diffèrent, déclarer le facteur et ajouter contrôle approprié. Mesurer à budget égal et à qualité cible; qualité, erreur, généralisation, robustesse, observations uniques/annotations, données synthétiques/héritées, mises à jour, temps bout-en-bout, RAM/VRAM, transferts, coût du préentraînement et des participants, énergie seulement instrumentée. Utiliser splits indépendants, graines appariées, dispersion, cas défavorables et coûts de constitution/amortissement. La différence peut être nulle ou négative. Prévoir aussi des comparaisons cumulées sur plusieurs travaux et transmissions. Les résultats classiques et les examens TL ne sont pas un score agrégé.

## 5. Appartenance candidate

| Composant | Contribution |
|---|---|
| Core/API C++ | Compositions scientifiques économes et conditions, réutilisation sans perte de sens, pas de nouvelle science du budget. |
| Runtime & Providers | Accès aux ressources, invocation et contexte, limites d'exécution, effets et coordination. |
| Python API & Bindings | Composition des travaux et protocoles, instrumentation et analyses externes. |
| Data & Interoperability | Vues, ownership, versions, échanges, accès différé et données de calibration. |
| Scientific Conformance | Conditions, oracles, identifiabilité et attribution; contrôles de conformité des optimisations. |
| Performance & Optimization | Mesure coûts bout-en-bout, copies, backend, mémoire, épreuves et amortissement; dossier #253. |
| Build | Reproductibilité, CI, plateformes, dépendances/versions, benchmarks distincts des tests normatifs. |
| DX | Exemples et protocoles reproductibles, budgets, limites et résultats sans surpromesse. |

Tests candidats : deux Disciples partageant un modèle, cache périmé, vue incompatible, deadline après effet externe, paramètres non identifiables, sélection plus coûteuse que travail évité, comparaison à information égale, reprise amortie, faible volume sans noyau connu. Aucun test exécuté ni dépendance choisie. Les cas LD-T01–28 du design restent à examiner avec les acceptances lors de la qualification des travaux.
