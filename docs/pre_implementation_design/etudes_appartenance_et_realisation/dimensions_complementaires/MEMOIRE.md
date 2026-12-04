# Mémoire — appartenance et réalisation

**Première passe critique, groupe 07 — 4 décembre 2026.** [Design V-01 à V-10](../../conception/dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `aeffe413fe3e0ec57c2ec1d62fe70eda6977f53c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/23-memory/memory.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/memory/catalog.json), 10 contrats lus (objectifs et interdictions; pour 22 et 23 également obligations), statuts vérifiés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`; code de référence des études précédentes `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Manuscrits non relus directement dans cette passe; les références théoriques aux §§3.18–3.21 proviennent du design. [Méthode R/E/A/Q](../README.md). Étude non normative : les réalisations, approximations et révisions proposées ne sont pas des API, équations scientifiques validées, ni des résultats expérimentaux. Aucun test effectué.

## 1. Fonctionnement à obtenir

La Mémoire scientifique désigne l'influence opératoire des histoires admissibles sur les activités et états. Elle ne se réduit ni à une sauvegarde, ni à l'Expérience vécue, ni à un journal ou un checkpoint. Elle peut mobiliser des représentations historiques, des schèmes accessibles ou distribués, des noyaux et opérateurs. Distinguer conservation technique, accès/rappel, pondération, influence effective et qualification de la préservation. Réutiliser les ressources existantes sans recopier tous les modèles, données ou états. La mémoire implicite et explicite de l'Imprégnation (domaine 34) nécessite une étude propre; pas d'identification automatique à 23.

## 2. Réalisation computationnelle

| Besoin | Piste candidate | Limite |
|---|---|---|
| Histoires | Références d'états et fonctions de lecture par temps/révision, traces partielles, états persistants | Une suite discrète ne satisfait pas C1 sans modèle; preuve d'admissibilité distincte. |
| Mémoire collective | Si histoires en même espace vectoriel et mesure finie connue, somme pondérée sur les histoires fournies | Une moyenne n'est pas l'intégrale universelle; préciser mesure, poids, alignement temporel, valeurs compatibles. |
| Noyau adaptatif | Exponentielle, distances et normes fournies ou calculées dans un espace défini | Coefficients et gradients non inventés; même mécanisme numérique qu'ER/robustesse. |
| Passé continu et événements | Quadrature/convolution ou opérateur externe; somme des contributions événementielles | Delta_epsilon et poids à définir; ne pas assimiler un événement à une impulsion normalisée sans justification. |
| Noyau mnésique | Association d'histoires identifiées, poids et preuves sur la période | Le forall temps sur une fenêtre finie ne prouve pas le noyau invariant. Seuil ne démontre pas minimalité ni perte irréversible. |
| Système héréditaire | RHS sur états et résumés historiques, filtre récurrent dans un cas défini, dérivées par modèle | Réutiliser fonctions, solveurs et événements; distinguer les noyaux K1/K2 et Temporalité. |
| Influence historique/résilience | Agrégat et intégrale de trajectoire, indicatrice et comparaison | Une mesure de vitesse peut favoriser une variation rapide sans établir la récupération. |

**Exemple économique** (modèle particulier proposé, pas une substitution normative à 004) : pour un noyau stationnaire exp(-beta(t-s)), beta>0, et un signal X constant égal à x_k sur un intervalle de durée h, le terme continu I(t)=int_0^t exp(-beta(t-s))X(s)ds satisfait I_{k+1}=exp(-beta h)I_k + ((1-exp(-beta h))/beta)x_k. Exact pour l'interpolation constante choisie. Avec beta=0, limite I_k+h x_k. On peut donc conserver un accumulateur par coordonnée au lieu de toutes les traces pour ce calcul. Le noyau adaptatif complet dépend de X(t) et des gradients; la récurrence ne s'y applique pas en général. Comparer une quadrature de référence et le filtre, mesurer erreur sur signal variable, et conserver les histoires nécessaires aux autres opérations. Réutiliser [scipy.signal](https://docs.scipy.org/doc/scipy/reference/signal.html) (convolution/filtrage) pour les modèles compatibles; une fonction simple ou l'algèbre native peut suffire pour la récurrence.

Les histoires peuvent rester dans des supports externes ou un stockage choisi par l'application. Ne pas créer une base de données scientifique obligatoire. Un accès paresseux, un index temporel, une fenêtre ou un résumé sont des options techniques; documenter pertes, provenance et récupération. Pour une intégrale sur passé long, une troncature est acceptable si le noyau et les bornes permettent une erreur défendable. Sinon annoncer le périmètre, pas une approximation garantie. Les poids d'un réseau ne sont pas automatiquement des poids d'histoires.

## 3. Problèmes à instruire

Le théorème de stabilité (008) ne suit pas des seules hypothèses listées. Contre-exemple pour leur lecture littérale : choisir K1=K2=0, G_i=0, F(X,.,.)=X en dimension 1, X*=0. Le champ est Lipschitz, les gradients bornés, la norme d'un noyau nul est <1, mais X(t)=X(0)exp(t) diverge. Il faut des hypothèses de dissipation/contraction sur F et des bornes de couplage; ne pas faire d'un test numérique une preuve. Dans le cas particulier X'=-aX avec a>0 et histoire sans influence, on obtient une décroissance exacte, qui n'établit pas le théorème général. Examiner la correction de la directive et les conditions adaptées aux modèles réellement utilisés.

La résilience 010 est nulle pour X constant, même si la mémoire est entièrement préservée, et augmente avec la vitesse dans le voisinage autorisé. Elle peut mesurer une activité de variation compatible avec la référence, plutôt qu'une capacité générale de récupération. Étudier séparément conservation, retour après perturbation et variation; ne pas imposer un score universel. La minimalité du noyau demande un examen de dépendances et de perte d'identité, pas la simple suppression de fichiers.

## 4. Contrats (TLC-FC-23-MEMORY-)

| ID | Statut | Travail |
|---|---|---|
| 001 | C | Admissibilité sur preuves C1, borne de dérivée et P>theta |
| 002 | S | Intégrale collective sans mesure/espace construits |
| 003 | C | Intégrale fournie + somme événementielle |
| 004 | E | Noyau exponentiel adaptatif |
| 005 | S | Seuil forall et minimalité/légitimité non définies |
| 006 | C | F avec termes héréditaires fournis |
| 007 | C | Somme de dérivées de convolutions fournies |
| 008 | S | Stabilité non certifiée |
| 009–010 | C | Intégrales d'impact et résilience, horizon et conditions |

3 S/6 C/1 E. Représentation et opérateurs sont mutualisables avec Temporalité, Expérience vécue et Cascade. Les 002/005/008 ne doivent pas devenir une API d'archivage de lacunes. Étudier réalisations concrètes sur ensembles finis, mécanismes de conservation et modèles stables, puis réviser les directives utiles.

## 5. Appartenance et dépendances

01 : sémantique des histoires et opérateurs mnésiques TL, composition et conditions; 02 : invocation et mobilisation du passé dans activités, continuité et effets; 03 : fourniture de sources historiques et noyaux, composition avec ressources externes; 04 : vues de traces, accès par révision, formats et ownership, échanges avec stockage choisi; 05 : oracles de noyau/récurrence, preuves de perte/approximation, stabilité et attribution; 06 : coût des accès, résumés et filtres, mémoire et copies; 07 : réutiliser chaîne, outils de signal optionnels; 08 : exemples rappel/conservation/checkpoint et effets distincts. Dépendances : Temporalité, états, références, Expérience vécue, Pratique, Tradition, Contexte et activités. Cas candidats : horizon zéro, noyaux incompatibles, événement absent, histoire partielle, filtre vs quadrature, perte de référence externe, stabilité contre-exemple, réutilisation sans copie. 
