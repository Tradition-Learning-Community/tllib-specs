# Message individuel — représentation computationnelle pour tllib

> **Statut :** conception de pré-implémentation, non normative.
> **Date :** 28 novembre 2026.
> **Objet TL :** Message, considéré individuellement dans la transmission Maître–Disciple–Communauté.
> **Décision de travail :** le Message correspond au contenu que le Maître cherche à transmettre, éventuellement partiel ou progressivement découvert ; un ou plusieurs Discours le véhiculent ; les schèmes rendent compte de ce qu'un Disciple en comprend et représente effectivement dans les conditions de son apprentissage.
> **Réalisation :** aucune API, opération scientifique, implémentation ou test de conformité nouveau n'est établi par cette note.

## 1. Sources et frontière d'autorité

- [Mathématiques du Message](../../../../maths/07-message/message.md) : Message, expression par les Discours, dimensions du contenu, révélation, transmission et compréhension non garantie.
- [Mathématiques des Principes](../../../../maths/08-principle/principle.md) : rôle structurant des Principes dans l'interprétation des Discours et des Messages.
- Manuscrits scientifiques *Tradition Learning - main.pdf* et *TraditionLearning.pdf*, développements sur Message, Discours et Principes.
- [Principe individuel — représentation computationnelle](PRINCIPE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md) ; [Schèmes — notes de travail](../../fondements/SCHEMES_NOTES_DE_TRAVAIL.md) ; [Pratique et Expérience vécue](PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md).
- [Constitution et frontières](../CONSTITUTION_ET_FRONTIERES.md) ; [Capacité individuelle](CAPACITE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md) ; [Compétence individuelle](COMPETENCE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md).

La théorie du Message, notamment sa description en contenu, symbolique, structure procédurale et contexte, demeure dans la source scientifique. **La présente note cherche une représentation informatique utilisable, sans dupliquer cette anatomie dans quatre champs obligatoires**. Elle ne modifie ni la théorie ni les contrats publiés dans registry/ et handoff/.

## 2. Définitions de travail retenues

### 2.1. Message individuel

> **Un Message individuel est le contenu que le Maître cherche à transmettre à un Disciple, à travers un ou plusieurs Discours, dont la compréhension peut être partielle, différente, erronée ou progressivement développée selon le Disciple et les conditions de son apprentissage.**

Cette définition couvre aussi un Message dont le Maître ne connaît pas encore la formulation complète, lorsque sa Mission est ouverte ou que le sens se révèle progressivement. **Vouloir transmettre un Message n'implique pas connaître d'avance la solution à un Problème**.

L'expression « contenu que le Maître cherche à transmettre » est le **point de vue de la transmission envisagée** ; elle ne signifie ni texte rédigé, ni cible supervisée systématiquement étiquetée, ni vérité déjà entièrement fixée. Un Disciple peut découvrir, interpréter, enrichir puis retransmettre des contenus nouveaux. Les contributions de la Communauté et les Maîtres-relais restent possibles.

### 2.2. Discours

> **Un Discours est une expression ou une présentation d'informations par laquelle un contenu peut être transmis, rencontré ou révélé.**

Pour le développement, le Discours est proche de ce que fournissent les **Sources d'apprentissage** : observations, données, images, textes, sons, représentations structurées, actions, démonstrations ou interactions. **Il n'y a cependant pas identité obligatoire** :

- une Source peut livrer plusieurs Discours ou fragments de Discours ;
- un Discours peut exploiter plusieurs ressources ;
- le format du Discours ne se réduit pas au type physique d'un fichier ni au paradigme ML/DL/RL ;
- la théorie des Discours demeure applicable : il ne s'agit pas de remplacer sa définition par « ligne de dataset ».

Le Discours est une notion de transmission, **pas un neuvième objet fondamental TL**. Pour la réalisation informatique, réutiliser les sources d'apprentissage et leurs mécanismes d'accès classiques : données, lots, flux, observations d'un environnement, démonstrations, expressions mathématiques ou actions. Le Maître qui présente dix observations parmi mille mobilise une partie d'une source comme Discours ; il n'a pas à créer un second dataset ni une nouvelle infrastructure de données. Le même ensemble peut être présenté différemment à différents Disciples. La sélection, la présentation, la réception et la compréhension restent distinctes. Une source disponible n'est pas encore une transmission effective.

La [source mathématique du Message, §5](../../../../maths/07-message/message.md) distingue les huit Discours : expressifs (visuel, textuel, sonique, structuré), existentiels (existentiel, énergétique), révélationnels (synchronique, ontologique). Conserver ces significations lorsque pertinentes ; les formats de fichiers et modalities des bibliothèques IA ne sont pas une classification scientifique de ces Discours. Ne pas fabriquer un encodage des modalités dont les conditions computationnelles ne sont pas établies. **Aucun module autonome de gestion des Discours, huit backends obligatoires ou étude de datasets supplémentaire n'est requis.** Les opérations scientifiques applicables et les ressources existantes suffisent à cadrer leur mise en œuvre, sous leurs conditions propres.

**Supports de transmission.** Distinguer le contenu (Message), sa présentation (Discours), le médium/support qui la rend accessible et les schèmes acquis. Un fichier, une vue de tenseur, un flux, une démonstration ou une référence externe peuvent soutenir une présentation sans porter automatiquement un Message reconnu. Conserver les références et conditions d'accès pertinentes plutôt que copier les données. La pluralité des supports ne prouve ni indépendance ni fidélité ; pour la robustesse informationnelle, voir [l'étude low-data, §6](../FAIBLES_RESSOURCES_LOW_DATA_CALIBRATION_CONCEPTION_PRE_IMPLEMENTATION.md). L'Artefact est une production numérique attribuée ; lorsqu'il est présenté, il est exploité comme Discours par les mêmes mécanismes. Le Livre sacré offre l'accès contextualisé aux productions validées. Voir [Artefacts, Livre sacré et corpus validé](../ARTEFACTS_LIVRE_SACRE_ET_CORPUS_CONCEPTION_PRE_IMPLEMENTATION.md).

**Cristallisation du Message.** La [source, §7](../../../../maths/07-message/message.md) traite la formulation explicite du Message. Relier les expressions successives et leurs contextes au contenu concerné, en distinguant formulation, compréhension, reconnaissance et transmission. Une expression devenue stable n'est pas nécessairement une interprétation fidèle ou un contenu canonique ; ne pas imposer de convertisseur universel. Pour la sélection canonique et la codification institutionnelle, voir [l'étude Tradition, §4](../TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md).

### 2.3. Schème : le Message tel que compris par le Disciple

> **Un schème est, dans notre terminologie computationnelle de travail, un élément de contenu représentationnel correspondant à ce qu'un Disciple découvre, interprète ou retient d'un Message au cours de son apprentissage. Un ensemble de schèmes peut rendre compte de sa compréhension du Message.**

Le schème n'est **pas un neuvième objet TL**. Il ne s'identifie ni au Message en tant qu'objet scientifique, ni à un poids, une activation, un neurone, une feature, un embedding ou une observation brute.

**Précision indispensable :** les objets, propriétés et relations qu'une unité cherche à découvrir peuvent déjà exister dans les observations ; cela ne veut pas dire que sa représentation interne existe déjà avant son apprentissage. Celle-ci peut être acquise, modifiée, distribuée, imparfaite ou non isolable. La définition de travail précédente des schèmes « internes acquis ou modifiés » reste compatible avec la présente articulation, maintenant précisée par **leur rapport au Message tel que compris par le Disciple**.

Une interprétation ponctuelle, une sortie ou une prédiction ne suffit pas à démontrer qu'un schème a été **durablement acquis et intégré**. La preuve de l'Expérience vécue reste une question distincte.

## 3. Correspondances, non identités

| Relation | Possibilité à prendre en charge | Assimilation interdite |
| --- | --- | --- |
| Sources → Discours | Des données et observations peuvent fournir des Discours de formats variés | Source = Discours dans tous les cas |
| Discours → Message | Un Discours peut exprimer plusieurs Messages ; plusieurs Discours peuvent contribuer à un même Message | Une image = un Message automatiquement |
| Maître → Message | Le Maître communique ce qu'il entend transmettre, parfois seulement en partie | Maître = solution complète ou étiquette de référence |
| Message → Disciple | Le Disciple reçoit une occasion d'interprétation, sous conditions TL | Message soumis = Message compris |
| Message → schèmes | La compréhension individuelle peut s'appuyer sur un ou plusieurs schèmes | Schème = copie garantie du Message |
| Schèmes → Expérience vécue | Les contenus effectivement intégrés et conservés peuvent contribuer à l'Expérience vécue | Ensemble de prédictions = Expérience vécue |
| Disciple → transmission | Le Disciple peut contribuer et devenir Maître-relais ; sa compréhension peut être reformulée | Transmission = réplication fidèle garantie |

Ces correspondances sont des **responsabilités scientifiques et informatiques**, pas sept nouveaux composants de la bibliothèque ni sept étapes obligatoires.

Le Message et le schème peuvent porter sur **un contenu apparenté**. Ils ne deviennent pas pour autant le même objet : le premier est envisagé du côté de la transmission, le second du côté de la compréhension représentationnelle d'une unité.

## 4. Exemple principal : une image, plusieurs contenus et plusieurs Disciples

Un Maître présente une photographie d'intérieur où apparaissent un **chien, une tasse, une table et une fenêtre**.

- **Discours :** la photographie, présentée comme contenu visuel ;
- **Messages susceptibles d'être véhiculés :** des contenus concernant le chien, la tasse, la table, la fenêtre, ou leurs relations ;
- **Intention du Maître :** elle peut viser un seul de ces contenus ou plusieurs ; tout objet visible ne devient pas automatiquement un Message explicitement voulu ;
- **Compréhension du Disciple :** dépend de sa Pratique, des Principes qui guident son interprétation, des Capacités mobilisables et des autres conditions scientifiques.

| Situation illustrative | Message proposé ou découvert | Apprentissage possible | Compréhension représentationnelle possible |
| --- | --- | --- | --- |
| D0, reconnaissance | Chien présent et caractéristiques pertinentes | Pratique de reconnaissance ; Principes et Capacités adaptés | Schèmes relatifs à la forme et aux régularités visuelles du chien |
| D1, localisation | Tasse et sa position | Pratique de localisation | Schèmes relatifs à la tasse et à sa localisation |
| D2, relations spatiales | Tasse sur la table | Pratique de relations entre objets | Schèmes relationnels concernant l'agencement |
| D3, interprétation erronée | Contenu reçu incomplet ou déformé | Pratique et conditions différentes | Corrélation trompeuse ou schèmes inadéquats |

Les lignes ne constituent **pas quatre catégories scientifiques de Disciples**. Un même Disciple peut apprendre plusieurs contenus, dans une seule activité ou au fil du temps. Les schèmes peuvent être partagés, distribués ou impossibles à dénombrer.

**Important :** la bibliothèque n'a pas à identifier textuellement « chien », « tasse » ou les parties du chien pour réaliser les traitements numériques. Ces descriptions servent seulement à expliquer les exemples. Une architecture peut exploiter des tenseurs, structures, signaux et représentations internes sans exposer un inventaire linguistique des acquis.

## 5. Pourquoi le même Message ne donne pas les mêmes schèmes

Considérons le **même Message T**, présenté au travers du même Discours ou de Discours différents.

- D0 réalise une Pratique X, sous un Principe Y, avec des Capacités Z et des conditions propres.
- D1 réalise une autre Pratique, mobilise d'autres Principes et Capacités ou dispose d'un parcours antérieur différent.

Ils peuvent développer des ensembles de schèmes distincts, éventuellement chevauchants ou contradictoires.

L'écriture informelle « Pratique X + Principe Y + Capacité Z + Message T → schèmes A » exprime seulement une **interaction possible**. Elle ne définit **ni addition mathématique, ni fonction TL universelle, ni garantie de produire des schèmes**.

Les **huit objets fondamentaux ne sont pas huit briques simultanées et de même niveau**. Chacun garde sa nature et ses relations : le Principe peut orienter l'interprétation ; la Pratique organise une activité ; la Capacité est un potentiel ; la Compétence est une maîtrise actualisée ; l'Expérience vécue concerne les acquis intégrés ; Valeurs et Vertus ne sont pas des métadonnées de Message.

Le Discours peut être transmis sans apprentissage. Une opération informatique peut s'exécuter sans transformation scientifique constatée. Un Disciple peut apprendre quelque chose que le Maître n'avait pas anticipé ou mal comprendre un contenu présenté.

## 6. Autres situations d'application

### 6.1. Régression — prix des parcelles

**Source :** table d'observations (superficie, localisation, accès, prix). **Discours possibles :** observations structurées, représentation graphique ou exposition de relations dans un autre format.

**Message envisagé :** contenu relatif à la dépendance du prix aux caractéristiques dans les conditions étudiées. Il peut ne pas être entièrement connu par le Maître, qui ne dispose pas nécessairement de la solution.

**Principe éventuellement mobilisé :** monotonie conditionnelle de la superficie lorsque son domaine de validité est établi. Ce Principe **n'est ni le dataset ni le Message entier**, et ne détermine pas le prix exact.

Selon la Pratique et les moyens mobilisés, un Disciple peut intégrer des régularités pertinentes, mémoriser surtout des observations, ou apprendre une corrélation accidentelle. Le résultat du solveur ne certifie ni le Message compris ni l'existence de tous les schèmes supposés.

### 6.2. Langues — phrases et accord

**Discours :** phrases écrites, prononcées ou structures linguistiques présentées.

**Message possible :** une signification linguistique ou une régularité que le Maître cherche à communiquer. Le Principe d'accord sujet-verbe peut cadrer certaines interprétations sans se confondre avec une traduction particulière.

Le Disciple peut en retenir des schèmes partiels ; une simple sortie grammaticalement correcte ne prouve pas qu'il a conservé une représentation générale du Message.

### 6.3. Apprentissage par interaction ou simulation

**Discours possibles :** observations d'environnement, démonstrations et informations produites au cours d'interactions. Les données ne sont pas nécessairement un dataset statique.

**Message possible :** un contenu concernant des relations entre situations, actions et conséquences, éventuellement non connu initialement.

L'environnement, le simulateur ou le modèle utilisé **n'est pas automatiquement le Maître**. Les rôles scientifiques doivent être constitués indépendamment des ressources logicielles. Aucune méthode RL particulière n'est exigée par cette définition du Message.

### 6.4. Transmission intergénérationnelle

M0 communique un enseignement par plusieurs Discours. D0 en développe une compréhension propre, possiblement partielle. D0 peut ensuite devenir Maître-relais et transmettre un Message reformulé à D1, qui développera éventuellement d'autres schèmes.

L'analogie des enseignements relatés différemment par plusieurs disciples éclaire cette possibilité : **la fidélité de la transmission n'est pas présumée**. Une génération exprime une filiation de transmission, non une étape d'entraînement synchronisé. Le Message transmis et l'Expérience vécue ne constituent pas, séparément, toute la Tradition.

## 7. Représentation informatique minimale visée

Le produit doit distinguer **contenu transmissible**, **supports d'expression** et **acquis individuels**. Il n'a pas besoin de les réifier tous sous forme de fichiers ou de classes supplémentaires.

| Responsabilité | Proposition de conception | Ce qui reste ouvert |
| --- | --- | --- |
| Message | Représenter ou référencer le contenu disponible et son lien avec la transmission | Contenu opaque, partiel ou encore non caractérisé |
| Discours | Référencer les supports d'information, leurs présentations et contextes pertinents | Forme concrète et correspondance avec les sources existantes |
| Correspondance | Admettre plusieurs Discours pour un Message et plusieurs Messages pour un Discours, lorsque connus | Aucun inventaire sémantique exhaustif obligatoire |
| Intention | Pouvoir distinguer ce qui est proposé par le Maître de ce qui est interprété par un Disciple | Intention partielle, implicite ou évolutive |
| Compréhension | Exploiter des indices accessibles de ce que le Disciple interprète ou a appris | Aucune extraction universelle et complète des schèmes |
| Mémoire | Permettre la continuation et la transmission des acquis et contributions sous conditions scientifiques | Aucun stockage obligatoire des datasets, poids ou interprétations textuelles dupliqués |

Ce tableau n'est **pas** une proposition d'API ni une table normative de propriétés obligatoires. Les liens doivent réutiliser les structures et contrats existants autant que possible.

Le développeur n'a pas à :
- annoter tous les Messages présents dans un dataset ;
- déclarer quatre champs exhaustifs pour tout Message ;
- décrire les schèmes en langage humain ;
- fournir la compréhension future de chaque Disciple ;
- connaître la solution à une Mission ouverte ;
- recopier les Sources d'apprentissage dans des objets Message.

Quand un Message ou une relation est inconnu, le système peut conserver cette indétermination **sans inventer le contenu manquant**. Un Message absent de la déclaration initiale ne constitue pas à lui seul une preuve que le système est invalide ; son statut dépend des contrats scientifiques concernés.

## 8. Réutilisation, modes développeur et rôle de tllib

- **Fondation :** le développeur fournit Mission, Problème, ressources, rôles et conditions nécessaires ; Messages et Discours peuvent être présents ou apparaître ensuite, selon les conditions applicables.
- **Réutilisation d'une Tradition :** réutiliser des acquis et ressources existants sans assimiler la Tradition à un dataset, des poids ou un ensemble de Messages stockés.
- **Continuation :** reprendre un système TL existant en respectant ses relations, sa mémoire et ses contributions effectivement conservées.
- **Héritage interne :** la transmission de Maître à Disciple et entre générations dans un système TL ne se confond avec aucun de ces trois modes développeur.

Le moteur scientifique de référence de tllib est en **C++20**, avec accès C++ et Python au même runtime et providers explicites. Les objets et relations ci-dessus devront être raccordés aux contrats et implémentations existants ; ils ne justifient ni un second moteur Python ni un moteur interne de reconnaissance visuelle, NLP ou apprentissage général réimplémentant les bibliothèques éprouvées.

## 9. Tests de conception et preuves à obtenir

| Scénario | Comportement à vérifier lors de la conception et de l'intégration |
| --- | --- |
| Une Source contient une photographie riche | Possibilité de plusieurs Messages liés, sans annotation automatique imposée |
| Plusieurs Discours expriment le même contenu | Association possible sans copies inutiles et sans garantir une interprétation identique |
| Message connu partiellement, ou Maître ignorant la solution | Conservation d'une situation ouverte, sans contenu ni solution inventés |
| Deux Disciples avec des Pratiques/Principes/Capacités différents | Aucun schème commun ou compréhension identique présumé |
| Réception du Discours sans apprentissage | Aucun schème durable ni transformation scientifique affirmé |
| Acquisition d'une corrélation trompeuse | Possibilité d'enregistrer/évaluer des manifestations sans les confondre avec une interprétation correcte |
| Sortie ou score amélioré | Pas d'inférence automatique « Message compris » ou « Tradition développée » |
| Disciple devenant Maître-relais | Possibilité de contribution/transmission selon les relations et conditions TL applicables |
| Source non textuelle ou flux d'interaction | Pas de dépendance obligatoire à une paraphrase humaine |

Les cas ci-dessus **ne sont pas des tests exécutés**. Ils deviendront des tests de contrat, d'intégration ou scientifiques uniquement une fois les exigences normatives, les préconditions et les mécanismes disponibles vérifiés.

### Questions d'implémentation encore ouvertes

1. Quelles représentations et relations Discours–Message sont déjà définies dans registry/, handoff/ et le runtime ?
2. Comment préserver les références à des contenus et ressources potentiellement opaques sans inventer une ontologie sémantique universelle ?
3. Quels indices d'interprétation, d'acquisition et de conservation des schèmes peuvent être observés, selon les providers et modèles, sans réduire le schème à une feature ou à un paramètre ?
4. Quelles opérations de transmission, transformation, évaluation-régulation et mémoire sont exécutables, conditionnelles ou seulement structurelles dans le snapshot contractuel visé ?

Ces vérifications relèvent de l'étape d'intégration, pas de la création d'une nouvelle théorie du Message.

## 10. Conclusion de conception

**Discours :** présentation ou expression d'informations, proche des Sources d'apprentissage mais distinct de leur simple support informatique.

**Message individuel :** contenu qu'un Maître cherche à transmettre à travers un ou plusieurs Discours, sans garantie de réception ni de compréhension uniforme.

**Schème ou ensemble de schèmes :** le Message **tel que compris et représenté par un Disciple** au cours de son apprentissage, potentiellement de manière partielle ou erronée ; les représentations internes acquises ne sont pas les objets externes découverts.

**Principe individuel :** contenu mathématiquement exprimé qui peut cadrer ou guider l'interprétation, sans se substituer au Message.

La constitution, le fonctionnement et la continuation de tllib doivent préserver ces distinctions **sans transformer les huit objets fondamentaux en huit champs équivalents ou en huit paramètres d'un opérateur universel**.

**Statut de cette note :** proposition computationnelle complète pour la pré-implémentation ; aucune modification des sources théoriques, des contrats normatifs ni du code tllib.
