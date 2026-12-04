# 6.1 — Dépendances techniques et graphe cible

[Architecture cible](ARCHITECTURE_CIBLE.md) · [Parcours](PARCOURS_ET_VALIDATION.md) · [Données du graphe](DEPENDANCES.json) · [Chantier 6](README.md).

Source : tllib main [ee41bfcb](https://github.com/Tradition-Learning-Community/tllib/tree/ee41bfcb73621f297c805ae0249d5fd5dc535204), consolidation `d608102b723b829704a1b5b4af0ec1e2a68b2349`, snapshot 07439babd59c657354e3200ed24c55e2e3eeb72c. HEAD contrôlés. Lecture directe de CMakeLists.txt, cmake/tllibConfig.cmake.in, tests/consumer/CMakeLists.txt, des neuf headers et du bridge CPython ci-dessous ; ADR-003/005/006 ; docs/v1/{ARCHITECTURE,PRODUCT-CONTRACT,FOUNDATION-BEFORE-DOMAINS,PROVIDER-PORT-AND-REGISTRY,NATIVE-RUNTIME-PROVIDERS,PYTHON-CXX-PARITY,SCIENTIFIC-DATA-NUMERICS-DECISIONS}. Réutilisation de PC/QR/RV/MR/RT/F/E des chantiers 1–5, relecture AF11/16 et fiches Mission/constitution, parcours et interactions/simulation. Pas de reprise du manuscrit.

## 1. Existant vérifié

| Fichier | Includes internes directs |
|---|---|
| `include/tllib/build_info.hpp` | Aucun |
| `include/tllib/core/identity.hpp` | `tllib/core/result.hpp` |
| `include/tllib/core/result.hpp` | Aucun |
| `include/tllib/core/array_view.hpp` | `tllib/core/result.hpp` |
| `include/tllib/shared/contracts.hpp` | `tllib/core/identity.hpp` |
| `include/tllib/providers/provider.hpp` | `tllib/core/identity.hpp`, `tllib/runtime/execution_context.hpp` |
| `include/tllib/runtime/execution_context.hpp` | `tllib/core/result.hpp` |
| `include/tllib/runtime/registry.hpp` | `tllib/providers/provider.hpp` |
| `include/tllib/generated/feature_metadata.hpp` | Aucun |
| `bindings/python/native/provider_bridge.cpp` | `tllib/providers/provider.hpp`, `tllib/core/array_view.hpp`, `tllib/runtime/execution_context.hpp` |

Extraction littérale : dix fichiers, 10 arcs, aucun cycle dans ce périmètre. Ce n'est pas la sortie d'un compilateur avec toutes ses transitives système. CMake exporte aujourd'hui `tllib::core` INTERFACE C++20, headers et config ; module optionnel `_native` du bridge CPython lié à Python3::Module. Tests natifs/consommateur externe lient core. Pas de cible scientifique compilée ni de source de système vivant dans l'arbre. Le clone local reste bloqué par DNS github.com ; aucun build du produit.

Ne pas transformer runtime et providers en deux targets mutuellement dépendantes : Provider inclut ExecutionContext, registry inclut Provider. Conserver les frontières context → core, providers → context/core, registry → providers. Context et registry restent dans runtime, pas de bibliothèques séparées.

## 2. Types de dépendances à distinguer

| Nature | Interprétation |
|---|---|
| Normative | Définitions, obligations, acceptances, dépendances de contrats ; freeze exige les dépendances déclarées présentes et acycliques. Un lien scientifique n'est pas automatiquement un arc de registration. |
| Fonctionnelle PC | Moyens requis par une variante ; les 101 arcs logiques du catalogue sont acycliques, pas des imports. |
| Compilation/link | Déclarations/types et symboles/bibliothèques réellement utilisés ; sens unique, installabilité. |
| Exécution | Appel, callback, capacité, feedback, conditions et effets ; boucles possibles sans cycle d'includes. |
| Données | Références, owners, révisions, capture et fermeture relative à usage ; cycles de références permis, parcours avec visited. |
| Travail/preuve | RT, oracles, revues, contributions ; ne deviennent pas dépendances runtime. |

Projection effectivement calculée des 101 arcs PC sur les propriétaires du chantier 5 :

| Demandeur → prérequis | Nombre | Exemple |
|---|---:|---|
| C01 → C04 | 7 | PC09 → PC08 |
| C02 → C01 | 15 | PC23 → PC02 |
| C04 → C01 | 3 | PC26 → PC09 |
| C04 → C02 | 1 | PC25 → PC23 |
| C02 → C04 | 4 | PC27 → PC25 |
| C01 → C02 | 2 | PC41 → PC39 |

Le cycle C01→C04→C02→C01 démontre le problème du découpage naïf par responsabilités humaines, **pas un cycle dans le code actuel**. PC41 utilise capture et codec mais sélectionne aussi les racines avant capture : séparer le choix d'usage des moyens d'accès et de l'encodage.

## 3. Graphe cible

Flèche = demandeur → fournisseur. Les arcs sont autorisés pour les usages nécessaires, pas imposés à tous les fichiers. Les zones ne sont pas des targets.

| Zone | Fournisseurs internes directs |
|---|---|
| core | — |
| shared | core |
| generated | — |
| context | core |
| providers | core, context |
| registry | providers |
| numeric | core |
| state | core, shared |
| resources | core, providers, context |
| domains | core, shared, numeric, state |
| codec | core, shared, state |
| system | core, shared, generated, context, registry, resources, domains, state, codec |
| bindings | core, context, providers, system |

```mermaid
flowchart TD
  shared --> core
  context --> core
  providers --> core
  providers --> context
  registry --> providers
  numeric --> core
  state --> core
  state --> shared
  resources --> core
  resources --> providers
  resources --> context
  domains --> core
  domains --> shared
  domains --> numeric
  domains --> state
  codec --> core
  codec --> shared
  codec --> state
  system --> core
  system --> shared
  system --> generated
  system --> context
  system --> registry
  system --> resources
  system --> domains
  system --> state
  system --> codec
  bindings --> core
  bindings --> context
  bindings --> providers
  bindings --> system
```

13 zones, 31 arcs proposés, contrôle DFS/topologique sans cycle, ordre prérequis d'abord : core → shared → generated → context → providers → registry → numeric → state → resources → domains → codec → system → bindings. JSON : includes observés, arcs cibles et placement des 41 PC. Le contrôle est documentaire, pas une compilation des futurs fichiers. Les backends natifs vont derrière numeric, privées à l'implémentation ; CPython/nanobind sont des dépendances de binding. Tests/outils Python/CI ne sont pas importés par le moteur.

## 4. Résolution des dépendances difficiles

| Risque | Solution retenue |
|---|---|
| Etat ↔ ressources | Clé de portée générique si utile en core, identité scientifique dans state ; state référence la ressource par valeur, ne possède ni ProviderRegistry ni PyObject. System résout explicitement via resources. |
| Relations ↔ graphe numérique | Domaine produit projection/convention ; numeric calcule sur valeurs/vues, sans connaître Cohorte ou Tradition. PC17 est partagé entre projection et calcul. |
| Histoire ↔ calcul | State donne fenêtre/portée ; numeric reçoit valeurs/fonction/noyau défini ; domains examine. Aucun noyau ne dépend du stockage. |
| Conditions ↔ exécution ↔ publication | Domains examine sur projections, fonctions fournies ou résultats ; system mobilise le runtime ; state réalise le commit interne sur révisions. Aucun callback sous verrou d'état. |
| Effet externe ↔ état interne | Port signale issue technique ; system conserve incertitude et observation attribuée ; domains décide l'effet scientifique permis. Pas de reconnaissance dans Provider. |
| PC39/40/41 | System sélectionne racines, coordonne capture via resources, codec encode la projection. Decode→contrôle→résolution→construction sous system ; codec ne rappelle pas system. |
| Calcul local ↔ guard normatif | Kernel pur direct, réalisation normative unique avec gardes du registre ; aucune invocation artificielle par scalaire, aucun bypass de statut ou provider obligatoire. |

Précisions par rapport aux chantiers précédents : C01 Core humain couvre la science, mais le dossier core reste sans domaine ; MR06 n'autorise pas le partage mutable par défaut ; PC24 ne crée pas un registry vivant de TLC-FC ; PC40 ne fixe pas un format .tl. Aucun cycle de code ne doit être résolu en déplaçant la science dans les providers, Python ou les outils. Une dépendance réelle nouvelle exige justification et vérification ; le chantier 7 n'en fait pas une tâche par arc.
