# Valeur individuelle — caractérisation computationnelle de travail

> **Statut :** conception de pré-implémentation, non normative.
> **Date :** 29 novembre 2026.
> **Objet TL :** Valeur, considérée individuellement chez une unité d'apprentissage (D0).
> **Nature retenue pour l'étude :** orientation appréciative propre à l'unité, susceptible de contribuer à ce qu'elle privilégie, apprécie ou recherche dans les conditions scientifiques pertinentes.
> **Portée :** distinction avec Principe, Message, Compétence et Vertu ; examen de plusieurs Valeurs candidates sur cinq régressions déjà étudiées ; implications et limites pour `tllib`.
> **Réalisation :** aucun apprentissage TL, test de conformité, contrat nouveau ni modification du runtime n'est établi par cette note.

## 1. Sources et frontière

1. [Mathématiques des Valeurs](../../../maths/09-values/values.md) : orientation axiologique, priorisation, hiérarchie, cohérence, transmission, intégration, conditions et dynamique. La représentation théorique est multidimensionnelle.
2. [Mathématiques des Vertus](../../../maths/10-virtues/virtues.md) : distinction entre orientation et disposition incarnée/développée.
3. Manuscrits scientifiques *Tradition Learning - main.pdf* et *TraditionLearning.pdf*, qui demeurent l'autorité théorique ; cette étude n'en remplace pas les formulations.
4. [Principe individuel](PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [Message individuel](MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [Capacité individuelle](CAPACITE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Compétence individuelle](COMPETENCE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [Pratique et Expérience vécue](PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md).
5. [Vertu individuelle](VERTU_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md), étude complémentaire de pré-implémentation.

Les définitions, conditions d'existence, domaines, axiomes et relations de `maths/`, `registry/` et `handoff/` conservent leur autorité. **Nous ne construisons pas ici de nouvelle équation TL, d'échelle, de seuil, de métrique, de fonction de valeur universelle ou d'opérateur d'orientation.** Les caractérisations ci-dessous sont des propositions de représentation pour le développement, non des preuves de conformité scientifique.

## 2. Nature individuelle

> **Une Valeur individuelle est une orientation propre à une unité d'apprentissage, contribuant à ce qu'elle privilégie, apprécie ou recherche dans les situations pertinentes de son parcours, sans être réductible à un résultat, à un critère d'optimisation ou à une préférence ponctuelle.**

Le mot **individuelle** signifie qu'une Valeur précise peut être examinée comme une orientation identifiable de D0. Il n'implique ni qu'elle soit indivisible, ni qu'elle doive recevoir un nom intelligible par l'humain, ni que D0 ne porte qu'une seule Valeur.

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

## 3. Représentation computationnelle : raisonner sur une orientation, pas la réduire à un score

L'étude de la théorie mentionne notamment noyau, hiérarchie, influence contextuelle, intégration, cohérence et transmission. Pour `tllib`, les responsabilités informatiques envisageables sont :

- **Distinguer une Valeur individuelle** des autres Valeurs éventuelles de D0, sans lui imposer un nom naturel.
- **Préciser sa portée** : situations où l'orientation est pertinente, conditions connues et limites.
- **Permettre la référence à son contenu ou à son support**, qui peut être symbolique, numérique, structuré ou opaque.
- **Conserver les relations** autorisées avec d'autres Valeurs, les objets TL, les acteurs et la transmission.
- **Distinguer déclaration, proposition, mobilisation et intégration effectivement établies**, sans fabriquer d'état scientifique supplémentaire.
- **Étudier son influence** sur des appréciations, comparaisons ou priorisations effectivement observables, lorsque les moyens le permettent.

Ces responsabilités ne sont **ni six attributs obligatoires, ni une nouvelle signature d'API, ni un modèle mathématique de remplacement**. La représentation théorique des Valeurs en dix composantes demeure la source scientifique ; aucune équivalence avec une structure informatique simplifiée n'est ici démontrée. **Point de conformité à vérifier :** la théorie mentionne notamment une articulation explicite de la Valeur au sein de la Tradition, ainsi que des conditions d'exemplification, de cultivation et de reconnaissance. Ne pas exiger une étiquette humaine dans l'interface de développement **ne dispense pas** de ces conditions scientifiques ; la représentation non verbale qui pourrait les satisfaire reste à établir par les contrats applicables.

L'évaluation peut examiner des appréciations ou priorisations **dans une portée définie**. Une seule décision, une seule récompense, un coefficient positif, la réduction d'une loss ou un changement d'hyperparamètre ne prouve pas l'existence d'une Valeur individuelle. Les mesures, lorsqu'elles sont applicables, doivent provenir de la théorie et des contrats ou être clairement qualifiées d'expérimentales.

## 4. Une unité D0, cinq régressions, plusieurs orientations candidates

Nous reprenons **sans les modifier** les cinq exercices des études sur les Capacités et les Compétences. Les cinq Pratiques ci-dessous ne produisent pas chacune une Valeur par construction.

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

Un Maître peut proposer ou transmettre une orientation qu'il ne maîtrise pas entièrement. Un Disciple peut l'interpréter différemment, développer d'autres Valeurs candidates et contribuer à leur transmission. La Communauté intervient selon ses relations et critères propres ; une hiérarchie de Valeurs n'est pas automatiquement une hiérarchie de personnes, de modèles ou de générations.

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

**Nature retenue pour la conception : une Valeur individuelle est une orientation propre à l'unité d'apprentissage, pouvant influencer ce qu'elle privilégie, apprécie ou recherche dans une portée pertinente.**

Elle ne se réduit ni à un Principe mathématique, ni à une préférence ponctuelle, ni à une fonction de coût, ni à la Compétence de réussir une tâche. D0 peut présenter **plusieurs Valeurs**, qui peuvent se manifester dans plusieurs Pratiques sans correspondance un-à-un.

**Ce qui est acquis dans cette note :** la distinction de nature et des cas candidats à éprouver.

**Ce qui n'est pas acquis :** l'existence scientifique de Val1–Val5 chez D0, leur indépendance mutuelle, les mesures d'orientation et les bénéfices TL sur des données rares. Aucun contrat, code ou test de conformité n'est modifié.
