# Consultation d'un système Tradition Learning — conception fonctionnelle

**Statut :** conception pré-implémentation consolidée, non normative — 3 décembre 2026.  
**Périmètre :** deuxième responsabilité du parcours `Constituer → Consulter → Compléter → Exécuter → Continuité`.  
**Objet :** définir l'usage attendu, sans prescrire une API, un stockage ou de nouveaux mécanismes scientifiques.

## Finalité

La consultation donne au développeur une **vue unifiée du travail d'apprentissage classique et du système TL**, à l'échelle qui lui est utile. TL complète les outils existants (PyTorch, scikit-learn, TensorFlow, JAX, etc.) ; il ne les remplace ni ne les réimplémente. Un système peut être consulté globalement sans obliger le développeur à manipuler individuellement ses Disciples et toutes ses instances internes.

La consultation est une **lecture ou exploration** : elle ne déclenche pas implicitement une opération scientifique, une modification d'acquis, une transmission ou une reconnaissance.

## Informations consultables

| Périmètre | Informations utiles, lorsqu'elles sont disponibles |
| --- | --- |
| **Travail IA** | Les onze éléments : Problème, Finalité, Tâche, Ressources, Sources d'apprentissage (dont datasets), Configuration, Algorithme, Critère, Mécanisme de modification, Modèle et Évaluation ; résultats, paramètres et références accessibles |
| **Système TL** | Mission, Portée, travaux associés, ressources, capacités, contexte et organisation |
| **Participants et contenus** | Maîtres, Disciples, Communautés, les huit objets fondamentaux, leurs instances, caractéristiques, associations et acquis établis |
| **Collectifs et relations** | Les trente relations, Cohortes, Générations, Cascades, branches, appartenances et filiations pertinentes |
| **Activités et milieux** | Pratiques, Cadres pratiques, sept phases, interactions, évaluations-régulations, Artefacts, corpus, rites et opérations applicables |
| **Tradition et continuité** | Traditions accessibles, transmissions, transformations, contributions, reconnaissances, héritage et réutilisations documentées |
| **Suivi** | Activités, résultats classiques et TL, diagnostics, provenance, évolution et états antérieurs effectivement conservés |

Ce tableau décrit des **possibilités de consultation**, pas des champs tous obligatoires à la constitution ni des éléments nécessairement présents dans chaque système.

## Usage et portée

- **Vue d'ensemble par défaut :** Mission, travaux, situation, résultats, activités, ressources et difficultés pertinentes ; présenter une synthèse plutôt que toutes les instances.
- **Exploration ciblée :** préciser, selon le besoin, un travail, un participant, un objet, une Cohorte, une Génération, un Cadre pratique, un Artefact, une Tradition, une relation, une activité ou une période.
- **Consultation actuelle ou historique :** lire un état courant cohérent, comparer des moments et retrouver les évolutions effectivement conservées, y compris pendant le fonctionnement.
- **Consultation du fonctionnement possible :** connaître les opérations prévues, leurs conditions, leurs capacités et dépendances connues, ainsi que les indisponibilités détectables sans exécution. L'applicabilité définitive se vérifie au moment de l'invocation.
- **Accès intégré aux ressources classiques :** consulter leurs représentations, descriptions, références ou contenus disponibles depuis `tllib` ; éviter leur duplication physique systématique. Signaler clairement une ressource externe non accessible.

Le même dispositif doit convenir à un système de quelques participants ou à des milliers de Disciples sur plusieurs générations. Le niveau de détail est choisi selon la question, et non imposé par la taille interne.

## Restitution et limites

Une réponse de consultation restitue les éléments pertinents avec leurs identités, contextes et provenances disponibles, ainsi que la révision ou période appropriée lorsqu'elle importe. Elle distingue **présent**, **absence explicitement établie dans le périmètre**, **indéterminé**, **inaccessible** et **non pertinent** ; ces distinctions informatiques ne constituent pas de nouveaux statuts scientifiques TL.

La présence d'une référence M0, D0 ou C0 ne prouve pas une qualification scientifique ; un score de modèle n'atteste pas une Compétence, une transformation du Disciple ou un développement de Tradition. Le résultat d'une consultation n'est pas le résultat d'une opération scientifique. Les habilitations techniques de l'application et les conditions scientifiques TL restent distinctes.

## Conservation, observation et continuation

La consultation suppose de conserver ou de pouvoir retrouver les informations nécessaires à l'état courant, à l'historique utile et à la continuation. Certaines peuvent rester en mémoire de travail, d'autres être temporaires, référencées à l'extérieur ou persistées. **La stratégie de stockage, de rétention et de récupération relève du design technique ultérieur**, sans obligation de reproduire intégralement datasets, poids ou états à chaque évolution. Une information non conservée ne doit pas être présentée comme historiquement récupérable.

Consulter peut se faire **sans suspendre** les activités. Les mécanismes de pause et reprise relèvent de l'exécution et de la continuité, pas de la consultation elle-même. Après un résultat obtenu avec, par exemple, quarante Disciples, le développeur peut consulter le résultat puis **continuer le même système** : les participants, relations, acquis et éléments de Tradition pertinents ne sont pas reconstitués de zéro. Un résultat de travail n'est pas nécessairement la fin de la Mission ou du système.

## Décision de conception

**La consultation est clôturée au niveau fonctionnel pré-implémentation.** Elle fournit une entrée unifiée, progressive, actuelle et historique sur le travail IA et sur TL, sans duplication inutile, sans exposition forcée de toute la boîte noire et sans exécution scientifique implicite.

**Hors périmètre de ce document :** signature C++/Python, schéma de persistance, interface graphique, politiques fines de conservation, mécanismes de pause/reprise, vérification de conformité et tests exécutés. Ces choix seront traités lors de l'assemblage des cinq responsabilités et de l'architecture technique.

**Études réutilisées :** [Constitution et frontières](../CONSTITUTION_ET_FRONTIERES.md), [Relations](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), [Parcours D0](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [Tradition et continuité](../TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [Rites et rituels](../RITES_ET_RITUELS_CONCEPTION_PRE_IMPLEMENTATION.md). Le manuscrit, les mathématiques et les handoffs de `tllib-specs/main` conservent l'autorité scientifique et contractuelle.
