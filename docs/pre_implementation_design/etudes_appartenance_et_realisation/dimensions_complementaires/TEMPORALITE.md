# Temporalité — appartenance et réalisation

**Première passe critique, groupe 07 — 4 décembre 2026.** [Design V-01 à V-10](../../conception/dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `aeffe413fe3e0ec57c2ec1d62fe70eda6977f53c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/22-temporality/temporality.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/temporality/catalog.json), 9 contrats lus (objectifs et interdictions; pour 22 et 23 également obligations), statuts vérifiés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`; code de référence des études précédentes `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Manuscrits non relus directement dans cette passe; les références théoriques aux §§3.18–3.21 proviennent du design. [Méthode R/E/A/Q](../README.md). Étude non normative : les réalisations, approximations et révisions proposées ne sont pas des API, équations scientifiques validées, ni des résultats expérimentaux. Aucun test effectué.

## 1. Fonctionnement à obtenir

La Temporalité organise les évolutions des phénomènes TL aux échelles micro, meso, macro et meta. Le temps d'une activité, la durée d'une Pratique, la maturation d'une Compétence, une filiation et la continuité d'une Tradition peuvent être observés dans des référentiels différents. Pas de calendrier universel ni de génération synchronisée. Une date technique est un support, une trajectoire caractérisée est une représentation possible de la dimension. Les quatre facteurs et le fibré théorique ne deviennent pas quatre horloges obligatoires.

## 2. Réalisations candidates

| Besoin | Solution utile | Condition |
|---|---|---|
| Repérage | Horodatage, durée, intervalle, ordre partiel d'événements, référence d'état | Horloge civile pour provenance, monotone pour durée locale, pas de comparaison interprocessus d'une origine monotone arbitraire. |
| Echelles imbriquées | Associations entre activités, périodes, phases et filiations; coordonnées temporelles quand définies | Ne pas confondre compteur d'epochs et temps scientifique. |
| Trajectoires | Accès à états horodatés ou fonction X(t), séquences discrètes et interpolation explicite | Une série de points n'est pas C1 par défaut. Ne pas interpoler des états symboliques. |
| Matrice g_tau | Calcul sur 4×4, validation de forme, coefficients et symétrie | Réutiliser algèbre; matrice brute distincte d'une métrique. |
| Distance temporelle | Dans un modèle fini à métrique SPD constante, racine de (t-u)^T g (t-u); pour métrique variable, longueur de chemin et minimisation sous conditions | Pas de géodésique universelle; un intervalle chronologique suffit aux activités ordinaires. |
| Flux héréditaire | Composer champ et terme historique; quadrature ou filtre récurrent si noyau le permet | Réutiliser Mémoire sans confondre signatures des noyaux. |
| Evolution et couplage | RHS par échelle; produits extérieurs si espaces compatibles; solveur ou événements discrets suivant modèle | Epsilon et fonctions fournis; ne pas matérialiser un tenseur si une représentation implicite suffit. |
| Régimes et transitions | Prédicats sur observations, spectres, vitesse et périodicité; score exponentiel | Classes éventuellement chevauchantes, pas de détecteur ou transition automatique. |

Réutiliser `std::chrono` C++ et [time/datetime](https://docs.python.org/3/library/time.html) Python pour repérage technique; les références et historiques communs pour provenance. Les interfaces de durée et coordonnées scientifiques restent distinctes. Un modèle discret multi-échelle peut traiter des événements à des fréquences différentes; une intégration à pas multiples est une option de simulation, pas un ordonnanceur imposé aux systèmes vivants. Pour des dérivées partielles de X dépendant de quatre temps, préciser compatibilité des champs (les dérivées mixtes doivent coïncider si une solution C2 est postulée). Quatre solveurs indépendants ne garantissent pas l'existence d'une trajectoire commune.

## 3. Problèmes utiles à résoudre

002 utilise alpha4*t3^3, non t4. Si t3=0, la quatrième entrée diagonale est nulle et la troisième aussi. Une matrice SPD a des diagonales strictement positives; des coefficients hors diagonale importants peuvent aussi détruire SPD même avec diagonales positives. Ne pas introduire arbitrairement t4 ou une régularisation. Pour un besoin réel de distance, examiner une métrique constante diagonale à coefficients positifs fournis comme premier modèle valide, ou une construction L L^T avec L inversible si les couplages sont justifiés. C'est une autre réalisation à valider, pas une preuve de SPD de la source. La métrique doit préserver les comparaisons temporelles qui servent l'opération.

008 : le facteur f indépendant de j multiplie la somme de la softmax; la masse totale vaut f, non 1. Si f=0,5, la somme vaut 0,5. Étudier un score modulé ou, dans un modèle de transition défini, un événement complémentaire de non-transition lorsque 0<=f<=1. Ce dernier n'est pas dans la source; ne pas le créer sans preuve de pertinence. Si le besoin est simplement de qualifier des régimes observés, des prédicats et traces peuvent suffire.

## 4. Contrats (TLC-FC-22-TEMPORALITY-)

| ID | Statut | Travail |
|---|---|---|
| 001 | S | Produit des quatre échelles, fibré non construit |
| 002 | E | Matrice brute 4×4, t3^3 conservé |
| 003 | S | Distance non certifiée |
| 004 | C | Addition du champ et terme mnésique fourni |
| 005 | C | Quatre RHS et hiérarchie epsilon fournie |
| 006 | C | Somme des produits tensoriels i<j |
| 007 | C | Critères de régimes sur preuves fournies |
| 008 | E | Ratio exponentiel × f brut |
| 009 | S | Réserve de normalisation |

3 S/4 C/2 E. Les gardes 003 et 009 peuvent être des conditions associées aux opérations et non des services autonomes. Les calculs d'exponentielles, matrices et produits extérieurs réutilisent les primitives générales; examiner si les providers d'intégrales/produits doivent être remplacés par composition d'opérations disponibles. Un repérage de temps utilisable ne nécessite pas l'exécution préalable du domaine 22.

## 5. Appartenance et dépendances

01 Core/API C++ : repères scientifiques, relations entre états et échelles, compositions TL; 02 Runtime : durée d'activité, ordre et contexte d'exécution, annulation et invocation d'évolutions, pas d'horloge scientifique globale; 03 Python : fourniture de trajectoires et fonctions, consultation temporelle, composition des primitives; 04 Data : dates/durées/unités, coordonnées, vues d'états, séries, matrices et interop; 05 Conformance : matrice exacte, gardes SPD, compatibilité des échelles et oracles de trajectoires; 06 Performance : accès historique, coût des pas, tenseurs implicites; 07 Build : standard et solveurs optionnels justifiés; 08 DX : distinguer temps scientifique, date et durée, exemples d'activités indépendantes. Dépendances : états, instances, relations, Mémoire, Valeurs, ER, Cohortes, Cascade et Contexte. Tests candidats : horloge corrigée, états asynchrones, matrice non SPD, f=0,5, intervalle vide, dérivée non disponible, incompatibilité de noyaux. 
