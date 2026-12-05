# Capacité — appartenance et réalisation

**Première passe, étude critique non normative — 4 décembre 2026.** Design au commit `444783fd54053494d44c5d18cb06eaf8cd319442`, handoff verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`. Sources : [étude de conception](../../conception/objects/CAPACITE_INDIVIDUELLE_FORMALISATION_MATHEMATIQUE_ET_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/11-capacities/capacities.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/capacities/catalog.json), 15 fichiers contract.json examinés; statuts confrontés à l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode R/E/A/Q](../README.md) : représenter, réaliser exactement dans un modèle défini, approximer sous hypothèses, ou approfondir une question scientifique. Toutes les propositions sont candidates, pas des API ou dépendances arrêtées.

## 1. Travail à réaliser

Capacité : potentiel opératoire d'une unité, non ressource, algorithme ou tâche. L'espace global Cp est une somme directe des composantes innée, acquise, latente, émergente dans un espace de Hilbert; une Capacité individuelle n'est pas obligatoirement un vecteur de ces quatre nombres. Le design C-P propose Possible_D,c(omega) ssi il existe B parmi les moyens effectivement mobilisables de D sous omega, satisfaisant une propriété Phi_c. C'est une caractérisation candidate, pas une définition normative supplémentaire. Les moyens disponibles ne prouvent pas leur mobilisation effective ni la qualification scientifique.

## 2. Déclinaisons computationnelles

| Structure | Piste candidate | Conditions |
|---|---|---|
| Somme directe et potentiel latent | R : références et blocs; E : somme directe finie d'espaces définis; A : projection/troncature de sous-espaces | Vérifier bases, indépendance et correspondances; un bloc de paramètres n'est pas une capacité. Latent inconnu non assimilé à zéro. |
| Variété hilbertienne et métrique riemannienne (§13.1) | E : modèle fini à cartes et métrique g fournies, espace tangent via coordonnées/Jacobiennes; A : discrétisation ou sous-espace | Les géodésiques requièrent une métrique admissible, conditions et méthode; une distance euclidienne n'est pas une approximation garantie d'une métrique inconnue. Courbure/difficulté : correspondance scientifique à établir. |
| Propriété individuelle Phi_c | E : prédicat ou expression contextualisée, possibilités via opérateurs admissibles identifiés | Réutiliser représentation de Principe sans assimiler les objets. L'ensemble des moyens de l'unité n'est pas le catalogue de tous les algorithmes possibles. |
| Quantificateur existentiel | E : témoin constructif ou recherche exhaustive sur ensemble fini connu; A : exploration/optimisation non exhaustive | Trouver un témoin ne prouve pas acquisition; ne pas conclure absence si domaine incomplet; ne pas introduire un taux de réussite arbitraire. |
| Actualisation A, innovation G | R : signatures; E : opérateur fourni, pré/postconditions et preuve; lien à Compétence | Cp dans Hilbert et Ca dans R^m : ne pas soustraire/comparer ou mesurer sans application/identification justifiée. |
| Dynamique et Hamiltonien (§7–13) | E : composition des termes définis; A : intégration, stochasticité ou gradient sur modèle fini | Réutiliser solveurs, quadrature et AD; l'énergie cognitive n'est pas joules/compute. Vérifier termes, unités, signes, coefficients, bruit et invariants. |
| Affinité, validité, métriques | R/E : prédicat sur contexte si fourni; ratios et normes calculables sous domaines définis | Inverse de norme latente et ratios exigent dénominateurs non nuls; pas de seuil, mesure ou échelle inventés. |
| Capacité collective | E : opérateurs définis sur population et espace commun; A : estimation si population partielle et hypothèses | La moyenne ne couvre pas le terme de synergie; capacité collective ≠ somme de capacités des acteurs. |

La géométrie théorique n'impose pas un package universel de géométrie différentielle. Si un cas concret est euclidien, vecteurs, produits et normes standards peuvent suffire. Pour une métrique variable définie, la matrice métrique et ses dérivées permettent d'étudier localement distances et courbure avec algèbre/AD; ne pas sélectionner un modèle à courbure nulle par défaut. Pour une projection orthogonale sur sous-espace d'un Hilbert, comparer énergie conservée et résidu quand norme connue; la réduction de dimension ne prouve pas la disparition d'un potentiel.

**Exemple de design C4.** La capacité à conserver une relation lors d'une perturbation non pertinente peut être étudiée par propriété sur deux entraînements et leurs sorties. Theil–Sen est un moyen externe possible, pas la Capacité. Un témoin peut être fourni pour un domaine défini, puis sa mobilisabilité par D, sa portée et ses conditions sont examinées. Une recherche sur plusieurs algorithmes ne crée pas automatiquement les capacités correspondantes.

## 3. Contrats

Préfixe TLC-FC-11-CAPACITIES-. 15 structural_only.

| IDs | Obligation |
|---|---|
| 001,002,003 | Descripteurs/AST et bundle de contraintes, axiomes et maîtrise; blockers conservés |
| 005,006 | Descripteur dynamique et deux nœuds indépendants, pas de simulation |
| 007 | AST de type Hamiltonien, pas d'énergie calculée |
| 008,009 | Huit équations et bundle de deux équations (validité, collectif) |
| 010,011 | Métriques et métrique riemannienne non évaluées |
| 012 | Index des tokens Hilbert/Riemann |
| 013,014 | Symbole de capacité émergente et signature d'actualisation, pas d'application |
| 015 | AST de prédicat, pas de seuil/membership calculé |
| 018 | Descripteur relationnel aux endpoints inconnus |

Les 15 packages requièrent essentiellement conservation, assemblage, signature et refus. Les mathématiques indiquent néanmoins des besoins communs en espaces, propriétés, opérateurs, trajectoires et observation. Examiner les problèmes de typage et les conventions de mesure en amont plutôt que traiter tous ces opérateurs comme définitivement opaques. Pas de révision normative ni d'exécution de 011 parce qu'une bibliothèque sait calculer une géodésique.

## 4. Appartenance et dépendances

01 : sémantique de potentiel/actualisation, propriétés et identité de Capacité, assemblage des contrats via primitives communes. 04 : espaces et représentations, projection, types/domaines, interop numérique, liens aux ressources de D. 02 : recherche/sollicitation d'opérateurs ou témoins autorisés, exécution et résultats distincts, pas d'actualisation implicite. 03 : fournir une propriété et des moyens existants, accès aux preuves, composition de primitives sans deuxième moteur. 05 : contrats, limites de quantification et attribution, invariants des projections, tests sous espaces compatibles. 06 : coût de recherche/exploration, opérations implicites et évitement de matérialisation. 07 : pas de dépendance spécialisée en géométrie imposée; 08 : exemples de potentiel connu/non constaté, ressources partagées, portée et témoins.

Dépendances : individu et état, Principe (propriétés distinctes), fonctions, relations, Valeurs/Vertus, Compétence, Pratique, contexte et évaluation. Réutiliser NumPy/Eigen, solveurs, AD et scikit-learn fourni par le développeur selon besoins. Cas à éprouver : témoin présent, domaine incomplet, espace non compatible, projection finie, opérateur opaque, norme nulle, ressources disponibles mais non mobilisables. 

Aucun test logiciel ou scientifique exécuté, aucune dépendance choisie, aucune modification des contrats. Les acceptances détaillées et la sélection finale des bibliothèques seront examinées lors de la qualification; les questions ouvertes n'interdisent pas les travaux indépendants.
