# Cadre pratique — conception pré-implémentation

**Statut :** conception générale consolidée, non normative.
**Date :** 2 décembre 2026.
**Périmètre :** environnement effectif des Pratiques, composition, identité, accès collectif, formation, provenance et exploitation par cadre.

## 1. Fondement scientifique

Le manuscrit développé `TraditionLearning.pdf`, §16.2.1 (pp. 601–602 imprimées), définit le Cadre pratique comme l'environnement concret dans lequel la Tradition est pratiquée et transmise :

$$CP=(L,R,D,C,T,I,E,S,A,P,M,V).$$

Le §16.2.2 précise les fonctions de l'immersion ; le §16.2.3 pose la condition d'authenticité des défis. Les [mathématiques de la Pratique](../../../maths/13-practice/practice.md), §§3–5, font du CP une condition de situativité, d'articulation et d'adéquation au domaine de validité de la Pratique. Les [mathématiques de l'Imprégnation](../../../maths/34-transmission-lifecycle/impregnation-phase.md), §1, traitent immersion et authenticité environnementale. Le CP n'est donc pas limité à une phase du parcours.

Le présent document développe leur représentation et leur exploitation informatique, sans modifier les définitions, contrats ou conditions scientifiques. Il complète [Pratique et Expérience vécue](objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [Constitution](CONSTITUTION_ET_FRONTIERES.md), [Parcours D0](SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [Dimensions complémentaires](dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md), [Communauté](entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md), [Cohortes et Cascades](structures/README.md), [Artefacts et Livre sacré](ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md) et [efficacité des ressources](FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md).

## 2. Nature et pertinence computationnelle

**CP-01 — Réutiliser les moyens existants de l'apprentissage IA classique.** Un apprentissage sans TL dispose déjà de ressources, tâches, conditions et moyens d'interaction qui peuvent soutenir un CP. En régression ou classification : données, fonctions, moyens de calcul, conditions d'entraînement et problèmes ; en RL : environnement, observations, actions et situations ; en génération : corpus, représentations et tâches ; en SciML : domaine de calcul, données, contraintes et solveurs. Ces moyens ne constituent pas automatiquement un CP scientifiquement qualifié. TL ne demande pas un nouvel environnement informatique à chaque apprentissage.

La définition computationnelle de travail est celle d'une **composition identifiable, partageable et évolutive des ressources, environnements, défis et conditions dans lesquels les participants d'un système TL réalisent leurs Pratiques**. Cette composition sert également de point d'accès collectif aux activités, participants et productions qui lui sont associés.

| Concept | Distinction |
| --- | --- |
| Mission et Problème | Entreprise poursuivie et question à résoudre ; le CP fournit les conditions concrètes des travaux |
| Pratique | Activité d'apprentissage définie, adaptée et réalisée ; le CP est le cadre où elle se déroule |
| Ressource | Moyen mobilisable ; un CP peut organiser plusieurs ressources |
| Contexte | Conditions contextuelles pertinentes ; composante du CP, non synonyme du tout |
| Environnement numérique | Support possible du CP, non équivalent nécessairement complet |
| Cohorte | Regroupement de Disciples ; un CP peut accueillir plusieurs Cohortes |
| Génération | Filiation ; un même CP peut accueillir plusieurs générations |
| Communauté | Entité fondamentale ; un CP n'est pas une nouvelle Communauté ou instance d'autorité |
| Tradition | Héritage vivant ; le CP contribue à son développement sans s'y substituer |

**CP-02 — Composer plutôt que réimplémenter.** La représentation informatique privilégie des références, vues et associations vers les moyens existants. Les douze composantes théoriques conservent leur sens ; elles ne sont pas douze modules, classes ou arguments obligatoires.

| Composante source | Supports et raccords possibles (non équivalences automatiques) |
| --- | --- |
| L — Lieux | Environnements numériques, physiques ou virtuels, espaces de travail et d'interaction |
| R — Ressources | Données, modèles, fonctions, moyens matériels, participants et Artefacts mobilisables |
| D — Défis | Situations, exercices et sous-problèmes accessibles ; pas une nouvelle Mission par défi |
| C — Contexte | États et conditions contextuels selon le design du domaine 24 |
| T — Temporalité | Conditions temporelles, disponibilité, cycles et temporalité scientifique applicable |
| I — Interface | Moyens d'observation, d'action et d'interaction, API ou ressources multimodales |
| E — Écologie | Organisation concrète des conditions d'apprentissage, soutien, adaptation et renouvellement |
| S — Sécurité | Conditions et protections pertinentes ; ne pas assimiler toute sécurité scientifique à la seule sécurité informatique |
| A — Accès | Possibilités et conditions d'accès aux lieux, ressources et activités, évolutives |
| P — Régulation | Processus existants de régulation ; ne pas créer un second moteur ER |
| M — Motivation | Mécanismes contextuels prévus par la source lorsque définis et mobilisables ; pas d'assimilation automatique à une récompense ML |
| V — Valeurs | Valeurs incarnées dans les conditions et activités du cadre, non simples étiquettes de configuration |

Les symboles sont locaux à cette définition : P désigne ici la régulation, et M la motivation ; ils ne deviennent pas automatiquement le Principe ou le Message d'autres domaines. Une représentation partielle permet les activités dont les conditions sont effectivement réunies ; elle ne certifie pas les douze composantes ni l'adéquation scientifique du CP.

## 3. Identité, constitution et évolution

**CP-03 — Donner une identité au cadre composé.** Les deux modes examinés (structure définie explicitement et composition à partir d'éléments existants) sont complémentaires. Le CP peut être identifié par une référence stable, avec ses associations et conditions évolutives. Un changement de ressource ou de configuration n'exige pas nécessairement un nouveau cadre. Conserver la situation effectivement mobilisée lorsque nécessaire à la provenance et à la reproductibilité, sans dupliquer systématiquement les ressources.

**CP-04 — Partager un cadre entre participants et Pratiques.** Plusieurs Pratiques peuvent se dérouler dans le même CP ; une même définition de Pratique peut être réalisée dans plusieurs CP. Un Disciple peut fréquenter plusieurs cadres, simultanément ou successivement selon les conditions. L'association ne crée ni filiation ni maîtrise automatique.

**CP-05 — Permettre plusieurs CP dans le même système TL.** Des cadres peuvent partager des ressources et participants, se spécialiser, se recouvrir ou évoluer. Ils ne sont pas nécessairement des partitions disjointes, des phases, des Cohortes ou des branches. Une application peut héberger plusieurs systèmes TL ; l'utilisation d'une même ressource ou d'un même environnement n'en établit pas la fusion.

**CP-06 — Constitution explicite, composée et dynamique.** Le développeur peut fournir un cadre particulier ou les ressources et conditions permettant de le constituer. Le système organise les associations autorisées à partir des informations disponibles ; Maîtres et Disciples peuvent mobiliser ou enrichir les cadres par leurs activités, nouveaux défis, ressources et contributions. Le CP peut préexister à une activité, et son évolution accompagne le fonctionnement du système. La constitution n'invente ni conditions manquantes, ni participant, ni qualification scientifique.

**CP-07 — Pas de saisie exhaustive obligatoire.** Les références peuvent être héritées des ressources et conditions du système ou fournies spécifiquement pour le CP. Les composantes pertinentes restent consultables lorsque connues ; les conditions exigées par une opération scientifique doivent être établies avant cette opération. Une définition de CP ne prouve ni l'exécution d'une Pratique, ni un apprentissage constaté, ni un développement de Tradition.

## 4. Le cadre comme unité d'organisation, d'accès et de provenance

**CP-10 — Regrouper par cadre sans réduire la formation à l'individu.** Dans les traditions humaines, une église d'un quartier, une académie ou un lieu de formation peut accueillir des participants successifs, soutenir plusieurs activités et produire des contributions reconnaissables par leur provenance. Le CP permet une organisation analogue des travaux IA. Une identité de cadre permet d'accéder aux ressources, activités, participants associés et Artefacts produits dans ce cadre, sans examiner d'abord tous les Disciples du système.

Distinguer les liens suivants lorsqu'ils sont connus :

| Lien | Signification |
| --- | --- |
| Participant — CP | Fréquentation, association ou participation effective selon les faits disponibles ; éventuellement datée |
| Pratique — CP | Cadre de définition, de mise à disposition ou de réalisation effective ; distinguer ces faits |
| Ressource — CP | Ressource mobilisable, conditions d'accès et éventuelle utilisation |
| Artefact — CP | Provenance de la production ou cadre où elle est accessible/exploitée ; ces deux relations ne se confondent pas |
| Résultat / évaluation — CP | Conditions du travail ou de l'examen, avec sujet et portée conservés |

Ces associations peuvent utiliser les identités, événements, activités et relations déjà représentés dans le produit. Ce ne sont pas cinq nouvelles relations scientifiques normatives. Dire qu'un Disciple est issu de CP1 signifie une formation ou participation effectivement établie ; une simple inscription ou autorisation d'accès ne la démontre pas. Un Artefact issu de CP1 garde au moins un auteur ; le CP n'est pas son auteur. Une production collective peut avoir plusieurs cadres de provenance.

**CP-11 — Mobilisation collective et ciblée.** Le cadre peut être utilisé comme point d'entrée pour :
- trouver les ressources, Discours, Artefacts et activités pertinents ;
- rendre un contenu disponible à plusieurs participants selon leurs conditions d'accès ;
- orienter un Disciple vers une activité, un cadre ou des participants expérimentés ;
- partager une configuration ou une ressource sans la recopier pour chaque Disciple ;
- retrouver les travaux et productions d'un cadre pour les réutiliser, les comparer ou les approfondir.

L'accès collectif n'implique ni que chaque participant reçoit ou assimile le contenu, ni qu'une opération scientifique individuelle puisse être remplacée par un calcul agrégé. Une comparaison entre cadres peut servir à une analyse des conditions et résultats des travaux ; ne pas en déduire un classement universel, un score collectif inventé ou des acquis individuels. Les opérations qui exigent un Disciple, ses opérandes ou une validation communautaire gardent cette exigence.

## 5. Exemple de design — Mission immobilière

Dans un système qui dispose initialement de 1 000 observations, plusieurs unités d'apprentissage peuvent travailler sur un modèle commun, sans modèle par Disciple obligatoire. Les cadres suivants sont des organisations possibles, non des domaines imposés :

| CP | Travaux et ressources accessibles | Productions possibles |
| --- | --- | --- |
| CP1 | Superficie, forme, dimensions ; observations et investigations correspondantes | Artefacts numériques portant des relations géométriques acquises |
| CP2 | Accès routier, localisation, infrastructures ; situations et investigations pertinentes | Artefacts numériques de relations d'accessibilité |
| CP3 | Marché, variation temporelle et contextes ; sources et situations pertinentes | Artefacts de relations économiques et temporelles |

D0 peut apprendre dans CP1 puis fréquenter CP2 ; D1 peut travailler simultanément dans CP2 et CP3. Plusieurs participants de CP2 peuvent produire un Artefact A1 contenant des arrays de relations acquises. Lorsqu'un autre Disciple doit approfondir l'accès routier, il peut accéder à CP2 pour y mobiliser un Discours issu d'A1, une Pratique, des observations ou l'appui d'un participant expérimenté. Un Artefact peut être utilisé hors de son cadre d'origine. Les auteurs et la provenance demeurent consultables ; la mise à disposition dans un cadre ne constitue pas une validation ou une intégration au Livre sacré.

Le passage par CP2 ne signifie pas qu'il faut concaténer toutes ses données, exécuter toutes ses Pratiques ou copier son modèle. L'exemple est valable pour d'autres familles d'apprentissage et modalités.

## 6. Représentation et responsabilités du produit

La réalisation privilégiée est une composition identifiable de références. Un CP minimal peut réutiliser un environnement existant et quelques associations. Les accès par cadre peuvent être des vues ou index sur les mêmes objets, sans créer de registre scientifique concurrent. Exemple de responsabilités en pseudocode, non API existante :

```python
cp = system.define_practical_framework(
    resources=resources,
    challenges=challenges,
    context=context
)
# Lier une réalisation de Pratique au cadre pertinent.
practice.use(cp)
# Résoudre les contenus et activités accessibles selon le besoin.
artifacts = cp.artifacts
participants = cp.disciples
```

Les propriétés illustrées ne supposent pas que le CP possède toutes les ressources ou tous les Disciples. Une vue de provenance et une vue d'accès peuvent sélectionner des ensembles différents. Une relation peut être ajoutée ou retirée selon les faits et décisions connus. La résolution peut être paresseuse et les sélections exploitées dans les Pratiques ordinaires. Ne pas exiger un moteur de recherche spécialisé ; un ensemble de références et des index ordinaires suffisent au premier cas.

**CP-09 — Architecture légère.** Moteur scientifique C++20 unique, API C++/Python, runtime, interopérabilité numérique et providers explicites ; pas de moteur d'apprentissage, gestionnaire de ressources, ordonnanceur ou moteur d'évaluation propre au CP. Le cadre ne devient pas une unité physique d'exécution ou de parallélisation obligatoire. Les droits, durées de vie et conditions de concurrence des ressources partagées restent applicables. Le format exact des types, vues, identifiants et persistence sera décidé dans l'architecture détaillée.

## 7. Authenticité, adéquation et frontières contractuelles

**CP-08 — Préserver les conditions scientifiques.** Le §16.2.3 du manuscrit exige des défis suffisamment proches de situations réelles :

$$\forall d\in D,\ \exists s\in S_{\mathrm{real}}:\ d_{CP}(d,s)<\delta_{\mathrm{authentic}}(t).$$

La [source mathématique d'Imprégnation](../../../maths/34-transmission-lifecycle/impregnation-phase.md) donne la mesure $\delta_{\mathrm{auth}}=\max_d\min_s d_{\mathcal C_P}(d,s)$, avec exigence de seuil et de décroissance. Préserver les notations et portées locales, notamment $\mathcal C_P$ employé comme communauté de pratique dans l'opérateur d'immersion. Ne pas identifier tous les symboles homonymes automatiquement.

Une simulation, des données synthétiques ou un environnement virtuel peuvent être des moyens computationnels de Pratique ; leur présence ne démontre pas l'authenticité requise par la source, laquelle insiste sur les situations réelles. Un exercice synthétique ne permet pas, à lui seul, d'affirmer le transfert au marché réel. La validité des Pratiques reste conditionnée par les sources du domaine 13.

| Contrat | Raccord |
| --- | --- |
| 34-037 | Descripteur de l'immersion, structurel, moyens externes requis |
| 34-038 | Garde de la contradiction de l'approximation vers zéro, structurelle |
| [34-039](../../../handoff/features/TLC-FC-34-TRANSMISSION-LIFECYCLE-039/contract.json) | Mesure d'authenticité environnementale conditionnellement exécutable ; ensembles, distance et sémantique de seuil fournis |
| 34-040 | Descripteur des modalités d'exposition et de la trace d'observation, structurel |

Le [registre du domaine 34](../../../registry/domain-finalization/transmission-lifecycle/feature-status.yaml) conserve ces statuts. Le contrat 039 interdit d'inventer ensembles, unités, conventions d'extrema ou tolérance de décroissance ; conserver la frontière provider et TLC-UR-TRL-034. Un CP identifiable ne fournit pas à lui seul une distance, une norme, un seuil ou la preuve d'immersion. Le raccord ne promeut aucune dépendance scientifique nouvelle ni n'autorise une exécution structurelle.

## 8. Efficacité et continuité

**CP-12 — Exploiter les avantages organisationnels sans les présumer démontrés.** Le CP complète les axes A–E : accès ciblé aux données, transmission de contenus partagés, orientation vers les activités pertinentes, réduction possible des recherches et configurations répétitives, capitalisation des productions issues d'un cadre.

Dans un système de 1 000 Disciples, rechercher directement dans un cadre pertinent peut éviter de parcourir toutes les identités et productions. Le gain dépend des index, de la sélectivité, des accès et coûts de résolution ; il n'établit pas une réduction des calculs d'entraînement ni une meilleure généralisation. Comparer, à résultat d'accès équivalent, recherche globale et accès par cadre : coût de constitution et d'entretien de l'index, temps de recherche, mémoire, ressources réellement mobilisées. Les comparaisons d'apprentissage restent celles de l'étude A–E, avec références classiques informées et budgets comparables.

Les cadres, leurs associations, conditions et productions pertinentes peuvent contribuer à une continuation ou à un export de contenus réutilisables. Préserver leurs identités et provenance lorsque nécessaires au périmètre demandé ; un export de corpus ou de ressources ne restaure pas automatiquement le CP complet, les activités ni la Tradition. Voir [Tradition et portabilité](TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md).

## 9. Cas d'acceptation de design à préparer

| ID | Situation | Attendu |
| --- | --- | --- |
| CP-T01 | Constitution initiale à partir des ressources disponibles | CP identifiable sans douze champs obligatoires ; conditions manquantes explicites |
| CP-T02 | Environnement classique fourni | Réemploi sans qualification scientifique automatique |
| CP-T03 | Une Pratique dans deux CP | Définition réutilisée ; conditions de réalisation distinctes |
| CP-T04 | Plusieurs Pratiques et générations dans un CP | Pas de duplication ni de confusion avec Cohorte ou filiation |
| CP-T05 | Disciple associé à deux cadres | Associations non exclusives ; provenance temporelle si pertinente |
| CP-T06 | Ajout d'une ressource ou d'un Artefact | Cadre évolutif ; identité et droits préservés |
| CP-T07 | Artefact de CP1 accessible dans CP2 | Origine, auteurs et destination distingués ; aucune validation induite |
| CP-T08 | Recherche d'une contribution via CP2 | Accès ciblé aux références pertinentes sans inventer de contenu |
| CP-T09 | Discours partagé à plusieurs participants | Mise à disposition distinguée de réception, acquisition et maîtrise |
| CP-T10 | Un modèle partagé par plusieurs Disciples et cadres | Identités scientifiques distinctes ; ressources partagées |
| CP-T11 | Mesure individuelle demandée à partir d'un cadre | Ne pas substituer agrégation ou score de cadre aux opérandes exigés |
| CP-T12 | Simulation sans preuve d'authenticité | Pas de certification du transfert ou de l'adéquation |
| CP-T13 | Contrat 34-039 avec moyens manquants | Respect de la frontière provider, aucun résultat inventé |
| CP-T14 | Ressource mutable et Pratique en cours | Conditions d'accès, concurrence et durée de vie respectées |
| CP-T15 | Continuation ou réutilisation | Restauration limitée au périmètre disponible, sans filiation ou qualification fictive |
| CP-T16 | Comparaison accès global / accès par cadre | Même besoin, coût complet et exactitude des sélections mesurés |

Ces cas ne sont pas des tests exécutés ni des remplacements des acceptance.json scientifiques.

## 10. Conclusion

Les décisions CP-01 à CP-12 consolident la conception générale : réemploi des environnements classiques, composition des douze dimensions, identité, partage, pluralité, évolution, constitution non exhaustive, authenticité, architecture légère, provenance, accès collectif et efficacité à mesurer. Le CP mérite une structure identifiable et un document autonome, mais pas un sous-moteur scientifique indépendant. Il permet de travailler à l'échelle d'un cadre au lieu d'énumérer systématiquement chaque Disciple, sans perdre les identités, auteurs et conditions propres aux activités.

La conception générale du CP est clôturée ; l'architecture détaillée et les tests restent à réaliser. Les rites et rituels constituent le dernier périmètre général réservé.
