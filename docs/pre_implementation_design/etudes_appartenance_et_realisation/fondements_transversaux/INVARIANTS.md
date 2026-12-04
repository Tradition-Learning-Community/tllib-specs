# Invariants — appartenance et réalisation

**Groupe 10, première passe critique — 4 décembre 2026.** [Mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/04-invariants/invariants.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/invariants/catalog.json), 10 contract.json consultés par objectifs et interdictions, statuts contrôlés dans l'[index produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, branche design au commit `b4378d2c1eca5f2bc7d6b380120f7028485d5683`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Design interactions/composition](../../conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [méthode](../README.md). Les manuscrits et démonstrations complètes n'ont pas été relus directement. Les propositions sont computationnelles et non normatives; aucune révision de théorie, aucun test exécuté.

## 1. Fonctions scientifiques et besoins logiciels

Le document mathématique présente trois invariants par entité. Certains sont des quantités conservées, d'autres des bornes, intervalles ou comportements limites. Le terme invariant ne signifie pas toujours égalité à une constante numérique. Distinguer les invariants d'entité, les propriétés du noyau de Tradition (raccord 35), les contraintes de viabilité de 05, les invariants logiciels d'identité/cohérence et les conditions de conformité des contrats. Le domaine 04 ne fournit pas actuellement un constructeur exécutable du noyau invariant. Ne pas faire passer son catalogue de déclarations pour ce service.

| Entité / propriété | Opération utile dans un modèle défini | Réemploi et conditions |
|---|---|---|
| Maître, éthique | Courbure scalaire et variation locale | Géométrie et métrique définies nécessaires; une propriété de stabilité des décisions peut être une autre réalisation à instruire, non la courbure. |
| Maître, transmission | Information mutuelle / coût | Estimation ou calcul sur distribution définie; coût positif, protocole, unités et horizon; pas de valeur de perte ML substituée. |
| Maître, structure | Seconde valeur propre du Laplacien normalisé | Réutiliser graphe et spectre; convention, poids, isolement et taille à préciser. |
| Disciple, plasticité | Intégrale de courbure et variation | Modèle d'espace accessible, mesure et temps; une comparaison de propriétés de plasticité/stabilité peut être plus opérable. |
| Disciple, identité | Produit de rapport de normes et cosinus | Réutiliser Identité, normes et comparateurs; espaces compatibles, dénominateurs non nuls. |
| Disciple, résonance | Somme w log w et terme de normalisation | Réutiliser entropie et bandes; distinguer poids et distribution, zéro et domaine. |
| Communauté, éthique | Intégrale de courbure sur espace des Valeurs, dérivée/gradient | Même calcul géométrique que plasticité si opérandes compatibles; pas de métrique universelle. |
| Communauté, transmission | Information mutuelle / coût × rapport de temps | Réutiliser calcul de transmission, temporalité; les deux durées ont sens distinct. |
| Communauté, relation | Ratio spectral × entropie normalisée × décentralisation | Réutiliser Cohorte/Cascade, graphes et ER; log N, lambda_max et facteur Delta à définir. |

## 2. Réalisation scientifique et computationnelle

Candidat transversal : une propriété référencée, ses sujets et domaine, les observations ou fonctions requises, le comparateur explicitement défini, et un résultat d'examen avec preuves. Les invariants numériques, propriétés symboliques, contraintes relationnelles et preuves de conservation peuvent partager ces mécanismes avec Principe, Fidélité et ER. Ne pas inventer une classe de propriété universelle obligatoire; confronter à la seconde passe. Un examen local peut constater une violation, une satisfaction sur un domaine fini, ou un manque d'éléments; la conservation globale demande une preuve ou une épreuve appropriée. Distinguer vérification exacte sur un ensemble fini et estimation statistique.

**Géométrie.** Si un modèle riemannien fini est fourni, calculer courbure à partir de métrique et dérivées par algèbre, AD ou outil de géométrie existant. Pour un besoin exclusivement relationnel, un graphe pondéré et une mesure de cohérence peuvent être une réalisation candidate plus économique; ce n'est pas une approximation de Ricci sans correspondance définie. Exemple : en dimension 2, intégrer une courbure sur une surface discrétisée suppose topologie, métrique, maillage et conditions; la courbure d'un graphe arbitraire ne conserve pas automatiquement cette intégrale. Une simplification doit préciser la propriété scientifique préservée et les cas où elle échoue. Ne pas construire un fibré ou un moteur différentiel général pour une seule déclaration.

**Rapport de transmission.** Pour deux variables discrètes finies avec loi conjointe explicite, l'information mutuelle est une somme p(x,y) log[p(x,y)/(p(x)p(y))], avec convention des termes nuls. La division par un coût défini est un calcul ordinaire. Pour estimations sur échantillon, préciser estimateur, taille et incertitude; pas de mesure d'efficacité universelle. Réutiliser outils statistiques existants, pas de nouveau moteur d'information.

**Conservation identitaire.** Dans R², base (1,0), G(base)=(2,0), état courant (1,sqrt(3)) donnent ratio 2 et cosinus 1/2, donc I_ident=1. Le produit peut masquer une compensation entre deux facteurs. Si l'objectif est la conservation simultanée de deux propriétés, examiner les facteurs séparément et proposer une condition adaptée; conserver formule source jusqu'à révision. Ne pas déclarer perte d'identité à partir d'un changement de ressource.

**Résonance.** Le terme lambda(1-sum w) ne contraint pas la normalisation par simple évaluation. Si sum w=1, il disparaît; conserver une entropie constante ne fixe pas une distribution (p. ex. permutations). Etudier le besoin de conservation du potentiel réceptif vs normalisation d'une distribution, en raccord avec les bandes du cycle. Aucun seuil inventé.

**Spectres.** Pour un graphe non orienté, Laplacien normalisé, poids non négatifs et conventions définies, calculer lambda_2 avec solveur creux si nécessaire. Le Laplacien normalisé n'est pas le Laplacien combinatoire; ne pas mutualiser valeurs propres sans vérifier la convention. Pour singleton, log N=0 et lambda_2 indisponible; communauté constituée n'est pas diagnostic de fragmentation. Les seuils de la synthèse et des paragraphes (strict / non strict) doivent être explicités avant exécution.

## 3. Couverture des 10 contrats

Préfixe TLC-FC-04-INVARIANTS-. Tous S; obligations de structure, pas de vérité scientifique.

| ID | Travail contractuel actuel | Orientation |
|---|---|---|
| 001–003 | Index de contraintes d'admissibilité, définitions documentaires, catalogue d'invariants | Validation de références et preuves documentaires mutualisée; specgen/conformance. |
| 004–005 | Portée Disciple différée, annotations non normatives | Documentation et provenance; aucune conclusion de diagnostic. |
| 006 | AST intégrale éthique collective, dérivée/gradient nuls | Expression commune; calcul seulement sur modèle défini et directive révisée. |
| 007–008 | Arête refers_to et vocabulaire d'états | Références documentaires; ne pas les assimiler aux 30 relations scientifiques ou états vivants. |
| 009 | AST appartenance à intervalle et deux annotations | Comparateur réutilisable si opérandes/borne définis; classification non automatique. |
| 010 | Index de trois fragments rejetés et non opérationnels | Conserver historique scientifique hors API opérationnelle, étudier retrait de la fonctionnalité. |

Les contrats 001–010 ne fournissent pas les neuf calculs du fichier mathématique. C'est un écart fonctionnel important. Il faut décider quelles propriétés sont nécessaires dans les systèmes réellement constitués, leurs réalisations et tests, plutôt que simplement créer dix descripteurs. Les annotations rejetées ne doivent pas être transformées en comportements. Réviser les directives en conservant références et historique, sans corriger arbitrairement la théorie.

## 4. Appartenance candidate

| Composant | Contribution |
|---|---|
| Core/API C++ | Conditions et compositions scientifiques de préservation, propriétés et diagnostics; primitives communes. |
| Runtime | Examiner au cours des activités si requis, invocation explicite des fonctions et ressources; aucune surveillance globale imposée. |
| Python | Fourniture de modèles/propriétés, composition avec algèbre, statistiques et graphes. |
| Data | Espaces, métriques, distributions, temps, références de noyau et observations. |
| Conformance | Validation structurelle, tests de domaine et propriétés, distinction preuve/estimation, oracles. |
| Performance | Calcul creux, agrégats et examens ciblés, pas de courbure universelle. |
| Build | Outils de génération et validation; dépendances numériques à qualifier si utiles. |
| DX | Documentation des propriétés, conditions et limitations; exemples de préservation locale et dérive. |

Dépendances : entités, objets, ER, Robustesse, Identité, Mémoire, Cohorte/Cascade, Fidélité et Tradition. Tests futurs : métrique absente, coût nul, graphe singleton, conventions de Laplacien, compensation de facteurs, poids non normalisés, intervalle aux bornes, invariant local vs global. Aucun test effectué.
