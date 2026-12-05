# Méthode et orientations de la deuxième passe

**Orientation validée dans la discussion précédant le lot 1.1, 4 décembre 2026.** Cette méthode est une orientation de conception, non un amendement du manuscrit ou des handoffs.

## 1. Cinq plans à ne pas confondre

| Plan | Organise quoi |
|---|---|
| Science TL | Trois entités, huit objets, relations, dimensions, structures, conditions et résultats scientifiques. |
| Système TL vivant | Activités, interactions, transmission, apprentissage, transformation, reconnaissance, régulation et évolution. |
| Consommation du produit | Constituer, consulter, compléter, exécuter, continuer ; responsabilités de l'interface développeur, non étapes obligatoires. |
| Architecture interne | Mécanismes, représentations, fonctions, modules, interfaces, dépendances et exécution. |
| Contribution humaine | Huit composants de contribution, responsabilités, issues et lots indépendants lorsque possible. |

Le fonctionnement d'un système TL n'est pas le fonctionnement interne de tllib. Le pipeline scientifique concerne le parcours des participants ; le parcours utilisateur permet de mobiliser et faire évoluer le système. Aucun deuxième moteur de phases ou d'exécution n'en découle. Les cinq responsabilités utilisateur peuvent composer les mêmes mécanismes internes. L'ordre de réalisation est déterminé par les besoins et dépendances techniques, pas l'ordre de lecture ni d'utilisation.

**Une notion scientifique n'est pas nécessairement un module, une classe, une fonction publique ou un lot de développement.** Respecter son identité et sa contribution sans l'assimiler à une abstraction informatique.

## 2. Analyse par contribution, non par nombre de notions

Nature constitutive, relationnelle/organisationnelle, opérationnelle, compositive, transversale, régulatrice/optimisatrice, justificative/vérificatrice : grille non exclusive d'analyse architecturale, pas une nouvelle classification scientifique. Pour chaque besoin, identifier ce qui constitue, réalise, compose, renforce, oriente, optimise, corrige, représente, vérifie ou réutilise un autre mécanisme. Distinguer identité scientifique, opération mathématique, réalisation technique et interface d'usage.

Low Data, Robustesse, Équité, Fidélité, Invariants, Théorèmes, Dynamiques, Temporalité, Contexte, Réflexivité, Rites, maturation et ER influencent les autres fonctions selon leur portée. Ils peuvent apporter de vraies opérations spécifiques ; leur existence n'impose pas un moteur autonome. Les mécanismes doivent permettre ces contributions sans hooks obligatoires ni réimplémentations parallèles pour chaque notion. Low Data oriente les décisions dès le début : travail évité, capitalisation, accès ciblé, frugalité et mesure des coûts complets. Robustesse/Équité/Fidélité ne se confondent pas avec les invariants logiciels ou les tests techniques.

## 3. Démarche des sept chantiers

1. Lire les fiches pertinentes et les sources exactes ; comparer besoins communs, redondances et incompatibilités. Juger ce qui sert réellement le fonctionnement. Consigner preuves, contre-exemples et questions.
2. Consolider les primitives seulement après identification des usages ; types, structures, fonctions, opérateurs, services, limites et dépendances.
3. Vérifier le produit réel et qualifier les bibliothèques ou recherches selon couverture, performance, licence, maintenance, compatibilité, coût. Distinguer dépendance, ressource externe, intégration optionnelle, outil et référence expérimentale.
4. Choisir réutilisation, héritage justifié, adaptation, encapsulation, composition, mutualisation, programmation, approximation défendable, représentation, révision, déplacement ou retrait. Préserver significations et traçabilité. Pas d'héritage automatique d'une notion scientifique depuis un type informatique.
5. Pour les travaux identifiés, préciser responsable et contributeurs des huit composants, langage, interfaces, dépendances, tests. Pas huit modules imposés.
6. Construire architecture intégrée à partir du graphe de dépendances, des coûts, des frontières et cas d'usage. Revenir sur un choix lorsqu'une dépendance réelle l'invalide.
7. Réconcilier avec 36 domaines, 694 contrats, 178 lots et issues/milestones du snapshot ; examiner révision, fusion, migration, ajout et retrait. Ne pas préserver leur nombre par principe. Ne pas modifier les dépôts normatifs ou le produit sans décision explicite et périmètre accepté.

## 4. Règles de preuve et de documentation

Les résultats de la première passe sont des études, non des tests. Consigner dans chaque lot sources et versions, existant vérifié, convergences, différences à conserver, décisions candidates et motifs, limites, cas discriminants et questions reportées au bon chantier. R/E/A/Q de la première passe restent utilisables. Ne pas transformer chaque constat en exigence d'API, classe, issue ou champ obligatoire. Une représentation exacte d'une déclaration ne prouve pas une exécution scientifique. Distinguer constitution structurelle, opération exécutable, apprentissage constaté et Tradition développée. Les solutions simples et défendables priment sur la reproduction littérale d'une abstraction difficile. Les manuscrits restent autorité scientifique ; les directives de réalisation sont révisables, sans altérer silencieusement le sens théorique.

Le lot suivant peut modifier un jugement de consolidation : noter la raison, les sources et les tests concernés au lieu d'empiler des versions contradictoires. Aucun choix définitif de langage, classe, stockage, ID ou dépendance ne résulte de cette méthode. Respecter le moteur scientifique unique et les deux API du contrat produit actuel jusqu'à révision explicite.

## 5. Continuité entre les lots du chantier 1

Les lots 1.1–1.6 sont des angles d'étude complémentaires, pas des analyses indépendantes. Chaque lot réutilise explicitement les conclusions utiles des précédents (références AFxx, mécanismes, arbitrages, dépendances et épreuves), et identifie ce qu'il ajoute ou révise. Par exemple 1.3 s'appuie sur 1.1 et 1.2 ; 1.4 sur les trois premiers ; 1.5 mobilise les résultats 1.1–1.4 ; 1.6 consolide aussi leurs besoins de continuité. Un constat ultérieur peut corriger un choix antérieur avec justification et mise à jour des références. Ne pas dupliquer des mécanismes ni imposer un ordre de développement à partir de cet ordre d'étude. Les sorties cumulées alimentent le chantier 2.
