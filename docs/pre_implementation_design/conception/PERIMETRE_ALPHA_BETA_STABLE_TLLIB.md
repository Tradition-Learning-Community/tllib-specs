# tllib — Périmètre de l'alpha, trajectoire bêta et version stable

**Date :** 3 décembre 2026.  
**Statut :** orientation produit retenue lors de la discussion de conception ; document préparatoire non normatif, soumis à la revue du corpus pré-implémentation.  
**Produit :** `tllib`, bibliothèque scientifique Tradition Learning.  
**Destinataires :** scientifiques, architectes, développeurs, responsables de conformité, qualité et release.

## 1. Décision et portée

Construire la véritable bibliothèque `tllib` dès maintenant, sur ses fondations durables, et atteindre une première version **alpha scientifiquement exploitable**, suivie d'une bêta puis d'une version stable. Ne pas ouvrir un chantier distinct de MVP jetable ni recommencer la bibliothèque à partir d'un prototype.

L'alpha doit être limitée dans la diversité de ses usages et la profondeur de certaines réalisations, mais préserver l'identité scientifique de TL, permettre des parcours réels de bout en bout et préparer l'évolution du produit sans reconstruction majeure.

Cette orientation concerne le **périmètre et l'ordre de livraison**, pas une réduction de la théorie, une modification des contrats scientifiques, une nouvelle architecture normative, ni l'affirmation que la bibliothèque est déjà prête. Les exigences scientifiques applicables à une opération ne sont pas négociables en fonction du calendrier.

### 1.1. Autorité et compatibilité avec V1

Le manuscrit scientifique reste l'autorité théorique ; les mathématiques, le registre et les Feature Handoff Packages de `tllib-specs` sont les références contractuelles ; `tllib` est le produit d'implémentation.

Le [contrat produit V1](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) prescrit une V1 couvrant l'intégralité de la population publiée du snapshot certifié : qualification de 100 % des domaines/features, conformité des fonctionnalités exécutables, providers explicites pour les conditionnelles et représentation honnête des fonctionnalités structurelles ou unresolved. **Cette exigence n'est pas abaissée.** Alpha et bêta sont des jalons de développement vers cette V1 ; aucune ne vaut certification du catalogue complet. Leur numérotation, les modalités de publication et les gates spécifiques devront être alignés sur la politique de release du dépôt produit.

Ce document ne crée aucune équation, aucun opérateur, seuil, état scientifique, identifiant TLC-FC ou contrat nouveau. Il ne modifie ni `maths/`, ni `registry/`, ni `handoff/`, ni le dépôt `tllib`. L'inventaire détaillé des features effectivement supportées et les décisions de release se font côté produit, à partir du snapshot verrouillé et des preuves exécutées.

## 2. Pourquoi ne pas retenir un MVP classique ?

Un MVP (Minimum Viable Product) est un produit minimal destiné à éprouver sa valeur auprès des utilisateurs. Il n'est pas intrinsèquement jetable ni mal conçu. Toutefois, dans le cas de tllib, retenir le seul minimum de fonctionnalités utiles peut conduire à supprimer des mécanismes qui définissent précisément le phénomène scientifique à expérimenter.

Une preuve de concept (PoC) peut isoler une idée, éprouver une hypothèse numérique ou explorer une intégration. Elle reste utile à l'intérieur du développement, mais ne constitue pas le produit scientifique de référence.

| Approche | Limite dans notre contexte |
| --- | --- |
| MVP fonctionnel réduit arbitrairement | Risque de tester un autre apprentissage que TL et d'attribuer abusivement les résultats à TL. |
| Prototype autonome à remplacer | Risque de double développement, de perte des acquis et de reconstruction du moteur, des API et des tests. |
| Implémentation exhaustive avant toute expérience | Retarde la confrontation à la réalité, la découverte d'erreurs de conception et la production de résultats. |
| Alpha intégrée à tllib | Permet une première exploitation réelle, sur le même moteur et les mêmes fondations qui porteront les versions suivantes. |

Le projet évolue dans un contexte de recherche et d'ingénierie IA rapide. Le temps de développement, les ressources disponibles et la disponibilité future des contributeurs ne peuvent être présumés illimités. Les approches d'apprentissage informé, de réemploi et d'efficacité des ressources constituent des travaux à comparer ou à réutiliser lorsque pertinents, pas des raisons de précipiter une implémentation non conforme. SciML est un domaine de recherche et d'outillage, non un modèle unique ni un équivalent établi de TL.

Il ne faut pas compter sur une réécriture ultérieure financée par un succès hypothétique. Il ne faut pas non plus chercher une architecture parfaite pour des besoins imaginaires avant de faire fonctionner le produit.

**Règle directrice : réduire la diversité et la complexité des réalisations initiales, non les propriétés scientifiques indispensables ni la qualité des fondations.**

## 3. Trois niveaux de minimum à distinguer

| Niveau | Ce qu'il signifie | Ce qui n'en découle pas |
| --- | --- | --- |
| Scientifique | Identité des notions, conditions, relations et invariants préservés ; aucun raccourci qui change la signification de l'expérience | Obligation d'activer toutes les notions dans chaque système |
| Fonctionnel | Parcours scientifiques réellement exploitables sur un périmètre déclaré | Couverture exhaustive de tous les cas et de tous les opérateurs |
| Architectural | Fondations permettant l'évolution du produit, interopérabilité et séparation des responsabilités | Implémenter immédiatement tous les accélérateurs, backends et infrastructures distribuées |

Une notion peut être fondamentale sans que toutes ses manifestations soient nécessaires à la première expérience. La priorité de livraison dépend de ses dépendances et de sa contribution aux parcours retenus, non d'une hiérarchie scientifique inventée.

## 4. Périmètre scientifique à ne pas sacrifier

La fondation scientifique, les mécanismes opérationnels et le développement de la Tradition ne constituent pas trois produits successifs indépendants. Ils forment ensemble le cœur de tllib. L'alpha doit préserver ce cœur et viser des réalisations opérationnelles conformes sur un périmètre intégré.

| Périmètre | Exigence pour l'alpha | Réduction admissible |
| --- | --- | --- |
| Maître, Disciple, Communauté | Identités, rôles, relations, conditions et évolutions utiles aux parcours | Typologies, variantes et dynamiques non nécessaires |
| Huit objets fondamentaux | Message, Principes, Valeurs, Vertus, Capacités, Compétences, Pratique, Expérience vécue : identités et fonctions distinctes | Nombre de formes, supports et opérateurs effectivement implémentés |
| Mission et Problème | Formulation computationnelle, ressources, capacités et conditions ; mission éventuellement ouverte | Nombre de formulations et de ressources prises en charge |
| Relations scientifiques | Préserver les types et contraintes ; réaliser les interactions nécessaires | Variantes relationnelles et opérations non requises, explicitement qualifiées |
| Transmission et transformation | Transmission et transformation effectives lorsque les conditions sont réunies | Modalités supplémentaires et variantes avancées |
| Évaluation et régulation | Évaluer, restituer et réguler selon les contrats applicables | Méthodes supplémentaires, analyses et outils avancés |
| Mémoire et dimensions complémentaires | Préserver les fonctions pertinentes de mémoire individuelle/collective, temporalité, contexte, culture, identité, réflexivité et finalité | Formes complexes non mobilisées, dans les limites des contrats |
| Cohortes et Communauté | Regroupement réel de Disciples, interactions et possibilités de travail collectif | Configurations et mécanismes collectifs avancés |
| Générations, filiation et Maîtres-relais | Continuité intergénérationnelle et passage de rôle lorsque les conditions sont établies | Nombre de générations, typologies et scénarios complexes |
| Branches et cascades | Préserver leur représentation et les opérations contractuellement disponibles ; viser des cas de propagation et de coexistence | Topologies, dimensions et variantes avancées |
| Contributions et Tradition | Contributions attribuables, intégration et évolution selon les conditions scientifiques | Variété des artefacts, modes de codification et mécanismes complémentaires |
| Réutilisation et continuation | Distinguer les deux modes développeur et l'héritage interne ; vérifier un parcours de reprise et les conditions de réemploi | Portabilité inter-backends étendue, catalogue public et automatisations avancées |

Les huit objets ne sont pas des métadonnées d'une feature ML, ni huit champs obligatoirement remplis à la constitution. Un schème est un terme de travail relatif au contenu représentationnel interne ; il n'est pas un neuvième objet. Un modèle, un tenseur, une fonction, un environnement ou un artefact n'est pas automatiquement une entité TL.

La constitution couvre les six responsabilités décrites dans [Constitution et frontières](CONSTITUTION_ET_FRONTIERES.md) : Mission et Problème, Ressources, rôles initiaux, Capacités, conditions scientifiques et mise à disposition. Ces responsabilités ne sont pas six étapes rigides. Le système reste évolutif : arrivée et départ d'acteurs, acquis, ressources, cohortes et relations nouvelles. Le développeur n'a pas à saisir toute l'anatomie scientifique dès le départ.

### 4.1. Pourquoi conserver les mécanismes collectifs et intergénérationnels ?

Sans Cohorte et interactions collectives, une expérience risque de n'observer que des apprentissages individuels indépendants. La possibilité de fédérer les travaux, d'évaluer les contributions et de produire des artefacts attribuables est une dimension importante à éprouver. Une Cohorte est un regroupement de Disciples, non une quatrième entité. La production collective ne signifie ni agrégation obligatoire de poids, ni fusion automatique des modèles.

Sans filiation et Maître-relais, on ne peut éprouver la continuité de l'héritage au-delà des premiers Disciples. Une génération est une filiation, pas un lot d'entraînement synchronisé. Les acteurs, cohortes et branches peuvent coexister et évoluer conformément aux conditions applicables. Une succession dessinée dans un graphe ne démontre pas une transmission scientifique.

La Tradition est un héritage vivant, intégré, évolutif et transmissible, et non une solution, un modèle, des poids, un paquet exporté ou une collection d'artefacts. Un gain de performance, une modification informatique ou une production d'artefact ne suffit pas à établir son développement. Le Maître peut ignorer la solution ; les Disciples peuvent découvrir et créer. Ne pas transformer le parcours minimal en un scénario de distillation obligatoire.

### 4.2. Existence conceptuelle, couverture et disponibilité réelle

La priorité donnée à ces périmètres n'autorise pas à inventer leur exécution. Pour chaque TLC-FC au snapshot retenu :

- appliquer les contrats exécutables et leurs tests d'acceptation ;
- pour les contrats conditionnels, disposer des providers explicites et des conditions scientifiques requises avant d'exécuter ;
- pour les contrats structurels ou unresolved, préserver la représentation et les limites, sans exécution fictive ni valeur de substitution ;
- signaler les obligations non couvertes, les contradictions et les dépendances réellement bloquantes ; solliciter la revue scientifique compétente si nécessaire.

Distinguer dans les API, la documentation et les preuves : système structurellement constitué ; opération scientifiquement exécutable ; apprentissage effectivement constaté ; développement de Tradition étayé. Une classe, une métadonnée, un test structurel ou un provider factice ne prouve pas l'étape suivante.

Si un mécanisme indispensable au parcours intégré est bloqué scientifiquement, ne pas le simuler silencieusement : identifier précisément le blocage et adapter le parcours dans les limites autorisées, ou différer l'annonce de l'alpha scientifique si l'objectif ne peut être atteint.

## 5. Périmètre applicatif : réduire le nombre de cas, pas l'universalité

Les [six familles opérationnelles](../fondements/SIX_FAMILLES_OPERATIONNELLES.md) sont un cadre de travail sur les finalités des modèles IA ; TL n'est pas une septième famille. Famille de problème, paradigme, architecture, catégorie de modèle et modalité des données sont des axes distincts.

| Finalité ou couverture | Périmètre initial |
| --- | --- |
| Classification | Première famille à réaliser et éprouver de bout en bout (orientation de travail, ordre révisable selon les dépendances réelles). |
| Régression | Deuxième famille prioritaire pour vérifier la généralité du moteur et permettre un autre type de problème. |
| Clustering | Facultatif pour l'alpha, si les fondations et providers existants rendent son ajout peu coûteux ou scientifiquement utile. |
| Génération, représentation, politique de décision | Couverture spécialisée et exemples complets différables. Ne pas interdire les opérations communes déjà nécessaires. |
| Segmentation, traitement du langage, vision avancée, simulation, robotique et applications métier spécialisées | Pas de couverture exhaustive ni d'intégrations spécialisées exigées pour l'alpha. |
| LLM, World Models, foundation models | Pas de support spécialisé obligatoire. |
| Multimodalité et multitâche | Pas de prise en charge avancée ou de combinaison imposée ; un modèle peut traiter plusieurs tâches dans une seule modalité. |

Un seul cas de classification, avec une modalité simple et des modèles modestes, peut être le premier jalon expérimental. Le cas de régression doit ensuite éprouver la séparation entre les opérations TL et les moyens IA utilisés. Si son ajout impose de réécrire les entités, objets ou mécanismes TL, examiner la frontière architecturale en cause plutôt que créer un second moteur spécialisé. La classification et la régression restent les cibles initiales de l'alpha ; l'ordre n'est pas une règle scientifique.

Il n'est pas nécessaire de coder une implémentation propriétaire des algorithmes de classification ou de régression. Réutiliser des bibliothèques, modèles, solveurs et environnements éprouvés au travers des interfaces prévues, lorsque leur emploi correspond aux capacités et conditions des contrats. Le moteur TL ne doit présupposer ni des labels, ni une fonction de perte particulière, ni un réseau de neurones, ni un format de données spécifique, ni le manque de données.

La couverture applicative initiale ne démontre pas à elle seule l'universalité scientifique ou empirique de TL.

## 6. Architecture : ce qui doit être correct dès le début

La préparation à l'optimisation n'est pas l'optimisation elle-même. Une exécution séquentielle peut être acceptable ; une architecture qui rendrait toute concurrence impossible sans réécrire le moteur ne l'est pas.

Références du produit : [Architecture V1](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md), [fondations avant domaines](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/FOUNDATION-BEFORE-DOMAINS.md), [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) et ADR applicables. Réutiliser les décisions et composants existants, ne pas créer une architecture alpha parallèle.

| À maintenir ou vérifier dès l'alpha | Ce qui peut être amélioré ensuite |
| --- | --- |
| Moteur scientifique C++20 unique ; API C++ et Python sur ce moteur | Enrichissement des interfaces et ergonomie avancée |
| Frontières core/shared/domaines/runtime/providers/bindings ; aucune science dupliquée en Python | Extension des providers et intégrations |
| Registry, dispatch, version/provenance et résolution explicite des providers | Ordonnancement avancé et politiques d'exécution supplémentaires |
| Conventions de types, ownership, RAII, lifetimes et erreurs structurées | Allocateurs spécialisés et réduction fine des copies |
| Contextes d'exécution explicites, cancellation, executor et device ; absence de global mutable non protégé | Exécution parallèle optimisée et distribuée |
| Dépendances et ordre scientifique des opérations préservés, indépendants des choix de scheduling | Parallélisation lorsque les dépendances le permettent |
| Abstraction et interopérabilité numériques conformes aux décisions existantes (ArrayView, dtype, shape, strides, device, mutability ; NumPy et DLPack selon le périmètre) | Backends GPU spécialisés, kernels, fusion d'opérateurs |
| Intégrité des états, identité des instances, provenance et diagnostics explicites | Stockage et observabilité à grande échelle |
| Continuité, persistance et reprise suffisantes aux parcours retenus | Formats et systèmes de stockage supplémentaires, migration avancée |
| Snapshot verrouillé, génération déterministe, conformité, tests et reproductibilité | Matrices plus larges et automatisation avancée |
| Mesure initiale des coûts et des performances | Profilage approfondi et optimisation ciblée |

L'abstraction doit correspondre aux points de variation réels ; ne pas multiplier les interfaces, couches ou dépendances au nom d'un futur hypothétique. Ne pas écrire un ndarray généraliste, un moteur numérique, un scheduler distribué ou un framework d'entraînement complet sans nécessité propre à TL. La préparation architecturale est démontrée par les interfaces, leurs tests et les preuves d'intégration, pas seulement par un schéma.

Les choix de binder, types communs, erreurs, providers, sérialisation, CI et release relèvent des fondations/ADR du produit ; les lots scientifiques réutilisent ces choix, sans forks de composants communs. Maintenir le gate existant avant les lots de domaine.

## 7. Ce qui est permissible de reporter

Le report est admissible tant qu'il ne modifie pas les contrats applicables, ne bloque pas le parcours scientifique de l'alpha, ne rend pas les expériences impraticables et ne crée pas une dette architecturale majeure.

| Domaine | Report acceptable |
| --- | --- |
| Couverture scientifique | Toutes les typologies, modalités de transmission, dynamiques, méthodes d'évaluation et variantes d'opérateurs non nécessaires au parcours initial ; statuts et limites explicites |
| Calcul | SIMD avancé, kernels GPU natifs, calcul distribué, parallélisation massive, compilation JIT, précision mixte et optimisations spécialisées |
| Ressources | Nombre étendu de backends, accélérateurs, providers et formats ; pas l'interopérabilité fondamentale |
| Performance | Optimisation fine de la mémoire, du temps de calcul et de l'ordonnancement |
| Applications | Multimodalité, multitâche, très grands modèles, ensemble des six familles et intégrations sectorielles |
| Écosystème | TL Studio, visualisations interactives, registre public de Traditions, catalogue de modèles, cloud, AutoML, outils graphiques et intégrations multiples |
| Industrialisation | Déploiements distribués massifs, haute disponibilité et services annexes qui ne relèvent pas du moteur scientifique initial |

Une opération correcte mais lente peut être acceptable. L'exemple discuté d'une expérience de cinq heures est illustratif, pas un seuil d'acceptation. Si le coût empêche les répétitions, contrôles ou comparaisons nécessaires, l'amélioration de performance devient une exigence expérimentale de l'alpha. Mesurer d'abord et optimiser les goulets avérés, sans sacrifier la conformité ni masquer les coûts.

La sécurité, l'intégrité, les erreurs, la qualité minimale, l'installation et la documentation des usages supportés ne sont pas des raffinements industriels reportables. En particulier, les formats de reprise ne doivent pas perdre les faits et références scientifiques nécessaires au parcours.

## 8. Parcours intégrés et preuves attendues

Les scénarios sont des objectifs de test de conception, pas une nouvelle séquence scientifique imposée à tous les systèmes. Réutiliser les simulations et expériences existantes.

| Cas | Preuve à obtenir |
| --- | --- |
| Constitution et consultation | Un développeur fournit Mission, Problème, Ressources, Capacités et conditions ; les rôles et états accessibles correspondent aux faits établis. |
| Apprentissage individuel | Une opération conforme est exécutée ; une acquisition ou transformation pertinente est constatée par les moyens scientifiques applicables. |
| Apprentissage collectif | Des Disciples regroupés peuvent travailler, interagir et produire des contributions attribuables ; l'évaluation et la mémoire pertinentes sont observables. |
| Continuité intergénérationnelle | Une qualification de Maître-relais, lorsqu'elle est scientifiquement établie, permet une transmission vers de nouveaux Disciples ; la filiation et l'héritage sont traçables. |
| Évolution de la Tradition | Examiner les contributions, transformations, continuité, fidélité et régulation selon les contrats ; les résultats ne sont pas présumés positifs. |
| Branches et cascades | Vérifier les opérations réalisables, l'identité et la coexistence lorsque les contrats le permettent ; rendre les limites explicites. |
| Reprise et réemploi | Distinguer continuation du même système, utilisation d'une Tradition par un autre système et héritage interne ; conserver les dépendances et la provenance requises. |
| Généralité | Réutiliser le moteur dans les cas de classification et de régression sans fork scientifique ni assimilation des notions TL aux particularités du modèle. |
| Échecs contrôlés | Conditions absentes, capacité/provider indisponible, contrat non exécutable, état ou référence invalide : diagnostic explicite, pas de réussite fictive. |
| Interfaces publiques | Cas supportés accessibles par C++ et Python sur le même moteur ; tests de parité, installation et consommation externe. |

Ces cas doivent se raccorder aux tests de conformité TLC-FC et aux fondations existantes ; un test de parcours ne remplace pas un test scientifique contractuel. Aucune exigence de résultat positif sur un benchmark n'est inventée.

## 9. Exploitation scientifique et comparaison

L'alpha doit permettre de confronter TL à des expériences réelles, pas seulement de présenter des classes, des API ou des simulations documentaires.

Réutiliser les [benchmarks sans TL](../benchmarks/sans_tl/README.md), l'[étude CPU/GPU](../benchmarks/ressources_cpu_gpu/README.md) et les [simulations intégrales](simulation/README.md), en conservant la distinction entre résultats mesurés sans TL, hypothèses documentaires et futures expériences avec TL.

Les premiers protocoles pourront examiner :

- efficacité selon plusieurs volumes de données ; distinguer low-data et définition de TL ;
- généralisation à des données non vues et robustesse face à des corrélations trompeuses ou changements de distribution ;
- apprentissage individuel et collectif, héritage intergénérationnel, contribution des mécanismes et évolution des acquis ;
- comparaison avec méthodes classiques et méthodes voisines pertinentes, notamment transfert, distillation ou apprentissage informé selon le cas ;
- coût total des ressources, temps, mémoire, éventuelles informations supplémentaires, coût des providers et des transmissions ;
- ablations ou comparaisons de variantes scientifiquement autorisées, sans prétendre qu'un système privé d'un élément essentiel reste nécessairement un système TL valide.

Définir pour chaque protocole des jeux de données et splits documentés, baselines pertinentes, budgets et informations comparables, conditions expérimentales, mesures externes adaptées à la tâche, répétitions et provenance. Comptabiliser les connaissances, ressources ou calculs apportés par le Maître, la Communauté, les Traditions et les providers ; ne pas cacher un coût de pré-entraînement ou une information inaccessible à une baseline. Éviter la fuite de données et ne pas confondre métriques de performance du modèle avec indicateurs scientifiques TL.

Accepter les résultats négatifs, neutres ou positifs. Les bénéfices espérés en faible volume de données, robustesse, biais et généralisation sont des hypothèses à éprouver, non des propriétés empiriquement acquises. Les études d'ablation ne constituent pas une autorisation de neutraliser un invariant normatif en production.

## 10. Trajectoire des versions

| Jalon | Rôle et critère principal | Ce qu'il ne prétend pas |
| --- | --- | --- |
| Alpha | Cœur scientifique préservé ; parcours intégrés réels sur un périmètre déclaré, fondations durables, premiers cas IA et preuves reproductibles ; installation, API et documentation utilisables. | Exhaustivité du catalogue, maturité industrielle, validation universelle ou supériorité empirique. |
| Bêta | Étendre et consolider le support scientifique et les usages ; traiter les limites de l'alpha, améliorer performance, compatibilité, expérience développeur, validation externe et préparation des releases. | Réduire l'objectif de couverture complète de V1 ni garantir que toute fonctionnalité expérimentale est stable. |
| V1 stable | Satisfaire le contrat produit V1 dans son intégralité, sur le même commit et snapshot certifié ; conformité, API, qualité, sécurité, performance, packaging et release gates vérifiés. | Impliquer que toute extension future, tout domaine applicatif ou toute optimisation imaginable est déjà réalisée. |

Alpha et bêta enrichissent progressivement le même produit. Aucun changement de numérotation ni de politique de release n'est acté dans ce dossier. Les gates existants du dépôt produit restent applicables ; une alpha publique ne doit pas être annoncée comme la V1 certifiée.

### 10.1. Conditions proposées avant de qualifier une alpha scientifique

- [ ] Inventaire de support par feature du snapshot, avec statut contractuel, périmètre retenu, dépendances, preuves et exclusions explicites.
- [ ] Fondations et interfaces communes nécessaires vérifiées par des tests exécutés ; pas de duplication scientifique ni de régression des gates existants.
- [ ] Parcours de constitution, opérations d'apprentissage et continuité intégrée exécutés conformément aux contrats, sans réussite déclarative fictive.
- [ ] Cas de classification et régression documentés et reproductibles ; limites des autres familles annoncées.
- [ ] Reprise, provenance, conditions manquantes et erreurs contrôlées ; tests de conformité et d'intégration pertinents réussis.
- [ ] API C++/Python utilisables, installation testée et exemples exécutables ; documentation des capacités supportées et non supportées.
- [ ] Premiers protocoles comparatifs avec résultats conservés, y compris négatifs, et coûts permettant une exploitation raisonnable.
- [ ] Revue de périmètre et décision de release côté tllib ; aucune assimilation à la couverture complète de V1.

Cette liste sert à préparer les preuves ; elle n'ajoute pas de gate normatif aux contrats scientifiques et ne remplace pas les critères du produit.

## 11. Règle de décision pour les développeurs

Pour chaque feature, opérateur, outil ou chantier, examiner dans l'ordre :

1. **Autorité :** quel contrat scientifique ou quelle responsabilité logicielle le justifie ? Quel est son statut d'exécution ?
2. **Nécessité scientifique :** son absence dénature-t-elle le parcours ou empêche-t-elle une opération fondamentale retenue ?
3. **Dépendances :** son absence oblige-t-elle à contourner les contrats, les fondations partagées ou à reconstruire ultérieurement une partie importante du produit ?
4. **Exploitation :** son absence rend-elle les expériences irréalisables, non reproductibles ou insuffisamment fiables ?
5. **Alternative :** peut-on réutiliser une réalisation existante, limiter les formes supportées ou différer une optimisation sans perdre ces propriétés ?

Si les questions 2, 3 ou 4 révèlent une nécessité, traiter le besoin dans l'alpha au niveau minimal conforme, sous réserve du statut scientifique et des dépendances. Sinon, reporter explicitement au jalon approprié. Documenter le motif, la couverture, les tests et les conditions de réexamen dans les outils du dépôt produit ; pas de pourcentage arbitraire de fonctionnalités ni de date de fin inventée.

Commencer par vérifier les composants déjà présents et leurs tests. Ne pas rouvrir systématiquement les fondations validées, les démonstrations mathématiques ou les analyses précédentes. Une anomalie précise mérite une correction ou une revue ciblée, pas un nouveau cycle général de conception.

## 12. Articulation avec les études existantes

- [Index de conception](README.md) ; [constitution et frontières](CONSTITUTION_ET_FRONTIERES.md) ; [Mission et Portée](MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md).
- [Entités](entities/README.md) ; [huit objets](objects/README.md) ; [relations](relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md) ; [Cohortes, Générations et Cascades](structures/README.md).
- [Évaluation–Régulation](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md) ; [dimensions complémentaires](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md).
- [Tradition : développement, transformations et continuité](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md) ; [artefacts et corpus](ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md) ; [cadre pratique](CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md) ; [rites et rituels](RITES_ET_RITUELS_CONCEPTION_PRE_IMPLEMENTATION.md).
- [Robustesse, équité et observabilité](ROBUSTESSE_EQUITE_OBSERVABILITE_CONCEPTION_PRE_IMPLEMENTATION.md) ; [interactions et composition](INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md) ; [qualité et efficacité des ressources](FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md).
- [Apprentissage informé](APPRENTISSAGE_INFORME_REUTILISATION_ET_DESIGN_TLLIB.md) ; [réemploi des recherches existantes](REEMPLOI_TRAVAUX_APPRENTISSAGE_EFFICACE_FAIBLES_RESSOURCES.md) ; [simulations intégrales](simulation/README.md).
- [tllib : contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md), [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) et [gate des fondations](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/FOUNDATION-BEFORE-DOMAINS.md).

Ce document consolide la discussion du 3 décembre 2026 et les orientations de produit ; il n'est ni un rapport de tests exécutés, ni un audit d'implémentation, ni une déclaration de conformité. Les choix exacts de features, providers, scénarios, critères mesurables de performance et politique de publication restent à qualifier à partir du code, des tests et du snapshot réellement utilisés.

**Cap : tllib alpha — limitée dans sa couverture, fidèle dans sa science, solide dans son architecture et réelle dans son fonctionnement ; bêta et stable prolongent ces mêmes fondations.**
