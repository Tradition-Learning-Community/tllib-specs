# Lot 1.3 — Ressources, données, modèles, algorithmes et interopérabilité

**Deuxième passe, chantier 01 — 4 décembre 2026.** [Méthode](../METHODE_ET_ORIENTATIONS.md), [lot 1.1](01_CONSTITUTION_IDENTITES_INSTANCES_STRUCTURES.md), [lot 1.2](02_REPRESENTATIONS_MATHEMATIQUES_EXPRESSIONS_FONCTIONS_OPERATEURS.md), [matrice et épreuves](03_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md).

Entrées : études de première passe au commit `bb6b9eb8528e5c623c26fcd7ced3d5fe9d835de0`, 42 fiches ciblées des douze groupes, trois documents de conception, résultats des lots 1.1 et 1.2, handoffs et registres au snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Lecture ciblée, pas de retour au manuscrit, pas d'implémentation ni de test exécuté. Les candidats ci-dessous sont des orientations de consolidation.

## 1. Continuité des lots : les ressources ne constituent pas un troisième socle indépendant

| Résultat antérieur | Application directe au présent lot |
|---|---|
| AF11-01/02 : identification et résolution contextualisées | Référencer les ressources sans confondre leur identité, le handle d'accès et l'identité du participant. |
| AF11-03/04 : composition et associations | Partager une source entre plusieurs travaux, cadres ou participants ; conserver l'usage, la portée et les conditions de chaque association. |
| AF11-05/06 : constitution évolutive et distinction des registres | Inventorier/associer/compléter les ressources vivantes sans reconstruire le catalogue gelé des fonctionnalités. |
| AF12-01/02 : représentations adaptées | Ne pas imposer une conversion de tous contenus en tenseur, AST ou bytes. |
| AF12-03/04 : expressions, fonctions et compositions | Accéder aux propriétés et moyens calculables externes ; ne pas confondre invocation et effet scientifique. |
| AF12-05/06 : calculs communs et blocages isolés | Calculer ce qui est défini avec les primitives disponibles ; solliciter l'externe seulement pour les capacités ou informations réellement nécessaires. |
| AF12-07 : frugalité | Références, vues, accès ciblé et réemploi conditionnel des calculs ; comptabiliser aussi transferts et coût des ressources. |

Le mécanisme commun d'identité/résolution du 1.1 et les représentations/opérateurs du 1.2 servent ici. Les besoins nouveaux concernent l'accès effectif, la durée de vie, les capacités opératoires, les effets, les frontières d'échange et la portabilité. Les lots suivants doivent réutiliser ces trois résultats et peuvent en réviser les conclusions avec justification.

## 2. Une ressource, plusieurs usages : distinguer ce qui doit réellement être représenté

Les fiches Maître, Disciple, Communauté, Message, Pratique, Cadre pratique, Artefact et Continuité convergent : les moyens peuvent provenir de l'application, de tllib, d'un outil externe ou d'une autre activité. Un même moyen peut changer de rôle d'usage sans changement de nature scientifique.

| Besoin | Exemple | Mécanisme commun candidat |
|---|---|---|
| Accéder à une source | Dataset, flux, corpus, document, expérience simulée | Référence et résolution ; accès partiel, sélection ou itération selon source |
| Utiliser un modèle ou état | Estimateur, réseau, arbre, politique, modèle génératif | Handle/référence à une instance ou révision, opérations offertes |
| Mobiliser une procédure | fit, predict, solveur, prédicat, transformation | Fonction, objet opératoire ou capacité invocable ; signature et conditions |
| Fournir un contexte d'exécution | Simulateur, environnement interactif, calcul distant | Référence, capacités, état et modalités d'interaction explicites |
| Exploiter une production | Artefact, contenu codifié, état enregistré | Référence/révision, sélection et provenance ; distinction reconnaissance et accès |
| Composer des moyens | Pratique, cadre, activité collective | Associations vers ressources et paramètres, pas copie ou nouveau propriétaire automatique |

**AF13-01 — Réutiliser identification, résolution et associations pour les ressources, sans les assimiler aux objets ou entités TL.** Distinguer identité du moyen, représentation accessible, révision observée, capacité technique offerte, usage contextualisé, attribution scientifique. Ce sont des responsabilités logiques, pas six champs obligatoires ni six classes. Une fonction locale éphémère peut n'avoir besoin que d'une référence de durée d'appel. Une ressource suivie/partagée ou exportée requiert une identité et des conditions de résolution appropriées. Aucun inventaire global de toute l'application. Aucun identifiant scientifique déduit du pointeur, du hash ou du nom du modèle.

Exemple : deux Disciples D0 et D1 utilisent B dans des cadres distincts. Réutiliser la référence B ; les associations d'usage et conditions sont propres à D0/D1. B remplacé par B2 dans une activité ne recrée ni D0 ni la Tradition. Une ressource peut être accessible mais inapte à une opération ; une qualification scientifique ne suit pas automatiquement la disponibilité. Restreindre l'assistance à D0 (voie de maturation) n'exige pas de retirer B à D1. Les effets d'une modification de B partagé doivent néanmoins rester visibles aux usages concernés.

## 3. Données : accès, sélection, alignement, sans infrastructure de données universelle

| Rapprochement | Besoin commun | Différence à préserver |
|---|---|---|
| Message/Discours, Artefact, CP, Low Data | Sélectionner une portion de source, référencer sa révision et l'exploiter | Source ≠ Discours ≠ Message ; sélection ≠ reconnaissance |
| Évaluation, Équité, Robustesse, Initiation | Population, masques, observations, sous-groupes et comparateurs | Population scientifique ≠ batch ; groupe inconnu ≠ vide ; éviter fuite de données |
| Mémoire, Expérience vécue, Imprégnation | Accès historique, fenêtre, flux ou résumé | Mémoire scientifique ≠ stockage ; une fenêtre partielle n'est pas l'histoire complète |
| Cohorte, Cascade, Communauté | Vues relationnelles, tableaux ou graphes pertinents | Population et arêtes réellement définies ; pas de matrice universelle |
| Mission/Problème, Pratique, simulation | Sources hétérogènes et opérations de collecte/interaction | Mission ne se réduit pas au dataset ; données statiques non obligatoires |

**AF13-02 — Préférer accès et vues adaptés à la ressource, sans imposer une conversion ou une matérialisation universelle.** Les sélections peuvent être indices, plages, masques, requêtes, itérateurs ou opérations externes, selon ce qui est fourni. Réutiliser le mécanisme du 1.1 pour références et vues, et les conditions de compatibilité du 1.2. Un flux non rejouable ne doit pas être consommé pour une simple consultation sans accord ; un support indivisible n'a pas besoin d'être découpé. Ne pas créer un DataLoader TL, une base vectorielle ou un format de dataset obligatoire. Conserver alignement des cibles, observations, versions et axes lorsque pertinent. Pour l'évaluation, conserver les partitions de données du protocole et distinguer sélection d'apprentissage et validation indépendante. Une politique d'échantillonnage/active learning est un moyen possible, pas une règle de sélection TL.

Cas de la fiche Artefacts : A1 contient 100 observations et cibles alignées, A2 250 représentations dans un espace différent. La sélection dans A1 doit conserver les paires et l'origine ; A1/A2 ne sont pas concaténables du seul fait d'une dimension égale. A3 produit à partir d'une sélection garde sa provenance et son attribution. La même mécanique d'accès peut servir une Pratique, un Discours, un examen ou un travail ultérieur.

## 4. Modèles et algorithmes : les utiliser là où ils sont, sans en faire des abstractions scientifiques

Le design Pratique/Expérience vécue et Constitution confirme que configuration, algorithme, critère, mécanisme de modification et ressources sont distinguables mais peuvent être réunis dans un outil existant. Ce ne sont pas cinq objets logiciels à remplir. Une même définition de Pratique peut être adaptée à des ressources hétérogènes.

| Usage computationnel | Réalisation candidate | Limite |
|---|---|---|
| Construire ou configurer un moyen | Factory, classe existante, objet déjà créé, configuration native | Aucun clonage implicite ; ne pas créer un modèle par rôle |
| Calculer ou prédire | Fonction pure ou méthode sur modèle | Pas d'inférence de compréhension ou d'acquis par retour réussi |
| Apprendre ou modifier | Méthode fit/update, solveur direct, interaction, boucle externe | Ne pas imposer loss, optimizer, backpropagation, epochs |
| Observer | Fonction de métrique, sortie, sonde ou hook fourni | Pas d'accès obligatoire à tous les poids ni d'extraction universelle des schèmes |
| Transformer | Encoder, décodeur, adaptateur, distillation, régression symbolique, sélection | Pas d'identification automatique au noyau, Message ou fidélité |
| Expérimenter | Clonage/snapshot si supporté, simulateur, perturbation isolée | Simulation distincte du système réel ; effet externe à réconcilier |

**AF13-03 — Exprimer les moyens par les capacités opératoires effectivement offertes, non par une interface ML universelle.** Réutiliser fonctions et compositions du 1.2, références du 1.1. Un algorithme analytique, une méthode scikit-learn, un réseau PyTorch, une fonction JAX ou un environnement peuvent offrir des opérations différentes. Les noms ci-dessus ne prescrivent ni signature générale ni bibliothèque obligatoire. Certaines ressources sont seulement lisibles, d'autres modifiables, interactives, clonables ou persistables. Un adaptateur déclare les possibilités disponibles avec leurs limites ; pas de méthode obligatoire factice. Les conditions TL sont vérifiées et les résultats interprétés par le moteur commun, pas réimplémentés dans chaque adaptateur.

Exemple issu du design : un estimateur Ridge ou Theil–Sen peut porter une Pratique de régression, un modèle de classification peut utiliser deux ou sept couches, et un simulateur peut permettre un travail de décision sans dataset statique. Le développeur fournit ses ressources et les fonctions pertinentes ; tllib organise les usages, conditions, interventions, observations et continuité. Il ne faut pas substituer un framework interne aux moyens éprouvés, ni demander au développeur de réimplémenter les relations TL ou chaque agrégat scientifique.

## 5. Providers : éviter de créer un provider par feature ou par calcul

Le produit dispose d'un ProviderRegistry explicite par CapabilityId, de validateurs d'entrée/sortie, de versions, provenance, contrôle de concurrence, annulation et gestion d'erreur. Le port C++ utilise actuellement std::string pour les payloads ; le pont CPython reçoit/retourne bytes et utilise des références fortes aux callables. Ce socle convient à des invocations explicites selon leurs contrats. Il n'offre pas encore une abstraction générale d'objet vivant, de tenseur device ou de ressource mutable partagée. La frontière opaque peut transporter un identifiant résoluble, mais le registre de ressources et les garanties de résolution/durée de vie nécessaires ne sont pas fournis par cette seule chaîne. Ne pas faire passer des pointeurs bruts Python comme des bytes.

Inventaire produit : 222 features external_provider_required, 237 conditionally_executable, 158 portant les deux statuts. Ce sont des populations de contrats, pas 222/237 providers à programmer. Un conditionnel peut demander des opérandes, non un appel ; un structurel peut citer un provider sans autoriser l'exécution. Les capacités doivent être qualifiées par usage, opération et contrat.

**AF13-04 — Séparer calcul local, accès à une ressource, invocation d'une capacité externe et fourniture d'une sémantique scientifique.** Une primitive connue (norme, min, Laplacien) peut être locale ; un modèle existant est une ressource ; un appel à une fonction externe peut être un moyen d'exécution ; une propriété/mesure non définie demande une autorité ou une définition. Une même capacité compatible peut servir plusieurs features après vérification de signatures, règles et portées. Ne pas imposer le passage par le dispatcher pour chaque calcul natif ni un nouveau runtime pour les ressources.

| Exemple vérifié | Orientation |
|---|---|
| MASTER-003, MASTER-010 | Conserver frontière scientifique : résultat opaque et provenance, pas de mutation. 003 demande symbole Communauté en lecture pour mode évalué. Réutiliser port et validation, sans transformer le symbole en implémentation complète préalable de Communauté. |
| COMMUNITY-006 | Même si un provider est cité, exécution bloquée par COMMUNITY-DECISION-001 ; ne pas laisser ce blocage empêcher accès aux ressources et activités indépendantes. |
| COMPETENCIES-012 | Le type source Function est descriptif, non callable. Créer une possibilité d'associer un moyen réellement fourni dans le produit, distinctement de la construction de ce descripteur. |
| ROBUSTNESS-023 / COHORT-007 | Réutiliser AF12-05 : calcul spectral commun si conventions et données compatibles, proposer révision du premier contrat plutôt qu'exiger tout résultat externe. |
| FIDELITY-006 | Handoff demande distances déjà calculées ; math-contract et algorithme décrivent candidats/projections/norme fournis. Candidat : réutiliser accès au corpus validé, projection, norme, min, avec calcul interne des étapes définies ; revoir la frontière observable du handoff. |
| EVALUATION-013 | Les quatre évaluations et poids valides sont exigés. Réutiliser les évaluateurs disponibles ; ne pas inventer E_community ou renormaliser les poids manquants. |
| LOW-DATA-007/012 | Compression, projection, reconstruction et normage peuvent mobiliser outils connus ; définir le modèle concret et les comparaisons. Une compression non injective ne possède pas d'inverse général. Réviser les directives lorsqu'une reconstruction définie permet un résultat utile. |
| TRANSMISSION-LIFECYCLE-099 | Le contrefactuel doit être fourni, pas estimé depuis la trajectoire observée. Une expérimentation isolée avec et sans intervention peut produire un comparateur dans un modèle défini, pas un contrefactuel universel. |

Ne pas pérenniser un wrapper de valeur finale lorsque tllib peut réellement calculer la valeur. Ne pas supprimer une authentique dépendance scientifique externe par convenance. Réutiliser l'infrastructure de provider existante, qualifier l'éventuel besoin d'invocations typées/handles en 2–4. Une extension du port est une alternative, pas une décision de remplacer le port bytes ou son ABI.

## 6. Interopérabilité : préserver les représentations et leurs garanties

Les fiches du 1.2 exigent surtout des vecteurs, matrices, structures de graphes, expressions, fonctions et opérations de passage. Le présent lot ajoute le besoin de les mobiliser dans les ressources réelles de l'application.

| Situation | Voie candidate | Garantie requise |
|---|---|---|
| Petits scalaires/vecteurs/matrices natifs | Types standard C++ et ArrayView quand justifié | Forme, domaine, précision et durée de vie |
| Données CPU externes compatibles | Emprunt/inspection ou future vue appropriée | Allocation réelle, strides, dtype, alignement, mutabilité et propriétaire |
| Tenseur de rang supérieur, sparse, GPU | Laisser dans son backend et invoquer l'opération ; adaptateur d'échange si besoin démontré | Device, stream/synchronisation, ownership, layout et conversion |
| Expression ou modèle symbolique | Référence/objet natif externe ou représentation utile | Domaines et opérateurs, pas de sérialisation universelle |
| Objet Python vivant | Adaptation/binding avec lifetime explicite ou accès via capacité | GIL, identité, réentrance, destruction et portée ; pas d'objet Python dans le core |
| Ressource distante ou fichier | Handle résoluble/versionné et protocole d'accès | Disponibilité, erreurs, droits, coût et provenance ; pas de réseau implicite |

**AF13-05 — N'étendre les frontières numériques que pour des usages démontrés ; éviter conversions silencieuses et double moteur.** Le contrat produit conserve C++20 comme moteur scientifique unique, API C++ et Python ; les algorithmes externes peuvent être réalisés dans leur langage/backend sans dupliquer la science TL. ADR-005 accepte CPU 1/2, int32/float64 ; le buffer Python inspecte pendant l'appel et ne retourne pas de vue persistante. Les vues non contiguës Python sont refusées si étendue physique non attestée, contrairement à certaines vues C++ stridées en lecture dont l'allocation complète est connue. DLPack/GPU ont été différés faute de nécessité dans le snapshot actuel. Les nouveaux usages étudiés (vision, génération, modèles hétérogènes) justifient d'examiner l'interopération avec ces ressources, pas d'intégrer immédiatement un framework tensoriel. Le passage d'un handle à une opération dans le backend peut suffire sans transfert GPU→CPU. Si le calcul commun doit lire/transformer un tenseur, qualifier protocole approprié, conversion explicite ou extension de vue. L'ADR et le gate d'acceptance restent en vigueur jusqu'à révision ; aucun nouveau dtype/rang/device retenu ici.

## 7. Ownership, mutabilité, concurrence et frugalité

**AF13-06 — Traiter la durée de vie et le partage des ressources comme des garanties de mobilisation, indépendamment de l'identité scientifique.** Un prêt pendant appel, une référence forte retenue, un ownership transféré, un accès externe résoluble et une copie indépendante sont des alternatives techniques. Aucune règle universelle d'ownership. La durée de vie du support doit couvrir tout usage et toute tâche asynchrone autorisée ; conserver un identifiant seul ne protège pas une allocation. Vérifier accès en lecture/écriture, alias, révisions, capacité de concurrence et effets sur les usages partageant le moyen. Le verrou d'un CapabilityId ne protège pas deux capabilities différentes accédant au même modèle mutable ; la coordination pertinente doit considérer la ressource et l'opération. Pas de verrou global, pas de pool obligatoire. Le lot 1.4 précise orchestration, point d'application et réconciliation ; 1.6 précise révisions, restitution et continuité.

Exemple : deux activités utilisent le même modèle B ; l'une lit les prédictions, l'autre ajuste B. Le partage en lecture est acceptable si le moyen le garantit, mais entraînement et lecture concurrente exigent coordination ou isolation adaptée. Si le développeur veut deux apprentissages indépendants, il peut avoir besoin de deux états distincts ; la frugalité ne permet pas de les fusionner. Un callback qui modifie B puis échoue ne peut pas être considéré annulé sans effet. Le port actuel sait signaler une issue indéterminée ; il ne restaure pas automatiquement le modèle. Ne pas relancer à l'aveugle.

**AF13-07 — Réduire le coût complet, pas seulement les copies.** Réutiliser les supports immuables, accès sélectifs, résultats valides (AF12-07), états natifs, chargement à la demande et ressources disponibles. Pour N utilisateurs d'un dataset immuable B de taille S, les copies coûtent N*S, un stockage partagé S plus références et vues, sous conditions. Pour une sélection de k observations sur N, un index peut coûter O(k) contre copie O(k*d) de données de dimension d ; mesurer les coûts d'accès non contigu, d'indexation, de conversion et de calcul. Une conversion CPU/GPU répétée peut annuler un gain. Un cache doit respecter la révision du moyen, le contexte et les conditions de calcul ; ne pas omettre une activité à effets. Préserver les supports scientifiques distincts et leur disponibilité ; deux copies corrélées ne démontrent pas une redondance robuste. Mesurer temps, mémoire, I/O, accès aux données, coût des Maîtres et providers, sélection, conversion, entraînement et qualité/fidélité. Aucun gain empirique revendiqué.

## 8. Continuité et frontières du travail

**AF13-08 — Rendre les ressources retrouvables et mobilisables selon le besoin, sans imposer leur capture intégrale.** Réutiliser AF11-02/05 et AF12-01/07. Consultation d'une histoire peut n'exiger que des références et observations ; continuation du système exige les moyens pertinents pour la suite ; reprise exacte d'un calcul peut demander état du modèle, optimiseur, environnement, position des données et aléa ; réutilisation d'une Tradition peut sélectionner des contenus sans importer tous les états. Un handle de processus n'est pas une référence portable. Un checkpoint n'est pas la Tradition. Préférer formats natifs/manifestes et adaptateurs de restitution lorsqu'appropriés, qualifier disponibilité et compatibilité ; pas de format universel arrêté. Le lot 1.6 fixera les besoins de cohérence, provenance, historiques et reprise. Ne pas promettre sérialisation universelle de callables ni chargement automatique de code externe.

## 9. Résultat transmis aux prochains lots et chantiers

Familles de besoins consolidées (non primitives arrêtées, non modules) : résolution/association de ressources (réemploi 1.1) ; accès et sélection de données ; exposition et mobilisation de capacités opératoires (réemploi 1.2) ; échanges de représentations ; durée de vie et partage ; révisions, portabilité et restitution ; coûts et réemploi.

- 1.4 : mêmes références/capacités pour activités, interventions et transmission ; conditions, effets, concurrence par ressource, réconciliation et composition.
- 1.5 : observations associées à sujet, ressource/révision, contexte et protocole ; calculs réutilisés, distinction résultat technique et décision.
- 1.6 : continuité des ressources et historique des états, disponibilité, capture/reprise et invalidation des résultats.
- Chantier 2 : consolider les primitives d'accès, invocation, références, vues et garanties de lifetime avec AF11/12/13, sans duplication.
- Chantier 3 : qualifier le port existant, standard C++, NumPy/buffer, DLPack, nanobind, BLAS/LAPACK et outils spécialisés selon besoins, licence et coût ; différencier dépendance interne, intégration optionnelle, ressource fournie, outil d'expérimentation.
- Chantier 4 : choisir les modes de réalisation, réviser les frontières et obligations redondantes ; chantiers 5–7 : responsabilités, architecture et programme.

Les huit décisions candidates ne fixent aucun ResourceManager, API de modèle, système de plugins, format d'archive ni backend. Le [document complémentaire](03_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) porte la traçabilité et les épreuves. Le prochain lot est 1.4.
