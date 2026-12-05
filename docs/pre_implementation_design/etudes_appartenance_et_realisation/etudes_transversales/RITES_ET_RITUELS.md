# Rites et rituels — appartenance et réalisation

**Groupe 12, première passe critique — 4 décembre 2026.** Sources de conception : [RR-01–40](../../conception/RITES_ET_RITUELS_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `e43142e64001e5700c446b736c947675cf59bdf6`. Contrats de référence : snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c` ; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Aucun nouveau domaine ou TLC-FC dénombré ; réemploi des études précédentes. Propositions non normatives, manuscrits non relus directement dans cette passe, aucun test exécuté.

## 1. Fonctionnement à réaliser

Le design distingue rite, forme réutilisable de rituel et ritualisation. Quatre responsabilités techniques : forme identifiable, occurrence située, contenus/preuves et conclusions/effets. Réutiliser définitions et réalisations de Pratique, activités, états/relations, ER, Mémoire, CP et corpus. Une forme disponible ne signifie ni réalisation ni effet scientifique. La demande d'un participant et l'occasion issue d'une activité doivent converger vers les mêmes mécanismes de contrôle et de mobilisation ; pas de deuxième RitualEngine, ni programmeur humain requis à chaque génération.

| Fonction | Composition candidate |
|---|---|
| Accueil/Initiation | Candidat, relations, conditions, présentation de contenus, décision et effet d'admission distincts. |
| Passage/Validation | Examen, décision, occurrence rituelle lorsqu'elle intervient, reconnaissance et légitimité. |
| Investiture/transmission | Conditions cumulatives, autorité et filiation ; préserver identité et histoire, nouvel exercice transmissif distinct. |
| Régularité/rappel | Pratique réutilisée, références de contenus, événements et mémoire ; ne pas inférer une ritualisation. |
| Correction | Diagnostic, intervention et effet, réutiliser ER et préservation. |
| Variantes de forme | Révision, contexte et conditions de fidélité, pas de fusion automatique. |

Le rite d'investiture est « souvent » associé au passage selon le design du §22.2.3, mais certaines opérations de 34 prévoient le rite. Ne pas ajouter universellement une cinquième condition à 35-017, ni le retirer des opérations qui l'exigent. La demande et la décision restent distinctes.

## 2. Composition et cohérence

Exemple de double initiative : une évaluation favorable et une demande de D1 suscitent le même examen de passage. Une référence d'activité ou tentative et un contrôle de la révision du rôle permettent de rapprocher les deux demandes ; cela ne doit pas dédupliquer deux occurrences réellement différentes. Préparer les changements internes liés (rôle, relation, décision, filiation) avant publication cohérente ; comparer versions au moment d'appliquer. Une ressource externe peut avoir été modifiée avant échec : conserver l'issue et réconcilier, pas de retry aveugle ni rollback fictif. L'hôte peut fournir événements/executor et bornes d'exécution ; une réaction issue du fonctionnement n'implique pas une boucle de surveillance globale. Une activité peut être proposée et traitée par les participants selon capacités sans autoriser l'enregistrement à chaud d'un algorithme scientifique arbitraire. La capacité de poursuivre sur 20 ou 100 générations est un objectif de test, pas une promesse actuelle.

## 3. Contrats et amélioration utile

34-034 signature T_init structurelle, 34-097 sauts de reconnaissance/légitimité structurels (objectifs/interdictions relus). 33-018 limite de ritualisation non garantie, 33-020 et 030 conditionnels pour efficacité mnésique/filtrage avec moyens externes ; les deux T_rit ne sont pas établis identiques. 32-017 métrique rejetée, à ne pas coder ; 25-007 quatre catégories de preuve de fidélité externe (relu), 35-017 conditions cumulatives du relais. Ces contrats ont déjà été comptés. Les calculs et signatures n'implémentent pas l'accueil, l'examen, la décision et la transmission. Le besoin d'activation et de composition commune doit être instruit pour devenir opérable ; ne pas laisser tout le comportement aux callbacks du développeur. Réexaminer les directives structurelles, étudier des actes concrets et leurs effets vérifiables plutôt que fabriquer des sauts de légitimité. Une forme répétée peut être utile avant toute qualification de ritualisation. Voir groupe 11 pour contre-exemple de série harmonique et conditions suffisantes de convergence d'un modèle fini.

Tests futurs RR-T01–50, notamment double sollicitation, absence d'autorité, reprise après effet externe, rite absent lorsque non requis, deux parcours concomitants, forme réutilisée sans nouveau code, transmission intergénérationnelle, distinction occurrence/effet. Aucun exécuté.
## Appartenance candidate

| Composant | Contribution |
|---|---|
| 01 Core/API C++ | Conditions et compositions scientifiques des actes et effets, réutiliser cycle, ER, relations. |
| 02 Runtime & Providers | Activités et sollicitations, résolution, invocation, cohérence, concurrence et réconciliation. |
| 03 Python API & Bindings | Façades de sollicitation et composition avec moyens existants, consultation. |
| 04 Data & Interoperability | Formes/révisions, occurrences, références, preuves, contexte et ressources. |
| 05 Scientific Conformance | Tests de reconnaissance, effets, refus, double initiative et continuité ; pas de faux succès. |
| 06 Performance & Optimization | Déduplication de demandes lorsque justifiée, accès ciblé, coût des occurrences et appels. |
| 07 Build, CI & Distribution | Chaîne commune, aucune infrastructure cérémonielle obligatoire. |
| 08 DX & Documentation | Exemples sans UI rituelle, parcours non synchronisés, relais et reprise. |

Aucune décision définitive de classe, langage, dépendance ou répartition. Réutiliser les fondations et mécanismes des groupes précédents ; revoir les directives si elles ne permettent pas le fonctionnement utile.
