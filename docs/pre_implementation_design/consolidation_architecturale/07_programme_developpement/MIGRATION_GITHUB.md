# 7.3 — Réconciliation du backlog GitHub et des jalons

[Chantier 7](README.md) · [Matrice des lots](MIGRATION_LOTS.tsv) · [Inventaire observé](INVENTAIRE_GITHUB.json).

## 1. Inventaire réel au 4 décembre 2026

Produit main `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Pages API issues state=all : 100 + 100 + 86 entrées, dont 27 PR et 259 issues distinctes ; 219 ouvertes, 40 fermées. Les 36 epics #15–50 sont ouverts, les 178 lots #53–230 sont ouverts, et les listes exactes de TLC-FC dans les corps des 178 lots couvrent les 694 ID du snapshot sans omission ni double attribution. #52 epic V1 autoritaire reste ouvert. Le JSON conserve titres, états, labels et jalons observés (pas d'assignations personnelles). L'API de liste des milestones n'a pas été utilisée avec succès lors du chantier précédent ; huit jalons ont été vérifiés par les métadonnées d'issues. Il ne s'agit pas d'une certification d'absence d'autres jalons sans issue associée.

| Jalon existant | Issues ouvertes | Lots inclus |
|---|---:|---:|
| M01 — Lot pilote | 1 | 1 |
| M02 — Objets fondamentaux | 34 | 27 |
| M03 — Transmission et apprentissage individuel | 52 | 42 |
| M04 — État, mémoire et contexte | 20 | 14 |
| M05 — Évaluation, régulation et robustesse | 33 | 27 |
| M06 — Propagation et expansion | 30 | 25 |
| M07 — Intégration scientifique | 45 | 42 |
| M08 — Qualification et Release V1 | 4 | 0 |
| Total | 219 | 178 |

Le découpage antérieur et l'ordre des jalons ne sont pas des dépendances techniques. READINESS-AND-GOVERNANCE et #261 indiquent que les milestones GitHub ne sont pas obligatoires. Conserver les jalons pour historique/visibilité si utile ; ne pas retarder PD06 parce que M01/M02 n'est pas terminé, ne pas introduire un nouveau calendrier de phases TL. La tranche de livraison et les interfaces réelles gouvernent les travaux ; M08 peut continuer à représenter la qualification complète de V1, non un report de tous les tests à la fin.

## 2. Décisions de rattachement, non mutations administratives

Le fichier MIGRATION_LOTS.tsv contient exactement 178 lignes, avec issue, titre, état/jalon, liste complète des IDs, décompte S/E/C, PD cibles, sous-familles structurelles, contexte, RV, gardes, blocage et proposition d'action.

| Action candidate | Lots |
|---|---:|
| Ventiler les obligations vers plusieurs PD sans perdre acceptances | 96 |
| Mutualiser support de représentation dans PD05, conserver checklist | 79 |
| Rattacher un lot mono-PD à une livraison cohérente après qualification | 3 |
| Total | 178 |

Ces nombres résultent du rapprochement mécanique de la matrice candidate et des vrais corps d'issues. Un lot mono-PD n'est pas automatiquement cohérent ni prêt ; un lot multi-PD ne doit pas automatiquement être remplacé par plusieurs tickets. Les 79 lots de PD05 comprennent aussi les constructions conditionnelles de Valeurs ; ne pas les déclarer structural_only. La migration est **proposée, non effectuée**. Ne pas clore/renommer/fragmenter massivement. Le registre autoritaire des obligations et la checklist actuelle restent intacts jusqu'à réception des successeurs.

Exemples : #53 et #54 mélangent représentations de Maître (PD05) et évaluation opaque (PD07) : mutualiser validations/références et adapters avec #239 existant, puis rattacher obligations précises ; #81 (MESSAGE-001/002/003) PD05, préserver PR #286 sur 002 et ses huit acceptances ; #119 (Cohorte, notamment 002) séparer noyau de métrique indépendant et autres besoins ; #157 (FIDELITY) garde de 007/009 à relier aux opérations parentes ; #177 contient EXPANSION-014 bloqué, lier tllib-specs#231 et maintenir possibilité d'avancer sur IDs indépendants. Les autres cas sont dans le TSV. Aucun lot ne perd ses tests ou son auteur de contribution.

## 3. Organisation cible à adopter

| Niveau | Traitement |
|---|---|
| #52 | Conserver epic V1 intégrale et critère de fin au snapshot adopté ; raccorder le programme PD |
| #15–50 (36 epics) | Conserver vues de couverture scientifique et sources ; pas 36 packages ou propriétaires de moteur |
| #53–230 | Rattacher chaque ID à une livraison utile, garder lien bidirectionnel avec issue d'origine. Conserver une issue si périmètre cohérent ; fusion/ventilation seulement avec successeur et transfert vérifié. |
| #234–244 et #246–261 clôturées | Réutiliser le socle et la gouvernance ; ne pas réouvrir globalement. Créer/adopter une tâche d'extension précise si comportement nouveau (cible native, état, ressources, effets). |
| #10/#11/#12 | Conserver issues transversales ouvertes pour PD18/PD17/PD16 et rattacher résultats au fil des tranches |
| #13/#14/#51/#253/#260/#261 clôturées | Appliquer politiques actuelles et revoir uniquement un changement réel ; pas de duplication de leur objet |
| #231 (tllib) et #231 (specs) | Conserver un blocker technique et une question normative autoritaire ; cibler EXPANSION-014, priorité PD13. |
| PR #286 | Préserver travail en cours : open, non merged, head 7253a8f97db4011111eee4b9019d36026194e7e8, base main ; review des preuves, pas remplacer ni compter comme couvert. |

Les huit composants et labels existants restent autoritaires ; un responsable principal par tâche, contributions et relecture de surfaces. Aucun nouveau label, assignation, permission, milestone ou quorum de revue. Les issues ouvertes ne deviennent pas status:ready parce que le tableau est complet. Les questions scientifiques restent dans tllib-specs et les tâches produit dans tllib, conformément BACKLOG-MIGRATION/READINESS-AND-GOVERNANCE.

## 4. Procédure de migration à exécuter après adoption

1. Revue du programme et des choix AI par mainteneurs, établir les changements nécessaires dans docs/v1/ADR de tllib. Réexaminer HEAD, état des PR et issues avant écriture. Ne pas fusionner la branche de design par hypothèse.
2. Prioriser les premières cartes de PLAN_LIVRAISONS. Chercher issue/PR existante et réutiliser si périmètre exact. Si aucun successeur n'existe, créer une tâche d'extension autonome avec références PC/RT/AI et contrats/acceptances si applicables, dépendances réellement prouvées, propriétaire et preuves. Pas 18 epics nouveaux.
3. Transférer chaque obligation concernée dans une checklist autoritaire, lien source→successeur→preuve, mise à jour de la matrice. Si une ancienne issue couvre plusieurs obligations, conserver ouverte tant que transfert et acceptation ne sont pas vérifiés ; ne pas confondre superseded avec implémenté.
4. Instruire RV en amont, issue scientifique précise et blocker ciblé seulement si nécessaire ; conserver conditions actuelles pour travaux indépendants. Nouveau snapshot : diff, migration #244/#240, mise à jour générée et décision de conformité ; pas de lock changé manuellement sans preuve.
5. Qualifier chaque tâche avec mini-matrice contract/operation/input/output/errors/providers/acceptance, interfaces et ports communs testés, puis label ready selon politique. En cours, retirer ready/blocked selon gouvernance. Fermer seulement sur preuves/revue et transfert exact. Aucune liste de 178 issues à recréer.
6. Vérifier la couverture après chaque migration : tous les IDs du snapshot (nouveaux/supprimés explicitement), aucune obligation orpheline ni double checklist autoritaire, preuve reliée à source. Réviser les PD et les tailles de lot si les interfaces réelles l'exigent.

Aucune écriture d'issue, PR, label, jalon ou dépôt produit n'a été effectuée par ce chantier. Les instantanés n'anticipent pas les futures évolutions.
