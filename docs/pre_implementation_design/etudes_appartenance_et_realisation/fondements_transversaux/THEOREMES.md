# Théorèmes — appartenance et réalisation

**Groupe 10, première passe critique — 4 décembre 2026.** [Mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/06-theorems/theorems.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/theorems/catalog.json), 9 contract.json consultés par objectifs et interdictions, statuts contrôlés dans l'[index produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, branche design au commit `b4378d2c1eca5f2bc7d6b380120f7028485d5683`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Design interactions/composition](../../conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [méthode](../README.md). Les manuscrits et démonstrations complètes n'ont pas été relus directement. Les propositions sont computationnelles et non normatives; aucune révision de théorie, aucun test exécuté.

## 1. Fonction des théorèmes dans le produit

Les théorèmes sont des résultats/énoncés scientifiques, pas des algorithmes à implémenter sous leur nom. Le domaine 06 conserve notamment stabilité C5, émergence, CNS, convergence trajectorielle, propagation d'onde, bifurcation de la réceptivité, conservation expérientielle. Le contrat 006 couvre exactement six déclarations avec cinq preuves partielles et une absente dans sa population; ne pas assimiler ce nombre à toutes les affirmations du chapitre. Le produit doit exploiter les conséquences réellement applicables à un modèle et ses hypothèses, conserver les références et permettre les examens nécessaires. Il ne doit pas annoncer une preuve nouvelle par une réussite de compilation, simulation ou validation d'AST.

| Résultat | Travail utile |
|---|---|
| C5 stabilité communautaire | Examiner hypothèses de connectivité, dispersion, transmission et innovation dans le modèle défini; réutiliser graphes, statistiques, propriétés et preuves. |
| Emergence collective | Protocoles et observables, comparaisons de populations, simulations hypothétiques; pas de classificateur d'émergence par taille seule. |
| CNS | Couverture des huit fonctions, intégration et traçabilité; expériences d'ablation ciblées pour étudier des contributions, sans prétendre démontrer nécessité/suffisance générale. |
| Convergence trajectorielle | Définir modèle, cible et hypothèses; tester stabilité numérique et preuves applicables; la cible du Maître n'est pas nécessairement solution de Mission. |
| Onde identitaire | Si PDE, domaine et paramètres définis, simulation avec solveur approprié et comparaison à une référence; pas de simulation obligatoire. |
| Bifurcation de réceptivité | Analyse locale sur modèle construit, spectres, continuation numérique si pertinente; ne pas inférer profils stables d'un franchissement de seuil. |
| Conservation expérientielle | Examen des hypothèses de dynamique/mémoire, bornes et statistiques stationnaires selon modèle; pas de conservation prouvée par sauvegarde. |

## 2. Frontières des tests et conditions d'utilisation

Ne pas refaire les démonstrations établies dans le manuscrit. Les remarques suivantes portent uniquement sur l'applicabilité computationnelle des formulations résumées dans maths/06; les preuves complètes ne sont pas relues ici.

- Pour un modèle de convergence avec bruit additif non nul persistant, une trajectoire peut fluctuer autour d'un attracteur. Exemple classique fini : dZ=-aZ dt+sigma dW, a>0, sigma>0, Z0 déterministe. Sa variance tend vers sigma²/(2a), non zéro. La seule borne supérieure de sigma ne suffit pas à autoriser une assertion de convergence exacte vers zéro pour tous les modèles. Ce cas illustre le besoin de vérifier les hypothèses sur le bruit et la dissipation avant d'utiliser un test de convergence; il ne tranche pas le théorème du manuscrit. Pas de suppression de bruit ou tolérance scientifique arbitraire. Le signe du gradient de 05 et du calcul de Lyapunov dans 06 est également à clarifier pour la réalisation choisie.
- La formule de vitesse d'onde de 06 contient sqrt(2 alpha beta (1/2-theta)). Si alpha,beta>0 et theta>1/2, elle n'est pas réelle. Le domaine des paramètres et la convention de propagation doivent être établis avant d'en faire un calcul. Ne pas prendre la valeur absolue du radicande. Une expérience sur une équation de réaction-diffusion définie doit rapporter conditions initiales, frontières, discrétisation et comparaison; elle ne constitue pas une preuve générale.
- CNS ne signifie pas huit entrées obligatoires pour toute opération. Une ablation peut étudier une réalisation particulière et ses conditions, pas l'absence scientifique d'une dimension dans toute Tradition. Les tâches classiques sans TL peuvent réussir; ne pas assimiler réussite ML au sens de transmission effective du théorème. Tester la présence et la mobilisation des huit fonctions pertinentes sans artificiellement inventer des acquis à la constitution.
- C5 mobilise Gromov–Hausdorff et ergodicité uniforme. Une comparaison de deux graphes finis peut fournir des observables utiles (connectivité, distances dans un modèle défini); ce n'est pas une approximation GH justifiée sans espaces métriques et correspondances. Pas de solveur GH obligatoire. Un spectre de graphe ne prouve pas l'ergodicité d'un opérateur de transmission distinct.
- Une bifurcation en fourche demande conditions et structure, au-delà d'un seuil ou d'une valeur propre observée. Une trajectoire simulée n'est pas un changement de rôle scientifique. Préserver les preuves scientifiques fournies, et signaler ce que le logiciel ne vérifie pas.

## 3. Couverture des 9 contrats

Préfixe TLC-FC-06-THEOREMS-. Tous S.

| ID | Obligation actuelle | Orientation |
|---|---|---|
| 001 | Descripteur conservation expérientielle | Référence scientifique et conditions, pas moteur de preuve. |
| 002–003 | Registres de trois et quatre équations opaques | Catalogue généré et provenance; préserver distinctions. |
| 004 | Hypothèse d'ergodicité non vérifiée | Référence et tests du modèle applicable; pas de certification. |
| 005 | Deux familles de claims CNS | Traçabilité et documentation, ablation expérimentale séparée. |
| 006 | Index de six déclarations et états de preuve | Outillage scientifique/documentaire; aucun booléen vérité. |
| 007 | Contexte de stabilité C5 et termes non résolus | Références, hypothèses et critères d'applicabilité. |
| 008–009 | Huit rôles et rôle Principe isolé, mappings non résolus | Réutiliser domaine 03/objets; pas nouvelle anatomie. |

La quasi-totalité du travail décrit par ces contrats est déclarative. Proposer de regrouper catalogue, provenance et état de preuve dans l'outillage/documentation, ou conserver un accès générique si un cas utilisateur le justifie. Le moteur scientifique doit surtout exploiter les propriétés applicables, sans fonction prove_CNS() fictive. Le retrait ou déplacement d'une obligation nécessite une révision explicite des directives et une migration de traçabilité; ne pas supprimer le résultat théorique. Un outil de preuve externe peut être mobilisé si un problème formel défini le requiert, mais aucun assistant de preuve ni CAS obligatoire n'est justifié ici.

## 4. Appartenance candidate

| Composant | Contribution |
|---|---|
| Core/API C++ | Seulement les propriétés/conséquences et compositions scientifiquement opérables, pas un moteur général de preuve. |
| Runtime | Invocation d'examens/expériences explicitement définis; aucune exécution d'énoncé opaque. |
| Python | Composition d'expériences et analyses externes, consultation des résultats. |
| Data | Représentations, hypothèses, provenance, références aux preuves et modèles. |
| Conformance | Destination majeure : oracles, hypothèses, validation de modèles, couverture et distinction preuve/test. |
| Performance | Coûts des expériences et méthodes numériques utiles, pas optimisation de descripteurs sans usage. |
| Build | Catalogue et validation générés, tests de traçabilité; pas de dépendance à un assistant de preuve par défaut. |
| DX | Référence aux résultats scientifiques, conditions et limites, exemples reproductibles sans surpromesse. |

Dépendances : domaines 03–05, entités, objets, Cohorte/Cascade, ER et expériences. Tests candidats : hypothèse manquante, référence inconnue, preuves partielles, simulation de modèle stochastique, vitesse non réelle, ablation contrôlée, aucun verdict scientifique produit par lookup. Aucun test exécuté.
