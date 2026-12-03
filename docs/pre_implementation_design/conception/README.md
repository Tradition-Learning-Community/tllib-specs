# Conception pré-implémentation TL

**Statut :** préparation de l'implémentation, non normative. Les manuscrits scientifiques, les mathématiques, les spécifications et les handoffs de `tllib-specs/main` conservent leur autorité.

## Stratégie de livraison de tllib — alpha, bêta et stable

[Périmètre de l'alpha, trajectoire bêta et version stable](PERIMETRE_ALPHA_BETA_STABLE_TLLIB.md) — orientation produit du 3 décembre 2026 : pas de MVP séparé, cœur scientifique et parcours intégrés à préserver, fondations architecturales durables, couverture initiale classification/régression, reports admissibles, preuves expérimentales et critères de qualification. Ne modifie ni les contrats scientifiques ni l'exigence de couverture intégrale de la V1 stable.

## Parcours d'utilisation du système TL — vue extérieure

Les cinq responsabilités fonctionnelles **Constituer → Consulter → Compléter → Exécuter → Continuité** sont consolidées dans trois études complémentaires : [Constitution](parcours_systeme_tl/01_CONSTITUTION.md), [Consultation](parcours_systeme_tl/02_CONSULTATION.md) et [Complément, Exécution et Continuité](parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md).

Elles définissent la frontière **développeur (informations, ressources et sollicitations) → `tllib` (organisation, consultation, opérations autorisées et suivi) → système TL résultant (instances, activités, résultats et continuité)**. La Constitution ne garantit pas l'exécution scientifique ; la Consultation n'en déclenche aucune ; les évolutions et résultats sont établis uniquement selon les contrats applicables. Les responsabilités se réutilisent pendant la vie du même système, sans imposer cinq étapes strictement successives.

**État :** parcours fonctionnel consolidé, conception non normative. Les signatures C++/Python, la persistance, l'intégration numérique et les tests de conformité relèvent du produit et ne sont pas décidés par cet index. Les [simulations intégrales](simulation/README.md) examinent déjà ce parcours sous les trois perspectives, sans attester une exécution scientifique.

## Entités fondamentales

[Disciple, Maître et Communauté — études dans `entities/`](entities/README.md). Les trois entités disposent de documents de conception consolidés.

## Huit objets fondamentaux

[Études individuelles — `objects/`](objects/README.md). Les huit objets sont documentés dans sept fichiers, Pratique et Expérience vécue étant traitées conjointement.

## Relations dynamiques et interactions — partie II

[Conception transversale des 30 relations — `relations/`](relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md). Types scientifiques, instances vivantes, articulation des opérations, gestion des références et continuité ; aucune redéfinition des mathématiques ni des contrats.

## Dynamiques collectives : typologies, Cohortes et Cascade

[Formalisation mathématique et computationnelle — `structures/`](structures/README.md). Partie III du manuscrit développé : typologies et Cohortes (§3.14), Cascade de transmission (§3.15), plus l'étude complémentaire de Génération. Les documents distinguent mathématiques existantes, propositions de représentation et limites d'exécution ; la reconnaissance transversale des générations demeure une question scientifique à qualifier.

## Évaluation et régulation — partie IV

[Conception transversale du système Évaluation–Régulation — `evaluation_regulation/`](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md). Douze composantes ER, évaluations et décisions, régulations distribuées, temporalité, raccord des résultats IA à la Mission, exercices immobiliers, contraintes TLC-FC et tests à préparer.

## Dimensions complémentaires — partie V

[Conception mathématique et computationnelle des sept dimensions — `dimensions_complementaires/`](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md). Temporalité, Mémoire, Contexte, Culture, Identité, Réflexivité et Finalité : représentations génériques, opérations compatibles, continuité des instances, exercice immobilier, contrats et tests de conception. La décomposition théorique d'un espace n'est pas transformée en champs obligatoires de l'API.

## Tradition — conception transversale (A–B–C)

[Développement, transformations, portabilité et continuité d'une Tradition — conception pré-implémentation](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md). Étude A (organisation, provenance, `.tl`, reprise/réutilisation), étude B (transformations, codification, fidélité et intégration), étude C (diagnostic, régulation, réforme, branches et schismes), décisions préparatoires et tests à réaliser ; aucune nouvelle mathématique ni contrat scientifique.

## Robustesse, équité et observabilité scientifique — groupe 1

[Conception pré-implémentation : robustesse, équité et observabilité scientifique](ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md). Propriétés systémiques, biais et pluralité des perspectives, indicateurs observables des transformations, examens conditionnels, limites des contrats des domaines 20–21, raccord à Évaluation–Régulation et tests à préparer. Ne redéfinit aucune métrique.

## Interactions transversales, composition et simulation — groupe 2

[Conception pré-implémentation : interactions, composition et simulation TL](INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md). Métamodélisation, compatibilité et interactions entre dimensions, opérations scientifiquement composables, sous-systèmes simulés, cohortes synthétiques, limites des sources d'intégration, décisions IC-01 à IC-19 et tests à préparer ; pas de solveur universel ni de nouveaux contrats.

## Qualité de l'apprentissage, efficacité des ressources et calibration — groupe 3

[Tradition Learning — Qualité de l'apprentissage, vitesse et efficacité des ressources](FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md). Universalité de TL, onze éléments IA, contributions des concepts scientifiques, axes A–E, exemple des 1 000 éléments, surcoûts, architecture, comparaisons CPU/GPU sans TL, 32 handoffs du domaine 33 et calibration ; décisions LD-01 à LD-20 conservées, 28 cas de design à préparer.

## Réemploi des recherches existantes — apprentissage informé et efficacité des ressources

L'[étude de l'apprentissage informé, PIML, PINN et SciML](APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md) précise la réutilisation des connaissances et méthodes numériques sans réduire les huit objets TL à des mécanismes ML. La [revue des travaux sur l'apprentissage efficace et les faibles ressources](REEMPLOI_TRAVAUX_APPRENTISSAGE_EFFICACE_FAIBLES_RESSOURCES.md) complète ce travail par les recherches antérieures sur l'enseignement, la sélection des données et des calculs, la continuité, le transfert, l'apprentissage collectif et DeepSeek : stratégie, résultats, limites, codes publiés, licences et critères de réemploi. Ces deux études sont **non normatives** et s'articulent avec la consolidation du groupe 3 ; elles ne créent pas de dépendances obligatoires ni de fonctionnalités scientifiques TL.

## Compléments ciblés de conception

Les raccords concernant les Discours/sources et supports de transmission, le Conseil des anciens, le contrat pédagogique, les mémoires d'Imprégnation, la cristallisation/sélection canonique et la transmission secondaire sont intégrés aux études existantes. [Artefacts, Livre sacré et corpus validé](ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md) : production numérique attribuée, exploitation comme Discours, composition, reconnaissance communautaire, corpus adressable, vue développeur facultative et portabilité .tl. [Cadre pratique — conception pré-implémentation](CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md) : cadre composé et identifiable, réemploi des environnements classiques, partage entre Pratiques, provenance des participants et Artefacts, accès collectif et authenticité. [Rites et rituels — conception pré-implémentation](RITES_ET_RITUELS_CONCEPTION_PRE_IMPLEMENTATION.md) : **fonctionnement computationnel**, mécanismes de tllib mobilisables par sollicitation ou par les activités du système, autonomie intergénérationnelle sans intervention manuelle obligatoire du développeur, initiation, reconnaissance et investiture, ritualisation des Pratiques, mémoire, fidélité, occurrences, risques d'exécution, frontières TLC-FC, **40 orientations de design et 50 cas d'acceptation préparatoires**. Les quatre périmètres ciblés sont consolidés au niveau du design non normatif ; leurs réserves scientifiques, interfaces et tests de conformité restent à traiter selon leurs autorités.

Le [design opérationnel des instances communautaires et interventions ponctuelles](entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), §5.4, précise les contenus exécutables ou référencés, la circulation entre générations, les instances composées par références, la connaissance partielle et les frontières d'autorité. Il n'y a plus de complément général réservé parmi les quatre périmètres initiaux ; l'implémentation et les vérifications scientifiques demeurent à réaliser.

## Voies de maturation du Disciple inspirées des traditions spirituelles

[Étude de conception pré-implémentation](VOIES_DE_MATURATION_DU_DISCIPLE_INSPIREES_DES_TRADITIONS_SPIRITUELLES.md) — distinction Disciple–Modèle et finalités complémentaires d'acquisition et de maturation, sept voies individuelles et collectives orientées par la Mission, également mobilisables par le Maître, expressions et sollicitations vers le développeur, réemploi des mécanismes existants et vérifications préparatoires. Complète les études de Pratique, de Cohorte, d'Évaluation–Régulation et de continuité sans redéfinir les rites, les objets ou les phases scientifiques.

## Simulations intégrales de la conception

[Répertoire des simulations — `simulation/`](simulation/README.md). Les simulations confrontent les études pré-implémentation aux trois perspectives **développeur / tllib / système TL résultant**, sur des scénarios complets incluant Constitution, activités, relations, Évaluation–Régulation, Cohortes, transmissions, Traditions éventuelles et Continuité. La première étude [SIM-001 : estimation immobilière](simulation/01_SIMULATION_INTEGRALE_IMMOBILIERE.md) conserve les événements E01–E30, hypothèses H1–H4, matrices de couverture et constats F01–F13. Elle est documentaire, non normative et non exécutée ; aucun résultat scientifique n'est présumé.

## Autres études

Les documents transversaux (Mission, constitution, parcours de D0, apprentissage informé, exercices et questions ouvertes) restent pour l'instant ici. Leur regroupement ultérieur n'ajoutera aucun nouvel objet ou entité scientifique TL.
