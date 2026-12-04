# Traçabilité des primitives et épreuves consolidées — chantier 2

[Catalogue unique](CATALOGUE_PRIMITIVES_COMMUNES.md) · [Arbitrages](README.md). Source épinglée : `23aafc139434d2e67ce17f610f6c84a4f22b9875`. Les six études et leurs six matrices ont été rouvertes ; les décisions et épreuves ci-dessous sont reprises par identifiant, sans nouvel audit des 694 contrats. Les versions des handoffs, registres et du produit restent celles documentées dans chaque lot.

## 1. Sources et couverture

| Lot | Etude source | Matrice et épreuves | Décisions | Epreuves source |
|---|---|---|---:|---:|
| 1.1 | [01_CONSTITUTION_IDENTITES_INSTANCES_STRUCTURES.md](../01_analyse_fonctionnelle/01_CONSTITUTION_IDENTITES_INSTANCES_STRUCTURES.md) | [Matrice](../01_analyse_fonctionnelle/01_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) | 6 | 26 |
| 1.2 | [02_REPRESENTATIONS_MATHEMATIQUES_EXPRESSIONS_FONCTIONS_OPERATEURS.md](../01_analyse_fonctionnelle/02_REPRESENTATIONS_MATHEMATIQUES_EXPRESSIONS_FONCTIONS_OPERATEURS.md) | [Matrice](../01_analyse_fonctionnelle/02_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) | 7 | 34 |
| 1.3 | [03_RESSOURCES_DONNEES_MODELES_ALGORITHMES_INTEROPERABILITE.md](../01_analyse_fonctionnelle/03_RESSOURCES_DONNEES_MODELES_ALGORITHMES_INTEROPERABILITE.md) | [Matrice](../01_analyse_fonctionnelle/03_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) | 8 | 38 |
| 1.4 | [04_ACTIVITES_RELATIONS_INTERACTIONS_TRANSMISSION_COMPOSITIONS.md](../01_analyse_fonctionnelle/04_ACTIVITES_RELATIONS_INTERACTIONS_TRANSMISSION_COMPOSITIONS.md) | [Matrice](../01_analyse_fonctionnelle/04_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) | 8 | 42 |
| 1.5 | [05_OBSERVATIONS_EVALUATION_REGULATION_PROPRIETES_OPTIMISATION.md](../01_analyse_fonctionnelle/05_OBSERVATIONS_EVALUATION_REGULATION_PROPRIETES_OPTIMISATION.md) | [Matrice](../01_analyse_fonctionnelle/05_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) | 8 | 48 |
| 1.6 | [06_ETATS_TEMPORALITE_MEMOIRE_PROVENANCE_EVOLUTION_CONTINUITE.md](../01_analyse_fonctionnelle/06_ETATS_TEMPORALITE_MEMOIRE_PROVENANCE_EVOLUTION_CONTINUITE.md) | [Matrice](../01_analyse_fonctionnelle/06_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md) | 9 | 48 |
| Total | 6 études | 6 matrices | 46 | 236 |

Couverture de travail : les 46 décisions AF11–16 et les 236 épreuves des matrices sont rattachées. Les 41 PC possèdent au moins une origine AF et une famille d'épreuves. Cela ne prouve pas une couverture normative ligne par ligne des 694 contrats ; elle sera réconciliée au chantier 7. Les cas de première passe non repris dans les matrices restent dans leurs sources et acceptances ; ils ne sont pas supprimés.

## 2. Rapprochement des décisions : 2.1 et 2.2

| Décision source | Besoin conservé | Primitives destinataires |
|---|---|---|
| AF11-01 | Identifier et résoudre sans dupliquer les structures. | PC01, PC02, PC04, PC05 |
| AF11-02 | Espaces d'identité et portée, non égalité de contenu. | PC01, PC02, PC03, PC04 |
| AF11-03 | Composition plutôt qu'héritage profond. | PC02, PC04, PC05, PC08 |
| AF11-04 | Association et cardinalité contextualisées. | PC04, PC05, PC17, PC29, PC32 |
| AF11-05 | Constitution et complément par mêmes opérations, pas phase scientifique. | PC01, PC02, PC04, PC23, PC24, PC29, PC32, PC34 |
| AF11-06 | Catalogue stable et situation vivante séparés. | PC02, PC24, PC27, PC28, PC33, PC34 |
| AF12-01 | Partage par contrat de calcul. | PC03, PC08, PC09, PC13, PC14, PC15, PC38 |
| AF12-02 | Représentation finie ou concrète, garanties conservées. | PC05, PC08, PC09, PC13, PC17, PC18 |
| AF12-03 | Descripteur, fonction, examen et conservation distincts. | PC06, PC10, PC11, PC29, PC40 |
| AF12-04 | Composition compatible, local/externe et effets distincts. | PC09, PC11, PC12, PC19, PC20, PC22, PC27, PC33 |
| AF12-05 | Calculs et résultats réutilisables. | PC13, PC14, PC15, PC16, PC17, PC18, PC22, PC38 |
| AF12-06 | Isoler science manquante et réalisation possible. | PC06, PC10, PC11, PC24, PC29, PC36 |
| AF12-07 | Frugalité sans suppression de supports scientifiques. | PC05, PC08, PC13, PC17, PC22, PC25, PC26, PC38 |
| AF13-01 | Ressource distincte de son utilisation. | PC01, PC02, PC03, PC04, PC23, PC24 |
| AF13-02 | Accès et sélection selon support. | PC05, PC09, PC23, PC25, PC30 |
| AF13-03 | Capacités hétérogènes, pas de framework ML universel. | PC11, PC23, PC24, PC27, PC29 |
| AF13-04 | Ne pas déléguer calculs locaux connus. | PC11, PC13, PC14, PC15, PC18, PC24, PC27, PC29, PC36 |
| AF13-05 | Interop explicite et adaptée. | PC08, PC09, PC25, PC26, PC27 |
| AF13-06 | Lifetime, alias, coordination et réconciliation. | PC03, PC25, PC33, PC34, PC35 |
| AF13-07 | Coût complet et réemploi. | PC05, PC23, PC25, PC26, PC30, PC38 |
| AF13-08 | Restitution selon usage. | PC02, PC03, PC23, PC39, PC40, PC41 |
| AF14-01 | Mobilisation d'activités à granularité utile. | PC06, PC11, PC28, PC30, PC31, PC33 |
| AF14-02 | Une occurrence, plusieurs effets propres. | PC04, PC28, PC30, PC32, PC34 |
| AF14-03 | Composition des fonctions et des activités. | PC11, PC12, PC24, PC29, PC33, PC34 |
| AF14-04 | Initiatives et poursuite locale. | PC24, PC28, PC29, PC31, PC32, PC33, PC34 |
| AF14-05 | Parcours non synchronisés, filiation et reconnaissance. | PC04, PC07, PC28, PC29, PC31, PC32, PC33, PC34 |
| AF14-06 | Cohérence au point d'application, effets externes. | PC03, PC25, PC29, PC34, PC35, PC39 |
| AF14-07 | Simulation isolée. | PC20, PC23, PC25, PC30, PC37 |
| AF14-08 | Eviter doublons de calcul, pas d'acte utile. | PC23, PC28, PC30, PC33, PC38 |
| AF15-01 | Observation commune, conclusions distinctes. | PC02, PC03, PC04, PC28, PC30 |
| AF15-02 | Propriétés et portée de preuve. | PC06, PC09, PC10, PC11, PC29, PC30, PC32 |
| AF15-03 | Contributions et agrégats compatibles. | PC04, PC06, PC14, PC15, PC16, PC29, PC30, PC32 |
| AF15-04 | Intervention et réexamen. | PC28, PC29, PC30, PC31, PC32, PC33, PC34, PC35 |
| AF15-05 | Protocoles contextualisés, pas score universel. | PC07, PC15, PC16, PC17, PC18, PC29, PC30, PC37 |
| AF15-06 | Recherche, faisabilité et décision distinctes. | PC09, PC10, PC11, PC19, PC29, PC36 |
| AF15-07 | Constantes, calibration et inconnues. | PC03, PC06, PC10, PC14, PC16, PC29, PC30, PC36, PC38 |
| AF15-08 | Comparateurs A/B/C et coûts complets. | PC07, PC14, PC16, PC23, PC30, PC37, PC38 |
| AF16-01 | Situations partielles et révisions. | PC01, PC02, PC03, PC04, PC05, PC08, PC34 |
| AF16-02 | Temps, ordre, simulation et échelles distincts. | PC07, PC08, PC09, PC16, PC19, PC20, PC21 |
| AF16-03 | Conservation et mobilisation mnésique. | PC04, PC21, PC22, PC23, PC28, PC30, PC39 |
| AF16-04 | Histoire/résumé selon garantie. | PC05, PC07, PC21, PC22, PC38 |
| AF16-05 | Provenance et filiations distinctes. | PC01, PC02, PC03, PC04, PC05, PC17, PC28, PC30, PC32 |
| AF16-06 | Evolution, correction et pluralité. | PC03, PC04, PC15, PC29, PC32, PC34, PC37 |
| AF16-07 | Dépendances par usage de continuité. | PC02, PC03, PC05, PC23, PC39, PC40, PC41 |
| AF16-08 | Capture cohérente et reprise. | PC25, PC34, PC35, PC39, PC40, PC41 |
| AF16-09 | Conservation frugale et validité. | PC03, PC05, PC21, PC22, PC25, PC38, PC39, PC41 |

Les regroupements et garanties transversales sont détaillés dans le README. Une décision d'optimisation, de frontière ou de non-duplication n'impose pas une nouvelle primitive. Les décisions de révision restent en attente de traitement au chantier 4.

## 3. Couverture des douze groupes par compositions

Cette matrice porte sur les besoins consolidés, non sur un nouveau découpage de modules ou un inventaire exhaustif des contrats.

| Groupe de première passe | Exemples de réalisations composées | PC principaux |
|---|---|---|
| Entités | Constitution, rôles contextualisés, profils, capacités offertes, examen, relations et état évolutif | PC01–05, PC08–11, PC23–25, PC28–34, PC39 |
| Huit objets | Représentation du Message, propriété de Principe, évaluation de Valeur, examen de Vertu, témoin de Capacité, manifestation/maîtrise de Compétence, Pratique, Expérience vécue | PC02–05, PC08–16, PC19–24, PC28–34, PC36, PC38–40 |
| Relations | Rapports multi-participants, activités communes et effets propres | PC01–05, PC17, PC28–34 |
| Structures | Cohorte, Génération et Cascade, graphes et filiation distincte | PC01–05, PC15–18, PC29–34, PC38 |
| Evaluation–Régulation | Observations, contributions, agrégats, correction et réexamen | PC11–16, PC19–22, PC28–36, PC38 |
| Robustesse–Equité | Perturbations, comparaisons, contraintes, récupération et accès | PC09, PC14–18, PC23, PC29–37, PC38 |
| Dimensions complémentaires | Temporalité, Mémoire, contexte, culture, identité, réflexivité et finalité | PC03–11, PC15–16, PC19–22, PC28–36, PC38–39 |
| Tradition | Contributions, continuité, expansion, institutionnalisation, dérive/correction et fidélité | PC01–05, PC15, PC17, PC23, PC29–35, PC38–41 |
| Cycle de transmission | Initiation, imprégnation, guidage, incorporation, intégration, validation, autonomisation et relais | PC04–07, PC11–15, PC21–25, PC27–35, PC37–39 |
| Fondements transversaux | Huit dimensions, invariants, dynamiques et théorèmes | PC08–22, PC29–30, PC36–38 |
| Low Data | Sélection, noyau/reconstruction, réemploi, frugalité et expérimentation | PC05, PC08–09, PC13–16, PC21–26, PC29–30, PC36–41 |
| Etudes transversales | Artefacts/corpus, cadre, rites, maturation, Mission/constitution, parcours, interactions/simulation | PC01–05, PC10–12, PC23–25, PC28–41 |

Les huit objets restent des objets distincts dans les opérations scientifiques. Une correspondance PC ne constitue pas une définition du concept ; la sémantique est portée par les compositions/règles applicables, qui seront détaillées au chantier 4. Les cinq plans de la méthode restent distincts.

## 4. Familles d'épreuves : 2.4

**35 familles de vérification** mutualisent les montages et invariants communs. Chaque ancien AFxx-Tyy est affecté exactement une fois à une famille principale ; il peut dépendre de plusieurs primitives. Le regroupement réduit la duplication de conception et permet des tests paramétrés ; il ne transforme pas 236 cas en 35 seuls tests suffisants. Conserver toutes les variantes et tous les oracles des matrices sources, les acceptances en vigueur et les cas négatifs. Les exemples analytiques ne sont pas des résultats d'exécution.

| Famille | Primitives | Cas sources (variantes conservées) | Invariant commun et discriminants |
|---|---|---|---|
| E01 — Identités, portées et égalités | PC01, PC02, PC03, PC04 | AF11-T01, AF11-T02, AF11-T05, AF11-T10, AF11-T22, AF16-T02 | Isoler espaces, relations et instances ; égalité de contenu n'efface ni identité ni origine. |
| E02 — Associations, partage, évolution locale | PC01, PC02, PC03, PC04, PC05, PC23, PC25, PC34 | AF11-T03, AF11-T04, AF11-T06, AF11-T08, AF11-T09, AF13-T01, AF13-T02, AF13-T03, AF13-T04, AF14-T02, AF14-T03, AF14-T41, AF16-T01, AF16-T29 | Partager le support ; préserver usages, rôles, cardinalité, autres appartenances et acquis. Ne pas confondre retrait et destruction. |
| E03 — Révisions, provenance et reconnaissance située | PC02, PC03, PC04, PC05, PC30, PC32, PC38 | AF11-T12, AF11-T13, AF15-T03, AF16-T04, AF16-T24, AF16-T25, AF16-T26 | Vue ancienne explicite ; pas de substitution rétroactive ni de validation transférée par égalité de contenu ; auteur et dérivation distincts. |
| E04 — Disponibilité, absence et population inconnue | PC02, PC06, PC23, PC24, PC29, PC30 | AF11-T11, AF11-T19, AF13-T05, AF13-T06, AF13-T10, AF15-T32 | Inconnu, indisponible, absence constatée et zéro distincts ; pas de suppression d'acquis ou d'agrégat fabriqué. |
| E05 — Constitution et complément sans reconstruction | PC01, PC02, PC04, PC23, PC24, PC28, PC29, PC31, PC32, PC34 | AF11-T14, AF11-T15, AF11-T16, AF11-T24, AF13-T13 | Fondation minimale conditionnelle, Mission/Problème non inventés, ajout de participants et ressources sans réinitialisation ni mutation du catalogue gelé ; environnement sans dataset obligatoire. |
| E06 — Autorité, admission, reconnaissance, filiation | PC01, PC04, PC29, PC30, PC31, PC32, PC34 | AF11-T07, AF11-T17, AF11-T18, AF14-T13, AF14-T23, AF14-T24, AF14-T25, AF14-T26, AF14-T27, AF15-T18, AF15-T19, AF15-T20, AF16-T27 | Examen des preuves et de l'autorité, non promotion. Les quatre preuves FIDELITY-017 et les deux seuils TRL-098 gardent leurs oracles propres ; absence de vote inventé. Admission/G_t : candidat après révision TRL-036. |
| E07 — Frontière déclarative/exécutable et indépendance | PC06, PC10, PC11, PC24, PC27, PC29, PC33, PC40 | AF11-T23, AF12-T09, AF12-T22, AF12-T28, AF13-T15, AF13-T16, AF13-T17, AF14-T04, AF14-T21 | Refuser l'exécution interdite actuelle, préserver les descripteurs ; opérations indépendantes disponibles ; 08-002, 16-004, 12-004, 12-012, MASTER-003, COMMUNITY-006, RELATIONS-002, TRL-034 gardent leurs gardes et acceptances. |
| E08 — Compatibilité des représentations et relations | PC04, PC05, PC08, PC09, PC10, PC13, PC14, PC29 | AF12-T01, AF12-T04, AF12-T05, AF12-T06, AF12-T07, AF12-T14, AF13-T08, AF15-T24, AF15-T36, AF16-T14 | Tester 12/81 coordonnées selon contrat, produit de blocs vs tensoriel, jointure fibrée finie, bases différentes, relation multivaluée et incompatibilités ; pas de moyenne/broadcast/conversion de catégorie arbitraire. |
| E09 — Composition et ordre, calcul pur et effets | PC09, PC11, PC12, PC19, PC20, PC22, PC28, PC33, PC34 | AF12-T11, AF12-T12, AF12-T13, AF12-T26, AF12-T27, AF14-T09, AF14-T10, AF16-T12 | Compatibilité, ordre et signature ; comparer RHS réellement identiques, distinguer intégration et acte mutateur ; aucun appel MEMORY-003/004 depuis TEMPORALITY-004 sans raccord démontré. |
| E10 — Normes et réductions, domaines et singularités | PC06, PC13, PC14, PC15, PC16 | AF12-T02, AF12-T03, AF12-T15, AF12-T16, AF13-T19, AF15-T35 | Oracles norme/cosinus, KL et somme/poids ; zéro, supports et dénominateur gardés. FAIRNESS-004 : erreur exacte du contrat, pas d'epsilon ; min/norme locaux si définis. |
| E11 — Graphes et spectres | PC05, PC08, PC09, PC13, PC14, PC17, PC18, PC38 | AF12-T17, AF12-T18, AF12-T19, AF12-T21, AF12-T32, AF15-T31 | Graphe complet à 3 sommets : spectre 0,3,3 pour L source ; déconnecté et conventions distinctes, densité 0,5 du cas orienté, comparer creux/dense ; ROBUSTNESS-023 réemploi après révision. |
| E12 — Opérateurs historiques et conservation proportionnée | PC07, PC14, PC20, PC21, PC22 | AF12-T23, AF12-T24, AF12-T25, AF16-T15, AF16-T16, AF16-T17, AF16-T18, AF16-T19, AF16-T21 | Oracles de réductions MEMORY-003/007, modèle stationnaire vs quadrature, noyau adaptatif non substituable ; portée des fenêtres/résumés et résultat de MEMORY-010 à vitesse nulle sans interprétation inventée. |
| E13 — Propriétés, preuve et portée | PC06, PC10, PC11, PC19, PC21, PC29, PC30, PC32 | AF12-T08, AF12-T10, AF14-T12, AF15-T05, AF15-T06, AF15-T07, AF15-T08, AF15-T09, AF15-T10, AF15-T11, AF15-T28, AF15-T34, AF16-T09, AF16-T13, AF16-T20 | Expression/callable, témoin, ordre partiel, hypothèses et quantification ; non établi distinct de réfuté ; pas de preuve de convergence, C1, Vertu ou invariant par score ou trace. Conserver gardes TRL-064 et MEMORY-001/008. |
| E14 — Sélection de données et protocole | PC05, PC09, PC23, PC25, PC30 | AF13-T07, AF13-T09, AF13-T11 | Sélection alignée, flux non consommé tacitement, partitions indépendantes et coût de sélection. |
| E15 — Hétérogénéité et capacités offertes | PC10, PC11, PC23, PC24, PC27, PC29 | AF13-T12, AF13-T14, AF13-T18, AF16-T23 | Fit, solveur direct et modèles non inspectables mobilisables selon capacités ; réemploi de port compatible sans inventer poids, schèmes ou acquis. |
| E16 — Interopérabilité, ownership et durée de vie | PC08, PC09, PC25, PC26, PC27 | AF12-T31, AF13-T24, AF13-T25, AF13-T26, AF13-T27, AF13-T28 | Cas ArrayView/buffer actuels : allocation, striding, refus Python non attesté et métadonnées sans vue persistante ; GIL/lifetime ; GPU/rang supérieur comme variante de conception, pas support déclaré. |
| E17 — Accès concurrents aux ressources | PC03, PC23, PC24, PC25, PC27, PC33, PC34 | AF13-T29, AF13-T30, AF14-T31, AF16-T03 | Deux capacités aliasent le même modèle ; coordonner/isoler, pas de confiance dans verrou par capability seul ; révision visible. |
| E18 — Simulation et isolation des continuations | PC03, PC20, PC23, PC25, PC30, PC34, PC37, PC39 | AF11-T21, AF13-T23, AF14-T38, AF14-T39, AF15-T47, AF16-T28, AF16-T47 | Variantes isolées, supports immuables partageables ; contrefactuel borné au modèle ; aucune suppression, qualification ou branche réelle publiée. |
| E19 — Effets externes, annulation, reprise et réconciliation | PC06, PC25, PC27, PC28, PC33, PC34, PC35, PC39 | AF13-T31, AF13-T32, AF14-T33, AF14-T34, AF14-T35, AF14-T36, AF14-T37, AF15-T22, AF16-T40 | Annulation avant appel, exception/expiration/sortie invalide après effet possible ; conserver motifs distincts, absence de rollback ou retry tacite ; compensation et reprise sous conditions. |
| E20 — Validité et réemploi | PC03, PC09, PC18, PC23, PC30, PC38 | AF12-T20, AF12-T34, AF13-T33, AF14-T40, AF15-T46, AF16-T46 | Réutiliser seulement dépendances/révisions/conventions compatibles ; changement invalide le réemploi, pas la trace historique ; pas de décision cachée. |
| E21 — Exploitation et sélection de dépendances | PC02, PC03, PC04, PC05, PC23, PC39, PC40, PC41 | AF11-T20, AF13-T34, AF13-T35, AF13-T36, AF16-T33, AF16-T34, AF16-T35, AF16-T36, AF16-T37, AF16-T38 | Distinguer consultation, continuation, exactitude de reprise et réutilisation ; ancien optimiseur requis seulement selon activité ; gérer alias/cycles, dépendances manquantes et handles non portables. |
| E22 — Frugalité et indépendance des supports | PC01, PC04, PC05, PC08, PC17, PC23, PC25, PC26, PC30, PC37, PC38, PC39, PC41 | AF11-T26, AF12-T33, AF13-T37, AF13-T38, AF15-T48, AF16-T45, AF16-T48 | Comparer coût complet et résultats : copies, transferts, stockage, isolation et restitution ; ne pas supprimer un support/une preuve scientifique requise. |
| E23 — Occurrence, résultat technique et conclusion | PC04, PC11, PC28, PC29, PC30, PC32, PC33, PC34 | AF14-T01, AF14-T05, AF14-T06, AF14-T07, AF14-T08, AF14-T15, AF14-T22, AF14-T42, AF15-T01, AF15-T02 | Une activité pour plusieurs relations ; répétitions légitimes ; Message non exécuté automatiquement ; livraison ≠ réception ≠ acquis ; observation commune, conclusions et effets propres. |
| E24 — Composition d'activités, poursuite locale | PC04, PC07, PC24, PC28, PC31, PC32, PC33 | AF14-T11, AF14-T16, AF14-T17, AF14-T18, AF14-T19, AF14-T20, AF14-T28, AF14-T32, AF16-T08 | Boucles locales, travaux indépendants, transition de retour définie, absence de travail admissible et limite technique ; pas de synchronisation de phases/générations. |
| E25 — Publication cohérente et réexamen avant effet | PC03, PC04, PC25, PC29, PC32, PC34 | AF11-T25, AF14-T14, AF14-T29, AF14-T30, AF15-T21, AF15-T23, AF16-T05 | Préconditions courantes, refus/réexamen en conflit, visibilité atomique locale si indivisible, aucun effet pour correction non appliquée, pas double publication du même effet. |
| E26 — Contributions et agrégations contextualisées | PC05, PC06, PC14, PC15, PC29, PC30, PC32 | AF13-T20, AF13-T21, AF15-T04, AF15-T12, AF15-T13, AF15-T14, AF15-T15, AF15-T16, AF15-T17 | Sources complètes et poids valides pour EVALUATION-013, CommunityEvaluationUnavailable si manque ; FIDELITY-006 non vide ; appréciations qualitatives/désaccords ; contre-épreuve 091/094 distincte de l'acceptance. |
| E27 — Recherche, reconstruction et faisabilité | PC09, PC10, PC11, PC13, PC29, PC36 | AF12-T29, AF12-T30, AF13-T22, AF15-T37, AF15-T38, AF15-T39, AF15-T40 | Non-unicité/infaisabilité, contraintes fortes, reconstruction sans inverse général ; J_sel non construit ; FAIRNESS-005/006 : convention et révision avant exécution élargie, pas de KKT implicite. |
| E28 — Dynamiques correctives et signes | PC09, PC13, PC19, PC20, PC29, PC36 | AF15-T25, AF15-T26, AF15-T27 | REGULATION-016 : e^t pour A=-1, e^-t pour candidat A=+1 ; ne pas certifier la convergence. Signes IDENTITY/REFLEXIVITY distincts ; épreuves de révision séparées. |
| E29 — Epreuves de robustesse et d'équité | PC15, PC16, PC17, PC29, PC30, PC37 | AF15-T29, AF15-T30, AF15-T33 | ROBUSTNESS-002 : zéro si perturbation nulle satisfaisante ; échantillon non preuve globale ; même erreur et accès distincts n'établissent pas équité. Protocole et portée conservés. |
| E30 — Seuils, identifiabilité, calibration | PC06, PC10, PC14, PC16, PC29, PC30, PC36, PC38 | AF15-T41, AF15-T42, AF15-T43 | FAIRNESS-017 strict >0,6 ; a*b seul non identifiant pour a,b ; validation indépendante après calibration, pas de seuil inventé. |
| E31 — Comparaison expérimentale et coût complet | PC07, PC14, PC16, PC23, PC30, PC37 | AF15-T44, AF15-T45 | Contrastes A/B/C avec information initiale et coûts déclarés ; budget égal et qualité cible égale distincts ; pas d'avantage TL revendiqué sans expérience. |
| E32 — Repères et conventions temporels | PC07, PC08, PC09, PC13, PC14, PC16, PC29 | AF16-T06, AF16-T07, AF16-T10, AF16-T11 | Temps monotone/civil et ordre partiel ; matrice TEMPORALITY-002 sans SPD ; TEMPORALITY-008 masse f=0,5, pas de normalisation cachée. |
| E33 — Réforme, continuité relative et reset | PC03, PC13, PC15, PC29, PC32, PC34 | AF16-T30, AF16-T31, AF16-T32 | Origine=1, courant=2, candidat=1 : distance 0, continuité 0,5 ; dénominateur nul erreur source ; prédicats satisfaits ne déclenchent pas reset. |
| E34 — Capture et publication portable | PC03, PC25, PC34, PC35, PC39, PC40, PC41 | AF16-T39, AF16-T41 | Modification pendant capture, interruption de publication ; cohérence ou limitation explicite, pas de paquet incomplet annoncé complet. |
| E35 — Encodage, versions, sécurité | PC06, PC10, PC26, PC39, PC40, PC41 | AF16-T22, AF16-T42, AF16-T43, AF16-T44 | Round-trip de descripteur LIVED-EXPERIENCE distinct de reprise ; incompatibilité/migration explicite ; traversée et volume/chemins dangereux refusés ; consultation sans exécution. |

### Stratégie de vérification à développer

- Unitaire : comparer les opérations pures à des oracles indépendants, avec domaines, erreurs, valeurs limites et tolérances justifiées. Les cas d'un même invariant paramètrent le même montage sans effacer leurs conditions.
- Contrats/frontières : respecter acceptances, erreurs précises, refus structural_only, validation des références et des providers. Les tests du port bytes actuel et les variantes d'extension ne sont pas le même test de conformité.
- Intégration vivante : compositions, autorité, cohérence locale, alias, indépendance des travaux, réconciliation et continuation ; établir les effets réellement observables.
- Conformité scientifique : propriétés et portée, non-promotion, distinction des objets/relations/états, preuve, reconnaissance et transmission ; une réussite technique ne suffit pas.
- Contre-épreuves/révision : TRL-036, profil 12/81, 091/094, REGULATION-016, ROBUSTNESS-002, FAIRNESS-005/006, TEMPORALITY/MEMORY et autres réservations. Les variantes de révision testent un modèle proposé et ne peuvent être présentées comme acceptances du snapshot actuel.
- Expérimentation/performance : comparer mesures et coûts complets avec protocoles A/B/C, budget égal/qualité cible et cas défavorables. Vérifier les garanties de préservation avant de compter un gain.

Les anomalies restent reliées à leurs sources dans le chantier 1. Aucun test logiciel, benchmark ou preuve nouvelle n'a été exécuté.

## 5. Vérifications documentaires de couverture effectuées

Lors de la génération du catalogue :
- 6 documents principaux et 6 matrices récupérés au commit épinglé.
- 46 références AF contrôlées dans le document principal correspondant.
- 236 identifiants AFxx-Tyy extraits des matrices : 236 distincts.
- 236 affectations principales : 236 distinctes ; zéro omission, zéro duplication, zéro identifiant étranger.
- 41 primitives : chacune a au moins une origine AF et une famille d'épreuves ; toutes les références PC employées dans ces deux matrices sont valides.
- Le graphe **des prérequis logiques retenus** ne comporte aucune référence à une entrée inexistante ni cycle (les arcs retenus sont vers des PC antérieurs). Cette vérification ne constitue pas un graphe de compilation, et n'interdit pas les boucles d'activité, les compositions de haut niveau ou les alternatives de réalisation.

Ces contrôles portent sur le document de conception. Ils ne valident pas encore les signatures, réalisations, conditions scientifiques ou performances des primitives. Les critères de passage au chantier 3 sont satisfaits au niveau du catalogue ; révisions possibles avec preuve et mise à jour de la traçabilité.
