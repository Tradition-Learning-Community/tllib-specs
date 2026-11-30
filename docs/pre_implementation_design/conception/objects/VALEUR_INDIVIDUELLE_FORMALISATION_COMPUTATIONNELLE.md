# Valeur individuelle — caractérisation computationnelle de travail

> **Statut :** conception de pré-implémentation, non normative.
> **Date :** 30 novembre 2026.
> **Objet TL :** Valeur individuelle, définie mathématiquement sans désigner préalablement un porteur.
> **Nature retenue pour l'étude :** orientation axiologique ; représentation de travail par une expression évaluative ordonnée.
> **Portée :** nature mathématique et calculabilité d'une Valeur individuelle avant porteur, Pratique et attribution ; exemples existants comme contre-épreuves seulement.
> **Réalisation :** aucun apprentissage TL, test de conformité, contrat nouveau ni modification du runtime n'est établi par cette note.

## 1. Sources et frontière

1. [Mathématiques des Valeurs](../../../../maths/09-values/values.md) : orientation axiologique, priorisation, hiérarchie, cohérence, transmission, intégration, conditions et dynamique. La représentation théorique est multidimensionnelle.
2. [Mathématiques des Vertus](../../../../maths/10-virtues/virtues.md) : distinction entre orientation et disposition incarnée/développée.
3. Manuscrits scientifiques *Tradition Learning - main.pdf* et *TraditionLearning.pdf*, qui demeurent l'autorité théorique ; cette étude n'en remplace pas les formulations.
4. [Principe individuel](PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [Message individuel](MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [Capacité individuelle](CAPACITE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Compétence individuelle](COMPETENCE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Pratique et Expérience vécue](PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md).
5. [Vertu individuelle](VERTU_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md), étude complémentaire de pré-implémentation.

Les définitions, conditions d'existence, domaines, axiomes et relations de `maths/`, `registry/` et `handoff/` conservent leur autorité. **Nous ne construisons pas ici de nouvelle équation TL, d'échelle, de seuil, de métrique, de fonction de valeur universelle ou d'opérateur d'orientation.** Les caractérisations ci-dessous sont des propositions de représentation pour le développement, non des preuves de conformité scientifique.

## 2. Nature individuelle, indépendamment d'un porteur

> **Une Valeur individuelle désigne une orientation axiologique identifiable en elle-même, avant de rechercher si un Maître, un Disciple ou une Communauté la possède ou la manifeste.** Une orientation acquise chez D0 est une question d'attribution ultérieure, non une composante obligatoire de la définition de Val_i.

Le mot **individuelle** signifie qu'une Valeur particulière peut être étudiée distinctement des autres, sans postuler un porteur. Il n'implique ni qu'elle soit indivisible, ni qu'elle doive recevoir un nom intelligible par l'humain, ni que D0 ne porte qu'une seule Valeur.

**Plusieurs Valeurs individuelles peuvent coexister** chez D0, être compatibles, entrer en tension, être diversement mobilisées selon les situations, évoluer et participer à des transmissions. Leur hiérarchie ou leur importance éventuelle n'est pas postulée constante. Une Valeur candidate peut être proposée par un Maître avant d'être intégrée chez D0 ; la simple déclaration ne vaut pas attribution scientifique.

Une Valeur appartient **à l'unité d'apprentissage**, non automatiquement au réseau, au solveur, au modèle, à une fonction de coût, à une récompense ou à une ressource informatique. Une même ressource peut soutenir plusieurs unités sans leur donner des orientations identiques. Les représentations éventuellement numériques, symboliques, relationnelles ou distribuées sont des **supports ou manifestations possibles**, non la nature de la Valeur.

L'expression « orientation appréciative » ne suppose pas nécessairement une conscience, un sentiment, un choix verbal, un jugement moral humain ou une intention psychologique. Elle sert à désigner le rôle scientifique de l'objet dans une unité IA.

### 2.1. Distinctions à maintenir

| Notion | Nature dans notre conception | Ne pas confondre avec une Valeur |
| --- | --- | --- |
| Principe | Expression mathématique structurante qui peut guider ou cadrer | Une contrainte satisfaite n'est pas automatiquement une orientation intégrée |
| Message | Contenu que le Maître cherche à transmettre par un ou plusieurs Discours | Le Message n'est ni la préférence de D0 ni sa compréhension |
| Schème | Élément de ce que D0 découvre, interprète ou se représente d'un Message | Une corrélation apprise n'est pas en elle-même une Valeur |
| Capacité | Propriété opératoire potentielle de l'unité | Pouvoir réaliser une opération ne dit pas ce qu'elle privilégie |
| Compétence | Maîtrise opératoire actualisée, du côté du **faire** | Réussir une tâche ne révèle pas à soi seul une orientation |
| Vertu | Disposition développée et durable, du côté de l'**être** | Orientation et disposition ne sont ni synonymes ni toujours coïncidentes |
| Pratique | Moyen d'apprentissage configurable et réutilisable | L'algorithme ou le critère d'apprentissage n'est pas automatiquement la Valeur |
| Expérience vécue | Acquis intégrés et conservés dans le parcours | Une représentation mémorisée ne prouve pas une orientation scientifique |

**Message ≠ Discours ≠ schèmes du Disciple.** Une orientation peut intervenir dans le parcours de compréhension, mais n'en constitue ni le contenu transmis ni l'ensemble des acquis.

## 3. Nature mathématique de travail : expression axiologique ordonnée

### 3.1. Forme retenue pour une Valeur individuelle

Comme pour les Principes, la représentation individuelle recherchée est **une expression mathématique directement caractérisable**, et non la saisie du décuplet théorique. La famille de formes retenue est une **fonctionnelle ou application évaluative orientée**, éventuellement partielle :

\[
Val_i:\quad \nu_i:\mathcal X_i\longrightarrow L_i,\qquad (L_i,\preceq_i),
\]

ou \(\nu_i:\mathcal X_i\rightharpoonup L_i\) lorsque l'appréciation n'est pas définie partout.

- \(\mathcal X_i\) : domaine pertinent de qualités, situations, configurations, états ou trajectoires ;
- \(L_i\) : ensemble ordonné d'appréciations, éventuellement qualitatif, numérique ou partiellement ordonné ;
- \(\nu_i\) : expression de l'appréciation associée à l'orientation considérée ;
- \(\preceq_i\) : sens de cette appréciation, sans imposer une échelle universelle.

**Ce choix représente le versant évaluatif de l'orientation ; il n'identifie pas à lui seul toute la Valeur scientifique TL.** La signature d'une application ne suffit pas à distinguer une Valeur d'un score, d'une métrique de performance ou d'une fonction de perte. Cette distinction relève de sa signification axiologique et des conditions théoriques, qui demeurent applicables.

### 3.2. Expression individuelle : exemple purement mathématique

Si deux grandeurs numériques \(g_1,g_2\) sont définies sur \(\mathcal X\), une expression orientant l'appréciation vers leur rapprochement pourrait être :

\[
Val_k:\quad \nu_k(x)=-|g_1(x)-g_2(x)|,\qquad L_k=\mathbb R,
\]

avec l'ordre usuel. Elle est calculable quand les données et opérations le sont. **La formule seule n'établit aucune Valeur TL** : elle pourrait aussi servir de score ou de critère technique. Elle illustre le *type de représentation*, pas une loi universelle ni une définition de sincérité, endurance, souplesse ou d'une quelconque Valeur.

D'autres Valeurs individuelles peuvent exiger un ordre partiel, des appréciations non numériques, des conditions sur leur domaine ou une expression mathématique différente. Aucune correspondance obligatoire « une Valeur = une Pratique = un critère d'apprentissage » n'est admise.

### 3.3. Calculabilité et frontières

| Expression | Conclusion informatique |
| --- | --- |
| Application sur des domaines et opérations effectifs | Calculable sous ses préconditions |
| Application partielle ou ordre partiel | Évaluable seulement là où l'expression et la comparaison sont définies |
| Orientation qualitative sans interprétation calculatoire | Formalisable, mais calculabilité non établie |
| Expression liée à des ressources ou procédures opaques | Éventuellement exécutable par un moyen explicite, non par la seule notation |

Ne pas confondre **définition mathématique**, **évaluation de l'expression**, **intégration scientifique chez une unité** et **développement d'une Tradition**. Aucun seuil ni nouvelle échelle n'est ici inventé.

### 3.4. Rapport au décuplet théorique et à la Pratique

La représentation normative \(Val=(\mathcal P,\mathcal H,\mathcal W,\mathcal O,\mathcal I,\mathcal T,\mathcal C,\mathcal E,\mathcal A,\mathcal M)\), ses axiomes, conditions d'existence et relations, restent établis par [maths/09-values](../../../../maths/09-values/values.md). **La réduction intégrale du décuplet à \(\nu_i\) n'est ni postulée ni démontrée.** Le passage de la forme individuelle aux exigences scientifiques complètes reste un point de conformité à résoudre.

Algorithmes, opérations, configurations et critères techniques peuvent relever de la Pratique ; on ne décide pas pour autant que tout mécanisme lui appartient. L'orientation n'est pas automatiquement une loss, une récompense ou un hyperparamètre. Cette étude ne fixe ni classe, ni JSON, ni format d'API, ni opérateur scientifique nouveau.

## 4. Cinq régressions : contre-épreuves, non définitions de Valeurs

Nous reprenons **sans les modifier** les cinq exercices des études sur les Capacités et les Compétences. Les cinq Pratiques ci-dessous ne produisent pas chacune une Valeur par construction. **Les orientations Val1–Val5 sont des hypothèses de laboratoire, pas des formules individuelles arrêtées ni des qualités automatiquement TL.**

| Pratique | Relation de l'exercice | Éléments de compréhension de D0 à examiner |
| --- | --- | --- |
| P1 — prix | `f(x) = 2x + 1` | Ordre pertinent et domaine dans lequel il est justifié |
| P2 — quantité | `f(x) = 3x²`, `x ≥ 0` | Courbure et distinction d'une fluctuation parasite |
| P3 — coût distance/charge | `f(d,q) = 5 + 2d + 3q` | Contributions additives et limites de leur séparation |
| P4 — valeur aberrante | `f(x) = 2x + 1` avec observation perturbée | Relation conservée face à une observation réellement aberrante |
| P5 — consommation par régimes | `f(x) = 2` si `x < 5`, sinon `8` | Rupture réelle entre deux régimes |

### 4.1. Plusieurs Valeurs candidates, non obligatoires et non exclusives

| Repère d'étude | Orientation candidate | Manifestations à examiner dans les cinq exercices | Ne constitue pas à elle seule une Valeur |
| --- | --- | --- | --- |
| Val1 — cohérence structurelle | Privilégier les interprétations compatibles avec les relations pertinentes dans leur domaine | P1, P2, P3 ; éventuellement P4 | Imposer partout la monotonie, la courbure ou l'additivité |
| Val2 — pertinence des informations | Accorder davantage d'importance aux informations qui caractérisent le phénomène qu'à celles qui sont parasites | P1, P4, P5 | Fixer un poids ou supprimer automatiquement les valeurs extrêmes |
| Val3 — différenciation des phénomènes | Privilégier la conservation des différences justifiées entre effets ou régimes | P3, P5 ; éventuellement P2 | Séparer tous les effets même lorsqu'ils interagissent |
| Val4 — conservation justifiée | Privilégier le maintien d'acquis étayés lorsque les nouvelles observations ne les contredisent pas valablement | P1, P4, puis confrontation avec P5 | Refuser systématiquement de modifier une représentation |
| Val5 — révision justifiée | Accorder de l'importance aux informations qui imposent réellement une révision | P4 et P5, éventuellement P2 | Réagir à toutes les fluctuations comme à un changement réel |

**Val1 à Val5 sont des repères analytiques candidats**, pas cinq Valeurs reconnues chez D0 ni cinq catégories TL réutilisables. Ils peuvent se recouvrir, être distingués autrement, être présents simultanément ou être absents. Plusieurs Valeurs peuvent intervenir dans **une seule Pratique** ; une Valeur peut se manifester dans **plusieurs Pratiques**.

### 4.2. P4 et P5 : coexistence de Val4 et Val5

Pour P4, les observations de l'étude comportent `(1,3), (2,5), (3,7), (4,9), (5,50)`, la dernière étant **supposée aberrante** relativement à la relation sous-jacente `2x+1`. Une orientation vers la conservation justifiée pourrait contribuer à privilégier une interprétation qui ne se laisse pas déformer par cette seule observation.

Pour P5, la référence change réellement de `2` à `8` selon le régime. Une orientation vers la révision justifiée pourrait contribuer à privilégier la reconnaissance du changement au lieu de le lisser artificiellement.

**Le même D0 peut avoir besoin des deux orientations sans contradiction** : l'adéquation dépend de la situation et de ce qui est justifié. Il faut éviter de déduire l'existence de Val4 du seul emploi de Theil–Sen, ou de Val5 du seul emploi d'un arbre. Une Pratique imposée peut produire ces résultats sans orientation intégrée attribuable à D0.

La distinction Val4–Val5 reste **une hypothèse de séparation de Valeurs candidates**, pas un théorème : il est aussi possible qu'une autre caractérisation scientifique les rattache à une orientation plus générale.

## 5. Relations avec les schèmes, les huit objets et la Tradition

Les schèmes rendent compte de ce que D0 comprend et se représente d'un Message, selon les conditions de son apprentissage. Des observations peuvent porter des régularités à découvrir sans déjà fournir leurs représentations internes.

Les Valeurs peuvent contribuer à orienter l'interprétation, la priorisation et les activités de D0 **en relation avec** les Principes, Messages, Capacités, Compétences, Pratiques et Expériences vécues. Cela ne les transforme pas en septième métadonnée d'un schème ni en terme d'une fonction de perte commune à tous les objets.

Un Maître peut proposer des Discours et des Pratiques susceptibles de favoriser le développement d'une orientation. **Cela n'implique pas qu'il copie une Valeur acquise chez un Disciple.** Un Disciple peut développer ses propres orientations et contribuer à leur cultivation dans d'autres générations. La Communauté intervient selon ses relations et critères propres ; une hiérarchie de Valeurs n'est pas automatiquement une hiérarchie de personnes, de modèles ou de générations.

La Tradition demeure distincte d'une collection de Valeurs, de schèmes, de modèles ou de poids.

## 6. Implications pour `tllib` et vérifications futures

| Situation | Vérification à préparer, sans annoncer une exécution scientifique |
| --- | --- |
| Plusieurs Valeurs propres à D0 | Pouvoir les distinguer et relier selon les contrats sans imposer une « Valeur globale » unique |
| Valeur candidate fournie par un Maître | Ne pas la déclarer automatiquement intégrée chez le Disciple |
| Deux orientations compatibles ou en tension | Préserver la pluralité et les relations admissibles, sans arbitrage numérique inventé |
| Expression opaque ou non intelligible pour l'humain | Pouvoir représenter ou référencer le contenu sans paraphrase imposée |
| Une fonction de perte ou une politique numérique exprime une priorité | Ne pas assimiler automatiquement ce support à une Valeur scientifique |
| P4 robuste puis P5 sensible à une vraie rupture | Examiner séparément ce que les traitements font et ce qui est réellement attribuable à l'orientation de D0 |
| Valeur déclarée sans mécanisme d'exécution | Représentation seulement, sans prétention de guidage scientifique effectif |
| Transmission à une autre unité ou génération | Respecter les relations et preuves disponibles ; ne pas supposer de copie fidèle |

Les modalités exactes de représentation, de hiérarchisation, de vérification et de reconnaissance **restent à confronter** aux contrats concernés, y compris aux conditions scientifiques de `maths/09-values/`. Aucun nouveau test n'est exécuté ici.

## 7. Conclusion

**Nature scientifique :** une Valeur est une orientation axiologique, définissable indépendamment de son éventuel porteur.

**Représentation mathématique individuelle de travail :** expression évaluative ordonnée, généralement notée \(Val_i:\nu_i:\mathcal X_i\to L_i\), avec un ordre \(\preceq_i\) explicite ou associé, et une forme partielle lorsque pertinente. Ce choix est **un support formel privilégié** et non la définition exhaustive de la Valeur TL.

**Calculabilité :** conditionnelle aux domaines, types, opérations et règles de comparaison effectivement définis. Une expression symbolique peut rester non exécutable. Une appréciation calculée ne prouve pas qu'une Valeur a été développée ou intégrée.

**À vérifier :** correspondance scientifique avec le décuplet et les conditions de \`maths/09-values\` ; aptitude à représenter des orientations non numériques ou partiellement ordonnées sans les assimiler à des critères classiques d'apprentissage. Les cinq régressions et Val1–Val5 restent des exercices analytiques, non des preuves expérimentales.

Aucun contrat, mathématique normative, code ou test de conformité n'est modifié par cette note.
