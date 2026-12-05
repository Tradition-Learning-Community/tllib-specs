# implementation — référentiel de réalisation de tllib

**Statut : lots 1–5 conservés, consolidation de réception engagée et orientations architecturales adoptées dans implementation/.** La précision et la qualification des interfaces de tranche, la clôture de la couverture sémantique et les preuves du produit restent distinctes. Aucun nouveau freeze scientifique ni implémentation exécutée.

## Objet et autorités

Ce référentiel est destiné à devenir le point d'entrée de réalisation de la bibliothèque unifiée `tllib`. Organiser le travail selon les besoins fonctionnels, mécanismes, dépendances, interfaces et comportements, et non par contrat isolé ou par profil de contributeur. Aucun dossier par TLC-FC ni par composant de contribution.

- [Corpus préparatoire épinglé](https://github.com/Tradition-Learning-Community/tllib-specs/tree/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design) : fondements, conception, simulations, benchmarks, douze groupes de première passe et sept chantiers de consolidation. Il reste intact et justifie les décisions.
- `maths/`, `registry/`, `handoff/` : autorité scientifique/contractuelle inchangée. Le référentiel de réalisation ne les remplace pas ; le mainteneur et C05 préparent et vérifient le contrat, ses dépendances, ses conditions et acceptances exactes au snapshot adopté dans les données de la carte de réalisation ; le contributeur travaille à partir de ce référentiel. Les propositions de révision ne sont pas des contrats applicables.
- [Produit tllib](https://github.com/Tradition-Learning-Community/tllib/tree/ee41bfcb73621f297c805ae0249d5fd5dc535204) : baseline examinée par la consolidation, moteur C++20 unique, API C++/Python, runtime et providers explicites. Les ADR et les politiques produit en vigueur restent applicables tant qu'une modification n'est pas adoptée.
- Snapshot scientifique consommé par le produit dans les études : `07439babd59c657354e3200ed24c55e2e3eeb72c`. Ne pas confondre ce snapshot avec le commit de conception `f6a61247f18faafe2989f325b5c0ac1b42927754`.

## Lire et contribuer

1. [Organisation de réalisation](ORGANISATION.md) : découpage fonctionnel, frontières de contenu, progression des cinq lots et ancrage PC/RT/PD.
2. [Couverture des sources](SOURCE-COVERAGE.tsv) : les 202 fichiers du corpus épinglé, avec identifiant de blob, destination(s) de réalisation prévue(s), mode de traitement et sujet. Toutes les lignes ont maintenant une disposition explicite ; `partial` indique une exploitation ciblée dans les lots 2–5, non une couverture sémantique intégrale. Aucune source n'est supprimée.
3. Les 21 spécifications cibles existent. Pour chaque contribution, l'issue désignera la spécification précise, le périmètre de code, le composant responsable, les dépendances et les preuves attendues ; une spécification commune peut servir à plusieurs issues/composants.

## Règles de capitalisation

Ne pas calquer les documents sources. Relation plusieurs-à-plusieurs entre études et spécifications. Une définition commune, des compositions qui y renvoient ; conserver les différences scientifiques. Les résultats adoptés, variantes conditionnelles, propositions à instruire et preuves expérimentales doivent être distincts. Pas de formule, seuil, état, sémantique ou acceptation inventés. Pas de duplication des matrices déjà structurées ; leur réutilisation est prévue au lot 5 avec traçabilité des sections de réalisation. Les études sans TL et les simulations documentaires ne valident pas l'apprentissage TL.

## Avancement

| Lot | Objet | État |
|---|---|---|
| 1 | Organisation et inventaire | Inventaire exhaustif au niveau fichiers, plan de destinations et ancrage des repères établis |
| 2 | Fondations et mécanismes | Huit spécifications rédigées ; PC01–38 raccordées ; vérification sémantique exhaustive et interfaces précises à compléter |
| 3 | Fonctionnement intégré | Cinq spécifications rédigées ; MR01–07 et PC39–41 raccordées ; couverture détaillée et acceptances à compléter |
| 4 | Architecture et interfaces | Trois spécifications rédigées ; 13 zones/31 arcs, AI01–09, F01–13 et API raccordés au produit ; adoption et tests à effectuer |
| 5 | Vérification et programme | Cinq spécifications rédigées, rapprochements mécaniques vérifiés ; lacunes de couverture encore explicites |

Le lot 1 n'autorise pas à ouvrir des travaux `status:ready` à partir de titres seuls. Les exigences de preuve, décisions AI/RV encore ouvertes, lecture précise des obligations et adoption du référentiel restent nécessaires. Aucune modification du produit, de ses issues ni des contrats normatifs.

## Spécifications disponibles — lot 2

- [foundations/MODEL.md](foundations/MODEL.md)
- [foundations/REPRESENTATIONS.md](foundations/REPRESENTATIONS.md)
- [foundations/NUMERICS.md](foundations/NUMERICS.md)
- [foundations/RESOURCES.md](foundations/RESOURCES.md)
- [mechanisms/ACTIVITIES.md](mechanisms/ACTIVITIES.md)
- [mechanisms/EXAMINATION.md](mechanisms/EXAMINATION.md)
- [mechanisms/HISTORY.md](mechanisms/HISTORY.md)
- [mechanisms/SEARCH.md](mechanisms/SEARCH.md)

PC39–41 sont maintenant spécifiées dans TRADITION au lot 3 ; PC40 pour les descripteurs existants reste raccordée dans REPRESENTATIONS. Aucun produit ou test exécuté. Les huit spécifications sont une première rédaction de réalisation commune, non une adoption des choix AI/RV ni une affirmation de complétude de toutes les sources. La matrice conserve les destinations à instruire.

## Spécifications disponibles — lot 3

- [system/CONSTITUTION.md](system/CONSTITUTION.md)
- [system/TRANSMISSION.md](system/TRANSMISSION.md)
- [system/COLLECTIVES.md](system/COLLECTIVES.md)
- [system/TRADITION.md](system/TRADITION.md)
- [system/OPERATIONS.md](system/OPERATIONS.md)

Les 41 PC possèdent maintenant une destination de réalisation rédigée. Les cinq responsabilités développeur, les 30 types de relations, les sept phases, les sept compositions MR et les parcours V01–07 sont raccordés sans moteurs séparés. Les six simulations sont des études documentaires, pas des tests exécutés. Les sources sont exploitées partiellement et les décisions AI/RV restent à adopter/qualifier. Le lot 4 stabilisera l'architecture et les interfaces ; le lot 5 vérifiera les preuves et la complétude. Aucun changement scientifique normatif ni code produit.

## Spécifications disponibles — lot 4

- [architecture/ENGINE.md](architecture/ENGINE.md)
- [interfaces/CONTRACTS.md](interfaces/CONTRACTS.md)
- [interfaces/API.md](interfaces/API.md)

Le produit main et son snapshot sont inchangés. Le graphe de 13 zones/31 arcs et la répartition des 41 PC ont été contrôlés contre les données du chantier 6 ; les 13 F et 22 RT sont raccordées aux interfaces. Les décisions techniques nouvelles restent proposées à l'adoption, dont la cible native, la surface System, l'extraction move-only de Result et le partage d'ownership du bridge CPython avec les nouveaux bindings. Aucun build ni test produit n'a été exécuté. La matrice conserve 84 sources partiellement exploitées et 118 en attente à la fin du lot 4 (état historique ; voir lot 5).

## Spécifications disponibles — lot 5

- [verification/CONFORMANCE.md](verification/CONFORMANCE.md)
- [verification/EXPERIMENTATION.md](verification/EXPERIMENTATION.md)
- [delivery/BUILD.md](delivery/BUILD.md)
- [delivery/PROGRAM.md](delivery/PROGRAM.md)
- [delivery/USAGE.md](delivery/USAGE.md)

Contrôles de population : 202 sources et toutes destinations présentes ; 694 IDs et 178 lots joints sans doublon ni omission ; 18 PD/25 arcs ; 35 E et 236 AF ; 93 constats routés (pas 93 tests réussis). État de SOURCE-COVERAGE : 67 retained_reference, 135 partial. retained_reference conserve intentionnellement des données/matrices historiques à la source ; ce statut n'est pas une vérification sémantique exhaustive. Aucune ligne n'est rendue verified par simple affectation ou lien. Lire les réserves et les critères de préparation de PROGRAM. Le référentiel est rédigé, mais son adoption, l'examen sémantique détaillé des sources partielles et les preuves de code demeurent nécessaires ; aucune V1 livrée.

## Réception de la consolidation et utilisation du référentiel

Les orientations AI01–09 sont retenues **au niveau de la conception**, avec leurs qualifications dans [ENGINE](architecture/ENGINE.md). Les 21 spécifications et tous les repères antérieurs sont conservés. La bibliothèque est construite selon ses dépendances internes, ses supports et mécanismes communs ; son fonctionnement informatique sert le fonctionnement scientifique des systèmes TL, exposé par les cinq responsabilités utilisateur. Les contributions et la vérification traversent ces plans ; aucun découpage scientifique, humain ou de livraison n'impose à lui seul l'arborescence du code.

L'entrée ordinaire du contributeur est [PROGRAM](delivery/PROGRAM.md) et la carte préparée : définition, dépendances, interfaces, données exactes et preuves ; [USAGE](delivery/USAGE.md) décrit les parcours. Le mainteneur et C05 font le rapprochement avec l'autorité du snapshot et rendent les obligations directement exploitables. Voir [OBLIGATIONS.tsv](verification/OBLIGATIONS.tsv) (694 lignes de routage), [PREMIERES-OBLIGATIONS.json](verification/PREMIERES-OBLIGATIONS.json) (données exactes des cartes initiales et des contrats partagés) et [EPREUVES.md](verification/EPREUVES.md) (236 cas, 35 familles). Ces vues locales ne constituent ni un nouveau freeze scientifique ni une preuve produit. Les données source sont conservées intactes ; l'export des autres obligations est préparé au besoin par le mainteneur selon CONFORMANCE.

La préparation d'une interface et ses tests isolés peuvent précéder l'intégration de son fournisseur ; la réception d'une fonctionnalité exige les réalisations et preuves réelles. Aucun double de test n'est un second moteur scientifique. Les 135 lignes partielles de SOURCE-COVERAGE ne sont pas déclarées vérifiées par les compléments de cette consolidation ; les apports supplémentaires sont tracés et les lacunes restantes sont traitées selon le besoin et la réception sémantique. Les réserves scientifiques demeurent ouvertes dans leur portée ; aucune signature ou qualification n'est inventée.

La prochaine transition, après réception de la conception, est l'harmonisation des documents directeurs du produit, puis la qualification effective des contributions et la migration du backlog. Cette consolidation reste exclusivement dans implementation/ sur la branche de pré-implémentation ; aucun code, ADR produit, issue, milestone, snapshot ou contrat scientifique n'est modifié.

## Réception R1/R2 — première tranche

Au 5 décembre 2026, sept sources précédemment partielles ont été relues intégralement, confrontées aux sections de réalisation et leurs empreintes comparées au corpus épinglé ; les lacunes ciblées sont complétées dans CONSTITUTION, TRANSMISSION, REPRESENTATIONS, USAGE, EXPERIMENTATION et PROGRAM. La matrice compte désormais 7 verified, 128 partial, 67 retained_reference (202 sources). Les deux index reçus ne certifient pas leurs documents liés. Les comptes précédents décrivent les lots historiques.

R2 : les quinze RV ont une disposition initiale dans CONFORMANCE, à partir de l'étude d'arbitrages et des 32 contrats associés rouverts au snapshot ; cinq fichiers d'acceptance ont été relus. Distinguer représentation conforme, exécution conditionnelle, contradiction préservée, extension/révision et blocage normatif. EXPANSION-014 demeure bloqué. Aucune révision scientifique, aucune validation exhaustive des autres acceptances, aucune preuve produit. R1 et R2 restent ouverts ; pas de clôture V1 ni de migration du backlog.
