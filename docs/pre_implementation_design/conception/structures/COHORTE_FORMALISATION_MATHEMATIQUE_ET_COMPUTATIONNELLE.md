# Cohorte — représentation mathématique et computationnelle pour \`tllib\`

**Projet :** Tradition Learning Community — conception pré-implémentation  
**Date :** 30 novembre 2026  
**Statut :** étude de design non normative, sans modification des équations, contrats ou handoffs  
**Périmètre :** constitution et évolution de cohortes, relations entre pairs, profils, opérations et métriques prévues, articulation avec Mission, Maîtres, Disciples, Communautés, générations et huit objets.  
**Implémentation :** aucune modification de \`tllib\` ; aucun test scientifique exécuté par cette étude.

## 0. Sources, autorité et limites

1. **Manuscrit scientifique principal :** *Tradition Learning - main.pdf*, notamment les chapitres relatifs au Disciple, à la Communauté et à la transmission. Le manuscrit principal demeure l'autorité théorique ; il ne contient pas à lui seul tous les développements spécifiques des cohortes du manuscrit étendu.
2. **Manuscrit développé :** *TraditionLearning.pdf*, §3.14, « Typologies of Disciples and Cohort Architectures », en particulier §§3.14.1 à 3.14.12. La construction de la Cohorte y est explicitement algébrique, topologique et dynamique.
3. **Mathématiques publiées :** [\`maths/16-cohort/cohort.md\`](../../../../maths/16-cohort/cohort.md), et, pour les relations avec les acteurs et le système, [Communauté](../../../../maths/02-community/community.md), [Évaluation](../../../../maths/18-evaluation/evaluation.md), [Régulation](../../../../maths/19-regulation/regulation.md), [Transmission en cascade](../../../../maths/17-cascade-transmission/cascade-transmission-system.md).
4. **Registre contractuel :** [inventaire du domaine Cohorte](../../../../registry/domain-progress/cohort/feature-inventory.yaml), [dépendances](../../../../registry/domain-progress/cohort/feature-dependencies.yaml) et handoffs de chaque \`TLC-FC-16-COHORT-...\`. Population actuelle : **17 fonctionnalités**, statut \`population_frozen_with_reservations\`.
5. **Études voisines :** [Maître, Disciple, Communauté](../entities/README.md), [huit objets](../objects/README.md), [constitution et frontières](../CONSTITUTION_ET_FRONTIERES.md).
6. **Produit visé :** [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md), [architecture](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) et [fondations](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/FOUNDATION-BEFORE-DOMAINS.md) de \`tllib\`.

Les décisions numérotées **K-D** ci-dessous sont des décisions de **conception préparatoire**, non de nouveaux axiomes. Les exemples d'activité commune ne constituent pas une condition scientifique de constitution absente des équations.

## 1. Nature de la Cohorte

**K-D1 — La Cohorte est un collectif structuré de Disciples, pas une entité fondamentale supplémentaire.**

Les trois entités scientifiques restent Maître, Disciple et Communauté. Les huit objets restent Message, Principes, Valeurs, Vertus, Capacités, Compétences, Pratique et Expérience vécue. La Cohorte organise des Disciples et leurs relations, sans devenir un neuvième objet ni une quatrième entité.

Une Cohorte n'est pas automatiquement :
- l'ensemble de tous les Disciples d'un Maître ;
- une Communauté ;
- une génération ou une branche de filiation ;
- une session d'entraînement, un batch de données ou un niveau de maîtrise ;
- un groupe créé seulement parce que plusieurs ressources utilisent le même algorithme.

**K-D2 — L'activité ou le travail commun peut motiver une Cohorte, sans remplacer sa définition scientifique.** Un Maître peut proposer des directives différentes à des collectifs de Disciples tout en maintenant des relations directes avec chacun. Une Cohorte peut regrouper des Disciples rattachés à plusieurs Maîtres ; plusieurs cohortes peuvent se chevaucher. Cette souplesse est une capacité d'organisation envisagée, à soumettre aux contrats applicables.

## 2. Anatomie mathématique conservée

La source définit la Cohorte par le quintuplet :

\[
\mathcal C=(D,R,\circ,\sim,G).
\]

- \(D\subset\mathbb D\) : ensemble de Disciples ;
- \(R\subseteq D\times D\) : relation d'apprentissage entre pairs ;
- \(\circ:D\times D\to D\) : opération de collaboration ;
- \(\sim\) : relation d'équivalence (affinité, niveau ou rôle dans la source) ;
- \(G=(V,E,w)\) : graphe valué, avec \(V=D\), \(E\subseteq V\times V\) et \(w:E\to\mathbb R^+\).

La source qualifie \((D,\circ)\) de **magma généralement non associatif** ; \(\sim\) induit des classes d'équivalence. Elle mentionne les opérations ensemblistes d'union, d'intersection et de projection temporelle sur les cohortes, mais ne livre pas ici une procédure universelle de constitution.

**K-D3 — Ne pas réduire le quintuplet à une liste de membres.** Pour \`tllib\`, un descriptif logiciel peut identifier séparément la population observée, les relations, la référence à l'opération de collaboration, les classes d'équivalence et le graphe. Une référence absente n'est pas un opérateur exécuté. La validité scientifique du quintuplet ne découle pas de sa simple sérialisation.

La lettre \(D\) est également utilisée dans la source pour la matrice diagonale des degrés de graphe ; l'implémentation devra désambiguïser ces rôles sans changer les équations.

### 2.1. Profils des Disciples

La théorie décrit un profil de **douze traits** répartis en quatre familles : cognitive, affective, comportementale et motivationnelle. Six archétypes y sont étudiés : Analyste, Intuitif, Pragmatique, Émotif, Volontaire et Visionnaire ; les profils peuvent être hybrides.

L'expression source de l'espace des traits est conservée :

\[
\mathcal T=\mathcal T_{\mathrm{cog}}\otimes\mathcal T_{\mathrm{aff}}
\otimes\mathcal T_{\mathrm{beh}}\otimes\mathcal T_{\mathrm{mot}}
\cong\mathbb R^{12}.
\]

**Réservation scientifique explicite :** le produit tensoriel de quatre espaces de dimension 3 aurait dimension 81, et non 12. Le registre conserve l'anomalie ; cette étude n'essaie ni de corriger le produit en somme directe ni d'inventer un nouvel espace normatif. Les profils à douze coordonnées sont représentables comme demandé par le contrat spécifique, avec provenance de leur interprétation.

La source définit notamment, sous conditions de dénominateur non nul :

\[
d_{\mathrm{euclid}}(D_i,D_j)
=\sqrt{\sum_{k=1}^{12}(t_{ik}-t_{jk})^2},
\qquad
\operatorname{sim}_{\mathrm{cos}}(D_i,D_j)
=\frac{\langle\vec t_i,\vec t_j\rangle}
{\|\vec t_i\|\,\|\vec t_j\|}.
\]

Ces distances entre **profils de Disciples** ne deviennent pas des critères universels de Cohorte, de Génération ou de transformation TL.

### 2.2. Graphe, cohésion et diversité

Avec \(A\) matrice d'adjacence pondérée, la source pose :

\[
\deg(v)=\sum_u A_{vu},\qquad L=D_{\mathrm{deg}}-A,
\]

et la condition de non-fragmentation \(\lambda_2(L)>0\) dans les hypothèses du chapitre. La cohésion prend la forme :

\[
\kappa(\mathcal C)
=\frac{\lambda_2(L)}{\lambda_n(L)}
\frac{1}{|D|}\sum_{i=1}^{6}p_i(1-p_i).
\]

Les conditions de calcul réelles (orientation du graphe, domaine spectral, cardinal non nul, \(\lambda_n\ne0\), proportions disponibles) doivent être traitées par la fonctionnalité correspondante. Les seuils \(\kappa_{\min}\), \(\kappa_{\max}\) et ceux de diversité ne sont pas inventés ici.

Le chapitre décrit aussi l'indice de diversité typologique, les dynamiques des proportions, la distribution de Fokker–Planck, l'intelligence collective, la synergie, la robustesse et l'indice de santé. **Ils ne constituent pas un unique calcul immédiatement exécutable** : plusieurs métriques, fonctions, opérandes et calibrations restent indéterminés. En particulier, l'indice de santé n'est pas normalisé dans la source malgré une interprétation qualitative « proche de 1 ».

## 3. Constitution et évolution ouverte

**K-D4 — Constitution initiale minimale, sans imposer l'anatomie complète à l'appelant.**

Le développeur peut identifier des Disciples, les activités pertinentes et des ressources ; les conditions scientifiques de constitution et d'exécution ne se déduisent pas automatiquement de ces déclarations. Certaines relations, classes ou profils peuvent demeurer inconnus et apparaître plus tard.

La Cohorte doit pouvoir être étudiée dans les situations suivantes :

| Situation | Conséquence de conception |
| --- | --- |
| M0 accompagne D0…D9 | Ce fait ne crée pas automatiquement une Cohorte unique |
| D0, D1, D2 étudient une activité ; D3, D4 une autre | Deux cohortes candidates sont possibles, sous conditions |
| D2 participe à plusieurs activités collectives | Chevauchement structurel représentable sans supposer sa qualification scientifique |
| D5 arrive après la formation du groupe | Évolution des membres et des relations sans destruction de l'histoire |
| D1 quitte une Cohorte | Le parcours et les acquis de D1 ne sont pas effacés |
| Un Disciple devient Maître-relais | Son passage doit être validé ; il ne crée ni nouvelle Cohorte ni Génération par automatisme |
| Certains membres ou relations ne sont pas connus | Une connaissance partielle est conservée comme telle |

Une Cohorte est un **collectif de Disciples**, tandis qu'une Communauté peut inclure des acteurs qui ne sont pas Disciples. Les affiliations communautaires et les relations Maître–Disciple ne se réduisent pas à \(R\).

**K-D5 — Ne pas imposer un rythme synchronisé.** Les Disciples d'une Cohorte peuvent progresser différemment ; une évaluation de groupe n'atteste pas automatiquement la transformation de chaque membre. La relation avec une activité commune ne remplace pas les Pratiques, Compétences, Principes, etc. scientifiquement pertinents.

## 4. Représentation computationnelle candidate

**Une représentation logicielle, non une nouvelle définition mathématique :**

| Élément de stockage ou référence | Fonction | Frontière |
| --- | --- | --- |
| Identité de Cohorte et référence au système TL | Suivi stable et traçabilité | Ne prouve pas la constitution scientifique |
| Références de Disciples | Population connue, ajouts et départs | Pas de conversion automatique ressource → Disciple |
| Références de Maîtres et de Communautés liées | Contexte relationnel | Le Maître n'est pas automatiquement membre de \(D\) |
| Références d'activités / de travaux / de Mission | Contextualiser l'organisation du travail | Pas de condition nouvelle « un objectif unique » |
| \(R\), \(\sim\), \(G\) | Décrire les relations et structures disponibles | Ne pas fusionner des relations aux sémantiques distinctes |
| Référence d'opération \(\circ\) | Préserver sa signature et sa provenance | Ne pas exécuter sans implémentation/provider autorisé |
| Profils et observations | Références aux traits et acquis disponibles | Pas de profil complet obligatoire par défaut |
| Références des huit objets et contributions | Explorer Pratiques, Principes, etc. | Conserver l'identité de chacun |
| Historique des changements | Provenance, contexte et versions | Pas de « génération » issue d'une simple révision de liste |
| Preuves d'évaluations | Délimiter les constats réels | Une métrique de graphe n'est pas une validation TL |

Illustration **non normative** :

~~~yaml
cohort:
  ref: K1
  tl_system_ref: TL0
  disciple_refs: [D0, D1, D2]
  related_master_refs: [M0]
  related_community_refs: [C0]
  activity_refs: [travail-analyse]
  learning_relation_refs: []
  collaboration_operator_ref: null
  equivalence_relation_ref: null
  weighted_graph_ref: null
  object_instance_refs: []
  evidence_refs: []
~~~

L'exemple représente une Cohorte **candidate sous connaissance partielle** et non un quintuplet scientifiquement qualifié. Il n'exige pas de huit conteneurs remplis et n'impose aucune API publique.

## 5. Fonctionnement et contrats

Le registre [Cohorte](../../../../registry/domain-progress/cohort/feature-inventory.yaml) distingue notamment :

- \`TLC-FC-16-COHORT-001\` : enregistrement/validation du profil à 12 coordonnées, partiellement défini ;
- \`002\` : distances euclidienne et cosinus, définies sous leurs préconditions ;
- \`004\` : distance typologique conservée **sans évaluateur scientifique inventé** ;
- \`006\` : descriptif algébrique et de graphe du quintuplet ;
- \`007\` : métriques topologiques du graphe ;
- \`008\` : cohésion, partiellement définie ;
- \`010\` : dynamique de distribution, conservée comme descripteur non résolu ;
- \`015\` : robustesse fonctionnelle, non résolue ;
- \`017\` : santé de Cohorte, avec seuils fournis et sans fausse normalisation.

Le statut \`scientific_status: defined\` dans un inventaire n'est **pas** une attestation de code fonctionnel ni de tests de conformité. Les autorisations d'exécution se déterminent feature par feature à partir du handoff publié, du snapshot verrouillé et des providers explicitement disponibles.

**K-D6 — Réutiliser les fondations de \`tllib\`.** Moteur scientifique C++20 unique, façade Python sur ce moteur, références et contrats partagés, runtime et providers explicites. Les bibliothèques numériques éprouvées peuvent calculer des primitives lorsque les contrats l'autorisent ; elles ne décident pas de la sémantique TL. Ne pas inventer une nouvelle API \`Cohort\` ni un système de graphes distinct des couches existantes sans examen du code et des ADR.

## 6. Articulation avec Génération et Tradition

Une Cohorte n'est pas une génération. Des membres d'une même Cohorte peuvent avoir des appartenances générationnelles différentes si celles-ci sont scientifiquement établies. Inversement, plusieurs cohortes peuvent participer à une même configuration générationnelle.

Les nouvelles Pratiques, Principes, contributions et Expériences vécues peuvent apparaître chez certains membres sans être automatiquement attribuées à toute la Cohorte. Leur éventuelle intégration au développement de la Tradition exige des preuves distinctes.

Voir [Génération — formalisation mathématique et computationnelle](GENERATION_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md).

## 7. Contre-épreuves de conception et tests proposés (non exécutés)

| Réf. | Cas | Attendu |
| --- | --- | --- |
| K-T01 | Ensemble de Disciples sans \(R,\circ,\sim,G\) | Représentation partielle possible ; aucune qualification complète déclarée |
| K-T02 | M0 possède dix Disciples liés directement | Aucune Cohorte unique créée automatiquement |
| K-T03 | D2 référencé par K1 et K2 | Liens de membre distincts, sans fusion des cohortes |
| K-T04 | Graphe dont \(V\ne D\) | Non-conformité au quintuplet source signalée |
| K-T05 | Collaboration non associative | Aucune hypothèse d'associativité ajoutée |
| K-T06 | Partition d'équivalence incohérente | Erreur structurelle, sans classe d'affinité inventée |
| K-T07 | Profil à 11 ou 13 coordonnées | Rejet par la fonctionnalité de profil concernée |
| K-T08 | Similarité cosinus avec norme nulle | Erreur de domaine ; aucun résultat fabriqué |
| K-T09 | Cohorte vide / \(\lambda_n=0\) | Pas de cohésion numérique fictive |
| K-T10 | Demande de distance typologique sans géométrie | Comportement non exécuté conforme à la réservation du handoff |
| K-T11 | Mise à jour des membres et révisions de Pratique | Historique préservé, sans apprentissage automatiquement attesté |
| K-T12 | Un Disciple devient Maître-relais | Ne produit aucune nouvelle génération par effet de bord |
| K-T13 | Demande de santé de Cohorte sans seuils applicables | Ne pas créer de seuils implicites ni normaliser le résultat |
| K-T14 | Cohorte avec ressources CNN, régression ou agent RL | Aucune hypothèse de paradigme TL imposée |

Ces cas sont des attentes de **design** ; chaque test effectif devra être rattaché au TLC-FC et aux obligations d'acceptation de son handoff. Les réservations mathématiques ne sont pas corrigées ici.

## 8. Décisions et questions à conserver

- **K-D1 :** collectif de Disciples, ni quatrième entité ni neuvième objet.
- **K-D2 :** activité commune possible, mais pas une condition nouvelle remplaçant le quintuplet.
- **K-D3 :** préserver \(D,R,\circ,\sim,G\) séparément.
- **K-D4 :** constitution incrémentale et informations partielles.
- **K-D5 :** apprentissages et évaluations non synchronisés par appartenance.
- **K-D6 :** réemploi des contrats et de l'architecture réelle de \`tllib\`.
- **À préciser :** sémantique des relations multi-Maîtres et multi-Communautés, modalités de chevauchement au regard des contrats, mise en œuvre de \(\circ\), géométrie typologique, domaine spectral, seuils et normalisation éventuelle laissés ouverts par la théorie.

**Prochaine utilisation :** qualifier les responsabilités de représentation et les features 16 effectivement exécutables dans le snapshot retenu, puis écrire les tests C++/Python de conformité adaptés. Aucune instruction ci-dessus n'autorise à exécuter une formule scientifiquement incomplète.
