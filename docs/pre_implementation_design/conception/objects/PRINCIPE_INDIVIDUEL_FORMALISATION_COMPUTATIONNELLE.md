# Principe individuel — représentation computationnelle pour tllib

> **Statut :** conception de pré-implémentation, non normative.
> **Date :** 28 novembre 2026.
> **Objet TL :** Principes, pris individuellement, dans la constitution et le fonctionnement d'un système Tradition Learning.
> **Décision de travail :** exprimer un Principe individuel comme un contenu mathématique contextualisé et réutilisable, sans imposer au développeur le remplissage d'un triplet théorique ni un mécanisme de guidage supplémentaire.
> **Réalisation :** aucune API, opération scientifique, implémentation ou test de conformité nouveau n'est établi par cette note.

## 1. Sources et frontière d'autorité

- [Mathématiques des Principes](../../../../maths/08-principle/principle.md), référence scientifique : nature structurante, domaine d'applicabilité, essence et relation de guidage.
- [Mathématiques du Message](../../../../maths/07-message/message.md), pour distinguer le contenu transmis du Principe qui peut en orienter l'interprétation.
- Manuscrits scientifiques *Tradition Learning - main.pdf* et *TraditionLearning.pdf*, notamment les développements consacrés aux Principes.
- [Message individuel — représentation computationnelle](MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md) ; [Pratique et Expérience vécue](PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md) ; [Capacité individuelle](CAPACITE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md).
- *Tradition Learning — Addendum IndabaX DRC 2026*, démonstrations pédagogiques sur les parcelles, les images rétiniennes et l'accord grammatical ; ce document n'est pas une preuve expérimentale TL.

La théorie demeure l'autorité scientifique. La représentation proposée ici sert à construire le produit ; elle ne remplace pas la formalisation théorique publiée, ses conditions ni les contrats de registre et de handoff. Elle **n'ajoute aucun axiome, métrique, seuil, opérateur TL ou type scientifique**.

## 2. Décision : un Principe individuel s'exprime d'un seul tenant

**Un Principe individuel est une loi, propriété, structure invariante ou contrainte mathématiquement exprimable qui, dans son domaine de pertinence, peut guider l'interprétation, l'orientation ou l'action.**

Pour sa représentation informatique, nous cherchons une **expression formelle unique** contenant, lorsque c'est nécessaire, variables, types, domaine, conditions d'application et propriété.

Notation de conception possible :

\[
P:\ \varphi
\]

Ici, \(\varphi\) représente une expression mathématique bien formée, et non un format de stockage ou une nouvelle équation TL.

Par exemple, pour une propriété universelle :

\[
P:\quad \forall x\in D,\ \Phi(x).
\]

Cette forme est utile mais **non universelle** : selon les domaines, l'expression peut être relationnelle, conditionnelle, existentielle, ensembliste, probabiliste, vectorielle, symbolique ou opératoire. Certaines formes ne sont pas immédiatement exécutables. Le domaine peut être porté par la quantification, les types, une condition ou un contexte explicitement associé, sans créer systématiquement un champ indépendant.

L'objectif n'est **pas** de transformer une phrase métier en formule inventée par la bibliothèque. Si l'expression, ses types ou son domaine ne sont pas suffisamment connus, leur représentation ou leur exécution demeure partielle.

### 2.1. Rapport à la définition théorique

La théorie décrit un Principe par \(P=(D_P,F_P,\succ_P)\) : domaine d'application, essence formelle et relation de guidage Discours–Message. Cette description **reste valable dans sa source**.

La proposition informatique est différente :

- l'expression individuelle réunit autant que possible la portée et l'essence, plutôt que de faire saisir deux objets artificiellement dissociés ;
- le guidage est une fonction scientifique des Principes dans TL, **pas une deuxième formule ou une fonction à fournir obligatoirement** lors de la constitution ;
- lorsque les moyens nécessaires sont disponibles, une opération scientifique peut mobiliser le Principe ; lorsque le lien entre Discours et Message n'est pas opérationnalisé, la bibliothèque ne doit pas prétendre l'avoir calculé ;
- l'expression ne détermine pas nécessairement une relation de guidage unique. **Aucune équivalence automatique** n'est affirmée entre la formule individuelle et la totalité du triplet théorique.

Ainsi, simplifier l'interface de développement ne signifie ni supprimer la théorie, ni inventer une sémantique de guidage.

## 3. Nature informatique : responsabilités, pas trois champs obligatoires

| Responsabilité | Ce qu'il faut rendre possible | Ce qui n'est pas exigé |
| --- | --- | --- |
| Représenter | Conserver ou référencer une expression formelle et son domaine/conditions pertinents | Une syntaxe TL unique ou trois champs imposés |
| Identifier | Distinguer les Principes réutilisés, évolués ou transmis | Attribuer une performance ou une validation implicite |
| Relier | Associer un Principe à des acteurs, Discours, Messages, Pratiques ou autres objets selon les relations réellement permises | Un graphe complet et figé dès la constitution |
| Mobiliser | Le transmettre à une opération ou à un provider approprié si les préconditions sont satisfaites | Un interpréteur universel de formules dans le noyau |
| Examiner | Distinguer expression disponible, applicabilité justifiée et effets observés | Conclure à un apprentissage parce qu'une expression a été enregistrée |
| Évoluer | Permettre correction, précision, réutilisation et contributions ultérieures sous les conditions TL | Traiter l'expression initiale comme exhaustive et définitive |

Les formats concrets (expression symbolique, prédicat fourni, structure formelle, référence à une représentation calculable, etc.) **restent à choisir selon les contrats et l'interopérabilité existants**. Un objet mathématique ne devient ni un fichier texte obligatoire ni une classe Python autonome par définition.

Il ne faut pas assimiler automatiquement un Principe à une fonction de perte, une régularisation, un embedding, un hyperparamètre, un filtre, un provider ou un modèle. Ces ressources peuvent éventuellement soutenir son traitement, sans constituer à elles seules son identité scientifique.

## 4. Trois Principes individuels, trois domaines

Ces cas sont issus de l'addendum de conférence. Ce sont des **illustrations d'expressions possibles**, non des équations constitutives de TL ni des expériences exécutées dans tllib.

### 4.1. P1 — Monotonie conditionnelle du prix de parcelles

Un prix prédit ne doit pas diminuer du **seul fait** d'une augmentation de superficie, lorsque les autres caractéristiques restent comparables et que la propriété est pertinente dans le marché étudié.

\[
P_1:\quad
\forall S_1,S_2,z\ \text{admissibles},\quad
S_2\geq S_1\ \Longrightarrow\
\hat y(S_2,z)\geq\hat y(S_1,z).
\]

- \(S_1,S_2\) : superficies ;
- \(z\) : caractéristiques maintenues fixes (localisation, accès, etc.) ;
- le domaine d'applicabilité est intégré par les conditions d'admissibilité ;
- pour une relation linéaire différentiable, l'exercice exprime aussi \(\partial\hat y/\partial S\geq0\) sous les conditions considérées.

Ce Principe ne fournit ni prix observés, ni coefficients du modèle, ni nouvelles transactions. Il peut être pertinent ou non selon le contexte : ne pas le généraliser sans justification.

### 4.2. P2 — Stabilité sur des images rétiniennes

Une transformation d'éclairage admissible, qui ne masque ni ne crée de signe clinique pertinent, ne devrait pas modifier sensiblement l'interprétation recherchée :

\[
P_2:\quad
\forall I,\ \forall T\in\mathcal T_{\mathrm{admissible}}(I),\quad
p_\theta(T(I))\approx p_\theta(I).
\]

- \(I\) : image rétinienne ;
- \(T\) : transformation admissible pour l'interprétation clinique ;
- \(p_\theta\) : prédiction du modèle étudié.

Le symbole \(\approx\) **ne constitue pas un test exécutable sans notion de proximité, conditions et critères appropriés**. Une transformation qui efface une lésion ne fait pas partie du domaine admissible. On ne déduit aucune garantie médicale ou robustesse de la simple présence de cette expression.

### 4.3. P3 — Accord grammatical dans les constructions concernées

\[
P_3:\quad
\forall Y\in\mathcal L_{\mathrm{concernée}},\quad
C_s(Y)=C_v(Y).
\]

Le domaine vise les constructions linguistiques où cet accord est requis : langue, variante, registre et constructions doivent être considérés. Les phrases pédagogiques de l'addendum comprennent *Mtoto anasoma* et *Watoto wanasoma* ; il ne s'agit pas d'imposer une grammaire unique à toutes les variantes du swahili congolais.

Le Principe peut guider la compréhension ou la génération linguistique **sans imposer un moteur de règles commun à toutes les tâches de langue**.

### 4.4. Portée comparative

| Principe | Expression centrale | Ce qu'il ne faut pas en déduire |
| --- | --- | --- |
| Prix | Ordre et monotonie sous conditions | Connaissance du prix exact |
| Rétine | Stabilité sous transformations admissibles | Invariance sous toute transformation ou sûreté médicale acquise |
| Grammaire | Accord entre structures dans un domaine précisé | Syntaxe universelle ou traduction correcte garantie |

Ces trois expressions montrent que l'objet Principe n'est pas limité à un type de tenseur, une famille de modèles ni un paradigme d'apprentissage.

## 5. Interaction avec Message, Discours et schèmes

Le **Discours** présente des informations, éventuellement portées par des Sources d'apprentissage. Le **Message** désigne ce qu'un Maître entend communiquer ou ce qui est progressivement révélé à travers ces Discours. Le **schème**, terme de travail et non objet fondamental TL, concerne la compréhension représentationnelle effectivement développée par un Disciple.

Un Principe peut **cadrer ou guider** l'interprétation d'un ou plusieurs Messages ; il ne produit pas automatiquement le même schème chez deux Disciples.

Dans un exemple photographique, une même image peut contribuer à des Messages concernant un chien, une tasse, une table et une fenêtre. Les Principes mobilisés par D0, ses Capacités, les Pratiques réalisées et les autres conditions pertinentes peuvent contribuer à des compréhensions différentes. La simple mention d'un Principe n'atteste ni son application ni son effet.

Ne pas réduire cette articulation à une formule où les huit objets fondamentaux seraient huit paramètres de même nature. Valeurs, Vertus, Capacités, Compétences, Pratique et Expérience vécue ont chacun leur identité scientifique.

## 6. Constitution, réutilisation et fonctionnement

1. **À la fondation :** le développeur peut fournir des expressions de Principes lorsqu'elles sont disponibles. La constitution d'un système TL ne doit pas exiger l'inventaire préalable exhaustif des Principes et Messages futurs.
2. **Par le Maître :** un Principe peut être proposé ou mobilisé comme contribution à un parcours de transmission sans que la solution à la Mission soit connue.
3. **Par le Disciple :** sous les conditions scientifiques, un Principe peut orienter l'activité, être interprété, précisé ou contribuer à des acquis ; la conformité de ces opérations reste à établir.
4. **Par la Communauté :** les contributions et leur évolution peuvent être évaluées, discutées et retenues selon les relations et opérations TL appropriées.
5. **En continuation :** une Tradition réutilisée ou un système poursuivi peut conserver des expressions connues sans présumer que leurs effets ou leur signification sont identiques chez chaque nouveau Disciple.

Ces cas ne prescrivent ni un ordre strict, ni une API, ni un mécanisme automatique de transmission ou de découverte.

## 7. Contrats et vérifications nécessaires pour l'implémentation

| Cas à couvrir | Observation attendue à terme |
| --- | --- |
| Principe mathématiquement exprimé avec domaine intégré | Représentation et consultation sans imposer un triplet d'entrée |
| Expression partielle, opaque ou non calculable | Conservation sans annoncer une exécution scientifique |
| Formule aux types ou conditions incompatibles avec une opération | Refus ou non-exécution justifiée, selon les contrats applicables |
| Principe réutilisé avec plusieurs Discours ou Messages | Liens permis sans dupliquer l'expression ni présumer le même résultat |
| Condition d'application non établie | Aucun effet scientifique revendiqué automatiquement |
| Implémentation par provider explicite | Exécution uniquement sous préconditions et avec preuves/tests du mécanisme réellement fourni |
| Modification ou transmission entre générations | Traçabilité dans les structures permises, sans supposer un succès d'apprentissage |

**Ce tableau définit des cas de conception, pas des tests déjà écrits ou exécutés.** Les tests effectifs devront être dérivés du catalogue, des contrats applicables et du moteur réel.

### Points non encore décidés

- Format concret des expressions et de leurs types, sans imposer une grammaire générale impraticable.
- Gestion et résolution des contextes d'applicabilité en cas de références externes.
- Raccordement d'une expression à un provider sans confondre déclaration, vérification et opération.
- Critères d'observation de l'effet scientifique, lorsqu'ils sont spécifiés dans les sources autorisées.

## 8. Conclusion de conception

**Principe individuel : expression mathématique contextualisée qui porte dans une même représentation sa propriété et ses conditions de validité, sans formulaire théorique tripartite obligatoire.**

Le Principe reste un objet TL qui peut guider les Messages et les activités sous conditions scientifiques. Le contenu mathématique seul ne prouve pas ce guidage, la compréhension du Disciple, l'apprentissage ou le développement d'une Tradition.

**Statut de cette note :** proposition de conception à intégrer et vérifier contre les contrats existants ; aucune modification de maths/, registry/, handoff/ ou du code tllib.
