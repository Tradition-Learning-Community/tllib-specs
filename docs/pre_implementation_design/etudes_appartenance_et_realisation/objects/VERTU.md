# Vertu — appartenance et réalisation

**Première passe, étude critique non normative — 4 décembre 2026.** Design au commit `444783fd54053494d44c5d18cb06eaf8cd319442`, handoff verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`. Sources : [étude de conception](../../conception/objects/VERTU_INDIVIDUELLE_FORMALISATION_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/10-virtues/virtues.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/virtues/catalog.json), 10 fichiers contract.json examinés; statuts confrontés à l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode R/E/A/Q](../README.md) : représenter, réaliser exactement dans un modèle défini, approximer sous hypothèses, ou approfondir une question scientifique. Toutes les propositions sont candidates, pas des API ou dépendances arrêtées.

## 1. Travail à réaliser

Vertu : disposition développée, intégrée, relativement durable et adaptable, distincte de la Valeur (orientation) et de la Compétence (maîtrise du faire). Le quintuplet source (identité, nature, fonction, structure, domaine) et la doctrine du juste milieu restent les références. Le design propose une expression dispositionnelle dynamique ou temporelle, sans réduire la Vertu à la satisfaction de la formule ou à une règle de décision. L'interprétation des catégories morales pour l'IA doit être validée, non résolue par substitution de mots.

## 2. Déclinaison computationnelle

| Besoin | Réalisation candidate | Limites |
|---|---|---|
| Quintuplet et portée | R : références et descripteurs; E : propriété dynamique contextualisée et attribution séparée | Identité de la disposition distincte de son support de calcul. |
| Défaut, vertu, excès | E : classes/ensembles et propriétés définies sur des situations; conditions distinctes de défaut et excès | Ne pas supposer un axe unique, des seuils universels ou une moyenne. |
| Juste milieu (argmin de somme de distances, §3.3/10.2) | E : solveur existant sur espace et distances explicités | Problème d'identifiabilité : avec distance absolue sur une droite, tout point entre défaut et excès minimise la somme. Donc la formule seule n'isole pas un juste milieu. Examiner domaine, objectif, critère de choix, existence et unicité en amont; ne pas ajouter arbitrairement un terme. |
| Représentation vectorielle | E : vecteurs dans espace défini et norme donnée; A : indices empiriques sur manifestations | Une norme ou maîtrise numérique ne suffit pas à attribuer une Vertu. |
| Propriété temporelle | E : vérification de modèle fini avec sémantique précise; A : monitoring de traces partielles ou échantillonnées | Distinguer propriété sur trace et propriété sur toutes les trajectoires; indétermination d'une obligation future sur préfixe fini. |
| Dynamique développementale et vice–vertu | E : composer RHS fourni et états; A : solveur/discrétisation si paramètres et domaines connus | Pas de coefficients inventés. Mesurer convergence/erreur et stabilité; si formes différentes, ne pas les fusionner sans preuve. |
| Manifestations et attribution | E : observations, conditions, résultats et provenance; comparaisons longitudinales et dans contextes variés | Une action réussie, une perte ou un modèle robuste ne prouve pas une disposition acquise. |

Exemple de design G(p => F q) : sur un modèle fini à transitions définies, vérifier la propriété selon sémantique choisie (éventuellement model checker externe); sur une trace finie où p vient de se produire sans q observé, ne pas déclarer automatiquement violation si le futur est ouvert. La formule ne définit pas une Vertu spécifique. Les propriétés de temps discret/continu, logique et événements doivent être explicites. Étudier outils de vérification temporelle existants ou simple prédicat sur trajectoire quand cela suffit; aucune bibliothèque imposée à ce stade.

P4/P5 sont deux contre-épreuves utiles pour la stabilité révisable : robustesse à une observation aberrante et adaptation devant une vraie rupture. Réutiliser des estimateurs classiques, ne pas confondre leur robustesse imposée avec la disposition du Disciple. La persistance d'une propriété à travers des activités, changements de ressources et contextes exige des observations et une attribution. Les théorèmes formulés dans la source ne justifient pas une addition informatique de Message, Principes et Vertus.

## 3. Contrats

Préfixe TLC-FC-10-VIRTUES-. Dix structural_only.

| ID | Obligation actuelle |
|---|---|
| 001,002 | Handoff de responsabilités d'apprentissage, affirmations d'observation sans dériver l'imitation |
| 005 | Descripteurs RHS développement/vice–vertu sans intégrer |
| 006 | Formes formelles fournies, aucune équivalence, fusion ou résolution |
| 007 | Conservation exacte des labels de rôles fonctionnels |
| 008 | Registre d'observations sans évaluer ou agréger |
| 009,010 | Dimensions quantitatives non résolues et catégories de propriétés, pas d'échelle/score |
| 011 | Preuves de vice et labels fournis, pas de diagnostic/correction inférés |
| 014 | Relations contextuelles déclaratives, sans résoudre endpoints ni exécuter domaines externes |

Les obligations se prêtent à des descripteurs, index et registres d'observation réutilisables. Elles ne demandent pas de moteur moral ou de reconnaissance automatique des vices. L'étude des dynamiques et propriétés concrètes reste distincte; le handoff exige explicitement de ne pas fusionner les formes 006. La non-unicité possible de l'argmin mérite une question scientifique ciblée, sans réécrire l'axiome ou remplacer le juste milieu par une règle artificielle.

## 4. Appartenance candidate

01 : identité, liens, propriétés et conditions scientifiques de Vertu; références communes et spécification temporelle éventuellement partagée avec Principe. 04 : traces, expressions, espaces, temps et représentations de preuve; 02 : observation, invocation de vérificateurs/solveurs autorisés, contexte d'activité; 03 : formulation et adaptation de fonctions externes. 05 : labels et observations exactes, refus des scores, tests de temporalité, contre-exemple de l'argmin et attribution. 06 : surveiller des traces sans tout conserver ou répéter, si sémantique le permet. 07 : options de backend temporel/numérique seulement si justifiées. 08 : montrer défaut/excès, manifestation vs intégration, sans anthropomorphisme.

Dépendances candidates : expressions, prédicats, traces, comparaisons, fonctions, opérateurs temporels, optimisation, contexte, état, acteurs, Valeurs, Principes, Pratique, Compétence et expérience. Éviter un module de calcul isolé par Vertu; réutiliser mécanismes de test de propriété et d'observation. Cas à éprouver : trace ouverte, vraie rupture, stabilité locale, plusieurs minimisateurs, changement de ressource et effet externe.

Aucun test logiciel ou scientifique exécuté, aucune dépendance choisie, aucune modification des contrats. Les acceptances détaillées et la sélection finale des bibliothèques seront examinées lors de la qualification; les questions ouvertes n'interdisent pas les travaux indépendants.
