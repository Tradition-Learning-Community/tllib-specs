# Études d'appartenance et de réalisation de tllib

**Première passe — 4 décembre 2026.** Études de conception critiques et non normatives. Le design de référence est celui du commit `917f2b4c2813ac1bf864ce5f39d5263670872fae`. Le snapshot scientifique consommé par tllib est `07439babd59c657354e3200ed24c55e2e3eeb72c`; le produit examiné est `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Ces références ne signifient pas que l'existant est définitif.

## But et méthode

Identifier les travaux concrets des huit composants techniques, puis leurs dépendances, afin de reconstruire les lots, issues et milestones. Première passe par groupes et documents du [design](../conception/README.md), en confrontant mathématiques, contrats et code. Seconde passe : confronter toutes les fiches, éliminer les redondances, décider les primitives, interfaces, dépendances et responsabilités. Pas de choix de langage par nom d'objet, pas de duplication systématique C++/Python, pas de progression imposée aux contributeurs indépendants. L'ordre de constitution, consultation, complément, exécution et continuité est un parcours d'utilisation, non l'ordre de construction.

TL est une stratégie, pas un nouvel algorithme d'apprentissage. Les développeurs conservent leurs modèles, algorithmes, données et bibliothèques (PyTorch, TensorFlow, JAX, scikit-learn, etc.). Distinguer la provenance du type, du contenu, de sa représentation et du traitement. Une ressource externe fournie par l'application n'impose pas une dépendance interne. Un Principe TL peut contenir une expression fournie par l'utilisateur et représentée par une bibliothèque externe. Examiner aussi les mécanismes transférables de PINN, SciML et autres recherches sans assimiler leurs concepts aux objets TL.

Modes de réalisation : conserver/réutiliser, hériter si la substituabilité est réelle, adapter, encapsuler, composer, mutualiser, programmer, représenter fidèlement, ou étudier une solution manquante. Réexaminer ce qui existe; proposer amélioration, remplacement ou suppression si justifiée (coûts, couverture, dépendances, preuves, migration). Ne pas supprimer du code ou des contrats dans cette passe.

**Orientation produit précisée le 4 décembre :** les formalismes et contrats de tllib-specs sont des directives de réalisation révisables, non des objectifs en eux-mêmes. Étudier leur utilité et leur coût au regard d'un logiciel opérationnel. Une réalisation simple, finie ou approximative qui préserve les propriétés utiles peut être préférable à la reproduction littérale d'un fibré, d'un espace ou d'un tuple théorique. Ne pas imposer le nombre de features, de descripteurs, de champs, de classes ou d'opérations actuels comme cible intangible. Proposer simplification, suppression ou remplacement justifié des directives/abstractions redondantes; distinguer fidélité scientifique, conformité au contrat actuellement publié et proposition de révision. Lorsqu'une directive est insuffisante pour faire fonctionner TL, étudier la réalisation utile et les tests qui la rendent défendable. Les évolutions normatives et du produit seront instruites séparément, pas effectuées silencieusement dans cette première passe.

## Déclinaison des mathématiques en informatique

Ne pas confondre une restriction normative actuelle et une impossibilité mathématique. Distinguer quatre cas dans chaque fiche :

1. **R — représentation exacte** de l'objet formel ou de ses références, sans prétendre le calculer.
2. **E — réalisation exacte dans un cas concret** : structure finie, opérandes et lois spécifiés, mêmes relations/observables que le modèle retenu. Le calcul flottant reste soumis à ses erreurs numériques.
3. **A — approximation candidate** : projection, troncature, discrétisation, échantillonnage ou estimation. Préciser domaine, hypothèses, quantités préservées/perdues, erreur ou convergence lorsqu'établissables et comparaison à une référence. Une réalisation pratique n'est pas automatiquement équivalente à la structure abstraite.
4. **Q — question scientifique** : donnée, opérateur, mesure ou identification non définis. Proposer des réalisations et expériences concrètes, sans inventer la signification d'un symbole ou présenter un proxy comme une preuve.

Un même besoin peut relever de plusieurs cas selon son utilisation. Les contrats publiés restent la référence de conformité du produit actuel : une nouvelle réalisation qui dépasse leurs permissions est une proposition de recherche/design, à valider et faire évoluer en amont avant publication normative. Ne pas transformer automatiquement tous les problèmes ouverts en blockers du travail indépendant.

## Destinations de travail

| Composant | Responsabilité étudiée |
|---|---|
| 01 Core C++20 & API C++ | Structures et opérations de référence; primitives communes et sémantique TL. |
| 02 Runtime & Providers | Dispatch, capacités d'exécution, contexte et composition autorisée. |
| 03 Python API & Bindings | Interfaces, compositions et adaptateurs; pas de second moteur normatif. |
| 04 Data & Interoperability | Représentations, échange, formats, ownership et durée de vie. |
| 05 Scientific Conformance | Tests de contrats, preuves de préservation, validation des déclinaisons. |
| 06 Performance & Optimization | Mesurer avant de spécialiser, coût des opérations et intégrations. |
| 07 Build, CI & Distribution | Dépendances, options, compatibilité et distribution. |
| 08 Developer Experience & Documentation | Parcours et exemples exacts, limites, intégrations. |

Le [contrat produit actuel](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PRODUCT-CONTRACT.md) prévoit un moteur natif unique et deux API. Les façades peuvent composer des mécanismes communs sans classe native homonyme. Si une autre frontière se révèle préférable, documenter la proposition et faire valider l'évolution. Les huit groupes ne sont pas huit modules ou huit tâches obligatoires pour chaque feature.

## Index de la première passe

- [Entities — synthèse du groupe](entities/README.md)
  - [Maître](entities/MAITRE.md)
  - [Disciple](entities/DISCIPLE.md)
  - [Communauté](entities/COMMUNAUTE.md)
- [Objects — synthèse du groupe 02](objects/README.md)
  - [Message](objects/MESSAGE.md), [Principe](objects/PRINCIPE.md), [Valeur](objects/VALEUR.md), [Vertu](objects/VERTU.md)
  - [Capacité](objects/CAPACITE.md), [Compétence](objects/COMPETENCE.md), [Pratique](objects/PRATIQUE.md), [Expérience vécue](objects/EXPERIENCE_VECUE.md)
- [Relations — groupe 03](relations/README.md)
- [Structures collectives — groupe 04](structures/README.md)
  - [Cohorte](structures/COHORTE.md), [Génération](structures/GENERATION.md), [Cascade](structures/CASCADE.md)
- [Évaluation et Régulation — groupe 05](evaluation_regulation/README.md)
  - [Évaluation](evaluation_regulation/EVALUATION.md), [Régulation](evaluation_regulation/REGULATION.md)
- [Robustesse, Équité et observabilité — groupe 06](robustesse_equite/README.md)
  - [Robustesse](robustesse_equite/ROBUSTESSE.md), [Équité](robustesse_equite/EQUITE.md)
- [Dimensions complémentaires — groupe 07](dimensions_complementaires/README.md)
  - [Temporalité](dimensions_complementaires/TEMPORALITE.md), [Mémoire](dimensions_complementaires/MEMOIRE.md), [Contexte](dimensions_complementaires/CONTEXTE.md), [Culture](dimensions_complementaires/CULTURE.md)
  - [Identité](dimensions_complementaires/IDENTITE.md), [Réflexivité](dimensions_complementaires/REFLEXIVITE.md), [Finalité](dimensions_complementaires/FINALITE.md)
- [Tradition — groupe 08](tradition/README.md)
  - [Développement et transformations](tradition/DEVELOPPEMENT_TRANSFORMATIONS.md), [Continuité](tradition/CONTINUITE.md), [Expansion](tradition/EXPANSION.md)
  - [Institutionnalisation](tradition/INSTITUTIONNALISATION.md), [Dérive et correction](tradition/DERIVE_CORRECTION.md), [Fidélité](tradition/FIDELITE.md)
- [Cycle de transmission — groupe 09](cycle_transmission/README.md)
  - [Pipeline et transmission secondaire](cycle_transmission/PIPELINE_ET_TRANSMISSION_SECONDAIRE.md), [Initiation](cycle_transmission/INITIATION.md), [Imprégnation](cycle_transmission/IMPREGNATION.md), [Guidage](cycle_transmission/GUIDAGE.md)
  - [Incorporation](cycle_transmission/INCORPORATION.md), [Intégration](cycle_transmission/INTEGRATION.md), [Validation](cycle_transmission/VALIDATION.md), [Autonomisation](cycle_transmission/AUTONOMISATION.md)
- [Fondements transversaux — groupe 10](fondements_transversaux/README.md)
  - [Huit dimensions](fondements_transversaux/HUIT_DIMENSIONS.md), [Invariants](fondements_transversaux/INVARIANTS.md), [Dynamiques](fondements_transversaux/DYNAMIQUES.md), [Théorèmes](fondements_transversaux/THEOREMES.md)
- [Architecture Low Data — groupe 11](low_data/README.md)
  - [Noyau, générativité et compression](low_data/NOYAU_GENERATIVITE_COMPRESSION.md), [Transmission, redondance et bruit](low_data/TRANSMISSION_REDONDANCE_BRUIT.md)
  - [Apprentissage informé et réemploi](low_data/APPRENTISSAGE_INFORME_ET_REEMPLOI.md), [Frugalité, calibration et expérimentation](low_data/FRUGALITE_CALIBRATION_EXPERIMENTATION.md)
- [Études transversales du design — groupe 12](etudes_transversales/README.md)
  - [Artefacts et Livre sacré](etudes_transversales/ARTEFACTS_ET_LIVRE_SACRE.md), [Cadre pratique](etudes_transversales/CADRE_PRATIQUE.md), [Rites](etudes_transversales/RITES_ET_RITUELS.md), [Maturation](etudes_transversales/VOIES_MATURATION.md)
  - [Mission et constitution](etudes_transversales/MISSION_ET_CONSTITUTION.md), [Parcours](etudes_transversales/PARCOURS_SYSTEME_TL.md), [Interactions, composition et simulation](etudes_transversales/INTERACTIONS_COMPOSITION_SIMULATION.md)
- Première passe achevée dans le périmètre des douze groupes (694 packages couverts documentairement, plus compléments du design). Seconde passe de consolidation à entreprendre ; ni tests ni réalisation intégrale revendiqués.

Principes : réutilisation avant réimplémentation; composition avant nouveaux opérateurs; mutualisation avant spécialisation; natif lorsque justifié; indépendance des frameworks classiques. Les listes de bibliothèques sont des candidates, non des requirements décidés. Aucun test scientifique, benchmark, modification des contrats ou refonte des issues n'est réalisé par ces fiches.
