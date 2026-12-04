# Chantier 6 — Architecture intégrée

4 décembre 2026. [Consolidation](../README.md) · [Chantier 5](../05_repartition_technique/README.md). Entrées cumulatives au commit `d608102b723b829704a1b5b4af0ec1e2a68b2349`, tllib main `ee41bfcb73621f297c805ae0249d5fd5dc535204` vérifié ; snapshot 07439babd59c657354e3200ed24c55e2e3eeb72c.

| Lot | Livrable | Etat |
|---|---|---|
| 6.1 | [Dépendances techniques](DEPENDANCES_TECHNIQUES.md), [JSON du graphe](DEPENDANCES.json) | Réalisé ; includes réels et graphe cible acyclique |
| 6.2 | [Architecture cible](ARCHITECTURE_CIBLE.md) | Réalisé ; AI01–09, zones, cibles et interfaces proposées |
| 6.3 | [Parcours et validation](PARCOURS_ET_VALIDATION.md), [P09](spikes/) | Réalisé au niveau conception ; 7 parcours, 13 vérifications techniques exécutées |

Conserver tllib::core INTERFACE, ajouter une cible native compilée principale (tllib::tllib proposé), C++20 unique, API Python du même moteur. Zones privées state/numeric/resources/domains/codec/system selon dépendances ; 13 nœuds du graphe, **pas 13 bibliothèques**. La façade compose ; le runtime existant mobilise les capacités ; la science définit les effets. Distinguer catalogue fixe/instances vivantes, liaison explicite ressource/capacité, bytes actuels/variante typée à revoir ; pas de second registre de fonctionnalités ni pipeline. Continuité selon usage ; aucun nouveau backend obligatoire.

Les 41 PC sont placées ; 22 RT, 13 F, 7 MR, 15 RV et 35 E/236 cas conservés. Le graphe de 31 arcs cible est acyclique ; extraction et 101 arcs logiques vérifiés. P09 indépendant éprouve installation native et sélection de ressources ; clone produit bloqué DNS, aucun test tllib, parité Python ou conformité revendiquée. Les noms de cible/API/dossiers et les choix AI sont des décisions de conception à adopter/revoir, non des fonctions déjà livrées. Aucun changement de code tllib, maths, registry, contrats, snapshot, issue ou dépendance. V1 complète selon snapshot adopté.

**Prochain chantier : 07 — réconciliation du programme de développement et du backlog**, sans duplication ni nouveaux gates administratifs.
