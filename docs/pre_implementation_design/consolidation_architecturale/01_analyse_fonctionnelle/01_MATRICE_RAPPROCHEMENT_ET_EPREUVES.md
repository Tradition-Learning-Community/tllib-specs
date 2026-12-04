# Lot 1.1 — Matrice de rapprochement, arbitrages et épreuves

[Étude principale](01_CONSTITUTION_IDENTITES_INSTANCES_STRUCTURES.md). Les jugements sont des candidats de consolidation. Les cas sont des spécifications d'épreuves futures, non des tests exécutés.

## 1. Traçabilité des rapprochements

Les chemins ci-dessous désignent les sources effectivement rouvertes à `baf58ee7f614a6891c1f480e98639b2618efa8e1` ; lecture ciblée des passages concernant le lot, pas réexamen exhaustif de chaque domaine.

| Groupe | Fiches rouvertes (chemins relatifs à etudes_appartenance_et_realisation/) | Besoin et jugement |
|---|---|---|
| 01 Entités | entities/MAITRE.md, DISCIPLE.md, COMMUNAUTE.md | Acteur, rôle, représentation partielle, ressources partagées ; même mécanisme d'identification, qualifications distinctes. |
| 02 Objets | objects/README.md et huit fiches individuelles MESSAGE, PRINCIPE, VALEUR, VERTU, CAPACITE, COMPETENCE, PRATIQUE, EXPERIENCE_VECUE | Contenu, support, attribution, état, activité et résultat ; références/collections communes sans uniformiser les fonctions. |
| 03 Relations | relations/README.md, RELATIONS_30.md | Type ≠ instance ; participants multiples et portée ; représentation canonique et vues, R-01–06. |
| 04 Structures collectives | structures/README.md, COHORTE.md, GENERATION.md, CASCADE.md | Affiliations multiples, structures suivies, vues de lignée et doctrine ; partager associations sans confondre Cohorte/Génération/branche. |
| 05 ER | evaluation_regulation/README.md | Sources d'évaluation, rôles, observations et décisions ; qualification distincte de présence et disponibilité. |
| 06 Robustesse/Équité | robustesse_equite/README.md | Populations, contextes, perturbations et préservation ; une suppression simulée n'est pas un départ réel, pas de parité imposée par structure. |
| 07 Dimensions | dimensions_complementaires/IDENTITE.md | Identité scientifique et ID distincts ; autres dimensions raccordées aux besoins déjà recensés, à approfondir 1.2/1.6. |
| 08 Tradition | tradition/DEVELOPPEMENT_TRANSFORMATIONS.md, CONTINUITE.md | Révisions, associations, héritage et portabilité ; pas de super-objet ni propriété exclusive. |
| 09 Cycle | cycle_transmission/INITIATION.md, PIPELINE_ET_TRANSMISSION_SECONDAIRE.md | Candidat, admission, relais et filiation ; pipeline interne distinct de constitution et exécution utilisateur. |
| 10 Fondements | fondements_transversaux/README.md | Déclaration/structure vivante/propriété/calcul/simulation ; éviter une instance métier par déclaration. |
| 11 Low Data | low_data/README.md | Orientation de frugalité, partage, capitalisation et accès ; aucun moteur autonome imposé. |
| 12 Design | etudes_transversales/MISSION_ET_CONSTITUTION.md, PARCOURS_SYSTEME_TL.md, CADRE_PRATIQUE.md, ARTEFACTS_ET_LIVRE_SACRE.md | Structure initiale évolutive, corpus, cadre, sélections et résolution ; mutualiser sans identifier les concepts. |

[Racine des études](../../etudes_appartenance_et_realisation/README.md). Sources de conception contrôlées directement : [Constitution](../../conception/parcours_systeme_tl/01_CONSTITUTION.md), [Frontières](../../conception/CONSTITUTION_ET_FRONTIERES.md), [Relations](../../conception/relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md). R-01 et R-02 confirment la responsabilité par système et référence canonique ; R-03–06 fondent les raccords à activité, cohérence, concurrence et effets externes. Les lectures de fiches ne remplacent pas une relecture de toutes les acceptances ou du manuscrit.

## 2. Contrats relus et décisions de révision candidates

Snapshot verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`. Les huit contract.json ci-dessous ont été relus par objectifs, obligations et interdictions. Les limites sont réelles ; ne pas les transformer en obligations scientifiques nouvelles ni annoncer qu'elles sont déjà levées.

| TLC-FC | Obligation actuelle vérifiée | Jugement pour la consolidation |
|---|---|---|
| 00-MASTER-004 | Conserver exactement 8 références d'objets de source, 10 de relations, 15 non résolus ; résultat immuable, évaluation externe conditionnelle, aucune mutation | Les IDs de source ne sont pas les instances des huit objets/relations vivantes. Réutiliser provenance/validation structurelle ; construire distinctement les moyens de qualification et d'activité utiles. |
| 01-DISCIPLE-009 | Un parent composite, références exactes, 31 tokens ouverts, deux subsymboles opaques du Maître, neuf dépendances ; interdiction de scinder/supprimer le parent, aucun effet | Ne pas faire de cette enveloppe documentaire le layout du Disciple. Étudier une composition vivante minimale ; si le parent documentaire doit être déplacé/regroupé, réviser explicitement son contrat avant changement. |
| 02-COMMUNITY-006 | Source TLC-SO-COMMUNITY-036, 29 non résolus, blocker COMMUNITY-DECISION-001, erreur scientifique dédiée | Le blocage est local à cet invariant. Ne pas fabriquer sa résolution, ni bloquer toute représentation de Communauté. Examiner séparation de documentation et mécanismes de collectivité. |
| 15-RELATIONS-002 | Six identités de source ordonnées, cinq non résolus, aucune création/évaluation de relation, graphe ou appartenance | Ce bundle n'est pas une relation d'instance à six participants. Conserver sa trace ; prévoir des mécanismes réellement utiles de relation, avec contrats adaptés plutôt que détourner celui-ci. |
| 16-COHORT-001 | Douze coordonnées ordonnées et ambiguïtés de dimension, pas de correction silencieuse | Ce profil n'est pas le registre des membres. La gestion de Cohorte ne doit pas dépendre de ce calcul pour toute opération. La réalisation mathématique relève de 1.2. |
| 29-GENERATIONAL-PROPAGATION-020 | Densité exacte, au moins deux sommets, refus de zéro pour petit graphe | La mesure n'est pas une condition universelle de constitution/affiliation. Réutiliser calcul et garde au besoin, sans créer un graphe ou reconnaître un transmetteur. |
| 34-TRANSMISSION-LIFECYCLE-036 | Conserver contradiction cérémonie insère Disciple dans G_t vs sommets = transmetteurs reconnus ; ne pas inventer un graphe intermédiaire pour la résoudre | Étudier séparation registre de participation et vue de transmission dans le produit. Ne pas prétendre résoudre la contradiction normative par ce choix technique. Décision scientifique/directive nécessaire avant raccord automatique de l'admission au G_t. |
| 35-FIDELITY-TO-INVARIANT-CORE-017 | Quatre preuves cumulatives : capacité au-dessus du seuil, validation communautaire, aspirant, accord explicite du Maître d'origine | Réutiliser références, conditions et publication de rôle/filiation ; ne pas remplacer une preuve absente par une valeur par défaut. Ne pas inférer relais d'une simple admission ou autonomie. |

Liens exacts : préfixe [handoff/features](https://github.com/Tradition-Learning-Community/tllib-specs/tree/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/features), dossiers TLC-FC suivis des identifiants ci-dessus. Aucune suppression ni révision effectuée. Le catalogue des 694 packages ne suffit pas à spécifier une gestion vivante commune ; les futures directives doivent être évaluées sur utilité et conditions scientifiques, avec migration et tests.

## 3. Alternatives jugées

| Alternative | Verdict candidat et motif |
|---|---|
| Un ID par type théorique | Écarter comme identifiant d'instance : collisions entre occurrences. Conserver identifiant de définition. |
| Utiliser modèle/objet Python comme identité du participant | Écarter : partage, remplacement et continuation rendent cette équivalence fausse. |
| Une classe de base universelle dont héritent toutes les notions | Non justifiée : identité et résolution n'exigent pas une substitution comportementale universelle ; composition d'abord. |
| Un modèle de données par domaine/phase | Écarter comme principe de découpage : mêmes références et associations dupliquées ; conserver spécialisations utiles. |
| Un unique sac de champs opaques pour tout le système | Écarter : ne suffit pas aux conditions de composition, résolution et opérations scientifiques. L'opacité peut être légitime sur un contenu externe particulier. |
| Graphe universel comme source de vérité | Non justifié : les types de relations, multiplicités, valeurs et effets ne sont pas tous des arêtes binaires ; une vue graphe peut suffire. |
| Collections locales avec références typées et index au besoin | Candidate de départ à qualifier : simple, coût transparent ; doit satisfaire résolution, durée de vie, conditions et cohérence sans multiplication de sources de vérité. |
| Stocker une collection dérivée et l'originale comme deux autorités | Écarter : contradictions possibles. Une projection/cache/index dérivé peut être conservé avec invalidation/garanties définies. |
| Supprimer en cascade tous les objets liés à un acteur qui quitte un système | Écarter comme défaut : références partagées, histoire, effets scientifiques distincts. Examiner les opérations explicitement demandées. |
| Registre unique de features et participants | Écarter la confusion : le registre actuel est gelé et dispatch des features ; la situation des participants est évolutive. Aucun second runtime exigé. |
| ID global généré, ID hôte ou clé locale contextualisée | Alternatives ouvertes ; évaluer collisions, interopérabilité, persistance et coûts au chantier 2/3, pas de dépendance UUID imposée. |

## 4. Épreuves discriminantes à préparer

Les labels suivants identifient des cas d'étude, pas de nouveaux TLC-FC. Aucun test n'a été exécuté.

| Cas | Situation | Résultat attendu |
|---|---|---|
| AF11-T01 | Deux systèmes S0 et S1 avec chacun un ID local D0 | Résolution dans le bon espace, pas de confusion ; forme exacte des clés à décider. |
| AF11-T02 | Même acteur identifié dans S0 et S1, rôles/qualifications différents | Identité partagée si établie, portées et preuves distinctes. |
| AF11-T03 | Deux Disciples utilisent une ressource B | Deux identités et attributions ; aucune copie obligatoire ni assimilation des acquis. |
| AF11-T04 | Remplacement d'une ressource B→B2 | Association modifiée ; ni nouveau Disciple ni transfert de maîtrise automatique. |
| AF11-T05 | Deux objets portent mêmes bytes/expression | Pas de fusion automatique ; partage de support possible. |
| AF11-T06 | Même contenu, plusieurs Discours | Références et contextes distincts, pas de duplication nécessaire du Message. |
| AF11-T07 | Un acteur candidat est refusé en Initiation puis revient | Identité et histoire pertinentes conservées, pas d'admission fictive. |
| AF11-T08 | D0 appartient à deux Cohortes, quitte l'une | Autre appartenance et identité préservées ; effets locaux sous conditions. |
| AF11-T09 | Relation M0–D0 vs M0–D1 ; relation collective évolutive | Nouvelle dyade distincte ; continuité de la collective selon ses conditions ; pas règle universelle de substitution. |
| AF11-T10 | Deux structures ayant exactement les mêmes membres | Identités/fonctions/conditions non assimilées. |
| AF11-T11 | Communauté partiellement connue et liste sans membres observés | Inconnu ≠ vide établi ; pas d'agrégat global non justifié. |
| AF11-T12 | Vue de membres puis modification de l'association | Vue reflète révision pertinente ou signale portée antérieure ; pas deuxième autorité. |
| AF11-T13 | Artefact reconnu dans corpus C1, référencé dans C2 | Contenu partageable, reconnaissance contextualisée et révision respectées. |
| AF11-T14 | Fondation générale M0/C0 et candidats sans données ni acquis complets, formulation fournie | Structure disponible si conditions de constitution réunies ; opérations manquantes explicitement distinguées. |
| AF11-T15 | Mission/Problème indispensables non fournis | Constitution à compléter, pas invention de formulation. |
| AF11-T16 | Ajout W2 et d'une ressource à S0 | Complément sans réinitialiser M0, D0 ou acquis existants. |
| AF11-T17 | Admission réussie, quatre conditions de relais non réunies | Pas d'attribution de Maître-relais ou de sommet reconnu de transmission par défaut. |
| AF11-T18 | 3 des 4 preuves 35-017 satisfaites | Pas de succès des conditions cumulatives, aucune preuve fabriquée. |
| AF11-T19 | Rupture d'une référence externe partagée | Indisponibilité explicite ; pas effacement du porteur ni résultat scientifique fictif. |
| AF11-T20 | Réutiliser une Tradition dans S1 puis continuer S0 | Distinguer réutilisation et continuation, préserver références et provenance pertinentes. |
| AF11-T21 | Simulation de perte d'un support ou acteur | Aucune suppression effective des instances vivantes ; résultats distincts. |
| AF11-T22 | Enregistrer deux relations du même type dans S0 | Identités distinctes même FeatureId, consultation sans écrasement. |
| AF11-T23 | Exécution d'une feature structural_only | Refus selon contrat actuel ; aucun succès de mutation scientifique. |
| AF11-T24 | Ajout d'un participant après gel du FeatureRegistry | Situation évolutive sans modifier arbitrairement catalogue d'implémentations. |
| AF11-T25 | Deux modifications indépendantes puis conflit sur une référence | Pas d'arrêt global imposé ; résultat indivisible publié de façon cohérente ou refus/réexamen. Étude 1.4/1.6. |
| AF11-T26 | Dédupliquer deux supports identiques sans fusionner leurs productions | Gain de stockage éventuel, provenance et effets distincts ; mesurer coût. |

## 5. Passage aux lots suivants

1.2 : distinguer valeurs, espaces, expressions, fonctions, compositions, représentations référencées et objets scientifiques ; démontrer quand un modèle fini conserve les propriétés utiles. 1.3 : résoudre ressources/ownership/version/interop, partage et isolation. 1.4 : associer activités aux instances et relations, qualification, effets, coordination. 1.5 : propriétés, conditions et résultats d'examens, rôle régulateur/optimisateur. 1.6 : histoire, révisions, temporalité et continuation/import.

Le chantier 01 doit conserver ces cas et décisions candidates comme matériau de consolidation. Ne pas transformer les labels AF11 ni la table des besoins en backlog d'implémentation avant qualification des primitives, des réutilisations et des dépendances. Aucun choix définitif de stockage ou architecture, aucun test ou modification normative.
