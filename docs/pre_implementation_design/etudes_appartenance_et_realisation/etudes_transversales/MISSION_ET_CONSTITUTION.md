# Mission, Problème et constitution — appartenance et réalisation

**Groupe 12, première passe critique — 4 décembre 2026.** Sources de conception : [Portée](../../conception/MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md), [Formulation mathématique](../../conception/MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md), [Frontières](../../conception/CONSTITUTION_ET_FRONTIERES.md), [Parcours constitution](../../conception/parcours_systeme_tl/01_CONSTITUTION.md) au commit `e43142e64001e5700c446b736c947675cf59bdf6`. Contrats de référence : snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c` ; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Aucun nouveau domaine ou TLC-FC dénombré ; réemploi des études précédentes. Propositions non normatives, manuscrits non relus directement dans cette passe, aucun test exécuté.

## 1. Mission et représentation

Mission=(E,P) : entreprise orientée/Horizon et population de référence/Portée, indépendantes des réalisations et des moyens. Le design propose une théorie typée ouverte <Sigma_tau,Gamma_tau^P,Gamma_tau^E>, avec conséquences dérivées Cn de la réunion. La synthèse finale du même fichier expose aussi Cn dans le triplet consolidé, alors que §2 le distingue d'un constituant supplémentaire. **Piste :** représenter les déclarations sources et leur portée comme données de référence, offrir les conséquences comme vue/résultat dérivé lorsque calculable, ne pas stocker deux sources de vérité ni exiger la fermeture complète. Clarifier la forme consolidée lors de la seconde passe. La Mission n'est pas une fonction de perte ni un dataset ; le Problème caractérise les inconnues/relations/conditions à examiner ; sa formalisation détaillée reste ouverte d'après le design. La Finalité scientifique 28 et la Finalité de travail ne deviennent pas E par identité automatique.

| Besoin | Réalisation candidate |
|---|---|
| Portée | Univers/type ou référence de population, prédicat d'appartenance lorsque défini ; ensembles/conditions sans énumération complète. |
| Horizon | Propriétés orientées et déclarations typées, distinguer souhaits, hypothèses et faits observés. |
| Formulation | Références, expressions, fonctions, contraintes, langage et version lorsque requis ; pas de DSL unique obligatoire. |
| Déduction | Pour fragment décidable, utiliser moyens de logique/contraintes éprouvés ; conclusion indéterminée ou preuve non disponible distincte du faux. |
| Révision | Conserver identité et formulation versionnée, préciser continuité de E/P ; pas de révision monotone imposée. |
| Travaux | Références et associations à Problèmes, Finalités/Tâches et ressources, sans un travail par Mission obligatoire. |

Exemple : P = parcelles satisfaisant une condition de zone. Une observation locale h_i:P×K_i partielle→X_i peut donner superficie et prix pour W1, météo et risque pour W2, sans changer P. Une nouvelle variable ne crée pas une nouvelle Mission. Pour un fragment de contraintes linéaires rationnelles, un solveur compatible peut examiner cohérence et conséquence en cherchant un contre-modèle de Gamma et non-phi (si théorie cohérente). SAT, UNSAT, inconnu du solveur et propriété scientifiquement constatée ne sont pas synonymes. Une contradiction classique rend la conséquence triviale ; vérifier cohérence avant de revendiquer une déduction. Réutiliser les moyens de représentation des Principes/propriétés, fonctions et domaines ; SymPy/Z3 candidats issus du design IML, pas de choix ni nouvelle revue externe. Une fonction simple peut suffire pour appartenance. Ne pas construire un moteur universel de logique.

## 2. Constitution réelle

Six responsabilités : Mission/Problème, inventaire des ressources, rôles initiaux, association de Capacités, vérification des conditions et mise à disposition. Elles ne sont pas six étapes irréversibles. Les onze éléments classiques décrivent les travaux (Problème, Finalité, Tâche, Ressources, Sources, Configuration, Algorithme, Critère, Mécanisme de modification, Modèle, Évaluation). Référencer les moyens déjà fournis au lieu de les saisir deux fois. Candidat : une situation de système identifiable avec références de formulation, travaux, acteurs/rôles, ressources, associations et conditions disponibles ; construire les relations permises, exposer les opérations accessibles, pas de classe pour chaque champ théorique. Les acteurs peuvent précéder leur rôle. M0/C0 peuvent être fournis ou représentés sans qualification scientifique fictive. Les deux candidats Apôtres par défaut (au moins un selon design) sont un choix de configuration du produit, non seuil scientifique ; distinguer candidat et Disciple admis. Examiner utilité et configurabilité lors de la consolidation, sans supprimer arbitrairement cette orientation. La population communautaire peut rester partiellement connue.

Origine de l'usage : fondation, réutilisation d'une Tradition, continuation d'un système (pas de nouvelle constitution de ses participants). Étendue générale/ouverte ou cadrée, modalités indépendantes. Pas de Mission universelle par défaut ni modèle, algorithme, dataset, noyau ou provider ML imposé. Les quatre niveaux de justification (structure constituée, opération admissible/exécutable, apprentissage constaté, développement de Tradition) restent séparés. Une constitution peut réussir alors qu'une opération est indisponible ; le développeur fournit les informations indispensables, la bibliothèque ne crée pas l'Horizon ou la qualification sans fondement. La fondation d'instances vivantes est un besoin produit que les contrats isolés ne couvrent pas suffisamment ; proposer les opérations et tests qui la rendent utilisable.

Tests futurs : constitution minimale, ressources externes partagées, Mission ouverte, candidat sans admission, population partielle, deux systèmes partageant modèle, nouvelle tâche sans nouvelle Mission, contradiction de formulation, propriété inconnue, continuation qui conserve les identités. Aucun test exécuté.
## Appartenance candidate

| Composant | Contribution |
|---|---|
| 01 Core/API C++ | Identité de système, formulation Mission/Problème, associations et conditions de constitution ; réemploi acteurs et propriétés. |
| 02 Runtime & Providers | Résolution de ressources/capacités et disponibilité, aucun entraînement implicite. |
| 03 Python API & Bindings | Entrée développeur C++/Python cohérente, composition avec algorithmes existants, valeurs de configuration explicites. |
| 04 Data & Interoperability | Références et formulations ouvertes, populations, ressources, états partiels et versions. |
| 05 Scientific Conformance | Tests de fondation, propriétés, qualifications et continuité ; distincts des tests numériques. |
| 06 Performance & Optimization | Construction minimale, résolution paresseuse de population, éviter copies. |
| 07 Build, CI & Distribution | Chaîne existante ; solveurs logiques facultatifs uniquement si besoin qualifié. |
| 08 DX & Documentation | Exemples de constitution générale/cadrée, Mission ouverte et travail classique. |

Aucune décision définitive de classe, langage, dépendance ou répartition. Réutiliser les fondations et mécanismes des groupes précédents ; revoir les directives si elles ne permettent pas le fonctionnement utile.
