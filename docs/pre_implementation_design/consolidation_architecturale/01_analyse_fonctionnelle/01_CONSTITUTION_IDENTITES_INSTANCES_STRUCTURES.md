# Lot 1.1 — Constitution, identités, instances et structures composites

**Deuxième passe — chantier 01, 4 décembre 2026.** [Méthode](../METHODE_ET_ORIENTATIONS.md), [matrice et épreuves](01_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md). Référence des études : `baf58ee7f614a6891c1f480e98639b2618efa8e1`. Snapshot de conformité consommé par le produit : `07439babd59c657354e3200ed24c55e2e3eeb72c`. HEAD produit main vérifié : `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Les douze groupes ont été croisés au niveau pertinent pour le lot (extraits ciblés de fiches et synthèses, non relecture exhaustive de 694 contrats). Les huit fiches d'objets et les études d'entités, relations, structures, parcours, Tradition ont été rouvertes ; voir la matrice des sources. Les trois textes de design Constitution/Frontières/Relations et cinq fichiers du produit ont été inspectés directement sur leurs sections pertinentes. Huit contrats ciblés relus. Aucun test logiciel, aucune relecture directe des manuscrits dans cette passe. Conclusions candidates de consolidation, pas API ni science arrêtées.

## 1. Jugement central : une responsabilité logique, plusieurs formes de représentation

Le système TL doit pouvoir distinguer et retrouver les participants, contenus, rôles, ressources, relations, structures et activités qui lui sont pertinents. Cela ne justifie ni une classe par notion, ni un gestionnaire global de tous les objets de l'application, ni un super-objet contenant toute la théorie. Le design R-01/R-02 demande une gestion logique des instances et références **par système**, et une représentation de référence de la relation. Ce n'est pas une prescription de table, singleton, ORM, base de graphes ou stockage.

**Candidate AF11-01 : mutualiser l'identification, la résolution, les associations et la composition lorsque leurs garanties sont communes ; maintenir la sémantique et les conditions propres à chaque usage.** L'expression « gestionnaire d'instances » désigne ici la responsabilité fonctionnelle. Son implémentation peut être plusieurs collections, des références à des objets natifs ou un mécanisme partagé plus générique si cela s'avère utile. L'inventaire n'exige pas un service ni une interface publique pour chacun de ces besoins.

Il faut distinguer quatre choses : une notion définie par la théorie, une occurrence identifiable dont on doit suivre l'évolution, une représentation manipulable de cette occurrence, et une vue dérivée à partir d'autres occurrences. Toute expression, coordonnée, forme de Discours ou résultat intermédiaire n'a pas besoin d'identifiant persistant.

## 2. Identités : séparer les sens avant de mutualiser le mécanisme

| Identité ou référence | Besoin précis | Ne pas confondre |
|---|---|---|
| Référence scientifique de définition | Retrouver la source et le contrat qui décrit une fonction | Instance vivante ; identifiant TLC-FC |
| Identifiant d'acteur | Reconnaître le même individu à travers changements de moyens et rôles, lorsque cette continuité est établie | Modèle, rôle, compte d'application, nom |
| Identité collective | Suivre la Communauté préexistante ou constituée, avec population éventuellement partielle | Ensemble exact de membres, Cohorte, réseau instantané |
| Participation/rôle contextualisé | Relier un acteur au système et à la responsabilité scientifique exercée, avec conditions et provenance | Type d'acteur immuable, qualification acquise, privilège technique |
| Identité d'instance scientifique | Retrouver objet, relation, structure ou production quand suivi, référence ou continuité le nécessitent | Type théorique, hash de contenu, égalité mathématique |
| Identité de système et de Tradition | Distinguer la situation suivie et l'héritage mobilisé ; continuité et réutilisation | Application, dossier, modèle, archive .tl |
| Identité/référence de ressource | Accéder au moyen effectivement utilisé et à sa version pertinente | Disciple/Maître, contenu scientifique, preuve d'acquis |
| Révision, occurrence, représentation | Identifier état ou contenu utilisé, réalisation d'une activité et version d'une forme | Nouvel acteur, nouvelle Tradition par défaut |
| Identité scientifique (dimension 26) | Examiner état objectif, représentation de soi, cohérence et évolution | ID logiciel, simple permanence d'une clé |

**Candidate AF11-02 :** séparer les espaces d'identification au niveau sémantique. Une même implémentation générique d'ID typé peut suffire, si les usages ne sont pas substituables par accident. Il n'est pas nécessaire d'écrire neuf générateurs d'identifiants. Étudier portée et collision : une référence peut être résolue dans un espace explicitement défini, avec catégorie si nécessaire. Un compteur local sans portée n'est pas suffisant pour distinguer deux systèmes exportés ; UUID, identifiant hôte, clé locale contextualisée restent alternatives à qualifier, non décisions. Un nom n'est pas une clé d'égalité. Une adresse mémoire n'est pas une identité portable. Un hash identifie une représentation selon ses conditions techniques, pas l'identité scientifique. Ne pas utiliser l'identifiant d'un contrat pour indexer toutes les instances du type : deux relations M–D du même type s'écraseraient.

L'individu identifiable est un moyen de distinguer porteur et rôle, pas une quatrième entité. Une Communauté a une identité collective distincte de celle de ses participants. Les rôles ne sont pas des sous-classes immuables de modèle : une unité peut être candidate, admise, puis reconnue comme relais selon conditions. Aucun état d'admission, de légitimité ou de maturation déduit d'une allocation d'ID.

Exemple discriminant : l'acteur a0 et le modèle B sont référencés dans S0 et S1 ; a0 peut intervenir comme Maître qualifié dans S0 et sans cette qualification dans S1. Les preuves doivent être contextualisées. Remplacer B par B2 dans une Pratique de S0 n'attribue pas automatiquement un nouveau rôle à a0 ni une continuité d'acquis. A l'inverse, deux acteurs distincts exploitant B ne doivent pas être fusionnés. Les deux systèmes peuvent utiliser une référence commune de B sans autoriser mutuellement toutes leurs interventions. La synchronisation, l'ownership et les effets sur B sont des questions du lot 1.3/1.4.

## 3. Quelles instances doivent réellement être suivies ?

Critère de jugement : le produit doit pouvoir référencer et retrouver ce qui est nécessaire à une opération, une association, une preuve ou une continuation, à la granularité pertinente. Si une valeur n'a aucune histoire, relation propre ou besoin de référence, une valeur ordinaire peut suffire. Une référence stable n'implique pas stockage local complet. Une structure partiellement connue n'est pas un objet vide.

| Notion ou famille | Réalisation fonctionnelle à étudier | Différence à conserver |
|---|---|---|
| Maître / Disciple | Individu, rôles contextualisés, représentations et références à états/objets ; profils et propriétés propres | Qualification et maîtrise, potentialité et trajectoire du Disciple, relations différentes |
| Communauté | Structure collective identifiable, associations de membres et autorités, éventuellement source externe ou partielle | Ni ensemble exclusif de tous les acteurs ni Cohorte |
| Huit objets | Identités/références là où partage, attribution, évolution, transmission ou preuve l'exigent ; représentation de valeur locale lorsque suffisante | Les huit fonctions ; pas de classe universelle « contenu + sept métadonnées » |
| Relation TL | Instance canonique de rapport, type théorique, participants et rôles, propriétés et portée | Une association de données n'est pas une relation scientifique qualifiée |
| Cohorte | Structure identifiable de Disciples, appartenance et relations propres | Pas groupe de modèles, génération, batch, ni groupe automatique des Disciples d'un Maître |
| Génération / branche / école | Configurations contextualisées, filiations et preuves ; identité propre si suivi nécessaire | Pas partition chronologique ou exclusivité ; une vue de branche ne crée pas une rupture |
| Cascade | Organisation des transmissions ; vues de lignée et doctrine, références de régulation et préservation | Deux graphes différents même si backend partagé ; pas chaîne de checkpoints |
| Tradition | Héritage identifiable/référençable, associations et provenance des acquis et transmissions | Pas contenant propriétaire de tout, pas neuvième objet |
| Artefact / Livre sacré | Production et révision attribuées ; corpus reconnu, références et vues | Contenu, support et reconnaissance distincts ; corpus ≠ Tradition |
| Cadre pratique | Composition réutilisable de moyens, défis, conditions et activités | Pas Pratique, environnement ou partition physique |
| Pratique | Définition réutilisable, adaptation/configuration, activité effective, résultat | Un même moyen algorithmique ne confond pas les occurrences |
| Rite/rituel, maturation, phase | Composition d'activités et constats ; identité de forme ou occurrence si utile | Pas nouveau type d'acteur, ni une phase unique stockée pour toutes activités |
| Mission / Problème / travaux | Formulation et portée, associations et révisions ; représentation selon besoins | Population ≠ source de données, horizon ≠ loss, travail ≠ Mission |
| Noyau, générateur, supports | Références de propriétés et contenus, composition et accès aux supports | Pas nouveau catalogue propriétaire ni déclaration automatique de fidélité |

**Candidate AF11-03 :** privilégier composition et références plutôt qu'héritage profond ou copie de l'anatomie. Les huit objets demandent des comportements spécifiques, mais peuvent partager types de références, opérations de collections et propriétés lorsque justifié. La question de créer ou non une classe publique Maître, Disciple, Pratique ou d'autres façades reste à trancher selon les opérations et API. Un même ensemble de références peut représenter deux structures scientifiques différentes ; la présence des mêmes membres ne les rend pas égales.

## 4. Structures composites : ne pas répliquer les informations

Quatre usages à distinguer, non quatre classes obligatoires :

1. **Valeur composée** : tuple, intervalle, collection, représentation locale sans identité indépendante nécessaire. La somme directe ou le fibré mathématique est traité dans le lot 1.2 ; un tuple n'établit pas les propriétés mathématiques.
2. **Structure suivie** : Cohorte, Communauté, cadre, corpus ou autre composition dont l'histoire, les relations et conditions propres importent. Référencer les membres au lieu de copier leurs états.
3. **Vue dérivée** : filtrer, projeter, grouper ou parcourir des références (participants d'un cadre, graphe de transmission, liste de productions). Pas une nouvelle instance scientifique ni une nouvelle source de vérité par défaut.
4. **Composition d'opérations** : rite, pipeline, activité de maturation ou correction ; compose des moyens et effets sous conditions. Ne pas confondre l'assemblage des ressources avec l'exécution effective. Le lot 1.4 approfondira.

L'association a plusieurs sens : appartenance, participation, provenance, utilisation, filiation, dépendance technique, référence scientifique. **Candidate AF11-04 :** partager stockage/navigation seulement lorsque les garanties coïncident ; conserver le sens et les règles de cardinalité, orientation, rôle, contexte et qualification. Un couple (sujet, objet) seul n'est pas toujours une identité : plusieurs rapports avec contextes différents peuvent coexister. Les relations collectives peuvent nécessiter des participants multiples, non une explosion en arêtes binaires qui perd la composition. Pour R(M0,D0), remplacer D0 par D1 n'est pas une simple modification de la même relation ; R(M0, collectif) peut au contraire évoluer dans sa composition si les conditions le permettent. L'identité de la relation et les règles de continuité spécifiques priment sur une règle générique de clé. Les associations techniques n'ajoutent pas de 31e relation scientifique.

Exemple de représentation candidate **non schéma** : une source de référence pour les instances de D0,D1, une association d'appartenance D0→Cohorte1, D0→Cohorte2, D1→Cohorte1, une relation M0–D0 et une relation M0–plusieurs Disciples. Une vue Cohorte1 contient D0,D1 sans recopier leurs états. En retirant D0 de Cohorte1, l'instance D0 reste accessible, son lien à Cohorte2 reste, et les relations indépendantes ne disparaissent pas. Aucune cascade de suppression automatique en fonction des seules références. Les effets scientifiques d'un départ demandent leurs conditions. Un index par membre peut accélérer une requête mais n'est pas source de vérité concurrente.

Pour un collectif de n participants utilisant une ressource de taille B octets, une copie par membre coûterait nB hors métadonnées ; des références avec un seul stockage partagé coûtent B+n*r si r est la taille effective d'une référence. Ce gain comptable n'est valable que si le partage est compatible avec les effets, les durées de vie et l'isolation nécessaires. Des états de modèles distincts réellement nécessaires ne peuvent être effacés pour économiser B. Une représentation de vue ou index a aussi un coût d'entretien. Low Data et frugalité interviennent ici en orientant ces choix, sans nouveau module.

## 5. Constitution et évolution : mutualiser les responsabilités, pas fusionner leurs résultats

Les six responsabilités de constitution sont confirmées dans le design, avec choix généraux/cadrés et trois origines d'usage. La constitution crée/associe les éléments autorisés à partir d'informations disponibles, pas la science manquante. Ce n'est ni un appel de dispatch de 694 contrats, ni un parcours scientifique complet.

| Responsabilité | Ce qui peut être commun avec les usages ultérieurs | Frontière |
|---|---|---|
| Définir Mission/Problème | Représentation, référence et modification cohérente de formulation | Ne pas inventer la Mission ni résoudre le Problème |
| Inventorier ressources | Résolution de références et associations, capacités et disponibilité | Une ressource n'est pas un acquis ou une entité |
| Constituer rôles initiaux | Identifier participants et associations de rôle, appliquer conditions pertinentes | Candidature ≠ admission/qualification |
| Associer Capacités | Lien aux moyens, propriétés et conditions ; distinction capacité de ressource et Capacité scientifique | Un callable disponible ne prouve pas une Capacité du Disciple |
| Examiner conditions | Validation de structure, examen d'opérabilité et conditions scientifiques | Les validations sont de natures distinctes |
| Mise à disposition | Situation consultable et complétable, accès aux opérations autorisées | Aucun entraînement implicite ni Tradition déclarée |

**Candidate AF11-05 :** faire de la constitution une composition des mécanismes communs de création/référencement, association, examen et publication. Les mêmes opérations internes peuvent servir à compléter le système ensuite, sans rejouer la fondation. Le pipeline de transmission utilise ces instances pour les activités scientifiques (Initiation, etc.) ; il ne constitue pas un second constructeur du système. Consultation lit les vues, exécution mobilise les activités, continuité réutilise les identités/révisions. Pas d'ordre technique déduit de ces cinq façades.

Conserver les décisions fonctionnelles actuelles : M0/C0 de référence, au moins un candidat Apôtre pour le système destiné à fonctionner, deux par défaut sauf choix explicite. Ce nombre est une configuration produit, non un seuil TL. Distinguer préparation de références et admission ; ne pas attribuer maîtrise/légitimité. La règle « deux par défaut » mérite examen DX/configuration mais ne devient pas une dépendance fondamentale de la gestion d'identité. Le premier Maître peut ignorer la solution. Une Communauté préexistante peut être partiellement connue. Aucune obligation de constituer tous les objets, Cohortes, corpus, graphes ou noyaux avant de rendre une structure disponible. Si Mission/Problème indispensables manquent, signaler constitution à compléter. Distinction entre information indisponible, inconnue, absence établie et non-pertinence ; pas de statut scientifique inventé.

Les trois origines d'usage ne doivent pas déclencher le même effet : fondation d'un système nouveau, réutilisation d'un héritage dans une nouvelle situation, continuation du même système. La transmission interne est un quatrième phénomène scientifique distinct, pas une commande d'import. Les règles d'identité lors d'une duplication intentionnelle/continuation divergente et les collisions d'import restent à instruire en 1.6. Ne pas générer de nouveaux IDs pour tous les participants lors de la continuation.

## 6. Écart concret avec tllib : éviter de confondre les deux registres

Lecture directe des interfaces du produit épinglé :
- [core/identity.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/core/identity.hpp) : FeatureId parse les TLC-FC, DomainId vérifie les slugs ; Version parse une version à trois composantes ; Fingerprint accepte SHA-1/SHA-256 hex ; statuts de package/science/exécution. Les conventions de types, égalité, hash et Result sont réutilisables. Aucun de ces types ne fournit en soi une identité d'acteur ou une révision d'instance. Ne pas détourner Version comme compteur d'état obligatoire ni Fingerprint comme identité de participant.
- [shared/contracts.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/shared/contracts.hpp) : ScientificReference contient chemin de source, objet/section/lignes/commit facultatifs ; ReferenceCollection distingue scalar, optional, sequence, set, ordered_set, multiset, map, ordered_map et membres string/ScientificReference ; wire TLHC canonique. Utiles aux références documentaires. Une collection de membres string ne résout pas leurs identités vivantes, leurs types, disponibilités ou conditions d'appartenance. Réexaminer réemploi de validations génériques et sérialisation après inventaire, pas une conversion automatique de DescriptorEnvelope en entité.
- [runtime/registry.hpp](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/include/tllib/runtime/registry.hpp) : FeatureRegistry construit puis gelé, dispatch des FeatureId et contrôle des statuts ; STRUCTURAL_ONLY refuse une opération scientifique structurelle. Le registre est celui des implémentations/capacités, non celui des participants. Il ne doit pas être dégelé à chaque arrivée d'un Disciple.
- [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PRODUCT-CONTRACT.md) et [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARCHITECTURE.md) : core indépendant des domaines/Python, moteur unique, API C++ et Python, composition et ownership explicite. Ce cadre ne décide pas la place finale des instances vivantes. Le registre des features et les références de source peuvent rester utiles à la conformité. Leur maintien, simplification et coût seront examinés aux chantiers 3–4.

**Candidate AF11-06 :** distinguer catalogue des opérations disponibles (stable pour une configuration donnée) et situation vivante (évolutive). Ne pas créer pour autant un deuxième runtime. La gestion d'instances est une responsabilité commune utilisée par la constitution, les opérations et la consultation ; le dispatch peut rester une brique de l'exécution. Une extension du socle est à instruire, pas 36 registres d'instances de domaines. Un objet vivant peut être référencé vers une ressource externe non propriétaire. Les conditions de résolution/ownership seront détaillées en 1.3 ; les règles de publication cohérente et de réconciliation en 1.4/1.6. Aucune base, classe générique, format, stratégie de verrouillage ou politique de stockage arrêtée.

## 7. Redondances jugées et distinctions à maintenir

| Rapprochement | Jugement |
|---|---|
| Identifiants d'instances par domaine | Mutualiser mécanisme d'identification/résolution ; ne pas fusionner types et portée. |
| Descripteurs de source vs instances vivantes | Pas équivalents ; réemploi de validations seulement. Maintenir traçabilité, examiner déplacement de descripteurs hors API d'exécution. |
| Collections dans objets, collectivités, corpus, cadres | Mutualiser les opérations élémentaires ; ordre, doublons, cardinalité et qualifications propres. |
| Graphes relationnels, lignée, doctrine, centres | Réutiliser navigation/index et représentations selon propriétés ; sources et sens distincts, pas graphe universel. |
| Constitution, complément, admission, relais | Mêmes moyens d'identification, association, publication et conditions ; effets différents et pas de promotion automatique. |
| CP, Tradition, corpus, structures | Références et vues communes ; pas même contenu, appartenance ou autorité. |
| Mémoire/Identité/Temporalité | Influencent continuité, repérage et état ; ID logiciel, historique et qualification ne remplacent pas ces dimensions. |
| ER/Robustesse/Équité/Fidélité | Examens, autorité, conditions, preuves et modifications autorisées ; pas validation structurelle assimilée à validation scientifique. |
| Low Data | Influence partage, accès, réemploi et déduplication ; coût et fidélité à vérifier, pas moteur d'identité. |
| Théorèmes/Invariants/Dynamiques | Conditions, justification, évolution ; aucune classe par énoncé ou matérialisation totale imposée. |
| Rites/maturation/pipeline | Compositions scientifiques d'activités et effets sur instances ; pas gestionnaires autonomes de participants. |

## 8. Résultat transmis à la suite

Sept familles de besoins provisoires (pas sept primitives définitives) : identification/résolution ; portée/contextualisation des rôles ; références de représentations et révisions ; associations et appartenance ; structures composites et vues ; constitution/modification cohérente ; conditions et provenance des qualifications. Les six décisions candidates AF11-01–06 orientent les prochains lots. Le catalogue de primitives, choix des bibliothèques, interfaces exactes, répartition entre composants et révision du programme restent aux chantiers prévus. Aucun nombre de classes ou de contrats cible. La [matrice](01_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) conserve les sources, cas discriminants et propositions de révision. Prochain lot 1.2 : représentations mathématiques, expressions, fonctions et opérateurs, en utilisant les distinctions valeur/instance/vue/composition du présent lot.
