# Dynamiques — appartenance et réalisation

**Groupe 10, première passe critique — 4 décembre 2026.** [Mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/05-dynamics/dynamics.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/dynamics/catalog.json), 7 contract.json consultés par objectifs et interdictions, statuts contrôlés dans l'[index produit](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, branche design au commit `b4378d2c1eca5f2bc7d6b380120f7028485d5683`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Design interactions/composition](../../conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), [méthode](../README.md). Les manuscrits et démonstrations complètes n'ont pas été relus directement. Les propositions sont computationnelles et non normatives; aucune révision de théorie, aucun test exécuté.

## 1. Fonctionnement recherché

Les entités évoluent et s'influencent, notamment par affinement du Maître, développement du Disciple, renouvellement de la Communauté, activités et feedback. Distinguer évolution effective des instances, exécution d'une fonction externe, et simulation d'un modèle d'équations. Les équations différentielles, stochastiques et à mémoire synthétisent des mécanismes, mais n'imposent pas une unique simulation globale de tout TL. Les arrivées, départs et changements de rôle sont des événements et relations; une dérivée d'un ensemble d'acteurs n'a pas automatiquement un sens numérique.

| Source | Réalisation envisageable |
|---|---|
| Maître, connaissance | Fonction d'évolution ou activité d'affinement; dans modèle fini, somme de gradient, rétroaction moyenne, entrée externe et bruit caractérisé. |
| Maître, exemplarité | Si grandeur numérique et forçage définis, système d'EDO d'ordre 2 converti en deux équations d'ordre 1; observation/conditions en dehors de ce modèle. |
| Maître, Valeurs | Sur complexe simplicial fini défini, matrices d'incidence et Laplacien appropriés; diffusion et dérive compatibles. Pas de Laplacien universel sur valeurs hétérogènes. |
| Maître, autorité | Relations et observations, évolution locale et sauts définis; pas de réputation inventée. |
| Disciple, trajectoire | Opérateur de guidage, projection et diffusion dans espaces compatibles; réutiliser états/Pratiques. |
| Disciple, identité | Réaction-diffusion sur domaine fini si justifié; sinon états et activités, propriétés et effets d'Identité. |
| Disciple, réceptivité | Vecteur fini et compétition, même RHS visible que Initiation; comparer contrats et conditions avant mutualisation. |
| Disciple, feedback | Fonction causale, convolution et noyau multi-exponentiel; réutiliser Temporalité, Mémoire et Guidage. |
| Communauté | Flux d'acteurs par événements, réseau par relations, valeurs et mémoire par fonctions/activités; modèle couplé numérique uniquement si signatures construites. |
| Viabilité | Quatre propriétés distinctes de taille, connectivité, Valeurs et mémoire; pas de verdict universel d'effondrement. |

## 2. Modèles numériques : calculer seulement ce qui sert

Réutiliser [IC-01–19](../../conception/INTERACTIONS_COMPOSITION_SIMULATION_CONCEPTION_PRE_IMPLEMENTATION.md), les fonctions d'évolution, solveurs, AD, représentations et événements déjà étudiés. Pour un modèle fini d'exemplarité, poser v=dE/dt donne E'=v, v'=F+eta-zeta v-omega0² E. Un intégrateur existant suffit si entrée et conditions initiales sont définies. Pour une EDS, préciser dérive, diffusion, covariance et convention d'intégration; une notation dW n'est ni une valeur ni un pas discret. Pour un terme de sauts, définir processus et effets. Les notations dX/dt avec dW doivent être interprétées/reformulées explicitement dans un modèle stochastique cohérent, pas évaluées littéralement. Pas de distribution ou bruit par défaut.

**Feedback frugal.** Sous paramètres constants, le noyau A exp(-lambda s) cos(omega s+phi) peut être calculé sans tout conserver du passé : poser z'=(-lambda+i omega)z+u(t) avec état initial représentant l'histoire antérieure, puis sortie A Re(exp(i phi) z). Dans le cas lambda>0, entrée bornée et histoire complète, cette sortie correspond à la convolution causale du noyau. Deux accumulateurs réels par mode suffisent pour une implémentation; pour u constant sur un pas, la mise à jour exacte s'obtient par intégration de l'exponentielle, avec limite si coefficient nul. Le terme interne F_int reste distinct. Avec M modes, stockage O(M) par coordonnée pour ce calcul, pas O(nombre d'observations); paramètres adaptatifs ou noyau non stationnaire demandent une autre analyse. Vérifier équivalence à une quadrature de référence et sensibilité aux pas. Réutiliser la récurrence exponentielle de [Mémoire](../dimensions_complementaires/MEMOIRE.md), pas un nouveau moteur.

**Diffusion et signe.** Avec Laplacien combinatoire L=D-A positif semi-défini et réseau fixe, r'=+Lr amplifie les composantes propres de valeur positive (e^{lambda t}); le modèle de diffusion contractive usuel utilise -Lr. La source 05 contient +L R. Clarifier convention avant simulation; ne pas inverser signe silencieusement. Le même problème peut être évité en définissant explicitement l'opérateur de diffusion dans un modèle fini, après validation. Une matrice d'adjacence variable et les arrivées/départs nécessitent des événements et révisions, éventuellement modèle hybride, pas un tenseur global différentiable.

**Viabilité.** Dans un cas concret, les quatre conditions de 001 peuvent être examinées séparément si effectif, graphe, référence de Valeurs, histoire et seuils sont définis. Le résultat peut nourrir ER; pas de booléen d'effondrement inventé. Une Communauté minimale peut être structurellement constituée sans satisfaire une borne de viabilité d'un modèle donné. Ne pas bloquer toute activité indépendante.

## 3. Couverture des 7 contrats

Préfixe TLC-FC-05-DYNAMICS-. Tous S.

| ID | Obligation actuelle | Orientation |
|---|---|---|
| 001 | Quatre prédicats de viabilité non évalués | Réutiliser propriétés et comparateurs, étudier leur exécution locale après révision. |
| 002 | Bundle ordonné d'équations déterministes/stochastiques | Index scientifique généré; modèles exécutables distincts. |
| 003 | Expression stochastique bloquée | Documenter domaine et hypothèses; pas de service de bruit opaque. |
| 004 | Intégrale de feedback et noyau non évalués | Fonction de convolution/filtre quand définie, réemploi 23/34. |
| 005 | Application d'opérateur non évaluée | Fonctions et activités communes, types et conditions explicites. |
| 006 | Candidat d'état complet/partiel/vide opaque | Références d'états et vues, pas de grand espace X universel. |
| 007 | Expression ambiguë état/évolution non classifiée | Trace documentaire et révision; pas de classe publique de lacune obligatoire. |

Le statut structurel n'empêche pas d'étudier un modèle calculable. Ne pas coder d'abord sept wrappers déclaratifs comme si cela faisait évoluer un système TL. L'architecture commune doit distinguer fonctions pures, opérateurs avec effets, événements, observations et simulation; la compatibilité de composition est une condition. Les modèles et solveurs externes restent des ressources; un seul moteur scientifique pour les règles propres à TL. Pas de dépendance mathématique de toutes les activités à un simulateur.

## 4. Appartenance candidate

| Composant | Contribution |
|---|---|
| Core/API C++ | Compositions, règles d'évolution et interactions propres à TL, propriétés et conditions. |
| Runtime | Activités, événements, invocation des moyens, coordination locale et effets; pas de scheduler global. |
| Python | Interfaces de modèles et fonctions, composition et simulation avec moyens externes. |
| Data | Etats et représentations, temps, matrices, graphes, paramètres et histoires; dimensions et unités explicites. |
| Conformance | Oracles de modèles finis, vérification de convergence numérique et conditions, distinction simulation/réel. |
| Performance | Filtres récurrents, modèles implicites, calcul creux, coûts de solveurs et copies. |
| Build | Réutiliser chaîne, intégrateurs et autres dépendances uniquement après justification. |
| DX | Exemples d'activités évolutives et de simulations partielles, hypothèses et limites. |

Dépendances : entités, relations, objets, Temporalité, Mémoire, Contexte, ER, cycle et invariants. Tests futurs : récurrence vs quadrature, signe diffusion, bruit non défini, état partiel, arrivée d'acteur, deux modèles aux espaces incompatibles, simulation sans mutation réelle, conditions de viabilité séparées. Aucun test exécuté.
