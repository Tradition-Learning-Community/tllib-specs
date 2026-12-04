# 6.3 — Parcours discriminants et validation

[Architecture](ARCHITECTURE_CIBLE.md) · [Graphe](DEPENDANCES_TECHNIQUES.md). Les parcours sont des tests de conception, pas des workflows obligatoires ni résultats de conformité TL. Les 35 familles E et 236 cas sources restent conservés, pilotes du chantier 5.

| Parcours | Moyens fournis | Composition | Critères et contre-épreuves |
|---|---|---|---|
| V01 — Fondation et complément (MR01) | Mission/Problème, ressources utiles, M0/C0, candidats et conditions selon design | API/system→state/resources/registry, domains examine, state publie associations | Système minimal, limites explicites ; ajouter ressource/participant sans recréer catalogue, ni admission/maîtrise automatique. E01–07/E24–25. |
| V02 — Régression informée (MR02/03) | Modèle natif, données éventuellement limitées, Principes et moyens de Pratique définis | system/resources→runtime ou domains/numeric ; observation state, examen domains, effet autorisé system/state | Pas de loss/batch imposé, pas de copie systématique, score correct ≠ Compétence. E09–10/E13–17/E23–31. |
| V03 — Mission ouverte, génération/décision (MR01/02/03) | Problème/critères sans solution connue, exploration et capacités natives | system/resources→appel/recherche domains/numeric, observations, examen et contribution | Maître peut ignorer solution, aucune cible inventée, aucun modèle automatiquement acteur. E05/E07/E15/E23–24/E27. |
| V04 — Relais et Cohortes évolutives (MR02/04) | Participants, Message et contenus requis, preuves de reconnaissance | state associations→domains examen→system/state publication ; graphe dérivé si utile | Transmission ≠ appropriation ; admis ≠ reconnu, quatre preuves de relais selon contrat, Cohortes coexistantes et retrait local. RV03 avant revendication révisée. E02/E06/E11/E23–25. |
| V05 — Régulation/effets externes (MR03/06/07) | Observation, règle, intervention définie et port mutateur | domains→system→registry/providers ; observation/incertitude state ; réexamen et commit ou réconciliation | Réponse invalide après mutation : pas de retry, ancien résultat préservé, inspection attribuable avant effet scientifique. E17/E19/E25/E28/E34. P08/P09 techniques. |
| V06 — Simulation et comparaison frugale (MR03/04/05) | Protocole A/B/C, mêmes informations/moyens pertinents, ressources isolables | system/resources isole, domains/numeric calcule, state observe ; C06 mesure, C05 portée | Simulation non publiée dans réel, aucune branche/Tradition déduite ; budget égal vs qualité cible, coût complet. E18/E22/E29–31. |
| V07 — Consultation historique/continuation/réemploi (MR04/05) | Références aux acquis/révisions, états natifs selon usage, ressources et conditions | system/state/domain sélection, resources capture, codec encode, system restitue/vérifie | Consultation partielle ≠ reprise exacte ; manque/incertitude conservés ; continuation garde identités, réemploi ne transfère pas qualification. E03/E12/E20–21/E33–35. |

Ces parcours composent un moteur, sans dépendance à un paradigme ML ni dataset universel. Les conditions exactes viennent des handoffs applicables ; les RV restent propositions et les acceptances actuelles inchangées.

## P09 — Prototype indépendant effectivement exécuté

[Script reproductible](spikes/run_p09.sh) · [Journal](spikes/p09.txt). Linux x86_64, GCC 14.2.0, CMake 3.31.6, Ninja, C++20 et -Wall -Wextra -Wpedantic -Werror. Trois unités compilées : état, interprétation pure de réponse technique, façade PImpl composant un port explicite. Cible INTERFACE + archive statique PIC, installation locale puis projet externe find_package(p09 CONFIG REQUIRED), build et CTest ; contrôles explicites par exceptions actifs en Release. Commande : bash spikes/run_p09.sh. Répertoire temporaire supprimé ; pas d'installation globale.

| Vérification | Résultat |
|---|---|
| Bibliothèque native distincte, installée et consommateur CMake | PASS |
| Catalogue fixe, deux liaisons de ressources ajoutées | PASS |
| Ressource absente sans fallback | PASS |
| Cible a explicite, b non appelée | PASS |
| Cible b explicite, même interface de port | PASS |
| Mutation de a suivie de réponse invalide, ancienne observation conservée | PASS |
| Aucun retry aveugle, compteur inchangé | PASS |
| Capture conserve incertitude | PASS |
| Ressource b indépendante poursuit | PASS |
| Inspection explicite sans réinvocation | PASS |
| Dépendance absente empêche contrôle de disponibilité | PASS |
| Liaison explicite permet contrôle de disponibilité, pas restauration exacte | PASS |
| ldd consommateur sans bibliothèque Python dynamique | PASS |

Treize vérifications imprimées et CTest externe réussi. Empreintes Git locales du script et journal : 0f0dacdb8f462865650c13c5df195b26b9a6576e et 6081777381d881479482881ae1ce840573fc0cd7. SHA-256 : 83bcb6d953d0e70e561e5d3e2404d61eecb1c7fd7c55cf6b0d47d08086aa747b et 87eaae2ac35682445be4245c8125e6d3486fc545d8a12130cd3da221105cfed8.

Limites : prototype **sans code tllib**, faux inventaire fixe et faux ports, synchrone monothread sans réentrance ; capture mémoire, pas codec réel ni reprise exacte ; inspection fake suffisante uniquement dans ce scénario. Pas de test réel FeatureRegistry/ProviderRegistry, alias mutable, exception d'allocation, concurrence (P08 fixture séparée), persistance, nanobind/Python, GPU, Windows/macOS ou conformité scientifique. La mission chaîne est seulement fixture technique. DNS GitHub bloqué dans conteneur, produit inspecté via connecteur ; aucun build/test du produit, ni gain TL démontré.

## Preuves attendues de l'architecture réelle

| Vérification | Preuve | Responsabilité |
|---|---|---|
| G6-1 Build et distribution | Graphes réels, consommation CMake core et façade sans Python après install, config exportée résout dépendances, build offline | C07 + C01 |
| G6-2 Parité | Wheel CPython 3.12, nanobind et bridge, typing, erreurs, lifetime, mêmes cas observables | C03 + C01/02/04/05/07 |
| G6-3 Situation vivante | V01–03 natifs puis Python selon API ; conditions, révisions, observations et absence de moyens ; pas d'effet implicite | C01 + C02/04/05 |
| G6-4 Runtime et effets | Deux ressources via vrai port/config, alias, preflight unique, structural_only refusé, conflits, annulation, erreur avant/après effet, réconciliation | C02 + C01/04/05 |
| G6-5 Transmission et continuité | V04/V07, reconnaissance/filiation, compatibilité de capture/reprise, manque, sécurité de lecture | C01/C02 + C04/05/07 |
| G6-6 Coûts et numérique | Oracles et baselines P01–08 dans leur portée, charges réelles, copies/allocations/coût complet, non-régression | C06 + C01/04/05/07 |
| G6-7 Conformité et usage | Acceptances liées à JUnit réussi selon snapshot adopté, exemples vérifiés, quatre niveaux de justification distincts, V1 complète | C05/C08 + propriétaires/mainteneurs |

Ce sont des vérifications à intégrer aux E et gates existants, pas sept nouveaux gates administratifs. Linux x86-64 CPython 3.12 reste Tier 1 fondations seulement. Respecter la revue et la migration des RV ; aucun test candidat ne valide la norme actuelle. Les tests Python, ABI, licences transitives, backend sélectionné, durabilité, concurrence et interfaces natives restent à réaliser dans produit.

## Sortie chantier 7

Les 41 PC sont placées une seule fois en responsabilité principale ; 101 arcs logiques PC, 10 includes directs et 31 arcs cibles ont été contrôlés. Les 22 RT, 13 F, 7 MR, 15 RV, 35 E/236 cas sont conservés par raccordement. Transformer l'architecture en programme : fondations conservées, extensions communes nouvelles, tranches verticales, migration/révision de directives, travaux RT17–22. Réconcilier les 694 contrats, 36 domaines, 178 lots, issues et jalons réels ; ne pas préserver nombres pour eux-mêmes ni créer un ticket par PC/zone. V1 demeure intégrale selon snapshot adopté. Aucun code, norme, lock, dépendance, issue ou ADR produit modifié.
