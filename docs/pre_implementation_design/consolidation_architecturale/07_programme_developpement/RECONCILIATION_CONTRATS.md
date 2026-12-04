# 7.1 — Réconciliation des obligations scientifiques et des réalisations

[Chantier 7](README.md) · [Programme](PROGRAMME_DEVELOPPEMENT.md) · [Migration](MIGRATION_GITHUB.md) · [Livraisons](PLAN_LIVRAISONS.md).

Sources : [handoff/catalog.json au snapshot 07439bab](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/catalog.json), generated/specs/feature_index.json, conformance/decisions.json, specs.lock.json du produit [ee41bfcb](https://github.com/Tradition-Learning-Community/tllib/tree/ee41bfcb73621f297c805ae0249d5fd5dc535204), les 36 fichiers registry/domain-finalization/<domain>/feature-status.yaml, compléments implementation-tasks pour huit dimensions, Message et Principe ; les six chantiers précédents au commit `b57b81fb1987449d534fe67291eb122df3ef3810`. 48 contract.json directement relus pour la matrice (25 executable, 14 Values, 9 Master conditionnels), puis cinq autres contrats distincts pour garde/pilote et sept acceptance.json ciblés ; les 32 contrats examinés au chantier 4 sont réutilisés via RV. Le reste est un **rapprochement de population et une orientation de réalisation issue des registres et des études**, pas une requalification intégrale de chaque opération/acceptance.

## 1. Existant et population

| Catégorie | Nombre |
|---|---:|
| Domaines | 36 |
| TLC-FC | 694 |
| TLC-HC partagés | 8 |
| structural_only | 432 |
| conditionally_executable | 237 |
| executable | 25 |
| Décisions main unimplemented | 693 |
| Décisions main blocked-by-spec | 1 |
| Décisions main avec preuve d'acceptance | 0 |

693 packages finalized, un pilot ; le statut scientifique est indépendant du statut d'exécution (60 defined, 222 external_provider_required, 137 partially_defined, 275 preserved_unresolved). Les métadonnées générées et décisions du produit correspondent aux 694 IDs du catalogue, statuts comparés sans divergence. Les champs package/execution/scientific et disposition demeurent inchangés. Le mot finalized ne garantit pas l'exécution ni la livraison. PR produit #286 ouverte, non fusionnée, sur MESSAGE-002 : ne pas compter son claim comme couvert sur main. Le socle #234–244 est déjà clôturé dans le backlog, pas de nouveau travail général de préparation.

## 2. Matrice unique de rapprochement

[Fichier TSV des 694 lignes](RAPPROCHEMENT_CONTRATS.tsv) : une ligne par ID exact, avec domaine, trois statuts, décision/evidence main, issue et milestone réels, libellé et nature du registry, famille PD principale et contexte scientifique, candidats PC, RV ciblé, garde parente candidate, purpose/operation pour les contrats directement relus dans la matrice, références et empreintes de source. Les 694 lignes sont uniques et jointes exactement aux 178 lots, sans doublon ni omission. Le TSV est une donnée de travail versionnée, UTF-8, triée par ID ; pas un nouveau catalogue normatif. Les champs purpose/operation/contract_blob vides signifient « non rouvert directement pour cette matrice », non absence de contrat.

- primary : rattachement principal de développement pour la version actuelle, **candidat**, pas statut ready ni module. context : composition scientifique de destination, y compris pour obligations structurelles. pc_candidates : repères de moyens à qualifier, pas dépendances de compilation ni liste exhaustive de PC exigées.
- registry_nature et label viennent des registres ; lorsque le titre est absent, opération/aptitude/scope de la source, ou purpose du handoff pour les 14 Values. Les classifications PD/S sont une orientation de regroupement par nature et sens, obtenue par règles explicites sur les libellés/types et arbitrages ciblés. Elles ne remplacent pas l'étude de contract/acceptance individuelle. Des noms génériques ou ambiguïtés peuvent demander correction lors de préparation d'une livraison.
- route : représentation fidèle et garde ; conditionnel de construction/validation structurelle ; contrat conditionnel à respecter ; calcul/examen local source ; garde intégrable candidate ; blocage actuel. Un conditionnel qui construit une AST n'est pas reclassé structural_only. Ne pas déduire d'une catégorie registry une autorisation d'exécuter.
- rv : 32 IDs directement raccordés aux 14 dossiers ciblés RV01 et RV03–15 ; RV02 est transversal (expressions/relations et propriétés) sans inventaire d'IDs définitif. La présence d'un RV ne signifie pas blocker global ; préserver variante actuelle et instruire nouvelle variante. guard_target : seulement cinq cas examinés et explicités ci-dessous. readiness : qualification contract/acceptance, dépendances et tests avant ready. Les dossiers scientifiques restants sont à traiter au besoin de livraison, pas à redémontrer.

## 3. Affectation principale proposée

| Livraison de travail | Structurel | Conditionnel | Exécutable | Total |
|---|---:|---:|---:|---:|
| PD05 Représentations, contraintes et preuves structurelles | 432 | 14 | 0 | 446 |
| PD06 Calculs, métriques et transformations définies | 0 | 26 | 7 | 33 |
| PD07 Examens et qualifications | 0 | 61 | 9 | 70 |
| PD08 Transmission et maturation | 0 | 20 | 0 | 20 |
| PD09 Collectifs et propagation | 0 | 42 | 2 | 44 |
| PD10 Dynamiques, mémoire et régulation | 0 | 41 | 7 | 48 |
| PD11 Tradition et continuité | 0 | 12 | 0 | 12 |
| PD12 Low Data et expérimentation | 0 | 21 | 0 | 21 |
| Total | 432 | 237 | 25 | 694 |

PD01–04 et PD13–18 construisent les moyens nécessaires et livrables transversaux ; leurs obligations sont reliées aux PC/RT et aux acceptances consommées, sans duplication de population. Les 446 lignes de PD05 ne forment pas une seule tâche ; leur regroupement concerne le support commun, pas la science spécifique. Les domaines de source restent visibles dans context, le programme les compose au lieu de construire 36 runtimes. La ventilation doit être corrigée si un contrat détaillé révèle un besoin différent. Les parts ci-dessus ne représentent ni nombre de classes, ni quantité de code, ni difficulté.

### Mutualisations concrètes à effectuer

Les patterns confirmés dans registry/global-finalization/shared-patterns.yaml incluent enveloppes traçables, charges opaques, unresolved lossless, validation déterministe, non-execution guard, erreurs structurées et round-trip. Ils sont déjà supportés en partie par les huit contrats partagés implémentés. Les tâches domain-finalization de duplication (p.ex. common Cohort, common Master, Values envelopes) doivent réutiliser le socle et les mêmes validateurs, pas les recréer par domaine.

| Sous-famille PD05 | Nombre de lignes candidates | Réalisation commune |
|---|---:|---|
| S1 — références, déclarations et catalogues | 99 | Carriers communs, collections ordonnées/ensemble selon contrat, index et provenance ; règles exactes spécifiques |
| S2 — expressions, équations, opérateurs et AST | 72 | Représentation de syntaxe/domaines et composition quand requise ; opaque si suffit ; aucune évaluation implicite |
| S3 — validations, limites, collisions et réservations | 216 | Garde ou conservation d'une frontière source ; erreur spécifique, pas un booléen générique ni équivalence de toutes les gardes |
| S4 — claims, théorèmes, hypothèses et obligations | 30 | Claim/proof carrier, absence explicite d'oracle, références ; jamais moteur de démonstration par défaut |
| S5 — structures composites, états et rôles | 29 | Value objects et références/contextes, composites minimaux, pas de copie d'anatomie ou classe par tuple |
| Total | 446 | Les sous-familles sont candidates, non preuve de 446 validations identiques |

Exemples vérifiés :
* Values 001,003–014,018 (14) sont conditionnels dans le handoff mais le purpose construit des AST/contraintes/opérateurs opaques ou valide une matrice, sans science évaluée. Réutiliser représentations, références, validation de shape/order et bornes. VALUES-018 garde intervalle fermé [-1,1], ordre positif, erreurs VALUES_DECLARED_ORDER_MISMATCH, VALUES_NON_SQUARE_MATRIX, VALUES_ENTRY_OUTSIDE_CLOSED_INTERVAL, unresolved et provenance. Les dix acceptances ont été relues, pas exécutées. Ne pas supposer que la présence d'un objet Value est une évaluation scientifique ; déterminer exigences provider/mode depuis chaque contrat.
* Master 003/004/007–012/014 utilisent une famille d'adaptateurs opaques de référence exacte, dépendance et provider. Mutualiser la construction et validation des carriers/ports ; garder ordres, références et erreurs par ID. MASTER-003 : trois refs d'objets, deux de relations et unresolved vide dans l'ordre exact ; provenance, réponse opaque immuable et aucune mutation. L'acceptance comporte neuf cas. Distinguer demande d'inspection et évaluation conditionnelle ; pas de changement de statut, ni fallback.
* Cohorte 002, EVALUATION-016 et autres calculs locaux utilisent réduction/dot/norme avec domaines et conventions propres. Pas de backend obligatoire. TEMPORALITY-002 ne certifie pas une métrique et TEMPORALITY-008 ne normalise pas une probabilité ; CONTEXT-002/009 conservent raw expression/range ; COHORT-011 donne RHS, pas trajectoire intégrée. MEMORY-004 conserve noyau adaptatif source. Les 25 purposes/opération exactes sont dans la matrice.
* Les 25 executable comprennent neuf validations/guards et ne correspondent pas à 25 moteurs ; 24 non bloquées dans les décisions actuelles, une #231. Le fait de ne pas être étiqueté blocked ne vaut pas ready. Les conditionnels peuvent combiner calcul interne déjà autorisé et provider ; les sorties scientifiques finales ne sont pas toutes déléguées automatiquement. RV04/08/10 etc. traitent les variantes plus opérationnelles.

### Cinq gardes candidates à intégrer

Les contrats parents et gardes ont été rouverts directement. Les parents imposent déjà la condition correspondante.

| Garde autonome | Opération parente | Condition commune | Orientation |
|---|---|---|---|
| FIDELITY-007 | FIDELITY-006 | collection d'Artefacts validés non vide | même garde, erreur d'ensemble vide préservée |
| FIDELITY-009 | FIDELITY-008 | nombre d'anciens/distances non nul | même garde, EmptyElderCouncil |
| GENERATIONAL-PROPAGATION-010 | GENERATIONAL-PROPAGATION-009 | cardinalité finie non nulle du noyau | même garde, erreur exacte |
| GENERATIONAL-PROPAGATION-011 | GENERATIONAL-PROPAGATION-009 | tous delta_x_max non nuls | même garde, aucune régularisation |
| DRIFT-016 | DRIFT-015 | projection_X_norm non nulle | garde du reset, ResetContinuityDenominatorZero |

Une implémentation technique commune et des adaptateurs compatibles avec les obligations actuelles sont possibles avant révision. **Retrait de façade autonome seulement après révision/compatibilité explicite** ; chaque ID et acceptance reste contrôlé. Les 5 gardes ne sont pas 5 suppressions de science. Une preuve de garde spécifique ne prouve pas l'opération parente. Les descripteurs purement justificatifs et liens d'ownership peuvent devenir obligations de conformité/documentation après examen individuel et revue normative ; aucun retrait automatique des 432 structural_only, aucun ID supprimé ici.

## 4. Révisions et blocage actuel

RV01–15 restent les dossiers précis du chantier 4, avec correction candidate, limites et contre-épreuves. Conserver la norme actuelle tant qu'aucune décision adoptée ; ne pas confondre descripteur exact, exécution autorisée et résultat scientifique. Le cas #231 a été revérifié dans les deux dépôts : le handoff EXPANSION-014 indique la somme de quatre résistances mais l'issue normative ouverte demande **une signature d'entrées exploitable** (quatre opérandes, types/structures, présence, contraintes/opacité/unités, erreurs, tests nominal/négatif). Le calcul arithmétique ne résout pas ce blocker. Réutiliser la décision RV15 sur le sens de R, préciser l'interface en amont, régénérer et valider handoff/catalogue, migrer ensuite le lock ; tllib#231 et lot #177 restent bloqués pour cet ID seulement. Ne pas normaliser ni pondérer ou confondre avec le taux de reproduction. Aucune modification normative.

La révision d'un contrat peut réduire, fusionner ou déplacer les surfaces publiques ; la population de conformité ne change qu'avec snapshot et migration explicites. Les 36 domaines et 694 ID sont conservés ici comme traçabilité, pas objectifs de granularité du produit.
