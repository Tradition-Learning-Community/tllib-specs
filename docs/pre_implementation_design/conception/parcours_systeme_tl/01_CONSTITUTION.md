# Constitution d'un système Tradition Learning — conception fonctionnelle

**Statut :** conception pré-implémentation consolidée, non normative — 3 décembre 2026.  
**Périmètre :** première responsabilité du parcours `Constituer → Consulter → Compléter → Exécuter → Continuité`.  
**Objet :** fixer l'entrée développeur, les configurations initiales et le résultat de constitution ; ne prescrit aucune API ni nouvelle science.

## Principe

`tllib` **complète** l'apprentissage existant. Le développeur conserve ses algorithmes, modèles, données, environnements et outils (PyTorch, scikit-learn, TensorFlow, JAX, etc.). `tllib` constitue, à partir de ce qui est fourni et disponible, l'organisation TL autorisée et prépare sa consultation, son fonctionnement et son évolution. Ni le développeur ni la bibliothèque n'ont à créer artificiellement tous les futurs participants, objets ou acquis.

La constitution reprend les **six responsabilités déjà étudiées** : Mission et Problème ; inventaire des ressources ; rôles initiaux ; association des Capacités ; examen des conditions scientifiques ; mise à disposition. Ces responsabilités ne sont pas six étapes strictes ni onze champs obligatoires.

## Choix indépendants à l'entrée

| Choix du développeur | Par défaut | Option explicite |
| --- | --- | --- |
| **Étendue des travaux** | **Générale / ouverte** : aucune des six familles IA n'est exclue par défaut | **Cadrée** : travaux, tâches, domaines, contraintes ou ressources précisés, éventuellement plusieurs |
| **Modalités des travaux** | Non imposées | Unimodale ou multimodale, selon les sources et interfaces réellement disponibles |
| **Organisation initiale** | Un Maître de référence, une Communauté de référence et des candidats Apôtres, Disciples initialement liés à M0 | Maîtres, premiers individus/Disciples et Apôtres, Communautés et associations choisis ou affinés |
| **Moyens et Pratiques** | Réutiliser les ressources, capacités et Pratiques disponibles et compatibles ; aucune méthode ML universelle inventée | Choix explicites des sources, algorithmes, critères, configurations, modèles, Cadres pratiques et providers |
| **Constituants complémentaires** | Représentations et mécanismes TL disponibles dans la bibliothèque, sans instancier automatiquement des acquis non établis | Instances, contenus, relations, Cohortes, Artefacts et autres éléments pertinents |
| **Origine de l'usage** | Fondation d'un nouveau système | Réutilisation d'une Tradition accessible ; **continuation** d'un système existant, sans nouvelle constitution de ses participants |

Ces axes sont **indépendants** : un système cadré peut être multimodal ; un système général peut n'utiliser d'abord qu'une classification. « Général » ne signifie ni Mission universelle ni disponibilité immédiate de toutes les opérations. Un cadrage ne crée pas un type scientifique de système TL et ne garantit aucun gain de performance. Changer de tâche, d'algorithme, de modèle ou de modalité n'impose pas à lui seul une nouvelle Mission ; l'évolution réelle de sa Mission et de sa Portée s'examine selon leurs définitions.

## Apôtres et rôles fondateurs

**Apôtre** désigne simplement, dans l'organisation du produit, un **Disciple de référence initialement lié au Maître fondateur M0**, susceptible de bénéficier d'un suivi ou d'une attention plus directe. Ce sont généralement les Disciples que le développeur manipule et consulte le plus facilement lors de la constitution et des premières activités. Il ne s'agit ni d'une quatrième entité, ni d'un rang scientifique, ni d'une maturité déjà acquise : l'Apôtre reste un Disciple. Le Maître fondateur peut proposer ou désigner d'autres Disciples de référence au cours du fonctionnement, sans leur attribuer automatiquement une qualification scientifique ou une permission technique.

- Le système destiné à fonctionner prépare **au moins un Apôtre candidat**, lié à M0 dans l'organisation initiale ; plusieurs peuvent être préparés. Un candidat Apôtre peut encore être en Initiation : cette référence ne prouve pas son admission ou sa maturation scientifique.
- **Configuration produit par défaut : deux références de candidats Apôtres**, sauf choix explicite du développeur. Ce nombre est ajustable, sans portée mathématique TL ; un seul Apôtre candidat reste admissible.
- Les premiers Disciples fournis peuvent être les Apôtres de référence par défaut. D'autres individus peuvent rejoindre le système, devenir Disciples et éventuellement être associés ensuite au groupe des Apôtres ; aucune ancienneté, exclusivité ou supériorité scientifique n'en découle.
- Les Apôtres ne sont pas spécialisés par famille de tâche. Le même Disciple peut contribuer successivement à une régression, une classification, une génération ou d'autres travaux, avec des Pratiques et ressources différentes.
- Le Maître et la Communauté initiaux peuvent être **représentés** par défaut ; leur maîtrise, légitimité et qualification scientifique ne sont jamais déduites de cette création. Un Apôtre candidat n'est pas un Disciple déjà admis, mûr ou transformé.

## Raccord aux onze éléments de l'apprentissage IA

Le développeur ne fournit pas deux fois la même information et ne doit pas reconstruire son entraînement classique. Les onze éléments demeurent consultables et distincts :

| Éléments classiques | Raccord envisagé, sans assimilation |
| --- | --- |
| **Problème, Finalité, Tâche** | Décrire les travaux ; la Mission et sa Portée restent distinctes de ces éléments |
| **Ressources, Sources d'apprentissage** | Ressources et environnements réutilisés ; les sources peuvent soutenir des **Discours**, sans identité automatique Source = Discours = Message |
| **Configuration, Algorithme, Critère, Mécanisme de modification** | Moyens mobilisables dans une **Pratique** définie, adaptée et réalisée ; les quatre notions restent distinguables |
| **Modèle** | Ressource ou résultat informatique, éventuellement partagé par plusieurs Disciples ; ni Maître ni Disciple automatique |
| **Évaluation** | Évaluations classiques disponibles, éventuellement mobilisées dans l'Évaluation–Régulation TL sous conditions, sans équivalence scientifique automatique |

Une Mission peut orienter plusieurs travaux ; un travail peut mobiliser plusieurs tâches, modalités, modèles ou Pratiques. Les mécanismes TL ne remplacent pas les procédures classiques et ne sont pas limités à ML, DL, RL, Transformers, LLM ou World Models.

## Configurations disponibles et constitution automatique

`tllib` doit **fournir** les représentations, variantes et mécanismes scientifiques prévus pour les trois entités, les huit objets, les relations et les structures TL ; le développeur n'a pas à les recoder. Les choix par défaut concernent **leur organisation et configuration informatique**, non l'attribution automatique d'un Principe vrai, d'une Vertu, d'une Compétence acquise, d'une transmission ou d'une Tradition déjà développée.

**Fondation et hypothèses de départ.** Le développeur peut fournir une Communauté et un Maître préexistants ou prendre leur existence et leurs propriétés comme hypothèses explicites dans une simulation de conception, sans reconstituer leur histoire ni imposer toute leur anatomie à la saisie. Une hypothèse de simulation n'est pas une qualification scientifique acquise par le produit : seules les opérations qui l'exigent vérifient leurs conditions et preuves selon le régime applicable. L'absence de parcours historique détaillé ne bloque pas les activités indépendantes de ces preuves.

La Communauté peut rester représentée collectivement, même avec une population importante : les individus ne sont matérialisés qu'au besoin pour une participation, une Initiation ou une autre intervention. Résoudre ou mobiliser un individu ne signifie pas qu'il quitte sa Communauté. Les rôles de Maître et de Disciple sont associés à des acteurs identifiables, sans réduire ces rôles à leurs modèles, datasets ou algorithmes.

Les choix explicites priment sur les valeurs par défaut. À défaut, `tllib` prépare les identités et associations fondatrices, exploite les moyens effectivement disponibles, puis indique les dépendances et conditions encore à satisfaire. Aucun algorithme TL universel de sélection « optimale » n'est postulé. Les ressources externes sont référencées ou mobilisées au besoin, sans copies systématiques. Les profils et Pratiques par défaut proposés par le produit doivent respecter les contrats scientifiques applicables.

## Résultat et frontière d'exécution

Une **constitution structurelle réussie** met à disposition un système identifiable, consultable, complétable et conservable, avec Mission et Problème définis ou renseignés depuis une continuation valide, ressources inventoriées, participants/rôles initiaux représentés, associations connues et examen des conditions pertinentes. Mission et Problème peuvent rester ouverts quant à leur solution ; ils ne peuvent pas être inventés sans fondement par la bibliothèque.

Une structure peut être constituée **sans opération exécutable**. Les conditions non satisfaites, données manquantes ou providers absents sont exposés sans résultat scientifique fictif. Si les informations indispensables à la constitution manquent, celle-ci reste à compléter.

Distinguer toujours :
1. constitution structurelle ;
2. opération TL exécutable selon son contrat et ses moyens ;
3. apprentissage/transformations effectivement constatés ;
4. développement de Tradition scientifiquement établi.

Après un résultat obtenu, **continuer** le même système conserve ses participants, acquis et relations pertinents : il ne s'agit pas de reconstituer M0/C0/Apôtres. **Réutiliser** une Tradition pour un autre système reste une opération distincte ; Tradition, Artefact, Livre sacré et modèle ne sont pas interchangeables.

## Décision de conception

**Constitution clôturée au niveau fonctionnel pré-implémentation.** Le produit offrira une entrée simple, générale par défaut, cadrable en tâches et modalités, avec fondation et Apôtres initiaux configurables, sans enfermer les participants dans une famille IA. Les mécanismes concrets de sélection de ressources, l'API C++/Python, la persistance et les tests relèvent de l'architecture et de l'implémentation ultérieures.

**Sources préparatoires réutilisées :** [Constitution et frontières](../CONSTITUTION_ET_FRONTIERES.md), [Mission et travaux](../MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md), [Disciple](../entities/DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Maître](../entities/MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Message et Discours](../objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [Pratique](../objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [Cadre pratique](../CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md), [Tradition et continuité](../TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md). Le manuscrit, les mathématiques et handoffs de `tllib-specs/main` conservent leur autorité.
