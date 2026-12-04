# Chantier 5 — Répartition des responsabilités entre les huit composants

4 décembre 2026. [Consolidation](../README.md) · [Chantier 4](../04_modes_realisation/README.md). Base `5a6e4f8aa83316bcaa00e379b687cef8e65bbf07`, tllib main `ee41bfcb73621f297c805ae0249d5fd5dc535204` contrôlé. Aucun nouveau découpage scientifique ou organisation de huit modules.

| Lot | Résultat | Etat |
|---|---|---|
| 5.1 | [Responsabilités et travaux](RESPONSABILITES_ET_TRAVAUX.md) : 41 PC, 22 unités de responsabilité RT, 7 compositions MR, 15 dossiers RV | Réalisé — attribution de conception |
| 5.2 | [Frontières, interfaces et tests](FRONTIERES_INTERFACES_ET_TESTS.md) : 13 frontières, langages, dépendances de travail et 35 familles de vérification | Réalisé — responsabilités et garanties |

## Résultat

Les huit composants et labels actuels sont conservés. Chaque PC a un principal de réalisation, des contributions concrètes et un RT associé ; les RT17–22 couvrent les surfaces transversales qui ne sont pas des primitives scientifiques. Les 236 variantes d'épreuves sont conservées. Le travail de C05 distingue preuve de conformité et instruction de révision, l'autorité normative reste tllib-specs. C01 porte la publication scientifique des effets ; C02 coordonne exécution et réconciliation ; C04 garantit représentation et lifetime ; C03 expose sans science parallèle. C06 pilote mesure/optimisation, C07 build et intégration de dépendances, C08 usages et exemples.

Le choix de 22 RT est une granularité de répartition, non de nouveaux lots de développement. Leur allocation n'implique ni nouveaux effectifs, ni 22 issues, ni modification des issues actuelles. Les personnes habilitées seront désignées par la gouvernance existante. Les issues #10/#11/#12 restent points de rattachement ; #231 reste ciblée. Milestones non obligatoires selon politique actuelle ; inventaire complet non vérifié (endpoint refusé), réconciliation au chantier 7. Les 18 documents produit relus et les contrôles de couverture sont tracés dans 5.1 et 5.2.

Les décisions de responsabilité n'ont ni révisé les ADR, ni arrêté les dépendances définitives, ni exécuté de tests du produit, ni modifié tllib, contrats, lock ou GitHub issues. Les propositions RV restent à approuver, et le chantier 7 assurera la réconciliation des 694 contrats. **Prochain chantier : 06 — architecture intégrée**, sur les dépendances et frontières réelles, les parcours et les coûts.
