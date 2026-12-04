# Validation — appartenance et réalisation

**Groupe 09, première passe critique — 4 décembre 2026.** [Parcours D0](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), design au commit `c9690bcab14bf5baed6f01086c0aaa1c4459ce24`; [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/34-transmission-lifecycle/validation-phase.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/transmission-lifecycle/catalog.json), contrats TLC-FC-34-TRANSMISSION-LIFECYCLE-090–098 (objectifs lus, statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json)). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Manuscrits non relus directement ici; références aux chapitres 14–22 issues du design. Les pistes de réalisation et contre-exemples ne modifient pas les directives en vigueur et ne sont pas des tests exécutés.

## Fonctionnement et réalisations

La Validation communautaire mobilise valeurs collectives, mémoire narrative, matrice de validation et système de légitimation. Réutiliser Communauté, ER, Équité, références de sources et conditions. Distinguer demande, préparation, convocation, activation, évaluations, décision, reconnaissance et légitimation; responsabilités composables sans workflow imposé. Une performance ML ne suffit pas, et une Communauté constituée ne garantit pas jury/quorum.

| Besoin | Réalisation candidate |
|---|---|
| Evaluateurs | Références d'acteurs habilités, preuves de compétence et population à examiner, avis contradictoires conservés. |
| Activation | Conjonctions des conditions source avec seuils fournis, convocation et disponibilité; pas de jury fictif. |
| Pondération | Produit de trois facteurs et normalisation, gardes d'ensemble vide et somme nulle. |
| Matrice M | Agrégat des évaluations et reconnaissance formelle, référence au candidat et au contexte, pas de score universel. |
| Légitimité | Etat et observations séparés, dynamique si modèle compatible, événements et preuves de reconnaissance. |
| Décision | Prédicat final sur M et L, décisions et effets habilités distincts, réexamen possible. |

091 et 094 : les poids normalisés somment à 1 si dénominateur non nul. M divise encore leur somme pondérée par le nombre d'évaluateurs. Exemple analytique : n évaluateurs identiques, facteurs de poids tous 1, v=0,8, terme de reconnaissance nul. w=1/n, M=0,8/n; pour n=1 M=0,8, pour n=4 M=0,2. Si l'objectif est une moyenne pondérée indépendante du nombre de juges, le facteur 1/n supplémentaire est à revoir explicitement. Si une pénalité de taille est intentionnelle, la justifier; ne pas corriger le contrat en silence. Le facteur de convocation non binaire fait du produit d'activation un score éventuel plutôt qu'un indicateur; une condition de convocation booléenne peut être étudiée si le besoin est l'activation. Aucune décision par simple arrondi. Les poids négatifs, somme nulle et plages de M/L nécessitent domaine valide, aucune normalisation inventée. La légitimité peut être observée par des mécanismes autorisés; une dynamique linéaire stable en modèle particulier ne garantit pas stabilité des sauts rituels. Les corrections d'équité relèvent du domaine 21, pas d'une seconde implémentation. La sortie conjointe M>=theta_M et L>=theta_L selon design, à vérifier dans les acceptances avant codage, ne confère pas seule la maîtrise transmissive.

## Couverture contractuelle

090 S (quatre composantes); 091 C (M); 092–093 S (garde et activation); 094 C (poids); 095–097 S (garde, équité, rite/L); 098 C (conditions conjointes). 6 S/3 C. Mutualiser les agrégats et les gardes avec ER; instruire correction de l'agrégation si effet contraire au besoin. Tests futurs : population vide, convocation fractionnaire, facteurs nuls, n=1/4 à avis identiques, M favorable L insuffisant, seuil exact, refus puis reprise, preuve d'autorité absente.
## Appartenance candidate et dépendances

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Conditions scientifiques de validation et légitimation, compositions ER et règles d'effets. |
| 02 Runtime & Providers | Examen, invocation des sources et activités, décisions et réévaluation. |
| 03 Python API & Bindings | Fourniture d'évaluateurs et critères, consultation et composition. |
| 04 Data & Interoperability | Populations, poids, observations, références temporelles et preuves. |
| 05 Scientific Conformance | Oracles de pondération et agrégation, quorum, légitimité, attribution. |
| 06 Performance & Optimization | Agrégats et filtrage sans NxN systématique, coût des évaluations. |
| 07 Build, CI & Distribution | Chaîne commune et dépendances justifiées. |
| 08 DX & Documentation | Exemples de validation partielle, ajournement, avis divergents. |

La répartition reste une hypothèse à confronter aux mécanismes communs et au code. Pas de classe C++/Python imposée par phase, pas de deuxième moteur scientifique, pas de dépendance arrêtée.
