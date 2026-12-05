# Voies de maturation — appartenance et réalisation

**Groupe 12, première passe critique — 4 décembre 2026.** Sources de conception : [Sept voies et VM-01–14](../../conception/VOIES_DE_MATURATION_DU_DISCIPLE_INSPIREES_DES_TRADITIONS_SPIRITUELLES.md) au commit `e43142e64001e5700c446b736c947675cf59bdf6`. Contrats de référence : snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c` ; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Aucun nouveau domaine ou TLC-FC dénombré ; réemploi des études précédentes. Propositions non normatives, manuscrits non relus directement dans cette passe, aucun test exécuté.

## 1. Fonctionnement et distinction

Acquisition d'un contenu et maturation du Disciple sont deux finalités complémentaires sous la même Mission. Les sept voies du design sont des familles de réflexion inspirées des traditions spirituelles, pas un enum scientifique, sept phases ou une nouvelle entité. Maître et Disciple peuvent entreprendre ces activités ; Cohorte regroupe des Disciples, ne fusionne pas leurs effets. Respecter la fonction formatrice même lorsqu'elle ne maximise pas directement la métrique du travail.

| Voie | Réalisation envisageable | Réemploi |
|---|---|---|
| Retrait/renoncement | Suspendre une assistance ou un accès dans une activité précise, conditions et reprise | Ressources, CP, contexte, autonomie |
| Intériorisation | Rappel, comparaison, synthèse ou examen de contenus accessibles | Mémoire, Réflexivité, Pratique |
| Communion/expression | Constats, besoins et demandes attribués, adressés au participant pertinent ou au développeur | Activités, ER, consultation, sortie de l'application |
| Consécration | Orientation d'activités vers une contribution à la Mission | Mission, Finalité, relations, ressources |
| Conversion/purification | Réexaminer puis corriger un acquis/une orientation selon conditions | ER, Fidélité, Identité, provenance |
| Discipline/épreuve | Pratique sous conditions nouvelles, répétition et comparaison | CP, robustesse, Pratique, cycle |
| Service/responsabilisation | Contribution à l'activité d'autrui, examen des effets pour chacun | Relations, Cohorte, transmission, ER |

## 2. Deux besoins opérationnels à ne pas omettre

Retrait ciblé : si D0 et D1 utilisent un modèle partagé B, une restriction temporaire d'assistance dans l'activité W0 de D0 peut être réalisée par la configuration des moyens accessibles à W0. Ne pas effacer B, modifier son état global, bloquer D1 ou déclarer rupture de relation. Un test peut comparer une activité avec/sans assistance sur états de départ cohérents ; compter les ressources, constater la différence, ne pas attribuer une Vertu par défaut. Dropout ou ablation sont des moyens techniques, non la définition de retrait.

Expression : une observation de hook n'est pas automatiquement un diagnostic, ni une expression du Disciple. Réutiliser données de provenance, observations et activités pour examiner, attribuer une demande selon capacité et rendre celle-ci accessible à l'interlocuteur pertinent. Ex. D0 constate une impossibilité d'identifier deux effets, propose une source supplémentaire ; la demande peut rester sans réponse tandis que d'autres travaux continuent. Une expression peut être numérique, structurée, symbolique ou textuelle, sans LLM. Le développeur reste extérieur au système, pas Maître par défaut. Une demande pour autrui doit conserver son auteur et son sujet sans mandat supposé. Regrouper des expressions par sujet, contexte et besoin seulement si équivalence opérationnelle défendable, préserver liens aux demandes originales et différences ; un regroupement informatique ne déclare pas unanimité. Pas de priorité, seuil ou escalade universels. Les hooks PyTorch, callbacks Keras et TensorBoard sont candidats mentionnés par le design, documentation externe non revalidée ici. Réutiliser instrumentation et interface hôte au lieu d'un service d'agent obligatoire.

## 3. Raccords et validation

Pas de TLC-FC dédié aux sept voies ; mobiliser les contrats de Pratique, cycle, Identité, Réflexivité, Mémoire, relations et ER dans leur portée. Les opérations à développer doivent servir des activités réelles, pas convertir automatiquement une technique ML en rite ou maturation. Une réponse du développeur peut compléter une ressource ; elle n'est ni un effet scientifique ni un ordre du Maître. Tests VM-01–14 : restriction partagée, intériorisation active, origine technique vs participant, sollicitation collective et pour autrui, regroupement sans perte, absence de réponse, concomitance apprentissage/maturation et effets divergents. Pas de nouvel algorithme de maturation validé.
## Appartenance candidate

| Composant | Contribution |
|---|---|
| 01 Core/API C++ | Composition des activités formatrices et conditions scientifiques, pas de sept classes imposées. |
| 02 Runtime & Providers | Gestion des sollicitations, accès dans la portée d'activité, interventions et effets. |
| 03 Python API & Bindings | Interfaces de composition, observations et expressions via application hôte. |
| 04 Data & Interoperability | Références de ressources et provenance des demandes/observations, versions. |
| 05 Scientific Conformance | Tests de restriction, attribution, reprise et distinction acquisition/maturation. |
| 06 Performance & Optimization | Regroupement et accès ciblé, mesurer coût des observations et sollicitations. |
| 07 Build, CI & Distribution | Réutiliser instrumentation existante, aucun LLM ou système de notifications obligatoire. |
| 08 DX & Documentation | Exemples de maturation individuelle et collective, Maître compris. |

Aucune décision définitive de classe, langage, dépendance ou répartition. Réutiliser les fondations et mécanismes des groupes précédents ; revoir les directives si elles ne permettent pas le fonctionnement utile.
