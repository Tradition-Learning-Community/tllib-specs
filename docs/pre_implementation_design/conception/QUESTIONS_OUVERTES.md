# Questions ouvertes pour les études de pré-implémentation

**Statut : travaux à examiner — pas de décisions normatives ni d'opérateurs inventés.**

## Questions scientifiques

1. Pour un système TL donné, comment plusieurs **Messages, Principes, Valeurs, Vertus, Capacités, Compétences, Pratiques et Expériences vécues** interagissent-ils pendant des apprentissages simultanés ou successifs ?
2. Quels éléments des relations internes entre plusieurs Disciples, Maîtres-relais et Communauté sont observables ou évaluables suivant les contrats existants ?
3. Comment distinguer la modification de schèmes, leur exploitation, la transformation scientifique du Disciple et l'évolution de la Tradition ?
4. Comment distinguer la contribution d'un Disciple, son artefact, son éventuelle reconnaissance et l'autorité des contenus transmis ?
5. Quels critères de développement de Tradition sont déjà autorisés par les sources, et quelles questions demandent encore une adjudication scientifique ?

## Questions sur le suivi des schèmes

**Conception déjà retenue :** le Discours présente des informations, le Message est le contenu que le Maître cherche à transmettre, et les schèmes rendent compte de ce qu'un Disciple en comprend et se représente, selon les Principes, Pratiques, Capacités et autres conditions de son apprentissage. **Message ≠ Discours ≠ schèmes du Disciple.** Les questions suivantes portent sur l'observation effective et non sur une remise à zéro de ces définitions. Voir [Message individuel](objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md).

1. À chaque instant, quelles relations existent déjà dans les différentes structures du modèle, y compris les relations stables ou peu exploitées ?
2. Quelles sondes permettent de distinguer une information simplement décodable et une information participant causalement au fonctionnement ?
3. Comment comparer les contenus internes malgré les permutations de neurones, la rotation des espaces latents ou les différences d'architecture ?
4. Quand une association est moins influente en sortie, quelles traces internes persistent éventuellement ?
5. Pour quels algorithmes et conditions peut-on étayer l'acquisition, la modification ou l'exploitation d'un schème sans confondre contenus représentés, exemples mémorisés, supports informatiques et abstraction éventuellement acquise ?

## Compléments ciblés de conception à traiter séparément

La revue des manuscrits et des études existantes a identifié quatre périmètres à approfondir avant leur conception finale. Les autres raccords (Discours et sources d'apprentissage, supports, Conseil des anciens, contrat pédagogique, cristallisation/sélection canonique, mémoires d'Imprégnation et transmission secondaire) sont traités dans les documents déjà concernés ; ne pas créer une étude indépendante pour chacun.

| Périmètre réservé | Sources et questions à examiner |
| --- | --- |
| Artefact | Manuscrit développé, chapitre 22 : nature, production, matérialisation de la compréhension, création, soumission, validation, intégration, usages ; distinguer une contribution, son support, sa reconnaissance et ses effets |
| Livre sacré et corpus validé | §22.4.5, §22.5.5 et définition 22.18 : nature et périmètre propres, rapport au canon, à la mémoire et à la Tradition, transmission du corpus et fichier .tl ; ne pas assimiler le corpus à la Tradition |
| Cadre pratique (CP) | §16.2.1 : douze composantes et conditions ; examiner la pertinence de sa représentation computationnelle et les raccords aux ressources et à la Pratique avant de décider d'une structure |
| Rites et rituels | Accueil, passage, transmission, investiture, rappel et ritualisation ; examiner leurs fonctions et conditions distinctes des répétitions numériques et des transitions techniques |

Les quatre études sont ouvertes, non réalisées par ce complément. Aucune nouvelle entité fondamentale, aucun objet supplémentaire, opérateur, seuil ou API scientifique n'est décidé.

## Travail technique ultérieur

- Conserver les **mêmes jeux synthétiques, modèles simples, scripts, états et sondes** des six références sans TL pour des comparaisons ultérieures.
- Ne pas utiliser les sondes de performance ni les sorties comme substituts automatiques des critères scientifiques de TL.
- Avant toute proposition d'implémentation, identifier les contrats exacts concernés et les statuts `structural_only` ou conditionnellement exécutables.
- Ne modifier ni `maths/`, ni `registry/`, ni `handoff/` à partir de ces notes de discussion.
