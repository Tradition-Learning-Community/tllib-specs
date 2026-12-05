# Artefacts, Livre sacré et corpus validé — conception pré-implémentation

**Statut :** conception générale consolidée, non normative ; interfaces, stockage et tests restent à implémenter.
**Date :** 2 décembre 2026.
**Périmètre :** nature numérique, production, composition, exploitation comme Discours, reconnaissance, organisation opératoire du corpus et portabilité.
**Produit :** moteur scientifique C++20 unique de `tllib`, API C++/Python, ressources numériques et providers explicites.

## 1. Autorité et continuité

Le manuscrit développé `TraditionLearning.pdf`, §22.1 (p. 685 imprimée), décrit les Artefacts comme des productions tangibles matérialisant la compréhension du Disciple, supports de mémoire, manifestations de maturation et vecteurs d'innovation. §22.3.6 (p. 691) décrit assimilation, interprétation, génération, soumission, validation et intégration. §22.4.5 (p. 693) traite leur création et leur exploitation dans la formation. §22.5.5 et définition 22.18 (p. 695) définissent le Livre sacré comme l'ensemble des Artefacts validés et mentionnent explicitement le fichier `.tl` pour sa transmission à distance. §22.3.4–5 traite fidélité, variation et innovation ; §§23.4 et 23.6 relient des productions contextualisées et pédagogiques aux manifestations de maturation. La cristallisation du Message (§1.38.9) constitue un raccord, non une identité avec toute production d'Artefact.

Les orientations de représentation ci-dessous découlent de la réflexion de design, pas d'une nouvelle définition normative. Les [mathématiques du domaine 35](../../../maths/35-fidelity-to-invariant-core/fidelity-to-the-invariant-core.md), les [statuts de ses features](../../../registry/domain-finalization/fidelity-to-invariant-core/feature-status.yaml), les contrats du snapshot et les manuscrits gardent leur autorité.

Réutiliser les études : [Message et Discours](objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [Pratique et Expérience vécue](objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [schèmes](../fondements/SCHEMES_NOTES_DE_TRAVAIL.md), [Principe](objects/PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [Communauté et instances, §5.4](entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Évaluation–Régulation](evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [Tradition et portabilité](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [efficacité de l'apprentissage](FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md). La présente étude est le point de référence unique pour le design des Artefacts et du Livre sacré.

## 2. Nature de l'Artefact et frontières

**ART-01 — Définition computationnelle de travail.** Un Artefact est une production attribuable à au moins un auteur, matérialisant des contenus issus des acquisitions, compréhensions, interprétations, découvertes ou transformations des participants, mise à disposition pour être conservée, transmise et exploitée comme Discours. Une production collective peut avoir plusieurs auteurs. La bibliothèque ne doit pas inventer un auteur ou lui attribuer une maîtrise non établie ; une ressource externe dont l'origine reste inconnue peut demeurer exploitable comme ressource sans qualification d'Artefact attribué.

Un système TL peut commencer sans Artefact ni Livre sacré. Le Maître oriente la Mission, transmet et cultive les huit objets selon les conditions de constitution ; les Disciples apprennent, communiquent, découvrent et produisent. Les Artefacts apparaissent au cours de ce fonctionnement. La capacité de produire des Artefacts valides peut manifester une maturation ; produire un Artefact ne suffit pas à reconnaître un Maître-relais, et il n'est pas nécessaire d'attendre une promotion pour produire.

| Concept | Nature et distinction |
| --- | --- |
| Message | Contenu susceptible d'être compris et transmis |
| Discours | Présentation de contenu, notamment via une source d'apprentissage |
| Schème | Contenu représentationnel interne acquis ou modifié ; terme de travail |
| Expérience vécue | Acquis intégrés et conservés du parcours effectif ; peut être portée par des paramètres appris |
| Artefact | Production attribuée matérialisant certains contenus et permettant leur présentation comme Discours |
| Ressource | Moyen informatique mobilisable ; une source quelconque n'est pas automatiquement un Artefact |
| Modèle IA | Ressource ou solution possible du Problème de la Mission |
| Livre sacré | Ensemble des Artefacts validés dans la portée de reconnaissance concernée |
| Tradition | Héritage vivant, intégré, évolutif et transmissible, non réductible à un corpus |

**ART-02 — Les Artefacts peuvent porter des schèmes sans constituer l'Expérience vécue de leurs auteurs.** Une production peut matérialiser seulement une partie des acquis ou une compréhension élaborée à partir d'acquis de plusieurs participants. Elle n'exige pas l'extraction exhaustive de schèmes ni leur formulation symbolique.

**ART-03 — Ne pas assimiler un Artefact à un modèle ou à ses poids.** Dans ce design, l'Artefact est du contenu produit et transmissible comme Discours, non le transfert des paramètres du modèle. Les poids peuvent soutenir l'Expérience vécue selon l'étude dédiée ; un checkpoint, un modèle entraîné ou une sauvegarde automatique ne sont pas des Artefacts par cette seule nature. Le Disciple est une unité d'apprentissage : plusieurs Disciples peuvent contribuer à un seul modèle, un participant peut mobiliser plusieurs ressources, et un modèle peut être utilisé dans plusieurs systèmes TL.

## 3. Représentation numérique et accès aux contenus

**ART-04 — Le contenu numérique natif prime sur sa description.** Pour l'IA, les représentations privilégiées sont arrays, vecteurs, matrices, tenseurs, séquences de tokens/identifiants numériques et structures numériques ou relationnelles directement exploitables. Les données textuelles, visuelles, soniques et structurées peuvent être encodées selon les moyens classiques. Un token n'est pas nécessairement un embedding ; un tableau NumPy en mémoire n'est pas un fichier `.npy`. Ni `.npy`, ni CSV, ni JSON ne constituent la définition de l'Artefact. Aucune obligation d'intelligibilité humaine, de conversion en document, de langage naturel ou de LLM. Les représentations structurées, creuses, multiples ou séquentielles restent possibles selon le travail.

| Responsabilité | Représentation minimale candidate |
| --- | --- |
| Identité et auteurs | Référence stable de production, auteurs identifiables, activité d'origine si disponible |
| Contenu | Ressource numérique native ou référence résoluble ; éventuellement plusieurs blocs liés (entrées, cibles, masque, relations) |
| Interopérabilité | Forme, dtype, device, disposition, encodage et durée de vie selon la ressource |
| Portée | Contexte, conditions, destination d'apprentissage et conventions utiles à l'exploitation, référencés lorsqu'établis |
| Dérivation et reconnaissance | Références aux sources, révisions et décisions pertinentes |

Il s'agit de responsabilités d'information, non d'un formulaire exhaustif ni d'une classe par format. Un Artefact peut être un seul array référencé. Les labels ou cibles, correspondances entre blocs et conventions nécessaires à une Pratique doivent rester accessibles ; un tenseur de caractéristiques seul ne suffit pas à un apprentissage supervisé s'il manque les cibles requises. Des dimensions identiques ne garantissent pas la compatibilité sémantique (base latente, tokenizer, unités, normalisation, ordre des axes). Réutiliser l'interopérabilité numérique de tllib et les bibliothèques existantes, sans moteur tensoriel supplémentaire.

## 4. Production, composition et évolution

**ART-05 — Produire par les activités ordinaires des unités d'apprentissage.** Les huit objets participent selon leur nature : le Message fournit un contenu à comprendre ; les Principes structurent ; les Valeurs orientent ; les Vertus sont des dispositions acquises ; les Capacités et Compétences rendent des activités possibles et effectives ; la Pratique réalise le travail ; l'Expérience vécue fournit des acquis mobilisables. Il ne s'agit ni de huit transformations numériques obligatoires, ni de huit métadonnées d'un array. Les moyens de production peuvent être calculs, transformations, sélection et structuration, échantillonnage, reconstruction, simulation, investigation de représentations accessibles, génération ou composition. Utiliser les ressources disponibles et les opérations autorisées ; pas de générateur universel ni de modèle par Disciple.

Exemple de travail : 1 000 observations initiales, quatre unités D0–D3 et un modèle partagé ou des ressources communes. D0 peut produire 100 éléments synthétiques matérialisant des relations acquises. D1 peut produire une autre représentation ; D2 et D3 peuvent être coauteurs d'une production. Les nombres sont illustratifs. L'Artefact synthétique n'est pas une observation indépendante de la réalité. L'augmentation de données classique peut servir de moyen, mais ne caractérise pas à elle seule la production TL.

Dans le générateur immobilier fictif déjà utilisé, supposons que D0 ait acquis la relation conditionnelle de contribution routière : 5 + 3S. Une production numérique pourrait être :

```python
import numpy as np

surface = np.linspace(1.0, 4.0, 100)
effet_route = 5.0 + 3.0 * surface
contenu_A1 = np.column_stack((surface, effet_route))
```

Exemple non exécuté ici : il illustre la matérialisation d'une relation supposée acquise, pas une découverte TL effectivement observée. Le tableau (100, 2) contient des couples superficie/contribution routière, non les prix totaux ; sa Pratique destinataire doit être compatible. La seule monotonie ne fournit pas des prix absolus : des paires ordonnées peuvent être produites lorsque seul l'ordre est connu. Les contenus n'ont pas à rester interprétables humainement.

**ART-06 — Un Artefact peut être source d'un autre Artefact.** Réutiliser des moyens classiques pour exploiter, transformer, combiner, reconstruire, enrichir ou corriger des productions. Ces catégories techniques ne sont pas de nouveaux opérateurs scientifiques TL. Si A1 et A2 matérialisent des relations compatibles, D2 peut en produire A3 par composition. Des tenseurs de formes (100, 128) et (250, 128) pourraient aussi contribuer à une nouvelle production plus petite ou plus grande, si leurs contenus et moyens d'exploitation sont compatibles. Une concaténation, une conversion de format ou un découpage purement technique n'établissent pas à eux seuls une nouvelle contribution.

Conserver auteurs de A3, références vers A1 et A2, et activités/dépendances pertinentes, sans confondre coauteurs et auteurs des sources. Le graphe de dérivation est un graphe informatique de dépendances, distinct de la filiation scientifique. Une production peut circuler entre Cohortes, générations, branches ou systèmes sans fusion des participants ou des Traditions.

**ART-07 — Préserver la possibilité de divergence.** Une production peut être partielle, erronée, contextuelle ou controversée. Plusieurs interprétations et productions peuvent coexister, être examinées ou corrigées. La validation d'une révision ne se reporte pas automatiquement sur une autre ; préférer des références de révision stables et conserver les décisions antérieures. Ne pas fusionner ou remplacer les productions divergentes par un score de performance. Les analogies de traditions humaines montrent que des productions postérieures aux fondateurs contribuent à la formation et parfois aux différenciations ; elles ne sont pas des règles de détection de branche ou schisme.

## 5. Exploiter l'Artefact comme Discours

**ART-08 — Un même chemin d'apprentissage.** L'Artefact est une production conservée ; lorsqu'il est présenté à un Disciple, son contenu sert de Discours. Réutiliser les mêmes sources, mécanismes de présentation, Pratiques et opérations TL que pour les observations initiales. La réception n'est pas l'acquisition automatique des schèmes de l'auteur. Pas de nouvel algorithme d'apprentissage spécifique aux Artefacts.

Les 100 éléments produits ne doivent pas être nécessairement concaténés aux 1 000 observations. Ils peuvent remplacer temporairement une source, alimenter une activité spécialisée, intervenir à un niveau représentationnel compatible, être étudiés seuls ou conjointement avec d'autres ressources. Une représentation intermédiaire peut être exploitée à un point compatible du calcul sans copier des poids. Un Artefact peut servir de référence pour comparer des résultats sans entrer dans le lot d'entraînement.

**ART-09 — Exploitation contextualisée.** Un support de formation initiale, un approfondissement et un support de formation à la transmission n'ont pas nécessairement les mêmes destinataires ou usages. L'analogie des manuels de formation à différents niveaux illustre cette portée. Utiliser les mécanismes déjà étudiés de Contexte, Guidage, Pratique, Capacités, Compétences, Mission et ressources ; ne pas instituer une taxonomie rigide, un classement universel ou un passage obligatoire par tous les Artefacts. L'adressage direct d'un contenu pertinent suffit au premier cas. Le Maître et les autres participants peuvent le proposer ; l'unité le mobilise selon ses activités et les conditions applicables.

| Famille IA | Exemple de contenu exploitable comme Discours |
| --- | --- |
| Régression | Couples numériques ou relations matérialisées, avec cibles compatibles |
| Classification | Représentations et cibles de catégories |
| Clustering | Vecteurs et structures découvertes |
| Génération | Séquences numériques et représentations de contenus |
| Apprentissage de représentations | Prototypes, tenseurs latents, correspondances |
| Politique de décision / RL | Situations, actions, transitions ou trajectoires |

## 6. Livre sacré : corpus de référence et reconnaissance

**LS-01 — Le Livre sacré est distinct de l'ensemble des Artefacts disponibles et de la Tradition.** La définition 22.18 identifie le Livre sacré à l'ensemble des Artefacts validés. Une production peut circuler avant son intégration, sous les conditions applicables, notamment pour être étudiée ou contestée. La reconnaissance communautaire lui confère un statut particulier de référence ; elle ne garantit ni perfection, ni universalité, ni pertinence pour toutes les Pratiques.

La source décrit assimilation, interprétation, génération, soumission, validation, intégration. Les trois premières peuvent se réaliser dans les activités des participants ; les trois dernières se raccordent à la Communauté et aux mécanismes existants d'Évaluation–Régulation et de fidélité. Ce n'est pas un automate informatique obligatoire à six états. Distinguer observation, examen, décision de validation, inscription au corpus et exploitation. Une décision connue et autorisée référence la production et la révision effectivement examinées, l'instance et la portée concernées ; ne pas inventer une procédure générale de vote, des seuils ou des approbations. Une bonne performance ML ne vaut pas validation communautaire.

**LS-02 — Corpus évolutif, contextualisé et versionné.** Plusieurs branches ou Communautés peuvent disposer de corpus partiellement communs et de reconnaissances différentes ; les productions communes peuvent être référencées sans duplication. La divergence des corpus ne prouve ni schisme, ni rupture du noyau, ni nouvelle Tradition. Le canon institutionnel et le Livre sacré ne sont pas automatiquement identiques. Préserver les révisions de corpus et les décisions disponibles ; l'évolution ou la remise en question reste soumise aux conditions scientifiques applicables, sans réécrire l'histoire. Un corpus peut ne pas encore être constitué ; ne pas fabriquer une référence validée pour les calculs qui l'exigent.

## 7. Organisation opératoire du Livre sacré

**LS-03 — Le Livre sacré est un corpus numérique directement mobilisable, pas un catalogue JSON de métadonnées.** Son intérêt tient à l'accès réel aux contenus, à leur sélection et à leur exploitation dans les Pratiques. Un index (ensemble, dictionnaire, table ou manifeste) peut faciliter l'accès, mais ne remplace pas les arrays, tenseurs ou ressources résolubles.

L'analogie de livres sacrés organisés en livres, chapitres, passages et versets inspire une organisation facultative par unités adressables. Elle n'impose pas une mise en page ni une hiérarchie religieuse. Le design privilégié comporte deux niveaux d'organisation distincts :

| Niveau logique | Fonction computationnelle |
| --- | --- |
| Livre sacré | Corpus reconnu ; accès aux Artefacts qui le composent |
| Sous-livre / Artefact | Référence de la production et de sa révision ; titre facultatif ou identifiant |
| Partie / chapitre | Sous-ensemble cohérent et adressable du contenu lorsqu'utile à une activité |
| Passage / verset | Unité de contenu plus fine, plage, lot, bloc de tenseur, séquence ou structure adressable lorsque pertinent |

Un Artefact simple peut rester indivisible. Un chapitre n'est pas nécessairement une plage de lignes, et un verset n'est ni un token ni une cellule de matrice. Ne segmenter que lorsque les unités préservent la cohérence nécessaire à leur exploitation : alignement des entrées et cibles, ordre temporel, structure de graphe, dépendances entre blocs. Les parties peuvent être définies par des vues/sélections sur le contenu natif, sans copie forcée. Un contenu peut appartenir à plusieurs sélections d'usage. Une subdivision technique ne crée pas automatiquement un Artefact distinct ni une nouvelle validation scientifique.

**LS-04 — Adressage stable et résolution effective.** Le Livre doit permettre de retrouver un Artefact entier ou une partie exploitable, d'associer les ressources nécessaires à une Pratique et de conserver la version réellement utilisée. Une adresse logique peut associer la référence de corpus, la référence de l'Artefact/révision et, si nécessaire, une sélection. Les numéros ou titres visibles ne doivent pas être les seuls identifiants persistants. Les références manquantes ou incompatibles doivent rester explicites ; le contenu ne peut pas être remplacé par des zéros ou un titre.

Exemple de design, non API publiée :

```text
Livre sacre C0 (revision L4)
  A1@r2 — Formation initiale
      bloc-ordre -> paire de tenseurs (entrees, relations d'ordre)
      bloc-exceptions -> tenseur de situations contextuelles
  A3@r1 — Approfondissement
      bloc-route -> array de relations apprises
  A8@r3 — Formation a la transmission
      contenu -> sequences d'actions et representations associees
```

Le Disciple ne reçoit pas ce texte d'index comme données d'entraînement. Une Pratique sélectionne une référence, résout le contenu et ses dépendances et le présente comme Discours :

```text
selection = corpus.selection(A3, revision=r1, partie=bloc_route)
contenu = ressources.resoudre(selection)
pratique.mobiliser_discours(contenu)
```

Ces noms décrivent des responsabilités de design, pas des méthodes existantes. Dans un cas simple, la sélection est une référence directe à un array déjà en mémoire ; une sélection composée peut contenir plusieurs références. Réutiliser les vues, itérateurs, chargements à la demande et mécanismes de lot classiques si pertinents. Ne pas exiger de charger tout le Livre, de fusionner ses tenseurs ou de lire tous ses chapitres. Aucun moteur de recherche sémantique, LLM, base vectorielle ou tokenizer supplémentaire n'est requis par principe.

**LS-05 — Vue développeur facultative et distincte.** Le même corpus peut fournir une présentation lisible pour le développeur : titres, table des matières, chapitres, versets, auteurs, origines, usages, décisions et descriptions disponibles, formes et types des arrays. Cette vue peut afficher une référence numérique ou une description sans expliquer un contenu latent inaccessible. Elle n'est pas une seconde source de vérité, ne modifie pas les contenus numériques et n'intervient pas dans l'apprentissage sauf si elle est explicitement mobilisée comme une source pertinente. La bibliothèque ne doit pas obliger le développeur à rédiger des chapitres ou à traduire les schèmes en langage naturel. La vue est générable à partir des références et informations connues ; son absence n'empêche pas l'utilisation computationnelle du corpus.

**Raccord Cadre pratique.** Le [Cadre pratique — conception pré-implémentation](CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md) permet de retrouver les productions issues d'un cadre et celles qui y sont accessibles. Conserver leurs auteurs et distinguer origine, destination, exploitation et validation ; un CP n'est pas un auteur, un Livre sacré ni une autorité de validation automatique.

## 8. Portabilité .tl et continuité

**LS-06 — Le fichier .tl transporte notamment le Livre sacré, sans être la Tradition.** Le manuscrit le mentionne au §22.5.5 ; le format physique reste à définir. Réutiliser les cinq responsabilités de paquet et les modes autonome/référencé de l'étude Tradition. Un export de corpus conserve la portée, les identités/révisions, auteurs, contenus numériques (ou références résolubles), sélections utiles, dépendances et décisions de reconnaissance disponibles. Le format peut comporter un index et des blocs natifs séparés : un JSON seul ne représente pas nécessairement un corpus opérationnel ; aucun encodage unique n'est imposé.

Distinguer :
- transmission interne et exploitation des Artefacts entre participants/générations ;
- transport d'un corpus validé vers une autre Communauté ;
- réutilisation d'acquis par un développeur dans un autre système TL ;
- continuation d'un système existant, qui peut nécessiter d'autres états et relations.

Importer un .tl n'établit ni une nouvelle transmission scientifique ni la reconnaissance locale automatique du corpus. Conserver la reconnaissance d'origine et examiner les conditions de destination lorsqu'elles sont requises. Un paquet référencé dont une dépendance manque n'est pas exploitable pour l'activité qui l'exige. La portabilité ne suppose ni un fichier monolithique ni la duplication de tout le modèle ou de toutes les ressources.

## 9. Raccordement scientifique et limites contractuelles

| Référence | Responsabilité et limite |
| --- | --- |
| Domaine 35, feature 006 | Mesure de référence aux Artefacts validés, conditionnellement exécutable avec les opérandes et moyens exigés |
| Domaine 35, feature 007 | Garde exécutable pour ensemble validé vide ; aucun minimum fictif |
| Domaine 35, features 012–013 | Expression brute combinée de correction et compatibilité hétérogène : structurelles, réserves préservées |
| Domaine 35, feature 015 | Prédicat d'innovation fidèle conditionnel ; ne suffit pas à valider ou intégrer |
| Domaine 35, feature 016 | Procédure de validation communautaire non construite ; structurelle |
| Domaine 17, feature 036 | Signature du Conseil des anciens sans procédure construite ; structurelle |
| Domaine 31, feature 007 | Sélection canonique avec opérandes et seuil fournis ; ne pas assimiler au Livre sacré |

La définition 22.13 fait intervenir la projection sur l'espace des Artefacts validés pour la formation ; la définition 22.18 utilise la projection sur le Livre sacré dans l'efficacité de transmission à distance. §22.3.4 définit également une référence aux Artefacts validés par une distance à une projection sur le noyau. Ces expressions ne sont pas réécrites. Le simple accès à un array ne fournit pas ces projections, normes, espaces ou conditions ; aucune nouvelle métrique, ni assimilation à une similarité de tenseurs, ni exécution revendiquée sans contrat autorisant l'opération. Les éventuelles réserves scientifiques et cas dégénérés sont maintenus. Les mesures de performance des travaux IA restent séparées.

## 10. Raccord produit et expérimentation

Réutiliser le moteur scientifique C++20 unique, le runtime, les providers, l'interopérabilité numérique, les identités et relations, la mémoire/provenance, les activités et la portabilité. Le développeur fournit les ressources et moyens nécessaires ; les participants les mobilisent dans leurs Pratiques, et tllib conserve les productions, leur attribution et leurs références exploitables. Le contenu natif est la source de vérité ; les index, vues et descriptions ne doivent pas provoquer de copies inutiles. Pour les ressources mutables, préserver l'intégrité des révisions effectivement présentées ou validées ; une vue non possédante doit respecter sa durée de vie. Les choix d'API, de stockage, de concurrence et de sérialisation restent à établir dans l'architecture détaillée, sans nouveau moteur d'Artefacts ou du Livre sacré.

Les contributions attendues rejoignent les axes A–E : efficacité en données, transmission, orientation, frugalité, capitalisation. Comparer sans TL, apprentissage classique informé avec les mêmes connaissances/données synthétiques accessibles, et TL conforme. Mesurer qualité, coût de production, validation, exploitation et continuité, avec budgets, provenance et évaluations indépendantes. Les Artefacts dérivés d'une même source ne sont pas des observations indépendantes ; éviter les fuites de données et la multiplication d'erreurs. Aucun gain empirique n'est établi dans cette étude.

## 11. Cas d'acceptation de design à préparer

| ID | Situation | Attendu |
| --- | --- | --- |
| ART-T01 | Fondation sans Artefact ni corpus | Pas de corpus artificiel ; conditions scientifiques propres conservées |
| ART-T02 | Quatre Disciples travaillent sur un modèle | Identités distinctes ; pas de modèle par Disciple imposé |
| ART-T03 | Artefact issu d'acquis, array opaque et auteur | Manipulation numérique directe ; pas de texte ou extraction de schèmes imposés |
| ART-T04 | Production sans auteur identifié ou simple checkpoint | Pas de qualification fictive d'Artefact attribué |
| ART-T05 | Coauteurs et Artefacts sources | Distinguer auteurs de la nouvelle production et provenance |
| ART-T06 | 100 éléments synthétiques issus de 1 000 observations | Pas de nouvelles observations indépendantes présumées |
| ART-T07 | Apprentissage sur un Artefact seul ou une sélection | Mêmes mécanismes de Discours et Pratique ; concaténation non obligatoire |
| ART-T08 | Deux tenseurs de même forme, espaces incompatibles | Pas de combinaison sémantique automatique |
| ART-T09 | Transformation, correction ou productions divergentes | Révisions, dérivation et coexistence conservées |
| ART-T10 | Corpus vide ou absent | Pas de valeur de référence scientifique fabriquée |
| ART-T11 | Artefact non intégré mais exploitable | Usage sous conditions sans reconnaissance fictive |
| ART-T12 | Validation d'une révision, contenu révisé ensuite | Décisions liées à la version concernée ; pas de transfert automatique |
| ART-T13 | Sélection chapitre/passage d'un corpus hétérogène | Résolution numérique avec dépendances, sans chargement global |
| ART-T14 | Artefact indivisible ou graphe non séquentiel | Aucune subdivision ou numérotation obligatoire |
| ART-T15 | Vue humaine désactivée ou titre modifié | Même contenu et accès d'apprentissage, identité stable |
| ART-T16 | Deux corpus de branches partageant des références | Reconnaissances distinctes ; pas de duplication ni de schisme déduit |
| ART-T17 | Export .tl autonome ou référencé | Contenus et versions résolubles selon le périmètre ; manque explicite |
| ART-T18 | Import de corpus dans un autre système | Reconnaissance d'origine conservée ; pas de filiation/validation locale automatique |
| ART-T19 | Demande de validation 35-016 ou Conseil 17-036 | Frontière structurelle respectée ; aucun succès scientifique fictif |
| ART-T20 | Comparaison TL / classique avec génération synthétique | Information, ressources et coûts de production/exploitation déclarés |

Ces cas sont des vérifications préparatoires, non des tests exécutés. Les tests de conformité doivent utiliser les contrats et leurs acceptance.json exacts.

## 12. Conclusion et suite

Les neuf décisions ART-01 à ART-09 et les six décisions LS-01 à LS-06 consolident les deux études. L'Artefact est une production numérique attribuée et réutilisable comme Discours ; le Livre sacré est un corpus reconnu, adressable et réellement exploitable. Les titres, chapitres, versets et la vue développeur sont utiles seulement lorsqu'ils servent l'accès ou la compréhension ; ils ne définissent pas l'apprentissage. L'architecture détaillée décidera des types et interfaces minimaux, du stockage et des formats selon les besoins réels.

Les questions scientifiques réservées restent ouvertes dans leurs contrats. Aucun nouvel objet fondamental, entité, opérateur, seuil ou calcul n'est institué. La conception générale de ces deux concepts est clôturée ; le chantier des rites/rituels reste à étudier.
