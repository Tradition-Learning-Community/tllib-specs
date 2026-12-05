# Consolidation architecturale de tllib — deuxième passe

Ouverture le 4 décembre 2026. [Première passe](../etudes_appartenance_et_realisation/README.md), référence `baf58ee7f614a6891c1f480e98639b2618efa8e1`. [Méthode et orientations](METHODE_ET_ORIENTATIONS.md).

La première passe couvre documentairement 36 domaines, 694 contrats et les compléments du design. La seconde rapproche les besoins plutôt que refaire les études par concept. Les directives actuelles restent applicables jusqu'à révision explicite ; leur nombre et leur découpage ne constituent pas une cible de produit.

| Chantier | Résultat | État |
|---|---|---|
| 01 Analyse fonctionnelle et redondances | Besoins communs, différences, rattachements et simplifications | Réalisé — 6/6 |
| 02 Primitives communes | [Catalogue intégré](02_primitives_communes/CATALOGUE_PRIMITIVES_COMMUNES.md), garanties, dépendances et épreuves | Réalisé — 4/4 (candidats à qualifier) |
| 03 Qualification des réutilisations | [Cartographie et essais](03_qualification_reemploi/README.md), solutions et méthodes | Réalisé — 4/4 (qualification, limites documentées) |
| 04 Modes de réalisation | [Modes, arbitrages et compositions](04_modes_realisation/README.md) | Réalisé — 3/3 (choix de conception, révisions proposées) |
| 05 Répartition technique | [Responsabilités, frontières et preuves](05_repartition_technique/README.md) | Réalisé — 2/2 (attribution de conception) |
| 06 Architecture intégrée | [Architecture cible, graphe et parcours](06_architecture_integree/README.md) | Réalisé — 3/3 (conception et prototype indépendant) |
| 07 Programme de développement | [Réconciliation, programme et livraisons](07_programme_developpement/README.md) | Réalisé — 4/4 (programme de conception, migration proposée) |

## Chantier 01 — clôturé

- [Lot 1.1 — Constitution, identités, instances et structures composites](01_analyse_fonctionnelle/01_CONSTITUTION_IDENTITES_INSTANCES_STRUCTURES.md) : étude réalisée, décisions candidates à confronter aux lots suivants ; [matrice de rapprochement et épreuves](01_analyse_fonctionnelle/01_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md).
- [Lot 1.2 — Représentations mathématiques, expressions, fonctions et opérateurs](01_analyse_fonctionnelle/02_REPRESENTATIONS_MATHEMATIQUES_EXPRESSIONS_FONCTIONS_OPERATEURS.md) : étude réalisée, décisions candidates ; [matrice de rapprochement et épreuves](01_analyse_fonctionnelle/02_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md).
- [Lot 1.3 — Ressources, données, modèles, algorithmes et interopérabilité](01_analyse_fonctionnelle/03_RESSOURCES_DONNEES_MODELES_ALGORITHMES_INTEROPERABILITE.md) : étude réalisée, réemploi des lots 1.1 et 1.2 ; [matrice de rapprochement et épreuves](01_analyse_fonctionnelle/03_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md).
- [Lot 1.4 — Activités, relations, interactions, transmission et compositions](01_analyse_fonctionnelle/04_ACTIVITES_RELATIONS_INTERACTIONS_TRANSMISSION_COMPOSITIONS.md) : étude réalisée, réemploi des lots 1.1–1.3 ; [matrice de rapprochement et épreuves](01_analyse_fonctionnelle/04_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md).
- [Lot 1.5 — Observations, évaluation, régulation, propriétés et optimisation](01_analyse_fonctionnelle/05_OBSERVATIONS_EVALUATION_REGULATION_PROPRIETES_OPTIMISATION.md) : étude réalisée, réemploi des lots 1.1–1.4 ; [matrice de rapprochement et épreuves](01_analyse_fonctionnelle/05_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md).
- [Lot 1.6 — États, temporalité, mémoire, provenance, évolution et continuité](01_analyse_fonctionnelle/06_ETATS_TEMPORALITE_MEMOIRE_PROVENANCE_EVOLUTION_CONTINUITE.md) : étude réalisée, réemploi des lots 1.1–1.5 et clôture du chantier 1 ; [matrice de rapprochement et épreuves](01_analyse_fonctionnelle/06_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md).

Ces lots ne sont pas six modules. Les résultats des lots précédents sont réutilisés et révisés si nécessaire par les suivants. Pas de dossier vide ni de livrable fictif pour les chantiers futurs. Les conclusions restent révisables avec justification. Aucun code ou contrat normatif modifié.

**Clôture du chantier 1 :** six lots étudiés et publiés. Le §9 du lot 1.6 établit le passage cumulatif au chantier 2 (catalogue consolidé des primitives candidates, dépendances et épreuves dédupliquées). Les orientations restent candidates, sans validation normative ni exécution de tests.

## Chantier 02 — Primitives communes (clôturé)

[Entrée du chantier, sous-lots 2.1–2.4 et arbitrages](02_primitives_communes/README.md). [Catalogue unique](02_primitives_communes/CATALOGUE_PRIMITIVES_COMMUNES.md) : 41 primitives candidates, entrées/sorties, garanties et prérequis logiques. [Traçabilité et épreuves](02_primitives_communes/TRACABILITE_ET_EPREUVES.md) : 46 décisions AF, 236 cas sources rattachés à 35 familles de vérification, sans omission ni double affectation principale. Les 41 PC ne sont ni des classes ni des contrats ; les cas sources et acceptances ne sont pas supprimés. Aucun test logiciel exécuté ni contrat normatif/code modifié. Prochain chantier : 03 — qualification du réemploi à partir du catalogue, non nouvel inventaire par domaine.

## Chantier 03 — Qualification des réutilisations (clôturé au niveau conception)

[Chantier 3](03_qualification_reemploi/README.md) : 41/41 primitives confrontées au code tllib, [cartographie](03_qualification_reemploi/CARTOGRAPHIE_REEMPLOI.md), [solutions et méthodes](03_qualification_reemploi/SOLUTIONS_ET_METHODES.md), [7 essais indépendants exécutés, sources et mesures](03_qualification_reemploi/ESSAIS_ET_ARBITRAGES.md). Réemploi, adaptation, composition et travail propre à TL distingués. Clone local bloqué, aucun test produit exécuté, aucune nouvelle dépendance ou modification normative/code. Prochain chantier : 04 — modes de réalisation et arbitrages de révision.

## Chantier 04 — Modes de réalisation (clôturé au niveau conception)

[Chantier 4](04_modes_realisation/README.md) : [modes des 41 PC](04_modes_realisation/MODES_PRIMITIVES.md), [15 dossiers de révision et arbitrage](04_modes_realisation/ARBITRAGES_CONTRACTUELS.md), [compositions MR01–07 et épreuve P08](04_modes_realisation/COMPOSITIONS_ET_DECISIONS.md). Première réalisation choisie, conditions des dépendances et révisions explicites ; prototype C++20 indépendant exécuté, aucune modification normative ou produit. Prochain chantier : 05 — répartition des responsabilités techniques et tests entre les huit composants existants.

## Chantier 05 — Répartition technique (clôturé au niveau conception)

[Chantier 5](05_repartition_technique/README.md) : [41 PC, 22 RT, 7 MR, 15 RV répartis](05_repartition_technique/RESPONSABILITES_ET_TRAVAUX.md) entre les huit composants existants, [13 frontières et 35 familles d'épreuves](05_repartition_technique/FRONTIERES_INTERFACES_ET_TESTS.md). Les 236 cas sources restent traçables. Aucune nouvelle issue, équipe ou architecture imposée ; aucun test logiciel exécuté, aucune modification du produit ou de la norme. Prochain chantier : 06 — architecture intégrée.

## Chantier 06 — Architecture intégrée (clôturé au niveau conception)

[Chantier 6](06_architecture_integree/README.md) : [graphe réel/cible](06_architecture_integree/DEPENDANCES_TECHNIQUES.md), [9 décisions d'architecture](06_architecture_integree/ARCHITECTURE_CIBLE.md), [7 parcours et P09 exécuté](06_architecture_integree/PARCOURS_ET_VALIDATION.md). Cible native compilée proposée au-dessus de tllib::core, moteur scientifique unique, frontières acycliques, 41 PC placées ; 13 vérifications indépendantes, pas de build produit ni modification normative. Prochain chantier : 07 — réconciliation du programme et du backlog.

## Chantier 07 — Programme de développement (clôturé au niveau conception)

[Chantier 7](07_programme_developpement/README.md) : [694 obligations rapprochées](07_programme_developpement/RAPPROCHEMENT_CONTRATS.tsv), [programme PD et dépendances](07_programme_developpement/PROGRAMME_DEVELOPPEMENT.md), [178 lots et migration](07_programme_developpement/MIGRATION_GITHUB.md), [premières cartes et plan de livraison](07_programme_developpement/PLAN_LIVRAISONS.md). Les 36 domaines et les 8 jalons observés restent repères, non granularité de code. 41 PC/22 RT raccordés ; cinq gardes intégrables candidates et 15 RV conservés. Aucune issue, code ou norme modifiée ; qualification de chaque opération, adoption de l'architecture et migration explicites avant implémentation. **Seconde passe : 7/7 chantiers, 26/26 sous-lots de conception réalisés.** Ce n'est pas une mesure d'implémentation. Passer au développement et aux preuves selon le programme, sans nouvel audit général.
