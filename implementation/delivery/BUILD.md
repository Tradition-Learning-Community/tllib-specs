# Build, distribution, compatibilité et sécurité
> Spécification de réalisation consolidée ; orientations de conception adoptées, interfaces et preuves produit à qualifier. Baselines : conception `f6a61247f18faafe2989f325b5c0ac1b42927754`, produit `ee41bfcb73621f297c805ae0249d5fd5dc535204`, snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`. Aucun test produit exécuté dans ce lot. Les contrats et acceptances du snapshot ont priorité ; les résultats historiques ne sont pas des preuves de réalisation.

## 1. Socle et choix proposés

Réutiliser le CMake, la CI et les politiques du produit. [ENGINE](../architecture/ENGINE.md), [API](../interfaces/API.md), AI01–09 fixent les orientations retenues ; F01–13 définissent les frontières à préciser par tranche. PD01 : maintenir tllib::core INTERFACE, ajouter une cible scientifique compilée C++20 (tllib::tllib candidate STATIC/PIC à adopter) avec install/export/config et consommateur externe. Pas de dépendance Python pour C++ ; lier le même moteur via nanobind et préserver le bridge CPython de providers. Pas de deuxième moteur, pas de dépendance numérique obligatoire tant que non motivée. Les deux écarts Result move-only et accès/ownership du registre et de la cancellation du bridge sont à réaliser puis tester, pas présumés résolus.

Le produit conserve le snapshot et le lock ; pas de téléchargement implicite de la science ou de provider au runtime. L'adoption des choix ABI, noms et chemins de code demande revue des ADR et du contrat produit. Conserver les constructions et tests actuels durant l'extension.

## 2. Réception incrémentale

| Travail | Preuves attendues, sur commit identifié |
|---|---|
| CMake natif | Configuration propre et offline avec prérequis disponibles, build Debug/Release selon politique, CTest/JUnit, installation dans préfixe neuf, find_package et consommateur externe sans Python ; core et cible compilée. |
| Python | Wheel CPython 3.12 selon baseline, installation en environnement vierge sans arbre source, import, typing, mêmes résultats/erreurs, vérification ownership/lifetime, bridge et nanobind. N'étendre les versions/plateformes qu'après preuve. |
| Qualité/CI | Conserver jobs et gates existants, ajouter les cas affectés, compilation stricte selon politique, tests d'intégration et sanitizers existants ; aucun job fictivement déclaré vert. |
| Compatibilité | Versions/schema/identifiants, lock et descripteurs opaques, captures et refus des versions incompatibles. Documenter rupture/migration ; aucune promesse d'ABI stable non adoptée. |
| Dépendances | Inventaire, versions/licences, origine, disponibilité offline, portabilité, coûts et garanties numériques ; vérifier données de distribution et obligations des licences. |
| Sécurité | Audit parsing/longueurs/overflow, ressources et lifetime, capability/provider non autorisé, symlinks/path traversal et entrées malveillantes lors de restitution, effets externes et secrets. Aucune exécution d'un objet capturé comme code. |
| Release | Artefacts installables, empreintes et provenance, tests et acceptances réels, rapports de sécurité/licences, benchmarks et docs ; gates G6-1/2/4/6/7 et V1 au même commit/snapshot. |

Les plateformes et versions réellement supportées sont celles des politiques tllib ; une plateforme cible n'est pas une plateforme testée. Ne pas déduire un support GPU ou un gain de la seule disponibilité du backend. P09 est un oracle indépendant, P01–08 des mesures de portée limitée (voir EXPERIMENTATION).

## 3. Procédure de contribution technique

Consulter les presets et workflows au commit effectif. Depuis un clone propre, configurer par la procédure officielle, construire, exécuter CTest avec JUnit, installer dans un préfixe neuf et compiler le consommateur contre l'installation, puis tester wheel et bridge dans un environnement isolé. Exécuter les gates conformance, qualité, compatibilité, licence et sécurité applicables ; conserver journaux et artefacts. Reproduire les erreurs négatives sans élargir le périmètre scientifique. Les options CMake nouvelles seront précisées lors de T-B ; ne pas documenter comme disponibles des targets ou commandes encore candidates.

Références produit :
- [FOUNDATION-BEFORE-DOMAINS.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/FOUNDATION-BEFORE-DOMAINS.md)
- [CI-OPERATIONS.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/CI-OPERATIONS.md)
- [QUALITY-LOCAL.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/QUALITY-LOCAL.md)
- [PLATFORMS-2027.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PLATFORMS-2027.md)
- [PYTHON-WHEEL-PACKAGING.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PYTHON-WHEEL-PACKAGING.md)
- [COMPATIBILITY-IMPLEMENTATION.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/COMPATIBILITY-IMPLEMENTATION.md)
- [SECURITY-QUALITY-COMPATIBILITY.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/SECURITY-QUALITY-COMPATIBILITY.md)
- [LICENSE-GATE.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/LICENSE-GATE.md)
- [DEFINITION-OF-DONE.md](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/DEFINITION-OF-DONE.md)

## 4. Niveaux de livraison

I1 socle utilisable et premiers calculs prouvés ; I2 boucle contextualisée ; I3 collectifs/continuité ; I4 conformité intégrale V1. Les versions intermédiaires peuvent être expérimentales et explicitement limitées. Une alpha scientifique requiert de vraies opérations intégrées et leurs preuves, pas une API squelette ; beta élargit et stabilise le périmètre prouvé. La V1 n'est publiable qu'avec couverture intégrale de son snapshot et tous les critères de DEFINITION-OF-DONE. Ni les lots documentaires ni une compilation seule ne sont une release.

## Build parallèle et preuve d'intégration

Conserver le socle existant et construire T-B comme extension de CMake, pas comme réorganisation globale. Les cibles et headers de la tranche sont communiqués à C01/C03/C04/C05 avant les travaux consommateurs. Le moteur doit être compilable/testable sans Python ; la façade Python peut préparer les stubs, tests et adaptations sur une interface convenue avant livraison de la cible native. Les tests qui utilisent des doubles restent isolés des tests du produit, et ces doubles ne sont ni installés ni empaquetés. Ne jamais remplacer au chargement un moteur indisponible par une réalisation scientifique Python.

Pour chaque tranche : tests unitaires du fournisseur ; tests indépendants du consommateur sur le contrat ; build/link réel et tests de raccord ; consommateur CMake installé ; wheel installée dans un environnement propre si surface Python ; preuve de parité, d'ownership et d'erreurs. La CI doit signaler explicitement la partie non intégrée, sans prétendre qu'un test de façade prouve la science. Les commandes et presets sont ceux effectivement présents dans tllib, aucune commande de nouvelle cible n'est annoncée comme exécutée.

Les ADR et la documentation officielle de tllib seront harmonisés après réception de cette conception ; la sélection et la qualification des backends, la compatibilité CPython et les choix ABI demeurent des travaux du produit. Aucun fichier de build, workflow, label, issue ou milestone du produit n'est modifié dans ce lot.

