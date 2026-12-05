# Finalité et téléologie évolutive — appartenance et réalisation

**Première passe critique, groupe 07 — 4 décembre 2026.** [Design V-01 à V-10](../../conception/dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `aeffe413fe3e0ec57c2ec1d62fe70eda6977f53c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/28-finality-and-evolutionary-teleology/finality-and-evolutionary-teleology.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/finality-and-evolutionary-teleology/catalog.json), 22 contrats lus (objectifs et interdictions; pour 22 et 23 également obligations), statuts vérifiés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`; code de référence des études précédentes `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Manuscrits non relus directement dans cette passe; les références théoriques aux §§3.18–3.21 proviennent du design. [Méthode R/E/A/Q](../README.md). Étude non normative : les réalisations, approximations et révisions proposées ne sont pas des API, équations scientifiques validées, ni des résultats expérimentaux. Aucun test effectué.

## 1. Fonctionnement à obtenir

Finalité = orientation par des buts scientifiques évolutifs dans l'espace d'états pertinent, avec priorité et contexte d'évolution. Mission (E,P), but d'un travail, objectif de calcul et Finalité ne sont pas interchangeables. Un Maître peut ignorer la solution; la bibliothèque doit permettre un but partiellement défini ou révisable. Les sous-variétés de TLS ne nécessitent pas un moteur universel de géométrie des ensembles. Une région définie par contraintes, un ensemble fini, un prédicat d'appartenance ou une fonction peuvent suffire aux opérations disponibles.

## 2. Réalisations candidates

| Besoin | Piste simple | Conditions |
|---|---|---|
| But particulier | Référence et description, ensemble de candidats ou contraintes/prédicat avec portée | Appartenance, distance, projection et dérivée sont des capacités distinctes. |
| Priorité et évolution | Ordre ou priorité explicitement fournis, contexte, versions et décisions | Ne pas supposer une priorité numérique ou un classement total universels. |
| Hiérarchie | Relations d'inclusion ou de dépendance de travaux, vues de buts | L'inclusion d'ensembles n'est pas un ordre d'étapes; pas de workflow rigide. |
| Réalisation | Distance à un ensemble défini, plus termes temps/contexte comparables | Pour ensemble fini non vide, minimum exact dans modèle donné; pour région fermée convexe euclidienne, projection par solveur si définie. |
| Attracteurs et préservation | Propriétés et observations d'évolution, conditions de noyau, preuves de convergence si disponibles | Une région atteinte à un instant n'est pas un attracteur; seuil seul ne garantit pas invariance. |
| Mise à jour de buts | Opérateur fourni ou modification contrôlée avec examen du noyau invariant et provenance | Une projection d'ensemble demande une notion d'image et comparaison. Pas d'édition libre des buts scientifiques. |
| Optimisation finalisée | Objectif composé, contraintes, fonctions d'état et de commande; solveurs disponibles si modèle défini | Ne pas réimplémenter optimisation, HJB, MPC ou RL comme cœur de TL. |
| Auto-finalisation | Pour un modèle fini de buts paramétrés, opérateur d'évolution sur paramètres, ou révision discrète de buts et preuves | Soustraire des sous-variétés n'est pas une opération générale. Paramétrisation, topologie et sens des gradients requis. |
| Indicateurs | Exponentielle de distance, coût actualisé, taux asymptotique ou estimation bornée | Le signe et les unités doivent rester explicites, pas de score global de Tradition. |

Exemple : un but de travail en régression peut être l'ensemble {a≥0} des coefficients compatibles avec une monotonie non décroissante. Dans R, la distance euclidienne à cet ensemble est max(0,-a). Une projection donne max(0,a). Exact pour ce cas fermé et cette métrique. Une monotonie stricte a>0 donne un ensemble ouvert dont la distance à 0 est zéro sans appartenance; ne pas confondre d=0 et satisfaction du prédicat. Ce modèle illustre une primitive utile pour des buts définis, pas une région TL automatiquement qualifiée. Pour une Finalité scientifique caractérisée par un ensemble de propriétés et conditions, une représentation par prédicats et preuves peut être plus fidèle et utile qu'un vecteur de tous les objets TL. Si le besoin est seulement de vérifier les conditions de réalisation, aucun solveur de distance n'est nécessaire.

## 3. Révisions à instruire

- 002 : G_imm⊂G_int⊂G_ult implique qu'un état appartenant à G_imm appartient déjà à G_ult. Cela ne formalise pas une progression temporelle nécessaire. Séparer inclusion de régions et relation de contribution/dépendance des buts; construire le mécanisme utile au parcours ouvert.
- 003/022 : les pénalités temporelles/contextuelles doivent avoir des échelles compatibles avec la distance d'état. Si d_real<0, exp(-d_real)>1, et d=0 ne prouve pas appartenance. Pour un cas de distance euclidienne non négative avec termes non négatifs, l'indice appartient à (0,1]; la propriété dépend des hypothèses. Ne pas clamp ni déclarer une mesure universelle.
- 006 : pi_N(G) peut être une image d'ensemble, non un point. Pour un modèle défini, examiner préservation de propriétés du noyau pour tout état admissible, ou comparaison d'images par une distance d'ensembles explicitement définie. Une vérification d'échantillons ne démontre pas forall. Ne pas imposer la distance de Hausdorff sans besoin.
- 007–011 : signe de la pénalité Psi et terme de préservation dans Hamiltonien à préciser avec convention min/max. Si le but est de minimiser une perte et préserver P_pres>theta, étudier une contrainte explicite ou une pénalité monotone justifiée; utiliser [scipy.optimize.minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html) ou solveur du développeur sur un problème compatible. Une pénalité finie ne rend pas la frontière répulsive à elle seule. L'optimisation HJB nécessite dynamique, conditions terminales et espace; elle n'est pas requise pour gérer un but et évaluer un prédicat.
- 012–014 : pour une famille de régions paramétrées par q, une évolution de q peut être étudiée si elle induit des régions admissibles et des propriétés préservées. Une moyenne de centres d'attracteurs ne donne pas toujours un but admissible (deux régions disjointes, centre entre elles). Une révision discrète contextualisée peut être une réalisation plus simple pour un système TL vivant. Ne pas choisir une loi de modification sans justification.
- 019/020 : si d_real(t)=d0 exp(-a t), d0>0,a>0, la limite log(d_real)/t vaut -a. Nommer explicitement exposant signé ou proposer un taux de décroissance positif avec convention distincte. Un ajustement sur fenêtre finie est une estimation, non la limite; traiter distance nulle et échelle de temps. Les hypothèses de contraction et invariance doivent être réellement établies avant toute certification.

Ces déclinaisons peuvent permettre un produit opérationnel même si la variété de toutes les sous-variétés n'est pas construite. Les opérations choisies doivent servir les buts et préserver les propriétés scientifiques utiles, pas imposer la notation pure.

## 4. Contrats (TLC-FC-28-FINALITY-AND-EVOLUTIONARY-TELEOLOGY-)

| ID | Statut | Travail |
|---|---|---|
| 001–002 | S | Espace des buts et inclusion/stades |
| 003 | C | Agrégation des distances/termes finaux fournis |
| 004–006 | S | Attracteurs, U, projection du noyau non construite |
| 007 | C | Coût composé fourni |
| 008 | S | Signe Psi |
| 009 | C | Hamiltonien brut |
| 010–011 | S | Signe et HJB sans solveur |
| 012 | C | RHS auto-finalisation fourni |
| 013–018 | S | But émergent, système état–but–commande, théorèmes et frontière non prouvés |
| 019 | C | Exposant asymptotique fourni |
| 020 | S | Convention de signe |
| 021 | C | Intégrale actualisée fournie / horizon non nul |
| 022 | E | exp(-distance fournie) |

15 S/6 C/1 E. Les gardes et théorèmes ne constituent pas des services de but vivant. Réutiliser mécanismes de propriétés/conditions, contexte, activités et changements de versions; mutualiser calculs généraux avec ER, Robustesse et Cascade. Examiner les directives qui externalisent tous les résultats au développeur, celles qui n'apportent pas d'opération utile et celles qui exigent une reformulation. Aucune modification normative ici.

## 5. Appartenance et dépendances

01 : sémantique de buts, conditions de réalisation, évolution et préservation, opérations TL et compositions; 02 : invocation de moyens de réalisation et révision, autorisation/effets, contexte, pas de planificateur obligatoire; 03 : interfaces de buts et prédicats, composition avec solveurs/ressources classiques; 04 : régions/ensembles, fonctions, représentations paramétrées, références d'états et compatibilité; 05 : oracles de distance, appartenance et préservation, contre-exemples, portée des théorèmes; 06 : coûts de recherche, projection et optimisation, ne pas matérialiser un espace infini; 07 : solveurs facultatifs, chaîne existante; 08 : Mission ouverte, buts révisables, distinction objectif de travail/Finalité. Dépendances : Mission, propriétés et objets, états/relations, Contexte, Temporalité, Identité, ER, Tradition et Fidélité. Cas : ensemble vide/ouvert, d=0 hors ensemble, projection non définie, but modifié avec noyau perdu, coût signé, T=0, exposant négatif, but inconnu de M0. Aucun test exécuté.
