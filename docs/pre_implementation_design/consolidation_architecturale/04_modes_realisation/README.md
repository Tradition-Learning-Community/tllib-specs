# Chantier 4 — Détermination des modes de réalisation

4 décembre 2026. [Consolidation](../README.md) · [Catalogue PC01–41](../02_primitives_communes/CATALOGUE_PRIMITIVES_COMMUNES.md) · [Qualification QR01–08 et P01–07](../03_qualification_reemploi/README.md). Base au commit `4390dd6c0d4360fb935148a00cac7f4d3ce085d6`, produit main `ee41bfcb73621f297c805ae0249d5fd5dc535204` confirmé, snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`.

L'objectif est de transformer la qualification en choix concrets de réalisation, pas de refaire un inventaire. Les choix du chantier constituent une orientation de conception proposée à validation et intégration ; aucun changement des contrats en vigueur sans décision explicite.

| Lot | Livrable | Etat |
|---|---|---|
| 4.1 | [Modes des 41 primitives](MODES_PRIMITIVES.md) : réemploi, adaptation, composition, encapsulation, programmation, représentation/approximation | Réalisé, conditions de qualification indiquées |
| 4.2 | [15 dossiers d'arbitrage](ARBITRAGES_CONTRACTUELS.md) : modèles utiles, frontières, contradictions, révision/déplacement/retrait justifiés | Réalisé au périmètre ciblé ; révisions normatives à approuver |
| 4.3 | [Compositions MR01–07 et épreuve P08](COMPOSITIONS_ET_DECISIONS.md) : parcours, publication locale et réconciliation | Réalisé ; fixture exécutée, pas test produit |

**Décisions principales :** socle standard et runtime existants par défaut, pas de backend obligatoire nouveau ; CBLAS/OpenBLAS-LAPACK première piste native pour opérations complexes définies, Eigen alternative à comparer selon besoins, Odeint pour ODE non raides, HiGHS pour classe de problèmes définie, DLPack optionnel selon usages. Pas de pile numérique imposée. Adapter ArrayView/port/nanobind selon garanties ; composants scientifiques vivants et coordination locale propres à tllib, et réutiliser ressources natives. Mémoire/conservation selon usage, manifeste portable logique distinct de format physique. Les résultats P01–P07 ne constituent pas preuve d'apprentissage TL ; P08 est une fixture technique C++20 indépendante.

Le travail couvre les 41 PC et les dossiers critiques issus des chantiers 1–3. Il ne prétend pas avoir révisé individuellement les 694 contrats. Les cas R/E/A/Q, 236 épreuves, 35 familles et acceptances restent traçables. Aucun contrat, registry, maths, lock, dépôt produit ou dépendance modifié. Les propositions RV doivent être réconciliées explicitement ; les calculs indépendants peuvent être réalisés sans attendre toutes les questions scientifiques. Prochain chantier 5 : répartir responsabilités principales et contributives, langages, interfaces, tests entre les huit composants humains existants, pas huit modules.
