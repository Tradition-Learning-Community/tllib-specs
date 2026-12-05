# Constitution et évolution de la situation initiale

**Statut : spécification de réalisation, lot 3 — consolidation de réalisation ; orientations adoptées pour la conception.** Snapshot scientifique de référence : `07439babd59c657354e3200ed24c55e2e3eeb72c`. Les règles du contrat applicable, ses entrées/sorties, erreurs et acceptances exactes, préparées par le mainteneur/C05 dans la carte de réalisation, priment sur les exemples et pistes de réalisation. Les formulations de conception ne deviennent pas des normes scientifiques par leur présence ici. Les noms d'opérations sont fonctionnels, non des signatures publiques adoptées ; interfaces et choix d'ABI au lot 4. Aucun test logiciel ou effet scientifique constaté par cette rédaction.

MR01 ; PD02/03/05/07 ; V01/V03 ; RT01/02/07/08/10. S'appuyer sur [MODEL](../foundations/MODEL.md), [REPRESENTATIONS](../foundations/REPRESENTATIONS.md), [RESOURCES](../foundations/RESOURCES.md), [EXAMINATION](../mechanisms/EXAMINATION.md) et [ACTIVITIES](../mechanisms/ACTIVITIES.md). L'unité constituée est un système TL, non l'application entière. Une application peut mobiliser plusieurs systèmes et Traditions.

## 1. Entrée et formulation computationnelle

La Mission est l'entreprise orientée E sur une population de référence P : Mission=(E,P). La représentation de conception est une théorie typée ouverte m_tau = <Sigma_tau, Gamma_tau^P, Gamma_tau^E>, propriétés de la Portée et de l'Horizon distinctes mais exploitables conjointement si le langage et le fragment logique sont définis. Cette proposition ne prescrit pas un DSL, un solveur logique obligatoire, ni la matérialisation de toutes les conséquences. La fermeture logique n'est pas nécessairement calculable. Une propriété recherchée n'est pas un fait établi.

| Information à fournir ou retrouver | Représentation et comportement |
|---|---|
| Mission et Portée | Identité/formulation versionnée ; univers, conditions ou prédicats d'appartenance s'ils sont définis ; propriétés de l'Horizon distinguées des faits et hypothèses. P inclut les unités pertinentes non observées ou futures ; dataset ≠ P. |
| Problème | Inconnues et relations à déterminer/examiner, conditions et représentation computationnelle fournie ; une solution peut être inconnue du Maître. Pas de réduction au manque de données ni à une fonction de perte. |
| Travaux | Associations à Problème, Finalité, Tâche, modalités et ressources ; plusieurs travaux sous une Mission, plusieurs moyens par travail. |
| Moyens | Références, accès, capacités et configuration selon RESOURCES ; seulement les ressources utiles et réellement offertes. |
| Conditions | Exigences scientifiques pertinentes, preuves ou références disponibles, déclarations/hypothèses avec portée, manques explicites. |

Les onze éléments IA sont indépendamment consultables : Problème, Finalité, Tâche, Ressources, Sources d'apprentissage, Configuration, Algorithme d'apprentissage, Critère d'apprentissage, Mécanisme de modification, Modèle, Évaluation. Ils peuvent être fournis à travers une ressource ou une configuration existante, sans onze champs obligatoires ni duplication. Sources ≠ Discours ≠ Message ; configuration/algorithme/critère/modification peuvent servir une Pratique, sans être celle-ci ; modèle ≠ acteur. Évaluation classique peut alimenter un examen TL sous conditions.

Les six familles (régression, classification, clustering, génération, représentation, politique de décision) éprouvent cette entrée sans déterminer les types scientifiques. Un changement de modèle, tâche, modalité, variable ou source ne change pas automatiquement E ou P ; extension délibérée de la population ou remplacement de l'entreprise appelle un examen d'identité de la Mission. Révision de formulation conservée sans imposer une croissance monotone.

## 2. Constitution : six responsabilités composables

| Responsabilité | Travail dans tllib | Résultat/limite |
|---|---|---|
| Définir Mission et Problème | Conserver formulations fournies, résoudre références et vérifier leur cohérence dans la portée accessible | Formulation exploitable ou manque indispensable ; ne pas inventer le Problème/solution. |
| Inventorier Ressources | Référencer supports et capacités, versions, accès, conditions ; réutiliser l'hôte | Moyens connus et limites ; pas de lecture destructive de flux ni de copie globale. |
| Constituer rôles initiaux | Créer/référencer identités et associations de situation ; distinguer individu, rôle, candidat, qualification | Organisation fondatrice ; aucun rôle reconnu par simple instanciation. |
| Associer Capacités | Relier possibilités scientifiques pertinentes, moyens opératoires et usages contextualisés | Association consultable ; disponibilité technique distincte de la Capacité TL établie. |
| Vérifier conditions | Examiner règles et preuves applicables à la constitution et aux opérations envisagées | Conclusion portée par condition ; préflight informatif ne garantit pas la future invocation. |
| Mettre à disposition | Publier les changements internes cohérents ; rendre situation identifiable et consultable | Système structurellement constitué si informations indispensables présentes ; dépendances, manques et possibilités visibles. |

Ces responsabilités ne sont pas six étapes strictement séquentielles. Une absence de preuve de maîtrise peut limiter une opération sans interdire un travail indépendant. Un résultat de constitution fournit la situation ou l'impossibilité explicite de la constituer et les motifs pertinents, sans enum scientifique nouveau. Aucune exécution d'apprentissage au seul acte de constitution.

## 3. Configurations d'entrée et rôles

Les axes de configuration de conception sont indépendants : générale/ouverte par défaut ou cadrée par travaux/contraintes ; modalité non imposée ou uni/multimodale ; organisation initiale par défaut ou fournie ; moyens/Pratiques réemployés ou choisis explicitement ; constituants complémentaires fournis au besoin ; origine fondation, réemploi ou continuation. « Générale » n'étend pas automatiquement la Mission à tout problème. Un défaut produit ne doit pas fabriquer de propriété scientifique.

- Fondation : préparer M0 et C0 de référence, avec candidats Apôtres initialement liés à M0. Apôtre est une appellation de conception produit pour Disciple de référence, non quatrième entité, rang, maturité, admission ou permission. Pour une fondation destinée à fonctionner, préparer au moins un candidat, deux références par défaut sauf choix explicite. Réutiliser les premiers Disciples fournis lorsque pertinents ; ne pas créer de doublons. M0 peut désigner ultérieurement des Disciples de référence selon les conditions convenues. Ce défaut de configuration retenu dans le design reste à réaliser et tester dans tllib, pas une constante TL. Un système partiel doit exposer ce qui manque. Un candidat peut encore être en Initiation. D'autres Disciples peuvent rejoindre, être associés ou devenir relais sous conditions ; aucune spécialisation imposée par famille.
- Le Maître est un rôle scientifique de maîtrise et de guidage, peut apprendre ou ignorer la solution. C0 peut être connue par des représentations collectives et des acteurs matérialisés au besoin ; ne pas confondre communauté, population de référence et Cohorte. Un Disciple est une unité scientifique distincte du modèle. Identité stable et usages de ressources multiples sont dans MODEL. Un Maître/une Communauté préexistants peuvent être référencés ; hypothèses explicites d'un scénario ne sont pas des qualifications produit.
- Les anatomies théoriques (Maître, Disciple, Communauté) n'imposent pas autant de champs/classes obligatoires. Conserver les descripteurs requis, réaliser localement les propriétés calculables avec REPRESENTATIONS/NUMERICS, garder les termes non définis. Maîtrise R1–R4, reconnaissance, capacités, niveaux, typologies, archétypes et relations sont distincts ; aucune conclusion par métrique ML. Les conditions d'admission et de relais sont traitées dans TRANSMISSION/COLLECTIVES, RV01/03/05.
- Les huit objets, relations, Cohortes, Cadres pratiques, corpus et acquis apparaissent selon les besoins et conditions. Ne pas exiger toute l'anatomie à la fondation. Le développeur fournit les contenus et moyens requis ; tllib constitue les structures autorisées. Ne pas inférer un Principe, une Valeur, une Vertu ou une Compétence de l'existence d'un backend.

## 4. Origine et évolution

| Mode | Effet sur les identités | Travail à réaliser |
|---|---|---|
| Fondation | Nouvelle situation et rôles initiaux | Six responsabilités ; aucune Tradition présumée déjà développée. |
| Réemploi d'une Tradition | Nouveau système ou usage associé, provenance d'héritage conservée | Sélectionner les contenus/acquis accessibles et dépendances ; aucune réactivation automatique des acteurs ni transfert de qualification. |
| Continuation | Même système, identités et relations pertinentes conservées | Restituer/compléter la situation cohérente selon TRADITION ; ne pas reconstituer M0/C0/Apôtres par défaut. |

Le complément utilise les mêmes associations, références, validations et publication locale ; ajout/retrait de moyens, participants, contenus ou liens ne reconstruit pas le registre gelé. Un retrait ne détruit pas arbitrairement le sujet ou son histoire. Une modification du Problème/Portée s'examine selon ses conditions et peut nécessiter un nouvel usage. Le résultat observable distingue toujours constitution, exécutabilité de l'opération, apprentissage constaté, développement de Tradition. Consulter et compléter restent possibles sans que toutes les opérations soient exécutables. Un nouveau travail, même d'une autre famille, ne recommence ni la constitution ni l'Initiation des participants existants.

## 5. Réception

V01/V03, E01–07/E15/E24–25 : Mission ouverte sans solution connue, portée indépendante de l'échantillon, configuration explicite à un candidat et défaut proposé à deux, M0/C0 représentés sans maîtrise reconnue, rôles et ressources partagées sans confusion, conditions manquantes visibles, absence d'opération scientifique exécutable sans échec arbitraire de toute constitution, complément local sans reset, continuation sans nouvelle identité. Tester les deux surfaces du même moteur lorsque disponibles. RV03 et les opérations structurelles restent soumis aux contrats ; ne pas annoncer de preuve de qualification.

## Constitution à partir des moyens communs (MR01 / F01 / F04)

Le travail T-G ne construit pas trois gestionnaires d'acteurs. Résoudre ou constituer d'abord les identités et associations communes de MODEL ; relier les rôles, preuves et ressources explicitement fournis à cette situation. Pour une fondation, produire les références de M0, C0 et candidats selon les choix de configuration retenus, avec les insuffisances de la situation ; ne pas certifier automatiquement maîtrise, admission ou légitimité. Pour un réemploi, distinguer les participants et ressources du nouveau système des références à l'héritage ; pour la continuation, préserver les identités et révisions de la situation poursuivie. Ces opérations ne sont pas un constructeur géant et ne constituent pas de nouvelles règles d'admission.

C01 fournit le support vivant commun ; C02 raccorde l'inventaire et les capacités ; C04 garantit la résolution/lifetime ; C05 prépare les cas de réception V01 ; C03 expose le rapport et le propriétaire natif dès que F01/F04 sont définies. L'utilisateur apporte les formulations, moyens et preuves nécessaires ; le moteur compose les structures permises. Ajouter un participant après fondation utilise le même support ; ne pas recréer le catalogue de features. Le travail de façade peut préparer les types et tests avant la disponibilité des ports, mais la constitution réelle exige les ports intégrés et prouvés.

Cas techniques discriminants : deux situations avec un identifiant local identique ; un acteur préexistant référencé avec rôles contextualisés ; communauté partiellement connue ; candidat non admis ; ressource absente, partagée ou remplacée ; constitution partielle avec limites explicites ; maintien de la Mission lors d'un nouveau travail. Les cas AF11/13/16 détaillés figurent dans EPREUVES. Aucun cas ne permet de produire une qualification faute de preuve.

## Sources de réalisation et de vérification

- [CONSTITUTION_ET_FRONTIERES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/CONSTITUTION_ET_FRONTIERES.md)
- [01_CONSTITUTION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/parcours_systeme_tl/01_CONSTITUTION.md)
- [MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/MISSION_PORTEE_ET_ARTICULATION_AVEC_LES_TRAVAUX.md)
- [MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/MISSION_REPRESENTATION_MATHEMATIQUE_UNIFIEE.md)
- [MISSION_ET_CONSTITUTION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/etudes_transversales/MISSION_ET_CONSTITUTION.md)
- [MAITRE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/entities/MAITRE.md)
- [DISCIPLE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/entities/DISCIPLE.md)
- [COMMUNAUTE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/etudes_appartenance_et_realisation/entities/COMMUNAUTE.md)
- [COMPOSITIONS_ET_DECISIONS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/COMPOSITIONS_ET_DECISIONS.md)
- [ARBITRAGES_CONTRACTUELS.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/04_modes_realisation/ARBITRAGES_CONTRACTUELS.md)
- [PARCOURS_ET_VALIDATION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/consolidation_architecturale/06_architecture_integree/PARCOURS_ET_VALIDATION.md)

### Complément : diversité des entités (lot 5)

M1–M9 : cinq types et hybrides du Maître, sept composantes étudiées, aucune obligation de les remplir comme champs. D1–D12 : distinguer niveaux Initié/Apprenti/Accompli, types de conception innovateur/conservateur/hybride, six archétypes et cinq types théoriques ; ne pas faire de classement automatique. Accompli peut devenir Maître sous conditions scientifiques, sans exiger le passage Mentor comme étape universelle. C-D1–21 : Communauté peut préexister, inclut des non-Disciples, sa population et sa Mission sont distinctes ; inconnu n'est pas vide. Une instance est constituée selon conditions de structure, son rôle/qualification et l'exécution sont examinés séparément.

Sources de complément (portée thématique ; extraction ciblée) : [EXPERIENCE_DE_PENSEE_MAITRE_DISCIPLES_EXERCICES_PHYSIQUES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/EXPERIENCE_DE_PENSEE_MAITRE_DISCIPLES_EXERCICES_PHYSIQUES.md) ; [VOIES_DE_MATURATION_DU_DISCIPLE_INSPIREES_DES_TRADITIONS_SPIRITUELLES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/VOIES_DE_MATURATION_DU_DISCIPLE_INSPIREES_DES_TRADITIONS_SPIRITUELLES.md) ; [COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/entities/COMMUNAUTE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md) ; [DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/entities/DISCIPLE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md) ; [MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/entities/MAITRE_CONCEPTION_PRE_IMPLEMENTATION_CONSOLIDEE.md).

### Raccord final : frontières des fondements

Le Maître peut orienter une Mission dont la solution reste inconnue ; plusieurs formes et instances des huit objets interagissent dans les travaux. Séparer acquisition/modification de schèmes, mobilisation d'acquis sans changement durable, et transformation scientifique du Disciple/développement de Tradition. Héritage interne, réutilisation d'une Tradition dans un autre système et continuation du système existant ne sont pas trois synonymes de transfer learning. La question de la constatation des acquisitions et de la Tradition reste ouverte selon contrat ; ne pas déduire la réussite scientifique d'une métrique de travail.

Sources de ce raccord ciblé : [MISSION_ENTITES_HUIT_OBJETS_ET_TRADITION.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/fondements/MISSION_ENTITES_HUIT_OBJETS_ET_TRADITION.md).

### Raccord R1 — périmètre et Cadre pratique

Le Cadre pratique peut être fourni explicitement ou constitué par composition des ressources et des conditions fournies ; il reste un point d'accès identifiable, partageable et évolutif (TRANSMISSION §3). Ni septième responsabilité de constitution, ni obligation de douze champs, ni création d'une Pratique par la seule présence du cadre. Les six responsabilités internes de constitution ne se confondent pas avec les cinq responsabilités générales d'utilisation de OPERATIONS §1. Une Mission ouverte ne requiert ni solution finale connue du Maître, ni remplacement du mécanisme d'apprentissage hôte.

Source relue : [CONSTITUTION_ET_FRONTIERES.md](https://github.com/Tradition-Learning-Community/tllib-specs/blob/f6a61247f18faafe2989f325b5c0ac1b42927754/docs/pre_implementation_design/conception/CONSTITUTION_ET_FRONTIERES.md). Les orientations restent des décisions de conception, non des exigences scientifiques nouvelles.
