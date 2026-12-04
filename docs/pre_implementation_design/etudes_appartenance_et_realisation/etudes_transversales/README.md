# Études transversales du design — groupe 12

**Première passe critique — 4 décembre 2026.** [Méthode](../README.md), [index de conception](../../conception/README.md). Sept fiches : [Artefacts et Livre sacré](ARTEFACTS_ET_LIVRE_SACRE.md), [Cadre pratique](CADRE_PRATIQUE.md), [Rites et rituels](RITES_ET_RITUELS.md), [Maturation](VOIES_MATURATION.md), [Mission et constitution](MISSION_ET_CONSTITUTION.md), [Parcours](PARCOURS_SYSTEME_TL.md), [Interactions, composition et simulation](INTERACTIONS_COMPOSITION_SIMULATION.md).

Ce groupe ne rajoute aucun TLC-FC au décompte de 694. Il porte sur des besoins de fonctionnement qui ne sont pas suffisamment capturés par les features isolées. Les décisions ART/LS, CP, RR, voies de maturation, Mission/Portée/formulation, constitution/parcours, IC et bilan SIM-006 ont été consultés dans leurs sections pertinentes. Les deux textes maths/integration ont été lus, ainsi que les objectifs/interdictions de 35-006/016, 34-034/097, 25-007 et 13-001 ; autres raccords réutilisent les études précédentes. Pas de relecture complète de chaque scénario, acceptance, manuscrit ou exercice de référence. Le périmètre alpha/bêta/stable, questions ouvertes et index de conception ont été consultés ; ils orientent les cas de livraison et tests, mais ne fixent pas un découpage immuable. Aucun test logiciel ou expérimental effectué.

## 1. Besoins qui traversent réellement les domaines

| Besoin | Raccord |
|---|---|
| Formulation et constitution évolutive | Mission/Problème, système, acteurs, rôles, ressources et conditions |
| Identités, références et révisions | Entités, objets, CP, Artefacts, corpus, relations, formes et occurrences |
| Accès et utilisation des ressources | Contenus natifs, sélections, espaces et bases, ownership, disponibilité et effets |
| Activités et sollicitations | Pratique, maturation, rites, interventions, transmission, demandes globales/ciblées |
| Composition et compatibilité | Fonctions, opérateurs, conditions, représentations, domaines et effets |
| Observations et décisions | ER, reconnaissance, fidélité, expression des besoins et qualification |
| Consultation et continuité | Vues ciblées, historique, versions, sauvegarde selon usage et réconciliation |
| Simulation/expérience | Modèles définis, isolation et reproductibilité, comparaison réelle et preuve scientifique |

Ces rapprochements ne constituent pas l'inventaire consolidé de primitives ; ce travail appartient à la seconde passe. Une fonction de recherche ou une vue d'instances peut servir plusieurs concepts sans les rendre scientifiquement identiques. Une façade n'exige pas une classe native homonyme. Les opérations scientifiques utiles doivent être rendues réalisables, avec réemploi des bibliothèques et compositions, sans faire coder chaque relation au développeur. Ni super-objet de système possédant tout, ni sept moteurs transversaux, ni nouveau framework ML.

## 2. Vérification de l'existant et écarts

Le HEAD produit main a été vérifié à `ee41bfcb73621f297c805ae0249d5fd5dc535204`. L'arbre récursif non tronqué contient les headers publics build_info, core/{array_view,identity,result}, generated/feature_metadata, providers/provider, runtime/{execution_context,registry}, shared/contracts ; tests d'ArrayView, identité, shared contracts, runtime/provider, Python/parité/buffers, qualité, consommation et specgen. Pas de header public identifié de gestionnaire vivant de système, d'activité, CP ou corpus dans cet inventaire. Ce n'est pas un audit exhaustif de chaque implémentation. Les lectures des groupes précédents établissent la vue CPU 1D/2D limitée et le runtime à executor explicite et registre gelé, pas une API générale de ressources, une transaction globale ou une persistance scientifique complète. Le produit doit encore réaliser ces raccords. Réutiliser ou simplifier les fondations selon leur utilité réelle et preuves, ne pas les considérer comme intangibles.

## 3. Appartenance candidate et clôture de périmètre

| Composant | Travaux candidats |
|---|---|
| 01 Core/API C++ | Gestion d'identité/instances et conditions scientifiques, compositions et effets propres à TL |
| 02 Runtime & Providers | Activités, sollicitations, invocation, accès/capacités, cohérence locale et réconciliation |
| 03 Python API & Bindings | Entrée développeur, façades et composition de moyens classiques, accès/consultation |
| 04 Data & Interoperability | Représentations, références/versions, sélections, ressources, ownership, I/O et compatibilité |
| 05 Scientific Conformance | Tests des parcours, propriétés, attribution et frontières, reprise, oracles |
| 06 Performance & Optimization | Accès ciblé, calculs implicites, réduction des copies, coûts et benchmarks |
| 07 Build, CI & Distribution | Chaîne commune, outils et intégrations utiles, reproductibilité et installation |
| 08 DX & Documentation | Interfaces et exemples utilisables, limites, continuité et scénarios intégrés |

Le catalogue de référence des onze groupes couvre 36 domaines et 694 packages au niveau documentaire. Ce groupe complète les périmètres transversaux annoncés. Les exercices immobiliers et physiques, les six familles historiques et la revue IML/Low Data sont des cas/références de conception, non de nouveaux domaines. Les questions ouvertes (schèmes, acquisition, reconnaissance, composition, effets et Tradition) ne sont pas déclarées résolues. La proposition alpha/bêta/stable privilégie initialement classification et régression, mais le choix des tranches et jalons doit être réexaminé à partir des dépendances et de l'utilité réelle, sans enfermer le produit dans cette trajectoire ni imposer une séquence aux contributeurs open source.

**Première passe d'appartenance achevée dans le périmètre des douze groupes**, pas une validation exhaustive de tous les fichiers du dépôt ni une preuve de fonctionnement. Aucune dépendance ni API définitive, aucun nouveau moteur ni modification de maths/registry/handoff, code tllib, issue, milestone ou manuscrit. Prochaine passe : rapprocher les fiches et les 694 obligations par besoins réels, dédoublonner et qualifier les primitives, déterminer ce qui relève de réemploi, composition, réalisation native, documentation, adaptation ou retrait justifié ; réexaminer l'existant, établir la répartition entre les huit composants, dépendances, interfaces et tests, puis proposer les modifications de directives et lots. Ne pas reprendre les études depuis zéro ni considérer le nombre 694 comme intangible.
