# Chantier 3 — Qualification des possibilités de réemploi

4 décembre 2026. [Consolidation](../README.md) · [Catalogue source PC01–PC41](../02_primitives_communes/CATALOGUE_PRIMITIVES_COMMUNES.md). Catalogue au commit `461cdfdf000cc00d70c877d0b2a49df083efebd9` ; tllib main au commit `ee41bfcb73621f297c805ae0249d5fd5dc535204` contrôlé. Le chantier repart des résultats consolidés, pas du manuscrit ni d'un nouvel inventaire des 36 domaines.

## Résultats des quatre sous-lots

| Lot | Livrable | Etat |
|---|---|---|
| 3.1 | [Cartographie des 41 PC et code réel](CARTOGRAPHIE_REEMPLOI.md) | Lecture et qualification réalisées ; build tllib bloqué localement |
| 3.2 | [Bibliothèques, standards et frontières](SOLUTIONS_ET_METHODES.md) | Criblage documenté, licences principales et maintenance apparente ; dépendances finales non sélectionnées |
| 3.3 | [Méthodes exploitables et conditions](SOLUTIONS_ET_METHODES.md#3-m%C3%A9thodes-et-r%C3%A9sultats-de-recherche-exploitables) | Réalisé dans le périmètre fonctionnel ; aucune nouvelle théorie TL |
| 3.4 | [Essais mesurés P01–P07 et arbitrages](ESSAIS_ET_ARBITRAGES.md), [sources et résultats bruts](spikes/) | Prototypes indépendants exécutés ; limites documentées |

Les 41 primitives ont chacune une orientation principale (D direct 1, A adaptation 15, C composition/réemploi 13, N responsabilité propre 12) ; le classement n'est ni une estimation d'effort ni un nombre de classes. Les 236 épreuves du chantier 2 sont conservées ; les 7 essais sont ciblés, non substituts aux familles E01–E35.

## Décisions de qualification à transmettre au chantier 4

| Repère | Orientation justifiée |
|---|---|
| QR01 | Conserver fondations C++20, Result, ArrayView, registry/providers, ExecutionContext, références contractuelles, binder nanobind déjà décidé ; étendre dans leur portée, aucun deuxième moteur. |
| QR02 | Utiliser standard et compositions simples pour identités, collections, temps, gardes et petits calculs ; ne pas créer de wrapper par PC. Réaliser règles scientifiques de portée/qualification dans tllib. |
| QR03 | Pour opérations d'algèbre dense et spectrales complexes, réutiliser backend éprouvé. P01 : fournisseur de BLAS optimisé change réellement le coût, LAPACK oracle exact à l'erreur flottante. Eigen reste candidat à comparer ; ne pas sélectionner une pile numérique obligatoire sans besoins et preuve. |
| QR04 | Choisir liste/CSR/opérateur factorisé selon structure. P02/P05 mesurent économies substantielles pour graphe creux et opérateur Kronecker particulier ; ne pas généraliser à tout graphe, fibré ou tenseur. Rapprocher modèles concrets du chantier 1 et réviser si nécessaire. |
| QR05 | Réutiliser solveurs/AD adaptés : Odeint P03, SciPy HiGHS P07, AD du modèle si disponible ; LP/QP/ODE et autres classes distinctes, pas d'optimiseur ou solveur TL universel. Dérivées et contraintes non définies restent à instruire. |
| QR06 | Conserver les supports natifs et échanges explicites. P06 confirme le partage CPU externe ; DLPack candidat conditionnel, clone pour isolation quand nécessaire ; pas de GPU/interop imposés. P04 confirme le résumé historique exact dans modèle stationnaire spécifique, pas substitution de MEMORY-004. |
| QR07 | Développer le résidu spécifiquement TL : identités/révisions vivantes, associations et relations, observations, examen et décision, composition/initiative des activités, cohérence des effets, réconciliation, continuité. Employer primitives existantes et ressources hôte, pas 36 services d'infrastructure. |
| QR08 | Séparer bibliothèque interne, intégration optionnelle, ressource externe et outil de recherche/conformité ; Python expérimental n'est pas un deuxième moteur normatif. Vérifier licences/versions/ABI/CI avant choix, conserver build offline. |

## Passer au chantier 4

Partir de la matrice PC et de QR01–08 pour choisir, par besoin, réemploi/adaptation/composition/programmation/approximation/représentation/révision/déplacement/retrait. Les propositions de révision doivent être instruites et reliées aux handoffs, registry, acceptances et décisions de design pertinents, sans être intimidées par structural_only/not_ready et sans annoncer la conformité à une directive ancienne. Examiner les contradictions et les modèles concrets utiles, y compris calcul spectral, géométrie finie, expressions et dynamiques, effets et continuité. Les risques restant à arbitrer (Eigen non essayé, packaging multiplateforme, ressources GPU, solveurs selon charge, transactions d'instances et état externe) sont détaillés dans le document d'essais ; ils n'empêchent pas la réalisation des mécanismes indépendants. Aucune preuve expérimentale d'apprentissage TL, benchmark produit ou validation des 694 contrats n'est revendiquée. Aucun code tllib, contrat normatif, lock, dépendance ou API modifié. La cartographie est exploitable pour le chantier 4 et pourra être révisée avec résultats supplémentaires.

## Complément de qualification : mécanismes et architectures

Le réemploi a été complété à un niveau supérieur aux PC : mécanismes complets et architectures de travail disponibles, en réutilisant la revue scientifique et les études de conception déjà produites. Voir [cartographie complémentaire](CARTOGRAPHIE_REEMPLOI.md#complément--raccordement-des-mécanismes-et-architectures-existants) et [comparatif](SOLUTIONS_ET_METHODES.md#complément--choix-des-mécanismes-complets). Les quatre modes D/A/C/N, les 41 PC, les 22 RT et les 18 PD restent inchangés. Une responsabilité scientifique nouvelle peut être réalisée avec un mécanisme technique entier déjà existant. L'orientation est de comparer un mécanisme hôte adéquat à une composition native minimale, de conserver les conditions/effets TL et de ne développer que le résidu justifié. Ce complément documentaire n'est ni un cinquième sous-lot autonome ni une nouvelle passe ; il ne constitue pas une qualification de versions, un test exécuté ou une adoption de dépendance.
