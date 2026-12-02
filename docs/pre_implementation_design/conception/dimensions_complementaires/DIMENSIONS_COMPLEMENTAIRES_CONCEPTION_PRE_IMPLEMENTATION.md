# Dimensions complémentaires TL — conception mathématique et computationnelle pour `tllib` (partie V)

**Statut :** consolidation de conception pré-implémentation, non normative — 1er décembre 2026.  
**Périmètre :** Temporalité, Mémoire, Contexte, Culture, Identité, Réflexivité, Finalité et téléologie évolutive ; représentations génériques, fonctionnement et raccord aux parties I–IV.  
**Produit :** `tllib`, moteur scientifique C++20 unique, API C++/Python, runtime et providers explicites.  
**Réalisation :** étude de design seulement ; aucune nouvelle équation TL, aucun contrat, code scientifique ni test de conformité modifié ou exécuté.

## 1. Sources, méthode et décision directrice

Le manuscrit *Tradition Learning - main.pdf* conserve l'autorité théorique générale. Le manuscrit développé *TraditionLearning.pdf*, §§3.18–3.21, traite successivement de Temporalité–Mémoire, Contexte–Culture, Identité–Réflexivité, puis Finalité–Téléologie. Les [mathématiques des domaines 22–28](../../../../maths/README.md), leurs inventaires `registry/domain-progress/` et leurs `handoff/features/TLC-FC-*` gouvernent les opérations et leurs limites. Aucun élément de cette note ne les modifie.

La conception réutilise la [Mission](../MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md), la [constitution](../CONSTITUTION_ET_FRONTIERES.md), les [trois entités](../entities/README.md), les [huit objets](../objects/README.md), les [30 relations](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md), les [structures collectives](../structures/README.md) et l'[évaluation–régulation](../evaluation_regulation/EVALUATION_REGULATION_CONCEPTION_PRE_IMPLEMENTATION.md). Le [contrat produit](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/PRODUCT-CONTRACT.md) et l'[architecture de `tllib`](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/ARCHITECTURE.md) fixent les frontières techniques.

**Décision V-01 — concevoir la dimension générique, pas recopier sa décomposition.** L'espace théorique d'une dimension, un élément particulier de cet espace, sa représentation informatique et ses opérateurs ne sont pas interchangeables. Le produit cartésien de cinq composantes contextuelles ne prescrit pas cinq champs d'API ; les quatre échelles temporelles ne prescrivent pas quatre horloges dans chaque activité. De même, une structure théorique identitaire ou téléologique n'impose pas un dictionnaire de toutes ses composantes.

**Décision V-02 — une représentation n'est pas une qualification.** Une ressource utilisable peut ne porter qu'une information partielle. La déclarer *élément complet* d'un espace mathématique TL exige les propriétés correspondantes. Une donnée informatique peut servir à une opération sans recevoir automatiquement le statut scientifique de la dimension.

**Décision V-03 — les formes computationnelles ne sont pas uniformes.** Une dimension peut être représentée, selon sa nature et ses usages, par une valeur, un ensemble, une fonction, un opérateur, une trajectoire, une structure numérique, un graphe ou une représentation opaque. L'important est l'ensemble **des opérations réellement applicables** à cette représentation, non un type de fichier commun. Une structure de données reste appropriée lorsqu'elle porte effectivement les informations nécessaires ; une fonction n'est pas obligatoire partout.

| Distinction | Question de conception |
| --- | --- |
| Espace ou structure théorique | Quels objets mathématiques la théorie autorise-t-elle ? |
| Élément scientifique particulier | Quel contexte, temps, histoire, état, processus ou but considère-t-on ? |
| Représentation computationnelle | Comment cet élément est-il fourni, calculé, conservé ou référencé ? |
| Supports et observations | Quelles ressources permettent son usage sans devenir automatiquement cet élément ? |
| Opérations | Quelles capacités mathématiques et preuves exigent les contrats appliqués ? |
| Effets | Un résultat est-il seulement calculé, effectivement appliqué, ou scientifiquement constaté ? |

Ces distinctions sont des responsabilités d'ingénierie, pas de nouvelles entités ni de nouveaux objets scientifiques TL.

## 2. Temporalité — représentation générique d'une évolution

**Nature.** La Temporalité est la structure scientifique des évolutions des phénomènes TL. La théorie présente un espace multi-échelle
\(\mathcal T=\mathcal T_{\mathrm{micro}}\times\mathcal T_{\mathrm{meso}}\times\mathcal T_{\mathrm{macro}}\times\mathcal T_{\mathrm{meta}}\), des couplages, flux et régimes. Cette anatomie reste valable dans [le domaine 22](../../../../maths/22-temporality/temporality.md) ; elle n'oblige pas chaque opération à instancier les quatre composantes.

**Forme computationnelle privilégiée.** Un référentiel temporel pertinent et, selon le phénomène, une trajectoire d'états, un ordre d'événements, une fonction temporelle ou une famille d'évolutions. Un instant utilisable ne fournit pas à lui seul toute la géométrie de \(\mathcal T\) ; une trajectoire discrète n'est pas automatiquement différentiable. Les représentations de temps et les échelles sont choisies selon les opérations à effectuer, sans supposer une durée uniforme de formation des Cohortes ou des Générations.

**Fonctionnement.** Accéder aux états successifs, examiner leurs variations, évaluer une expression temporelle ou composer des évolutions lorsque leurs domaines coïncident. Les couplages et termes héréditaires exigent des opérandes supplémentaires. Un calendrier ou un horodatage est un support de repérage, non un calcul scientifique de distance temporelle.

**Contrats représentatifs.** `TLC-FC-22-TEMPORALITY-001` décrit les échelles ; `002` évalue la matrice temporelle brute avec les coordonnées et coefficients fournis ; `004` évalue un membre droit héréditaire à partir de termes scientifiques fournis, avec provenance de Mémoire ; `003` interdit la certification d'une distance sans géométrie suffisante. La matrice de la source ne possède pas de garantie générale de définition positive ; sa quatrième diagonale conserve la notation publiée.

**Exercice D0.** Une itération de Pratique, l'évolution d'une Compétence, une transmission à D3 et la progression de la Tradition peuvent être suivies à différentes échelles. Elles ne constituent ni des étapes obligatoires communes ni une Génération synchronisée.

**Décision V-T.** Le produit manipule des évolutions temporelles de formes diverses ; les constructions multi-échelles complètes sont sollicitées seulement par les fonctionnalités qui les requièrent.

## 3. Mémoire — histoires et influence opératoire du passé

**Nature.** La [Mémoire scientifique, domaine 23](../../../../maths/23-memory/memory.md), est construite autour d'un espace d'histoires admissibles \(\mathcal H\), de pondérations, de noyaux et d'opérateurs d'influence historique. Ce n'est pas une simple archive. L'intégrale collective sur les histoires n'est pas universellement calculable faute, notamment, de mesure construite sur l'espace de trajectoires.

**Forme computationnelle privilégiée.** Histoires exploitables et mécanismes mnésiques applicables : trajectoires, fonctions d'état accessibles dans le passé, supports persistants, noyaux, fonctions de pondération, agrégateurs et intégrateurs adaptés. Il ne s'agit pas d'imposer un `Memory` contenant obligatoirement `events` et `weights`. Selon l'opération, les états historiques peuvent être consultés, échantillonnés ou fournis directement par un provider.

**Fonctionnement.** Appliquer les opérateurs théoriques aux histoires admissibles et aux contributions requises, puis rendre leur résultat utilisable dans les activités suivantes. L'accès technique à un historique est distinct de l'exécution d'un opérateur mnésique scientifique. Aucun poids de rappel, seuil de légitimité ou noyau minimal ne sera déduit arbitrairement de simples dates.

**Contrats représentatifs.** `TLC-FC-23-MEMORY-001` examine l'admissibilité avec les preuves et la valeur du fonctionnel requises ; `004` calcule le noyau proposé lorsque les normes sont définies ; `003` agrège un résultat d'intégrale continue et des contributions événementielles **déjà fournies** ; `002` ne construit pas une mesure d'histoires à partir d'une simple collection ; `008` protège la revendication de stabilité.

**Raccord aux objets.** L'[Expérience vécue](../objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md) porte des contenus représentationnels intégrés et conservés, potentiellement distribués et non isolables. Elle peut avoir pour supports des poids, états, exemples mémorisés ou autres structures. Ces supports peuvent contribuer à des mécanismes de Mémoire ; ils ne sont pas, par simple stockage, l'opérateur mnésique ni toute la Tradition.

**Exercice D0.** D0 peut réutiliser un checkpoint ou des données antérieures pour poursuivre sa Pratique sans que le domaine 23 ait nécessairement été exécuté. Si une opération mnésique est invoquée ensuite, ses histoires, noyaux et contributions doivent satisfaire ses conditions propres.

**Mémoire implicite et explicite dans l'Imprégnation.** La [source du domaine 34, §4](../../../../maths/34-transmission-lifecycle/impregnation-phase.md) décrit deux dynamiques distinctes. Un contenu représentationnel peut contribuer au fonctionnement sans être explicitable individuellement ; une représentation accessible ou rappelable peut soutenir d'autres activités. Cette distinction de travail ne qualifie pas automatiquement les poids ou un checkpoint de mémoire implicite, ni un dataset, registre ou fichier de mémoire explicite. Préserver les opérandes, temporalités, références aux observations et conditions de rappel de chaque occurrence lorsque disponibles ; ne pas identifier les deux dynamiques au domaine 23 par le seul nom « mémoire ». Le terme de rappel explicite demeure non défini dans la source, et les notations d'observation de la mémoire implicite restent à distinguer. Ne pas fabriquer un opérateur de rappel, une conversion implicite-explicite ni un stockage scientifique obligatoire. Voir [le parcours d'Imprégnation, §7.2](../SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md).

**Décision V-M.** Mémoire = mécanisme scientifique opérant sur des histoires ; historique et supports = moyens potentiels, sans identité automatique.

## 4. Contexte — représentation générique de conditions évolutives

**Nature.** Le [domaine 24](../../../../maths/24-context/context.md) définit
\(\mathcal C=\mathcal C_{\mathrm{cultural}}\times\mathcal C_{\mathrm{social}}\times\mathcal C_{\mathrm{institutional}}\times\mathcal C_{\mathrm{material}}\times\mathcal C_{\mathrm{symbolic}}\).
Cette expression caractérise un **espace théorique**. L'objet de conception est le **contexte particulier**, sa représentation admissible et les opérations qui le mobilisent. Les cinq facteurs ne deviennent pas des champs publics obligatoires.

**Forme computationnelle privilégiée.** Un état de conditions contextuelles, éventuellement numérique, symbolique, relationnel, composé ou externe ; sa représentation peut être partielle. Lorsque toutes les conditions scientifiques sont établies, cet état peut être considéré dans l'espace \(\mathcal C\). Un ensemble de variables accessibles à l'application ne constitue pas, par lui-même, un contexte TL entièrement qualifié.

**Fonctionnement.** Conditionner les opérations TL, examiner les variations, utiliser des fonctions de sensibilité ou des mécanismes d'adaptation lorsque les gradients, espaces et opérandes exigés sont disponibles. L'opérateur théorique \(\mathcal A_{\mathrm{contexte}}(X,c)\) peut être mobilisé sans imposer une représentation informatique particulière de \(c\). Une structure symbolique peut convenir à des opérations non différentielles, sans offrir automatiquement les gradients nécessaires à d'autres.

**Contrats représentatifs.** `TLC-FC-24-CONTEXT-001` décrit la structure sans construire sa variété ; `002` représente ou évalue le tenseur brut ; `007` calcule l'expression d'adaptation uniquement avec les termes optimaux et dérivées fournis ; `003` interdit la certification d'une géodésique sans garanties. Une opération utilisant seulement un contexte pertinent ne doit pas déclencher `002`–`007` par défaut.

**Exercice D0.** Dans la Mission immobilière à Lubumbashi, des conditions de marché, de disponibilité des observations et de réalisation des Pratiques peuvent intervenir comme contexte. La superficie ou l'accès routier peuvent être des variables du travail, sans devenir automatiquement des coordonnées scientifiques de \(\mathcal C\). Passer de \(c_0\) à \(c_1\) peut justifier une adaptation sans imposer un changement de Mission.

**Décision V-C.** Privilégier la représentation d'un contexte pertinent et les opérateurs qui savent l'utiliser ; ne pas confondre l'espace produit de la théorie, un contexte local, des variables métier et des métadonnées d'environnement.

## 5. Culture — structure contextuelle active dans la transmission

**Nature.** La [Culture, domaine 25](../../../../maths/25-culture/culture.md), intervient par les composantes culturelle et symbolique du Contexte. La source ne fournit pas un espace d'état ou un opérateur culturel autonome universel. Elle décrit une influence sur la réception du Message, l'application des Principes, l'incarnation des Valeurs et la pratique des Compétences, ainsi que des exigences de fidélité et de plasticité.

**Forme computationnelle privilégiée.** Représentations des aspects culturels et symboliques effectivement pertinents pour des transmissions : conventions d'expression, structures symboliques, relations, contenus et moyens d'adaptation des formes. Une langue, une étiquette géographique ou un profil statique ne suffisent pas à établir une Culture scientifique ni ses effets.

**Fonctionnement.** Mobiliser des représentations culturelles contextualisées dans les transmissions et les adaptations autorisées ; distinguer une forme adaptable des éléments robustes lorsque les conditions et preuves existent. L'adaptation culturelle est traitée via l'autorité des mécanismes du Contexte, non par un second opérateur scientifique créé pour `tllib`.

**Contrats représentatifs.** `TLC-FC-25-CULTURE-001` et `002` sont descriptifs ; `004` délègue une évolution de poids au Contexte ; `006` délègue une adaptation avec conformité du provider et preuves de sensibilité/préservation ; `005` et `008` préservent les limites de classification et détection. Il n'existe pas de calcul numérique culturel autonome prescrit par ces inventaires.

**Exercice D0.** M0 peut exprimer un même Message par plusieurs Discours et adapter une Pratique selon les conditions de D0 et D1. Cette différence de support n'établit pas à elle seule un phénomène culturel ; il faut caractériser les facteurs et mécanismes correspondants.

**Décision V-Cu.** Culture = contribution structurante du milieu contextuel à la transmission, pas base de profils humains ni simulateur d'interprétations psychologiques.

## 6. Identité — structure scientifique d'état et de cohérence

**Nature.** Le [domaine 26](../../../../maths/26-identity/identity.md) décrit un espace identitaire associant état objectif, représentation et dimension métacognitive, avec une écriture pratique \((X,R)\). Il ne définit ni un identifiant d'instance de Disciple ni un format universel de poids neuronaux.

**Forme computationnelle privilégiée.** Représentations d'états scientifiques dans des espaces compatibles, éventuellement avec des fonctions de différence, norme, gradient, évolution ou couplage. Le couple \((X,R)\) est une structure mathématique pratique, pas un dictionnaire qui deviendrait identitaire parce que ses clés portent ces lettres. Des espaces symboliques ou autres ne sont utilisables dans un calcul géométrique que si l'opération correspondante est rigoureusement définie.

**Fonctionnement.** Calculer la cohérence, la dissonance ou certains membres droits de dynamiques à partir des états et opérations requises ; étudier des évolutions identitaires sans les inférer de la simple modification d'une ressource.

**Contrats représentatifs.** `TLC-FC-26-IDENTITY-001` décrit l'espace sans construire l'isomorphisme annoncé ; `002` évalue le coût de dissonance avec géométrie compatible fournie ; `004`–`005` traitent des membres droits sous conditions ; `007` et `009` ne prouvent pas une convergence ou bifurcation générale.

**Exercice D0.** Un changement de paramètres de modèle est observable. L'identité logicielle de D0 peut persister. L'état identitaire scientifique et ses variations doivent toutefois être caractérisés séparément ; ni les poids ni une métrique de prédiction ne fournissent d'office \(X\) et \(R\).

**Décision V-I.** Identité = structure d'état scientifique opérable dans son espace, distincte d'un ID logiciel, des ressources et des transformations techniques.

## 7. Réflexivité — processus de réexamen et d'autocorrection

**Nature.** La [Réflexivité, domaine 27](../../../../maths/27-reflexivity/reflexivity.md), décrit des mécanismes opératoires en relation avec l'Identité, et non une quatrième entité ou une simulation de conscience humaine. Elle n'est pas synonyme d'évaluation technique.

**Forme computationnelle privilégiée.** Processus et opérateurs sur des représentations identitaires admissibles : accès aux termes requis, examen de dissonance, calcul d'un membre droit de correction et, séparément, réalisation d'une intervention autorisée. Aucun champ `reflexive=true` ni méthode universelle `self_reflect()` ne suffit à lui attribuer un fonctionnement scientifique.

**Fonctionnement.** Les opérations peuvent produire des résultats calculés, sans que ceux-ci modifient automatiquement un état ni démontrent une diminution de dissonance. La gestion effective des modifications relève des responsabilités de continuation et de régulation déjà conçues dans les parties II et IV.

**Contrats représentatifs.** `TLC-FC-27-REFLEXIVITY-002` conserve **l'expression littérale avec signes positifs** ; `003` évalue le membre droit de l'autocorrection avec gradient négatif lorsque tous les termes sont fournis ; `009` signale leur contradiction interprétative et les lacunes du cycle de crise. Le développeur ne doit ni changer le signe silencieusement ni annoncer une correction réussie sans preuve.

**Exercice D0.** Une comparaison de RMSE peut motiver un nouvel examen de Pratique ; elle n'est pas en elle-même une opération réflexive TL. La Réflexivité scientifique exige les états, termes et conditions de son propre domaine.

**Décision V-R.** Réflexivité = processus mathématique et computationnel opératoire, distinct de l'état identitaire et de l'auto-évaluation ordinaire.

## 8. Finalité et téléologie — buts scientifiques évolutifs

**Nature.** Le [domaine 28](../../../../maths/28-finality-and-evolutionary-teleology/finality-and-evolutionary-teleology.md) décrit un espace de buts \(\mathcal F\), chaque but scientifique \(\mathcal G\) étant une région admissible de l'espace d'états \(\mathcal{TLS}\), avec priorité et contexte d'évolution. Le domaine étudie aussi réalisation, attracteurs, mise à jour des buts et préservation de l'essentiel.

**Forme computationnelle privilégiée.** Un but particulier caractérisé comme ensemble, région, expression de contraintes, prédicat d'appartenance ou autre représentation mathématique appropriée. Ces formes n'offrent pas nécessairement les mêmes capacités : connaître l'appartenance à \(\mathcal G\) ne fournit pas automatiquement une projection, une distance, un gradient ou une dynamique téléologique. Priorités et conditions d'évolution sont exploitées seulement lorsque leur définition est disponible.

**Fonctionnement.** Mobiliser les buts dans les opérations de réalisation, d'évolution et de préservation prescrites, avec des états et providers compatibles. \(\mathcal U\) est l'opérateur théorique de mise à jour, non une fonction générale à inventer pour toute liste d'objectifs.

**Contrats représentatifs.** `TLC-FC-28-FINALITY-AND-EVOLUTIONARY-TELEOLOGY-001` reste descriptif ; `003` calcule une expression de distance lorsque ses termes sont fournis ; `012` évalue le membre droit d'auto-finalisation conditionnel ; `006` garde non résolue la projection sur le noyau invariant ; `022` évalue exactement \(e^{-d_{\mathrm{réal}}}\) à partir d'une distance **fournie**, sans la fabriquer.

**Raccord à la Mission.** La [Mission](../MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md) \((E,P)\), ses formulations, les buts des travaux et les constructions téléologiques TL demeurent distincts. Un ensemble de coefficients compatibles avec la monotonie d'une régression est un objectif de travail dans l'espace des paramètres du modèle ; il n'est pas automatiquement un but \(\mathcal G\subset\mathcal{TLS}\).

**Décision V-F.** Finalité = structure de buts scientifiques et de leurs évolutions, non dictionnaire d'objectifs métiers ou simple fonction de perte. Une Mission ouverte ne requiert ni solution connue de M0 ni but final numérique figé.

## 9. Ce qui est la dimension, et ce qui n'en est qu'un support

| Dimension | Ce qui est scientifiquement recherché | Support ou observation insuffisant à lui seul |
| --- | --- | --- |
| Temporalité | Évolution caractérisée dans le référentiel et aux échelles applicables | Date, horodatage, numéro d'epoch |
| Mémoire | Histoires admissibles et mécanisme d'influence du passé | Journal d'événements, fichier, checkpoint |
| Contexte | Conditions contextuelles pertinentes et opérables | Vecteur de caractéristiques, géolocalisation, variables de régression |
| Culture | Influence contextuelle/culturelle caractérisée sur la transmission | Langue, pays, simple changement de format |
| Identité | États identitaires dans des espaces compatibles et leurs relations | ID de D0, poids, profil logiciel, score |
| Réflexivité | Processus opératoire d'examen/correction identitaire | Comparaison de deux métriques ou booléen |
| Finalité | Buts \(\mathcal G\) scientifiques dans l'espace concerné | Liste de tâches, RMSE cible, loss ou contrainte sur les poids |

**Décision V-04.** Ces supports peuvent être utiles et même essentiels à une implémentation. Leur insuffisance scientifique ne doit pas empêcher leur usage informatique licite, mais elle interdit de leur attribuer automatiquement une qualification TL.

## 10. Compatibilité, composition et effets : un même moteur scientifique

**Compatibilité d'opération.** Chaque fonctionnalité examine les propriétés mathématiques et techniques de ses propres opérandes : domaine, types, différentiabilité, géométrie, fonctions, preuves et providers nécessaires. Aucune conversion implicite entre états simplement parce qu'ils sont tous notés \(X\) dans plusieurs chapitres. Un contexte symbolique peut être disponible pour une activité sans fournir le gradient demandé par un opérateur particulier.

**Composition explicite.** Un résultat d'une fonctionnalité peut alimenter une autre si leurs espaces, signatures et préconditions sont compatibles. Une adaptation intermédiaire doit être explicite et justifiée. Le raccord théorique Temporalité–Mémoire, par exemple, n'établit pas automatiquement l'interchangeabilité entre le noyau à plusieurs arguments de `MEMORY-004` et le \(K(\tau-s)\) d'un flux temporel ; les inventaires préservent cette différence.

**Continuation.** Distinguer : résultat calculé ; modification réellement appliquée à une ressource, un objet ou une relation ; transformation scientifique constatée ; éventuel développement de Tradition. Chacun peut être repris par des activités suivantes selon ses conditions. Aucun résultat numérique n'entraîne une mutation TL automatique.

**Décisions V-05 à V-07.**
- **V-05 :** représentation ouverte, opérations exigeant uniquement les capacités qui leur sont nécessaires ;
- **V-06 :** composition explicite sans chaîne obligatoire `Temporalité → Mémoire → Contexte → Culture → Identité → Réflexivité → Finalité` ;
- **V-07 :** continuation des ressources et instances effectivement modifiées, avec qualification scientifique séparée.

Les fondations vérifiées du produit sont `FeatureRegistry`, `Invocation`, `ExecutionContext`, le registre de providers, les validateurs, `OpaqueValue` et les contrats partagés. `OpaqueValue` permet de transporter une représentation déclarée ; il ne l'interprète pas scientifiquement. `ScientificReference` désigne les sources scientifiques, **pas** l'identifiant d'un D0 vivant. Le runtime actuel ne constitue pas à lui seul le gestionnaire des instances évolutives proposé dans la [partie II](../relations/RELATIONS_30_CONCEPTION_PRE_IMPLEMENTATION.md).

**Décision V-08.** Réutiliser le moteur C++20, les providers explicites et la gestion des instances prévue ; pas de second moteur des dimensions, de base de données imposée, de nouvelle norme de sérialisation TL ni d'ordonnanceur global.

### Représentations multiples et niveaux d'abstraction — apport de la partie VI

La [Synthèse et intégration supérieure](../../../../maths/integration/synthesis-and-supreme-integration.md) étudie une hiérarchie de métamodèles, des passages entre niveaux et la compatibilité entre dimensions. **Décision V-10 — un système TL peut admettre plusieurs représentations et niveaux d'abstraction, reliés par des transformations explicites lorsque celles-ci sont définies. Leur cohérence doit être examinée sans imposer une représentation totale unique ni une hiérarchie informatique obligatoire.**

Une même activité ou un même système peut ainsi être examiné sous des représentations de Pratiques, de Compétences, de transformations et d'interactions entre dimensions. La coexistence de ces représentations ne les rend ni interchangeables ni exhaustives ; chaque passage doit respecter les espaces, conditions et opérations applicables. La hiérarchie théorique \(\mathcal M_0,\mathcal M_1,\ldots\) n'est **ni** une succession de Générations, **ni** une progression synchronisée des Disciples, **ni** une obligation de classes imbriquées dans `tllib`.

Les foncteurs adaptatifs, produits fibrés, métriques d'harmonie et théorèmes d'émergence de la partie VI restent sous l'autorité de leur source, avec ses réserves de construction et de preuve. Cette précision **n'ajoute aucune fonctionnalité scientifique exécutable**, aucun opérateur de conversion implicite et aucun second moteur d'intégration. Elle complète les décisions V-05 à V-08 sur la compatibilité, la composition explicite et la continuation.

## 11. Exercice de continuation : Mission immobilière à Lubumbashi

Une Mission ouverte \((E,P)\) concerne les parcelles pertinentes de Lubumbashi. M0, D0, D1 et D2 constituent le système TL avec la Communauté C0. P1 est le Principe de monotonie conditionnelle ; D0 réalise une Pratique de régression, et une ressource informatique fournit un modèle.

| Situation | Fait disponible | Usage permis | Conclusion interdite sans condition supplémentaire |
| --- | --- | --- | --- |
| À \(t_0\), contexte \(c_0\), D0 entraîne un modèle | Pratique réalisée, observations et version de ressource | Reprendre ces résultats dans une activité suivante | Une Compétence ou une Mémoire TL est acquise automatiquement |
| De nouvelles observations conduisent à \(c_1\) | Conditions et observations nouvelles | Adapter les activités si les moyens applicables existent | La Mission \((E,P)\) a nécessairement changé |
| Le modèle satisfait P1 sur un domaine examiné | Comportement technique caractérisé | Évaluer la conformité au domaine testé | D0 a intégré scientifiquement le Principe dans tous les contextes |
| D1 utilise une ressource partagée avec D0 | Modèle et version communs | Effectuer d'autres Pratiques et observations | D1 reçoit automatiquement les acquis de D0 |
| Un calcul de correction est produit | Résultat d'opération | Proposer puis éventuellement effectuer une intervention autorisée | L'état a été modifié du seul fait du calcul |
| Une contribution de D2 est proposée | Contenu et provenance identifiables | Examen, réutilisation et éventuelle reconnaissance | La contribution constitue déjà la Tradition |
| D0 transmet éventuellement à D3 | Nouveaux contenus, relations et activités | Continuer le système avec filiation si les conditions sont remplies | Création automatique d'une Génération reconnue |

Les sept dimensions peuvent intervenir à des moments différents. Ni leur présence ni l'exécution de chacune ne sont des étapes obligatoires. Les différences entre D0, D1 et D2, les relations coexistantes et la Mission ouverte sont préservées. Une réalisation de TL peut mobiliser plusieurs modèles ou paradigmes ; le cas affine reste une contre-épreuve de conception, non une limite du produit.

## 12. Disponibilité scientifique et frontières d'exécution

Les statuts concernent **les fonctionnalités TLC-FC**, pas une dimension entière ni la qualité de sa représentation générique.

| Domaine | Exemple d'expression calculable avec ses opérandes | Exemple conditionnel | Limite à conserver |
| --- | --- | --- | --- |
| 22 Temporalité | `TEMPORALITY-002` : matrice brute | `004` : flux héréditaire avec termes fournis | `003` : géométrie de distance non certifiée |
| 23 Mémoire | `MEMORY-004` : noyau proposé | `003` : agrégation avec intégrale et événements fournis | `002` : mesure des histoires non construite |
| 24 Contexte | `CONTEXT-002` : expression tensorielle brute | `007` : adaptation avec état optimal et gradient fournis | `003` : géodésique non certifiée |
| 25 Culture | Aucun calcul numérique culturel autonome | `006` : délégation au Contexte avec preuves | `005`/`008` : classification/détection non automatiques |
| 26 Identité | Expressions de dissonance et cohérence avec géométrie fournie | `002`, `004`–`005` : calculs sous conditions | `007`/`009` : pas de théorème certifié par un calcul |
| 27 Réflexivité | Formes littérales des membres droits | `003` : correction avec termes compatibles | `009` : contradiction de signes et cycle de crise |
| 28 Finalité | `022` : \(e^{-d_{\mathrm{réal}}}\) avec distance fournie | `003`/`012` : distances ou dynamiques avec providers | `006` : préservation du noyau non construite |

Les fonctions dites « calculables » ne sont pas nécessairement déjà implémentées dans le runtime : elles possèdent une forme contractuelle évaluable sous les conditions précisées. Les fonctionnalités structurelles ne deviennent pas exécutables parce que le système possède des données.

**Décision V-09.** Pas de nouvelles équations, normes, gradients, seuils, métriques ou opérateurs pour rendre artificiellement tous les domaines exécutables. Préserver leurs anomalies et développer progressivement les contrats effectivement applicables.

## 13. Vérifications d'acceptation à préparer (aucune exécutée)

| Test | Critère |
| --- | --- |
| V-T01 — contexte particulier | Une opération accepte une représentation pertinente de \(c\) sans exiger cinq champs |
| V-T02 — contexte partiel | Une représentation incomplète n'est pas certifiée élément complet de \(\mathcal C\) |
| V-T03 — temps particulier | Une activité peut être située sans construction de la géométrie multi-échelle |
| V-T04 — trajectoire | Une suite d'états ne fournit pas implicitement des dérivées continues |
| V-T05 — mémoire | Un historique ou checkpoint seul ne réalise pas `MEMORY-003` |
| V-T06 — noyau | `MEMORY-004` évalue sa formule avec normes et coefficients valides fournis |
| V-T07 — culture | Une adaptation ne devient scientifique que selon `CULTURE-006` et ses preuves |
| V-T08 — identité | ID, poids ou RMSE seuls ne suffisent pas à `IDENTITY-002` |
| V-T09 — réflexivité | Le calcul littéral `REFLEXIVITY-002` ne revendique pas une réduction démontrée de dissonance |
| V-T10 — finalité | Un but de paramètres ML n'est pas automatiquement une région de \(\mathcal{TLS}\) |
| V-T11 — distance de réalisation | `FINALITY-022` exploite \(d_{\mathrm{réal}}\) fourni sans remplacer sa définition |
| V-T12 — composition | Les opérations compatibles se composent explicitement ; incompatibilité détectée sans conversion fictive |
| V-T13 — continuation | D0 réutilise une ressource modifiée sans nouvelle identité scientifique automatique |
| V-T14 — partage | D0 et D1 peuvent utiliser une même ressource sans acquisition TL identique présumée |
| V-T15 — intervention | Calcul, mutation et effet constaté demeurent séparés |
| V-T16 — concurrence | Activités indépendantes simultanées, conflit de modification partagée détecté |
| V-T17 — provider externe | Issue indéterminée conciliée avant nouvelle tentative ; aucun réentraînement aveugle |
| V-T18 — transmission | Contribution ou transmission possible sans Génération ni fidélité proclamées sans preuve |

Les oracles propres à chaque TLC-FC demeurent l'autorité pour les tests scientifiques. Cette matrice prépare aussi des tests d'intégration du futur gestionnaire d'instances, elle ne certifie pas la théorie.

## 14. Décisions consolidées, non-décisions et suite de produit

**Retenues pour la conception :** V-01 à V-09, V-T, V-M, V-C, V-Cu, V-I, V-R et V-F. Elles se ramènent à quatre règles utilisables :

1. Représenter **l'élément générique pertinent** selon sa nature, plutôt que transcrire son anatomie théorique en champs obligatoires.
2. Exposer et réutiliser **les opérations scientifiques effectives** sur les représentations compatibles, sans simulation globale `TL(X) → Y` ni mécanisme humain fictif.
3. Permettre **l'évolution et la continuation** des ressources, objets, relations et activités sans confondre changement informatique, transformation TL, acquisition et Tradition.
4. Préserver **l'autorité des contrats** : calcul exact, exécution conditionnelle, description structurelle et résultat scientifiquement démontré sont des statuts distincts.

**Non-décisions :** aucune API C++/Python définitive ; pas de classe obligatoire par dimension, de représentation identique de tous les \(X\), de modèle universel de Contexte ou de Temporalité, de détecteur automatique de schèmes, de moteur autonome de Culture, de métacognition humaine simulée, de métrique de fidélité inventée, de nouveau système de persistance ou d'optimiseur téléologique universel.

**Travail restant au code :** raccorder les représentations et providers disponibles aux fonctionnalités réellement implémentées, choisir les interfaces minimales sans doubler le runtime, construire progressivement les responsabilités de gestion d'instances de la partie II, puis exécuter les tests contractuels et d'intégration. Les problèmes mathématiques non résolus restent localisés dans leurs contrats ; ils ne bloquent pas la constitution structurelle d'un système TL ni les activités qui ne les exigent pas.

**Conclusion.** La partie V décrit sept dimensions scientifiques complémentaires, dotées de natures computationnelles distinctes et articulables. Elle ne prescrit pas sept conteneurs ou sept étapes ; elle prépare un produit où des systèmes TL vivants peuvent représenter les conditions pertinentes, utiliser des opérateurs conformes, exploiter leurs résultats et poursuivre leurs transmissions. Il s'agit d'une conception consolidée, **pas** d'une implémentation ou d'une validation expérimentale.
