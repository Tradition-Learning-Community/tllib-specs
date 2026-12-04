# Développement et transformations de la Tradition — appartenance et réalisation

**Groupe 08, première passe critique — 4 décembre 2026.** Sources : [design A–B–C, A-01–20 et B-01–15](../../conception/TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [complément/exécution/continuité](../../conception/parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md) au commit `9e1577b128a88714b2341d66be2b9c51e9e9ed8c`. Réutiliser [entités](../entities/README.md), [objets](../objects/README.md), [relations](../relations/README.md), [structures](../structures/README.md), [ER](../evaluation_regulation/README.md), [dimensions](../dimensions_complementaires/README.md). Les quatre domaines associés sont traités dans leurs fiches; pas de double comptage. Les références aux manuscrits proviennent du design, non d'une relecture directe.

## 1. Fonctionnement à construire

La Tradition est un héritage vivant intégré, transmissible et évolutif. Elle ne devient pas un neuvième objet, un modèle, un checkpoint, un corpus, un graphe ni un catalogue d'artefacts. La représentation exploitable peut être partielle et distribuée. Le système TL, les Traditions mobilisées, les acteurs, les objets, les travaux et les ressources ont des identités et des responsabilités différentes. Le logiciel doit permettre de poursuivre une Mission ouverte, développer des contenus, les transmettre, les examiner, les reconnaître et les réutiliser sans exiger toute l'anatomie dès la fondation.

| Besoin concret | Réalisation candidate | Ne pas confondre |
|---|---|---|
| Référence à un héritage | Identité/référence et associations vers les instances et leurs révisions | Une référence n'est pas un objet possédant tous les contenus |
| Mobilisation de plusieurs Traditions | Associations plusieurs-à-plusieurs entre usages, activités, travaux, ressources et origines | Pas de model.tradition_id exclusif |
| Acquis et contributions | Références vers objets, états, manifestations, activités et preuves existants | Un gain de score ou une découverte ne devient pas un acquis reconnu automatiquement |
| Transformations | Opérateurs propres à l'objet, contenus d'origine et résultats, contexte, provenance | Pas d'opérateur de transformation universel ni de copie de poids par transformation |
| Codification | Expression, séquence, fonction ou représentation exploitable; moyens existants | Codification ≠ exécution ≠ transmission |
| Examen et reconnaissance | Propriétés/conditions, contributions de sources habilitées, décision et effets distincts | Fidélité locale ≠ validation communautaire |
| Variantes, branches et intégration | Références de révisions, filiations, graphe doctrinal et décisions; plusieurs origines | Pas de fusion implicite ni effacement des contestations |
| Continuité | Sélection des références et ressources nécessaires selon l'usage | Import technique ≠ héritage transmis |

A-06 : préférer un ensemble de références et compositions aux super-objets. Candidat concret : un index des associations vers les instances canoniques et leurs révisions, interrogeable par Tradition, activité, objet ou ressource. Une vue de provenance orientée peut être construite avec les mécanismes de relations du groupe 03. Les types de liens et opérations doivent préserver les sens propres à TL; pas de nouveau système de graphe si les collections et index existants suffisent. Ne pas assimiler une arête de provenance à une filiation scientifique. Une même ressource peut intervenir dans plusieurs activités, sans partager automatiquement leurs acquis ou droits.

## 2. Transformations réellement utiles

Pour une reformulation du Principe P1, l'expression peut être une propriété symbolique, un prédicat fourni, une fonction évaluée par un backend ou une contrainte d'optimisation. Les mécanismes déjà étudiés suffisent à la représentation et à certains examens. Par exemple, sur un modèle affine p(s,z)=a*s+g(z), la non-décroissance en s à z fixé correspond exactement à a>=0; la croissance stricte à a>0. Ne pas assimiler les deux. Une transformation de représentation qui préserve cette propriété sur le domaine défini peut être justifiée mathématiquement; elle ne prouve pas que tout le Principe ou la Tradition sont identiques. Si le contenu est non numérique, une comparaison de propriétés explicitement définies peut être plus utile qu'une norme inventée entre textes. Réutiliser AD, calcul symbolique ou solveurs lorsque les opérandes le justifient. Si le développeur fournit une Pratique Ridge, un entraînement PyTorch ou un modèle JAX, tllib organise leur mobilisation et l'examen TL, ne réécrit pas fit, loss ou optimizer.

Une contribution peut être conservée, examinée, mobilisée et éventuellement reconnue/intégrée. Ce sont des responsabilités non nécessairement séquentielles, pas des états scientifiques inventés. Pour une correction, réutiliser ER et les mécanismes de modifications cohérentes : calcul, décision, activité, effet et réévaluation distincts. Les ressources externes ne sont pas systématiquement réversibles. Le canon, les Artefacts et le Livre sacré ont des rôles différents; étude détaillée du design des Artefacts à effectuer séparément, sans refaire les domaines 31 et 35.

## 3. Existant et orientations de réalisation

Le [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PRODUCT-CONTRACT.md) et l'[architecture](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARCHITECTURE.md) ont été relus : moteur scientifique unique C++20, API Python sur le même runtime; contribution Python possible pour interfaces, providers, tooling, tests, prototypes et compositions qui n'introduisent pas un deuxième moteur scientifique. Ne pas déduire une classe C++ homonyme pour toute façade. Les références scientifiques du handoff ne sont pas les identités d'instances. Le registre de features ne constitue pas un gestionnaire de Tradition. Examiner utilité, réemploi ou remplacement des fondations lors de la seconde passe. Aucun nouveau modèle d'autorité, seuil ou opération scientifique n'est introduit.

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Identités/associations scientifiques, conditions et compositions de transformation, intégration et préservation; réutiliser gestionnaire d'instances |
| 02 Runtime | Activités et providers, qualification, coordination d'effets et réévaluation, pas de moteur de Tradition parallèle |
| 03 Python | Interfaces de composition, fourniture de contenus et ressources classiques, consultation de provenance, pas de duplication de science |
| 04 Data | Références, révisions, expressions, vues et ressources externes; représentation multiple, ownership explicite |
| 05 Conformance | Tests de provenance, identité, propriétés, reconnaissance distincte et effets réels |
| 06 Performance | Eviter copies de ressources et recomputations, mesurer requêtes, transformations et propagation |
| 07 Build | Dépendances de calcul justifiées, distribution de l'API unique, outils de génération séparés |
| 08 DX | Exemples fondation, contribution, transformation, réutilisation et transmission distinctes |

Cas de validation proposés : 30 modèles associés à une Tradition; modèle partagé par quatre Traditions; contribution sans origine M0 connue; deux représentations du même Principe; conflit de révision; résultat favorable sans intégration; deux continuations divergentes sans schisme; réutilisation d'un acquis dans une autre Mission. Aucun test exécuté. Voir [continuité](CONTINUITE.md), [expansion](EXPANSION.md), [institutionnalisation](INSTITUTIONNALISATION.md), [dérive](DERIVE_CORRECTION.md) et [fidélité](FIDELITE.md).
