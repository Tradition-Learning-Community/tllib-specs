# Artefacts, Livre sacré et corpus validé — appartenance et réalisation

**Groupe 12, première passe critique — 4 décembre 2026.** Sources de conception : [ART-01–09, LS-01–06](../../conception/ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `e43142e64001e5700c446b736c947675cf59bdf6`. Contrats de référence : snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c` ; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Aucun nouveau domaine ou TLC-FC dénombré ; réemploi des études précédentes. Propositions non normatives, manuscrits non relus directement dans cette passe, aucun test exécuté.

## 1. Besoin opérationnel

Un Artefact est une production attribuée, issue de contenus acquis, compris, découverts ou transformés, qui peut être conservée et utilisée comme Discours. L'auteur et le contenu sont distincts des ressources informatiques ayant permis la production. Le Livre sacré est l'ensemble reconnu des Artefacts validés selon le design, non le catalogue de tous les fichiers, ni le canon par définition, ni la Tradition. Plusieurs corpus peuvent partager des Artefacts sans partager les reconnaissances. Une ressource sans auteur connu reste utilisable comme ressource. Le modèle/checkpoint n'est pas par nature un Artefact ; une production n'implique pas extraction exhaustive des schèmes.

| Besoin | Réalisation candidate |
|---|---|
| Produire | Activité et résultats natifs, association auteurs et provenance, mécanisme de publication de contenu, sans générateur dédié. |
| Référencer | Identité de production, révision, contenu ou handle résoluble, dépendances et provenance ; réutiliser références d'instances. |
| Sélectionner | Référence de révision et plage/ensemble de blocs/indices ou sélection définie par la ressource ; un graphe ou un contenu indivisible ne doit pas être découpé de force. |
| Exploiter | Résolution du contenu puis mobilisation par les mêmes mécanismes de Discours et Pratique que les autres sources. |
| Reconnaître | Décisions et preuves liées à la révision et à l'autorité pertinente ; réutiliser ER et Communauté. |
| Constituer un corpus | Collection de références validées, portée et historique de reconnaissance ; index pour accès, pas de copie systématique. |
| Consulter/porter | Vue développeur facultative générée et paquet autonome ou référencé selon usage, réemploi Continuité. |

## 2. Réalisation concrète

Exemple : A1 contient 100 exemples et leurs cibles alignées, A2 250 représentations dans un espace différent ; A3 est une production issue d'une activité de D2 utilisant une sélection de A1 et une fonction compatible. Ne pas concaténer A1/A2 à cause d'une dimension égale. Pour une sélection de lignes 20..39 de A1, une vue de 20 lignes et la sélection correspondante des cibles suffisent si la disposition, la mutabilité et la durée de vie le permettent. Une vue sur un buffer mutable ne garantit pas la stabilité d'une révision validée ; utiliser snapshot fourni, immobilisation, copie ciblée ou référence immuable effectivement résoluble selon le backend. Le hash vérifie une représentation, pas le sens scientifique. Conserver l'origine des exemples synthétiques, ne pas les compter comme observations indépendantes.

Une collection de références peut supporter plusieurs vues (par auteur, CP, usage, chapitre, passage, corpus) avec index inverses construits au besoin. La structure chapitre/verset est facultative et ne crée pas un type de tenseur. Aucun moteur vectoriel, tokenizer, base de données ou LLM obligatoire. La résolution doit donner le contenu ou une indisponibilité explicite, pas seulement le titre ou des zéros. Réutiliser formats natifs et itérateurs du propriétaire des ressources ; comparer coût des copies, des index et de la capture. Les cinq responsabilités de paquet du groupe 08 s'appliquent ; .tl reste une piste, pas un format arrêté.

## 3. Raccords contractuels et révisions utiles

35-006 calcule un minimum sur candidats validés non vides et résultats de providers ; 35-007 garde le vide. 35-015 est un prédicat d'innovation fidèle, 35-016 une validation non construite. 17-036 (Conseil) est structurel ; 31-007 sélection canonique n'est pas constitution du Livre sacré. Les 35-012/013 préservent l'expression combinée non exécutable. 35-006 et 016 relus directement : aucun mécanisme de recherche/validation/projection n'est fourni. Ne pas imposer 35-006 pour tout accès ordinaire à un corpus. Une recherche exacte sur candidats finis avec distance effectivement définie peut réaliser le minimum après qualification ; la validation requiert règles propres, pas de vote ou quorum inventé. Étudier une API utile de corpus/production indépendamment des mesures conditionnelles. Les directives doivent être complétées ou simplifiées, non reproduites comme catalogue de descripteurs. Tests proposés ART-T01–20 : fondation sans corpus, coauteurs, origine des synthèses, sélection alignée, révision modifiée, accès concurrent, non-validé utilisable, import avec dépendance absente, deux corpus partageant une référence. Aucun test exécuté.
## Appartenance candidate

| Composant | Contribution |
|---|---|
| 01 Core/API C++ | Identités/attribution et conditions scientifiques de production/reconnaissance ; composition avec objets et ER. |
| 02 Runtime & Providers | Activités de production et mobilisation, résolution et effets, accès contrôlé. |
| 03 Python API & Bindings | Façades de corpus/sélection et composition de sources avec les frameworks. |
| 04 Data & Interoperability | Handles, sélections, révisions, ownership, formats natifs et portabilité. |
| 05 Scientific Conformance | Tests de provenance, révision, accès, distinction validation/usage et fidélité. |
| 06 Performance & Optimization | Index, lecture partielle, copies explicites, déduplication et mesure des coûts. |
| 07 Build, CI & Distribution | Formats/interop à qualifier, aucune pile documentaire obligatoire. |
| 08 DX & Documentation | Exemples de corpus numérique, production collective, accès partiel et réemploi. |

Aucune décision définitive de classe, langage, dépendance ou répartition. Réutiliser les fondations et mécanismes des groupes précédents ; revoir les directives si elles ne permettent pas le fonctionnement utile.
