# Collectifs, filiation, relais et cascades

**Statut : spécification de réalisation, lot 3 — consolidation de réalisation ; orientations adoptées pour la conception.** Snapshot scientifique de référence : `07439babd59c657354e3200ed24c55e2e3eeb72c`. Les règles du contrat applicable, ses entrées/sorties, erreurs et acceptances exactes, préparées par le mainteneur/C05 dans la carte de réalisation, priment sur les exemples et pistes de réalisation. Les formulations de conception ne deviennent pas des normes scientifiques par leur présence ici. Les noms d'opérations sont fonctionnels, non des signatures publiques adoptées ; interfaces et choix d'ABI au lot 4. Aucun test logiciel ou effet scientifique constaté par cette rédaction.

MR02/04 ; PD09/10/11 ; V04/06 ; RT01/03/04/06/07/08/11. Réutiliser [MODEL](../foundations/MODEL.md), [NUMERICS](../foundations/NUMERICS.md), [ACTIVITIES](../mechanisms/ACTIVITIES.md), [EXAMINATION](../mechanisms/EXAMINATION.md), [HISTORY](../mechanisms/HISTORY.md), [TRANSMISSION](TRANSMISSION.md). Ne pas créer de moteur collectif par forme de regroupement.

## 1. Communauté et participations collectives

La Communauté est une entité scientifique collective, non collection de modèles, population de Mission, batch, réseau seul ou ensemble de Cohortes. Elle peut préexister à la Mission, être connue partiellement et évoluer. L'acteur existe indépendamment de son rôle ; matérialiser les participants quand nécessaire, garder leurs identités et associations. Rôle d'un jury ou conseil et habilitation de décision ne sont pas automatiquement équivalents à un droit technique.

| Composante étudiée | Forme opérationnelle selon disponibilité | Limite |
|---|---|---|
| A : acteurs et affinités | Index/ensembles d'acteurs, affiliations, vues et espace d'affinité défini | Population inconnue ≠ vide ; produit scalaire et seuil d'admission non inventés. |
| R : réseau | Vue de graphe des relations, poids et provenance | Cohésion calculable uniquement dans convention et population compatibles ; réseau partiel ≠ totalité. |
| Vc : Valeurs collectives | Références, ordre, propriétés et conditions de consensus | Pas de moyenne obligatoire de Valeurs individuelles. |
| N : narratif | Corpus, expressions, ressources, versions | Embedding ou fichier ≠ continuité symbolique établie. |
| T : transmission | Pratiques, activités, contenus et opérateurs définis | Copie de poids ≠ transmission. |
| M : mémoire collective | Associations, histoires et opérateurs de reconstruction/influence définis | Stockage seul ne garantit aucun invariant. |
| E : composante conservée | Référence et résolution selon source | Ne pas assimiler E/E_exp arbitrairement à expérience, score ou légitimité. |
| G : identité collective | Opérateur fourni sur acteurs, Valeurs et narratif, état/temps si définis | Même ID informatique ≠ identité collective préservée. |

Légitimité distincte du huit-uplet. La décision communautaire utilise population, conditions, appréciations, preuves et règle d'autorité établies. Une agrégation n'est possible que sur données/poids compatibles et autorisés. Une contribution, un avis et une reconnaissance ne se substituent pas. RV05 distingue agrégats, validation et légitimité ; aucun vote/quorum universel. Dans un graphe fini complet au sens des données disponibles, non orienté, à poids non négatifs et convention établie, réutiliser Laplacien et lambda2 ; une connectivité ne prouve pas toutes conditions de cohésion ou chemins (C2). Distinguer CC1–CC4 du design et C1–C4 source.

## 2. Cohorte : regroupement de Disciples

Distinguer membres référencés D, relations d'apprentissage R, collaboration, équivalence et graphe G ; ces composantes du quintuplet n'imposent ni cinq classes ni une partition exclusive. Une Cohorte candidate peut exister avant qualification complète. Les arrivées, départs, chevauchements, liens à plusieurs Maîtres et travaux communs sont représentés par les mêmes associations. Ne pas dupliquer l'état du Disciple. Un groupe statistique, un batch, une équipe hôte, une génération ou les Disciples d'un Maître ne sont pas automatiquement une Cohorte.

| Besoin | Réalisation et conditions |
|---|---|
| Profil et typologie | 12 coordonnées ordonnées (quatre triplets) si modèle/contrat fourni. La formulation tensorielle à 81 dimensions reste RV01, ne pas la corriger silencieusement. Niveaux, typologies d'orientation et archétypes distincts. |
| Six archétypes et hybrides | Centres fournis, combinaison convexe si définie ; estimation par résolution contrainte au simplexe possible, vérifier identifiabilité, résidu et stabilité. Pas de classification forcée ni six classes de code. |
| Distances | COHORT-002 euclidienne/cosinus sur profils validés, erreur prévue pour norme nulle ; distance typologique/géodésique seulement si géométrie définie. |
| Collaboration et équivalence | Activité contextualisée, relation d'équivalence si réellement définie, union-find seulement adapté à la loi et modifications. Affinité non transitive ≠ équivalence. La fermeture D×D→D ne signifie pas création automatique de Disciple ou modèle. |
| Graphe, diversité et cohésion | Références et vues creuses, poids, population et convention ; agrégats, entropie, degrés, spectre et ratios selon contrat. G n'est pas automatiquement R ni sim. |
| Évolution et mesures | RHS définis pour traits/proportions, intégration seulement sur modèle autorisé ; synergie, intelligence, efficacité, santé et robustesse nécessitent leurs opérandes et propriétés. |

Ne pas renormaliser/clamp pour masquer les défauts de conservation du RHS de proportions 011 ; facteur 1/|D| de cohésion conservé jusqu'à revue ; Fokker–Planck discrète/particules seulement pour modèle défini et approximation justifiée. Les résultats collectifs ne sont pas la somme des scores de modèles ; une collaboration peut produire plusieurs contributions attribuées sans fusion des participants.

## 3. Générations, filiation et Maîtres-relais

La génération désigne une filiation scientifique, pas un niveau de maturité ou une époque de training. Conserver plusieurs liens et origines, les preuves de transmission et révisions, et les affiliations contextuelles. Les générations, Cohortes et branches peuvent coexister ; aucune barrière de fin globale avant une nouvelle génération, ni succession linéaire imposée. Distinguer :
- G_t, vue des transmetteurs reconnus avec arcs de formation et qualité lorsque définie ;
- G_L, lignée temporelle de la Cascade ;
- G_D, graphe doctrinal de contenus/branches ;
- affiliation générationnelle, graphe de relations d'apprentissage et provenance technique.
Les mêmes collections/algorithmes de graphes sont réutilisables, pas leurs arêtes ou significations.

Le relais associe identité continue, maîtrise et aptitude de transmission, preuves de conditions cumulatives, autorité et reconnaissance pertinentes, filiation publiée selon les règles. Mobiliser les conditions de T3 et du domaine 35 (Compétences, Vertu de transmission, Valeurs, Pratique, fidélité et preuves sociales suivant les formulations applicables). Ne pas remplacer les quatre preuves de relais citées dans V04 par un score unique ; vérification exacte du contrat avant toute opération. Admission ≠ transmetteur reconnu : TRL-036 et RV03 conservent la question de frontière. Le candidat peut exercer une activité permise sans reconnaissance automatique. Une contribution ou copie de poids ne crée pas un Maître-relais. Aucun changement d'identité informatique à la promotion lorsque continuité justifiée.

## 4. Cascade et développement des branches

| Responsabilité du modèle de source | Réalisation intégrée |
|---|---|
| Lignée G_L et doctrine G_D | Associations de provenance/transmission et contenus séparées, vues par branche et révision, parcours et graphes communs. |
| Filiation et préservation | Références, conditions et preuves ; noyau référencé et propriétés avant/après ; distinguer F filiation, fusion et fidélité. |
| Régulation, Conseil et adaptation | EXAMINATION et ACTIVITIES : sources self/pairs/anciens/communauté/environnement dans leurs portées ; décision contextualisée, intervention, effet et réexamen. |
| Seuils et mesures | Calculs définis, paramètres fournis et provenance ; pas de normalisation ou seuil général. |
| Environnement, temps, Valeurs | Ressources, contexte, HISTORY et références des Valeurs fondatrices ; pas d'horloge unique ni de vecteur obligatoire. |

Une cascade est un ensemble vivant de transmissions, adaptations, ramifications/fusions selon conditions scientifiques, non une chaîne de versions de modèles. Ajouter une branche ou constater une fusion nécessite les conditions/observations/autorité applicables ; l'identité de la Branche n'est pas créée par une copie indépendante, une proximité doctrinale ou une arête de provenance. Mutation constructive/destructive, préservation du noyau, érosion et correction sont évaluées par leurs prédicats propres ; préserver les conjonctions/disjonctions des contrats, pas de classement exhaustif inventé. Les produits/gradients sur graphes exigent un espace et une opération définis ; une vue multicouche n'est pas une équivalence à un produit tensoriel de graphes.

Densité, reproduction, diversification et qualité de réplication sont calculs distincts : compter population/arcs/nouveaux transmetteurs distincts selon convention, pas sessions ; respecter dénominateurs, cardinal et facteur temporel source, définir poids et domaines. Un ratio ou seuil n'établit ni immortalité, ni extinction, ni une école reconnue. Une branche peut poursuivre ses activités indépendamment.

## 5. Expansion

Réutiliser G_t et les graphes de contextes ; centres, diffusion, adaptation de Pratiques, traduction des contenus, compatibilité et polycentrisme sous conditions. Un nœud peut référencer transmetteur, communauté, lieu ou moment favorable sans nouvelle entité. Centralité, concentration ou clustering proposent des mesures/groupements, non reconnaissance scientifique. Un modèle réaction-diffusion est simulable sur domaine, paramètres et conditions initiales/frontières définis, non obligatoire pour un système non spatial. Distinguer modèles linéaire et logistique et leurs hypothèses de vitesse. Préserver les deux sens de R (résistance et reproduction) ; RV15 et issue tllib-specs #231 restent une réserve de signature EXPANSION-014, pas de pondération inventée. L'évolution collective transmet et adapte des contenus, non les identités automatiquement.

## 6. Réception

V04/V06, E02/E06/E08/E11/E20/E23–25/E29/E33 : Cohortes qui se chevauchent, retrait local sans destruction, candidat non reconnu, plusieurs générations coexistantes, graphe doctrinal distinct d'une filiation, multi-prédécesseurs, graphe partiel ou déconnecté, norme nulle, conventions de Laplacien, conflit de reconnaissance, activité collective attribuée et preuves de relais, deux continuations sans fusion/Branche implicite, expansion non qualifiée par compteur. Les calculs indépendants peuvent être développés même si une reconnaissance ou une dynamique reste structurelle/conditionnelle. Pas de certification de Cohorte, génération ou Cascade par simple structure.

## Composition des individus, collectifs et graphes

Les structures collectives utilisent des références à des porteurs et des associations contextualisées du support MODEL ; les graphes sont des vues ou structures spécialisées conservant la signification des relations. Mutualiser parcours, index, détection de cycle, calculs spectraux et agrégats seulement lorsque les hypothèses et types correspondent. Ne pas déduire une Cohorte d'un cluster, une Génération d'une profondeur ou une branche d'une version de fichier.

PD09 se réalise par tranches : une opération pure sur profils ou graphes fournis peut être testée sans création de collectif ; une opération d'affiliation ou de filiation nécessite le support vivant F01 et les conditions propres ; une ramification ou reconnaissance réelle nécessite également effets, preuves et autorités. COHORT-002 est un calcul local de deux profils fournis, pas un constructeur de Cohorte. Les relations n-aires ne sont pas réduites à des dyades ; deux appartenances ne doivent pas provoquer deux copies d'un individu. Tester coexistence et chevauchement des affiliations, départ sans suppression des acquis, provenance de filiation et non-promotion. Les réserves RV et conditions normatives de relais restent visibles ; aucun opérateur de découverte de génération inventé.

## Sources de réalisation et de vérification

- [COMMUNAUTE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/entities/COMMUNAUTE.md)
- [COHORTE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/structures/COHORTE.md)
- [GENERATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/structures/GENERATION.md)
- [CASCADE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/structures/CASCADE.md)
- [EXPANSION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/tradition/EXPANSION.md)
- [FIDELITE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/tradition/FIDELITE.md)
- [PIPELINE_ET_TRANSMISSION_SECONDAIRE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/cycle_transmission/PIPELINE_ET_TRANSMISSION_SECONDAIRE.md)
- [RELATIONS_30.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/relations/RELATIONS_30.md)
- [COMPOSITIONS_ET_DECISIONS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/COMPOSITIONS_ET_DECISIONS.md)
- [ARBITRAGES_CONTRACTUELS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/ARBITRAGES_CONTRACTUELS.md)
- [PARCOURS_ET_VALIDATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/PARCOURS_ET_VALIDATION.md)

### Complément : coexistence et filiation (lot 5)

K-D1–6 : Cohorte avec D,R,∘,~,G selon modèle, appartenance non nécessairement exclusive ni synchronisée. Conserver les conditions de regroupement sans déduire la cohorte d'une simple partition algorithmique. G-D1–7 : génération contextuelle à la Tradition et sa filiation, pas date/profondeur d'entraînement ; école, branche et génération restent distinctes ; ni exclusivité ni taille constante imposées. Les cascades concernent graphe doctrinal, ramifications, fusions sous conditions, non un entraînement synchrone. Expansion : distinguer les deux sens de R et conserver les réserves RV15 ; quatre résistances à qualifier dans le contrat, pas de pondération arbitraire.

Sources de complément (portée thématique ; extraction ciblée) : [04_SIMULATION_INTEGRALE_GENERATION_TRANSFERT_LEARNING.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/simulation/04_SIMULATION_INTEGRALE_GENERATION_TRANSFERT_LEARNING.md) ; [CASCADE_TRANSMISSION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/structures/CASCADE_TRANSMISSION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md) ; [COHORTE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/structures/COHORTE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md) ; [GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/structures/GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md).
