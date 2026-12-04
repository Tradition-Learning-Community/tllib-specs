# Message — appartenance et réalisation

**Première passe, étude critique non normative — 4 décembre 2026.** Design au commit `444783fd54053494d44c5d18cb06eaf8cd319442`, handoff verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`. Sources : [étude de conception](../../conception/objects/MESSAGE_INDIVIDUEL_FORMALISATION_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/07-message/message.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/message/catalog.json), 6 fichiers contract.json examinés; statuts confrontés à l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode R/E/A/Q](../README.md) : représenter, réaliser exactement dans un modèle défini, approximer sous hypothèses, ou approfondir une question scientifique. Toutes les propositions sont candidates, pas des API ou dépendances arrêtées.

## 1. Travail à réaliser

Le Message est le contenu que le Maître cherche à transmettre, éventuellement découvert ou reformulé progressivement; le Discours est sa présentation. Le support et le schème effectivement compris restent distincts. L'anatomie de la source est (contenu, symbolique, structure procédurale, contexte). Le design ne demande pas quatre champs obligatoires au développeur. Le Message n'est ni une image, ni une ligne de dataset, ni une étiquette, ni une sortie de modèle. Une même image peut servir à plusieurs Messages et Disciples, plusieurs Discours peuvent exprimer le même contenu. Le schème reste un terme de travail non normatif, pas un objet TL supplémentaire.

## 2. Réalisation mathématique et computationnelle

| Besoin | Piste R/E/A/Q | Réutilisation et limites |
|---|---|---|
| Quadruplet formel | R : AST ordonné, références et contenus opaques conservés; E : composition de contenus structurés et contexte explicitement fourni | Réutiliser collections et références, pas quatre buffers ni quatre types numériques obligatoires. |
| Contenu et symbolique | E : contenu textuel, graphe, expression, fonction, résultat ou référence externe; vue d'une source | Formats et outils de l'application, pas nouveau langage universel ni obligation d'encodage. |
| Structure procédurale | E : référence à une procédure, démonstration, fonction ou séquence définie | Réutiliser mécanismes d'activités, sans exécuter une procédure seulement parce qu'elle apparaît dans un Message. |
| Contexte et portée | E : association aux conditions et à la présentation, projection ou sélection de source | Accès aux données existantes, index, slices, itérateurs, flux; lifetime et mutabilité explicites. |
| Transmission et réception | E : relier présentation, acteurs, activité et provenance; A : sondes/observations de compréhension | Réutiliser interactions et relations. Une transmission informatique réussie n'établit pas réception, interprétation ou transformation. |
| Préexistence, révélation, cristallisation | R : déclaration et formulations successives; Q : caractériser le sens et sa fidélité | Un oracle de contenu est distinct d'une fonction de hachage ou comparaison syntaxique; plusieurs versions et formulations possibles. |

Les huit types de Discours de la source (expressifs, existentiels, révélationnels) sont des significations scientifiques, pas huit backends. Ne pas inventer une mesure énergétique, synchronique ou ontologique. Les formes calculables peuvent mobiliser les supports habituels (texte, images, signaux, structures, actions). Un contenu ouvert peut rester partiel. Une déclaration de Message, ses supports et ses relations peuvent être consultés et enrichis sans analyse sémantique universelle.

**Exemple :** conserver une image une fois dans le pipeline de vision du développeur, présenter une référence ou région d'intérêt aux acteurs concernés; un contenu de relation spatiale peut être exprimé par un prédicat sur des objets identifiés. Le prédicat, s'il est fourni, peut être évalué par des fonctions de géométrie usuelles; sa vérité dans cette image ne prouve pas le Message compris. Une représentation distribuée de la relation chez un Disciple reste éventuellement inaccessible. L'interopérabilité n'exige pas de produire une interprétation linguistique.

## 3. Contrats

Préfixe TLC-FC-07-MESSAGE-. Six structural_only.

| ID | Obligation actuelle |
|---|---|
| 001 | AST immuable des quatre slots dans l'ordre source; aucune interprétation |
| 002 | Enregistrer la préexistence comme affirmation non évaluée; oracle absent |
| 003 | Associer exactement deux éléments de preuve existentiels; acceptation non résolue |
| 004 | Indexer exactement 45 enregistrements de formes/états sans hiérarchie ou transitions inférées |
| 005 | Assembler 18 enregistrements de cycle, quatre partitions et six références d'étapes; pas de simulation |
| 006 | Profil racine non exécutable, trois rôles de preuve, deux relations exactes; pas de champs transport, canal, expéditeur ou destinataire dans ce contrat |

Le profil 006 n'est pas le schéma général du Message vivant; les liens aux acteurs et aux supports prévus par le design sont à réaliser dans des structures distinctes compatibles. Examiner des constructeurs et index communs pour 001–006, paramétrés par obligations exactes. Pas de code d'encodage scientifique, de découverte de Message ou de machine à états induite par un catalogue. Les références de source du handoff ne sont pas les références d'instances d'un système TL.

## 4. Appartenance candidate et modes de réalisation

- 01 Core/API C++ : identité et associations du Message, sémantique de transmission autorisée, descripteurs et AST réutilisés; une façade peut composer les mécanismes communs.
- 04 Data & Interop : lien vers source, support et vue, référence externe, formats et ownership. Utiliser les pipelines de données du développeur; aucune classe Message héritée systématiquement de ndarray.
- 02 Runtime : activités de présentation, réception observée et invocation d'une fonction fournie, sans interprétation implicite.
- 03 Python : ergonomie des contenus polymorphes, ressources Python, association et consultation; pas de double implémentation du Message.
- 05 Conformance : ordre, cardinalités, références et interdictions de 001–006; tests de lien plusieurs-à-plusieurs, préexistence non évaluée.
- 06 Performance : copie vs référence de supports volumineux, coûts d'accès, versionnement; 07 Build : aucun backend de modalité obligatoire; 08 DX : expliquer contenu/Discours/support/schème avec des exemples multimodaux.

Dépendances candidates : identité et référence d'instance (entities), expressions, fonctions, relations, provenance, activités, contexte, mémoire et accès aux ressources. Préférer composition/héritage uniquement si substituabilité réelle, aucune déduction automatique d'acquis. Cas à éprouver : même support, deux intentions; même contenu, deux présentations; source remplacée ou inaccessible; Message partiellement connu; refus d'exécution d'un cycle; préservation exacte des 45 et 18 références. 

Aucun test logiciel ou scientifique exécuté, aucune dépendance choisie, aucune modification des contrats. Les acceptances détaillées et la sélection finale des bibliothèques seront examinées lors de la qualification; les questions ouvertes n'interdisent pas les travaux indépendants.
