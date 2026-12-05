# Pré-implémentation — Conception et études expérimentales

**Statut : études préparatoires non normatives, conservées pour la compréhension, la justification des choix et la recherche.**\
**Périmètre :** les études préparatoires liées à Tradition Learning (TL) et aux modèles d'intelligence artificielle, rassemblées depuis le 15 novembre 2026.

Ce répertoire conserve les idées, distinctions, hypothèses, questions ouvertes et **résultats expérimentaux sans TL** issus de nos travaux, afin de pouvoir les retrouver avant de décider ce qui mérite une formalisation scientifique ou une implémentation. Les textes de ce dossier ne changent ni la théorie, ni les contrats existants, ni les exigences de conformité.

Le [référentiel de réalisation V1](../../implementation/), adopté le 5 décembre 2026, constitue le point de départ opérationnel du développement de tllib. Il consolide les orientations de réalisation retenues sans conférer une autorité normative à l'ensemble de ces études. Les études restent consultables pour comprendre les concepts, retrouver les alternatives et les résultats historiques, ou approfondir une question scientifique. Les contrats applicables de `handoff/` et les décisions du produit tllib conservent leurs responsabilités respectives.

## Organisation

Les études de conception sont maintenant structurées en **`conception/entities/`** pour les entités fondamentales et **`conception/objects/`** pour les huit objets fondamentaux. Les autres études restent provisoirement dans `conception/`.

- [Index de conception](conception/README.md) — organisation des études.
- [Qualité de l'apprentissage, vitesse et efficacité des ressources](conception/FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md) — consolidation transversale A–E, fonctionnement intégré de TL, low-data, calibration et préparation de l'implémentation.
- [Entités fondamentales](conception/entities/README.md) — Maître et Disciple consolidés ; Communauté à ajouter.
- [Maître — conception consolidée](conception/entities/MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md) — maîtrise, guidage, distinction avec sources et onze éléments classiques, continuité et conformité.
- [Disciple — conception consolidée](conception/entities/DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md) — niveaux Initié/Apprenti/Accompli, typologie Innovateur/Conservateur/Hybride, archétypes, transmission non obligatoire et continuité.
- [Huit objets fondamentaux](conception/objects/README.md) — sept documents couvrant huit objets, dont Pratique et Expérience vécue réunies.

- [`fondements/SCHEMES_NOTES_DE_TRAVAIL.md`](fondements/SCHEMES_NOTES_DE_TRAVAIL.md) — définition de travail des schèmes, acquisition et exploitation, limites de l'observation interne.
- [`fondements/SIX_FAMILLES_OPERATIONNELLES.md`](fondements/SIX_FAMILLES_OPERATIONNELLES.md) — classification opérationnelle des finalités des modèles IA, sans confondre architectures et paradigmes.
- [`fondements/MISSION_ENTITES_HUIT_OBJETS_ET_TRADITION.md`](fondements/MISSION_ENTITES_HUIT_OBJETS_ET_TRADITION.md) — compréhension de travail des rôles, de la Mission, des huit objets et des contributions.
- [`conception/MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md`](conception/MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md) — formalisation mathématique de conception de la Mission.
- [`conception/MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md`](conception/MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md) — définition de la Portée comme population de référence et articulation de la Mission avec les travaux, les variables et les six exercices immobiliers.
- [`conception/CONSTITUTION_ET_FRONTIERES.md`](conception/CONSTITUTION_ET_FRONTIERES.md) — responsabilités de constitution et séparation entre ressources et fonctionnement scientifique.
- [`conception/objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md`](conception/objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md) — étude de la Pratique et de l'Expérience vécue.
- [`conception/objects/CAPACITE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md`](conception/objects/CAPACITE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md) — potentiel et réalisabilité d'une Capacité individuelle.
- [`conception/objects/COMPETENCE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md`](conception/objects/COMPETENCE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md) — maîtrise actualisée et manifestations d'une Compétence individuelle.
- [`conception/objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md`](conception/objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md) — expression mathématique unifiée, domaine d'applicabilité et usage opérationnel d'un Principe individuel.
- [`conception/objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md`](conception/objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md) — Message transmis, Discours, compréhension en schèmes et implications pour tllib.
- [`conception/objects/VALEUR_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md`](conception/objects/VALEUR_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md) — orientation d'une Valeur individuelle et plusieurs Valeurs candidates chez D0, examinées sur cinq régressions.
- [`conception/objects/VERTU_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md`](conception/objects/VERTU_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md) — disposition durable individuelle, distinction être/faire et étude de défaut et excès sur cinq régressions.
- [`conception/APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md`](conception/APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md) — étude PIML, PINNs, IML et domaines voisins ; réutilisation des mécanismes existants, cadre computationnel TL, indépendance Disciple–Modèle, schèmes, architecture et expérimentations.
- [`conception/QUESTIONS_OUVERTES.md`](conception/QUESTIONS_OUVERTES.md) — points à approfondir avant toute proposition de contrat.
- [`benchmarks/sans_tl/README.md`](benchmarks/sans_tl/README.md) — protocole et inventaire des six familles ; études intégrales et chronologies enregistrées.
- [`benchmarks/ressources_cpu_gpu/README.md`](benchmarks/ressources_cpu_gpu/README.md) — protocole reproductible de régression CPU/GPU **sans TL**, script autonome et premiers résultats CPU ; questions d'instrumentation et conséquences possibles pour `tllib`, sans décision normative.

## Autorité et garde-fous

1. Le **manuscrit scientifique Tradition Learning** demeure l'autorité théorique ; `maths/` conserve la source scientifique publiée dans ce dépôt.
2. Les contrats structurés de `registry/` et `handoff/` conservent leur autorité propre. **Rien dans ce dossier ne les modifie, ne les remplace ou n'ajoute une obligation.**
3. `tllib` est la bibliothèque d'implémentation séparée. Aucune API ni opération TL nouvelle n'est décidée ici.
4. Les six familles décrivent des **finalités opérationnelles de modèles IA** : régression, classification, clustering, génération, représentation et politique de décision. **TL n'est pas une septième famille.**
5. Le mot « schème » est un **terme de travail** pour ce qu'un Disciple découvre, interprète ou retient d'un Message et se représente dans les conditions de son apprentissage. Ces contenus peuvent être acquis ou modifiés dans ses structures internes ; les structures observées ne sont pas pour autant créées par l'apprentissage. **Message ≠ Discours ≠ schèmes du Disciple**. Le schème **n'est pas un neuvième objet scientifique TL**.
6. Les benchmarks existants étudient les mécanismes d'apprentissage **sans TL**. Leurs sondes et chiffres ne mesurent ni une maturation scientifique de Disciple ni une Tradition.

Les questions et décisions futures devront suivre les circuits de revue et d'adjudication déjà en place. La simple présence de ces notes dans Git ne vaut pas validation scientifique.

## Conservation des expérimentations

Les études détaillées, leurs chronologies complètes et les inventaires SHA-256 sont conservés sous `benchmarks/sans_tl/`. Les archives et fichiers binaires bruts des expériences (NPZ, JSON, checkpoints, ZIP, scripts) restent **hors de ce dépôt**, dans l'archive autonome `ETUDE_SIX_FAMILLES_SANS_TL.zip`. Leur absence de ce répertoire est intentionnelle : **le chantier initial des six familles** n'ajoutait que des documents `.md`, conformément à son périmètre. Le nouveau protocole CPU/GPU possède un **script Python isolé**, sous `benchmarks/ressources_cpu_gpu/`, sans modifier les contrats ni les scripts originaux des six familles. Les résultats bruts de ce nouveau protocole demeurent des artefacts séparés. Voir les limites de reproductibilité dans les README des deux chantiers.
