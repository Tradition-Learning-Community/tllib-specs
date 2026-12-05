# Lot 1.5 — Observations, évaluation, régulation, propriétés et optimisation

**Deuxième passe, chantier 01 — 4 décembre 2026.** [Méthode](../METHODE_ET_ORIENTATIONS.md), [1.1](01_CONSTITUTION_IDENTITES_INSTANCES_STRUCTURES.md), [1.2](02_REPRESENTATIONS_MATHEMATIQUES_EXPRESSIONS_FONCTIONS_OPERATEURS.md), [1.3](03_RESSOURCES_DONNEES_MODELES_ALGORITHMES_INTEROPERABILITE.md), [1.4](04_ACTIVITES_RELATIONS_INTERACTIONS_TRANSMISSION_COMPOSITIONS.md), [matrice et épreuves](05_MATRICE_RAPPROCHEMENT_ET_EPREUVES.md).

Entrées : 42 fiches des douze groupes, quatre documents de conception et quatre lots antérieurs au commit `cf2523be948b2fd23032e32dffbf222a7c8f1987`. 15 contrats, cinq acceptances et huit fichiers du registry au snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c` ; sept fichiers du produit au commit `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Lecture ciblée des besoins de consolidation, pas de retour au manuscrit. Les propositions ci-dessous ne modifient pas la norme et aucun test logiciel n'a été exécuté.

## 1. Continuité des quatre premiers lots

| Résultats utilisés | Contribution au lot 1.5 |
|---|---|
| AF11-01–06 | Sujets, références, qualifications, relations, vues et révisions ; distinguer instance vivante et contrat |
| AF12-01–07 | Propriétés, expressions, prédicats, normes, agrégats, gradients et optimisation ; compatibilité et réemploi |
| AF13-01–08 | Sources, accès aux observations, évaluateurs et moyens externes, portée des résultats, coûts et durée de vie |
| AF14-01–08 | Activité de référence, initiative, composition, autorité, distinction résultats/effets, réconciliation et isolation expérimentale |

Le besoin nouveau est de permettre au système d'examiner ce qui est réalisé, de distinguer les conclusions justifiées, d'orienter les travaux et de réguler effectivement. Ce n'est pas une couche indépendante de scoring. Les décisions IV du design ER, les études Robustesse/Équité et LD guident cette consolidation.

## 2. Observer une fois, examiner selon plusieurs besoins

| Besoin convergent | Exemples | Mécanisme réutilisable |
|---|---|---|
| Observer un travail | Prédiction, résidu, trace d'action, sortie de solveur | Source ou résultat référencé ; accès AF13 ; protocole et portée |
| Examiner une propriété | Principe, Capacité, manifestation de Compétence, Vertu | Prédicat, témoin, comparateur ou fonction AF12 ; attribution AF11 |
| Comparer une évolution | Identité, Imprégnation, Mémoire, dérive | Révisions, état de référence, contexte, observations dans le temps |
| Examiner une perturbation | Robustesse, Équité, Fidélité, autonomie | Protocole, groupe/contextes, comparateurs, scénario isolé AF14 |
| Examiner une qualification | Admission, maîtrise, validation, relais, Artefact | Contributions de sources habilitées, conditions et conclusion |
| Examiner l'apport du système TL | Low Data, coût, généralisation, robustesse | Comparaisons expérimentales et budgets, provenance |

**AF15-01 — Réutiliser les observations et leurs provenances sans fusionner les conclusions scientifiques.** Identifier les sujets concernés, la source, l'activité, la révision, la population/contexte, le protocole et les limites lorsque nécessaires ; ce ne sont pas des champs obligatoires pour tout scalaire. Une mesure calculée peut servir plusieurs examens si son sens et sa validité sont conservés. Ne pas recopier les données de modèle par domaine. Une observation peut être qualitative, partielle, externe, relationnelle ou numérique. L'observabilité est une responsabilité technique, ni neuvième objet TL ni obligation de journaliser toute activation. Distinguer observation directe, appréciation attribuée, estimation, résultat simulé et conclusion. Le sujet d'une mesure peut être un modèle ; celui de l'examen scientifique peut être D0, une relation ou la Tradition. Le passage demande une justification.

Exemple : une Pratique de régression produit des prédictions et des erreurs. Les mêmes sorties peuvent servir à une évaluation technique et à un examen de monotonie sur une portée définie. Des essais sous perturbation peuvent contribuer à une épreuve de stabilité. Ni cette erreur ni la réussite ponctuelle n'établissent à elles seules une Compétence, une Vertu ou l'équité de transmission. Un appel de hook n'est pas automatiquement une expression du Disciple. Les observations disponibles doivent rester utilisables même si un autre examen ne peut conclure.

## 3. Propriétés, conditions, preuves et qualifications

**AF15-02 — Partager les moyens d'examen, conserver le type de justification et les conditions propres à chaque propriété.** Une propriété n'est pas nécessairement une métrique numérique. Le mécanisme AF12-03 peut mobiliser une expression, une fonction, un ordre partiel, un prédicat, une recherche de témoin, une vérification de modèle fini ou une preuve fournie. Le résultat doit permettre de distinguer ce qui est satisfait ou réfuté dans la portée, ce qui reste non établi, et ce que l'opération n'a pas pu examiner (indisponibilité, type incompatible, erreur). Ces distinctions sont fonctionnelles ; pas de nouvelle énumération normative des états scientifiques ni de logique universelle imposée. Un Result<T> réussi n'est pas la vérité d'une propriété. Un échec technique n'est pas une réfutation.

| Usage | Examen candidat | Ce qui reste distinct |
|---|---|---|
| Principe | Propriété sur un domaine, expression ou relation de guidage | Satisfaction locale et universalité, attribution et transmission |
| Valeur | Application évaluative sur codomaine ordonné | Incomparabilité et absence de mesure ; pas de score forcé |
| Capacité | Témoin d'une possibilité admissible | Possibilité de l'unité, pas existence d'un algorithme sur le marché |
| Compétence | Manifestations et preuves selon conditions de maîtrise | Une manifestation ne suffit pas à une maîtrise |
| Vertu | Propriété de disposition dans des situations ou trajectoires | Préfixe fini, propriété future non établie ; robustesse technique distincte |
| Invariant / Fidélité | Préservation, borne ou comportement limite pertinent | Un score global peut masquer une violation ; référence et portée nécessaires |
| Théorème | Examiner hypothèses, calculs et certificats applicables | Test numérique ≠ preuve du théorème |

La constitution, les gardes d'activités, les qualifications et les réexamens peuvent partager la composition logique des conditions déjà étudiée en 1.1/1.2. Ne pas imposer une preuve formelle pour chaque utilisation, ni faire d'une observation statistique une preuve universelle. Pour un domaine fini exhaustivement connu, une énumération peut vérifier un quantificateur ; pour un domaine incomplet, elle ne fournit qu'un examen limité. Un témoin négatif peut réfuter une proposition universelle dans sa portée ; l'absence de contre-exemple observé ne la prouve pas. La reconnaissance reste une décision scientifique autorisée, pas un effet de la seule satisfaction d'un prédicat.

## 4. Agrégations et évaluations multisources

ER, Communauté, Initiation, Validation, Cohorte, Cascade, Fidélité et Équité partagent la collecte de contributions, la sélection des sources admissibles, le filtrage, la comparaison et certaines agrégations. Préserver identité, habilitation, contexte, pondérations et désaccords. Les sources (Maître, pairs, soi, Communauté, Conseil, autres) ne sont pas interchangeables.

**AF15-03 — Mutualiser collecte, contrôle et agrégation des contributions, non leurs règles scientifiques.** Les opérations de somme pondérée, moyenne, produit de puissances, minimum et conjonction utilisent les primitives AF12 ; ne pas imposer un agrégateur unique. Une appréciation non numérique ou une relation d'ordre partiel peut être conservée sans conversion. Distinguer valeur nulle attestée, ensemble vide, information manquante et source non applicable. Quand un contrat exige toutes les sources, conserver les résultats partiels sans annoncer un agrégat complet. Eviter normalisations/clamps automatiques. Si une moyenne partielle est utile, la désigner comme telle avec sa population et sa règle, pas E_total.

### Rapprochement vérifié : EVALUATION-013, TRL-091/098, FIDELITY-017

- EVALUATION-013 demande les quatre évaluations, poids déjà conformes, somme pondérée, produit géométrique et synergie. Le registre et les acceptances exigent absence d'E_community => CommunityEvaluationUnavailable, poids non valides => erreur sans projection ni renormalisation. Réutiliser sources/évaluateurs disponibles plutôt qu'exiger leurs résultats finaux si calculables dans la portée. Pas de formule communautaire inventée.
- TRL-091 demande une population non vide, évaluations, poids, reconnaissance et lambda ; TRL-098 exige les deux seuils simultanés M et L, sans score de substitution. La fiche Validation relève que les poids de 094 somment à 1 puis que 091 divise encore par n. Avec avis identiques à 0,8, reconnaissance nulle et poids uniformes normalisés, M=0,8 pour n=1 et 0,2 pour n=4. Contre-épreuve de conception (non test exécuté). Si l'objectif est une moyenne indépendante du nombre de juges, proposer suppression du facteur 1/n supplémentaire ; si la pénalité de taille est voulue, la justifier. Instruire la révision de 091/094 ; ne pas modifier silencieusement la formule.
- FIDELITY-017 : conjonction de quatre preuves, dont validation communautaire et accord explicite du Maître d'origine. Réutiliser les références aux décisions et observations existantes sous leurs conditions, non une note de validation seule. Le résultat d'éligibilité ne réalise pas le passage (AF14-05).

Ces trois usages peuvent partager l'infrastructure d'examen et les réductions, mais ne partagent ni formule universelle ni autorité. Une normalisation calculée correctement n'établit pas la légitimité des poids.

## 5. Réguler : du diagnostic à l'effet et au réexamen

ER, Réflexivité, Identité, correction de dérive, Guidage, adaptation contextuelle et correction de fidélité convergent sur une même responsabilité : examiner, identifier une insuffisance éventuelle, proposer ou choisir une intervention admissible, l'appliquer si autorisée, observer son effet et réexaminer. Le parcours peut être partiel, composé dans un appel, ou repris ultérieurement. Pas de chaîne obligatoire pour toute évaluation.

**AF15-04 — Mutualiser le mécanisme d'intervention et de réexamen, pas les lois de correction.** Une correction peut mobiliser un changement de Pratique, de Guidage, de contenu, de relation, un solveur ou une action externe ; elle ne se réduit pas à une mise à jour de poids. Distinguer score, diagnostic, proposition, décision, opération, modification effectivement constatée et effet scientifique. Une correction calculée n'est pas une correction appliquée. Réutiliser AF14-06 pour cohérence et réconciliation ; si les états ou conditions ont changé, réexaminer avant l'effet. Les conclusions doivent servir les activités et pouvoir provoquer des sollicitations selon les mécanismes autorisés (AF14-04) ; ne pas construire un simple tableau de bord. Aucune intervention automatique sur la seule base d'une valeur, ni procédure d'autorité inventée.

Cas de la monotonie : une propriété non décroissante définie sur une portée est violée par des prédictions observées. D0/M0 peuvent examiner le défaut et la pertinence de la propriété, choisir une Pratique contrainte ou demander d'autres observations. Un optimiseur/solveur externe peut réaliser cette Pratique. Vérifier les propriétés et résultats après intervention. Si l'appel échoue après modification possible, réconcilier la ressource avant une nouvelle tentative. La correction de la ressource et l'appropriation de la propriété par D0 restent distinctes.

### Anomalies de réalisation : ne pas multiplier les descripteurs

| Source vérifiée | Problème fonctionnel | Piste concrète non normative |
|---|---|---|
| REGULATION-006 | Addition scalaire d'erreur quadratique et matrice de relaxation sans règle de compatibilité | Conserver les termes séparés ; pour un modèle de feedback paramétré et consensus défini, qualifier un objectif de consensus et un optimiseur sur W_f, sans prétendre calculer le RHS source |
| REGULATION-016 | A négative définie dans A(X_ideal-X) implique -Ae répulsif dans le sous-modèle homogène | Si correction attractive recherchée, instruire A positive définie pour le modèle euclidien à cible fixe ; réemploi d'opérateurs de correction, pas de garde publique comme produit final |
| IDENTITY-005 / REFLEXIVITY-003 | Terme de gradient à signes opposés et espaces potentiellement incompatibles | Partager l'examen de Phi et ses dérivées sur espace compatible ; conserver les RHS distincts, examiner une correction négative du gradient déjà présente dans 27-003 |
| FIDELITE (fiche) | Scores/distances d'examen ne construisent pas un opérateur de correction | Séparer examen, opérateur fourni ou recherche admissible et effet ; pas de somme de scores traitée comme transformation |
| TRL-064 (1.4) | Décroissance conditionnée à existence de L | Examiner si L est définie, pas d'arrêt universel ni preuve par baisse de loss |

Contre-épreuve déjà issue de la première passe : cible fixe 0, e(0)=1 et A scalaire -1 donnent e(t)=exp(t) pour la partie homogène ; A=+1 donne exp(-t). Le second modèle est une piste de révision, pas la conformité à 19-016. Pour un modèle euclidien de Phi différentiable, le sens négatif du gradient dans 27-003 est déjà une opération source, mais les autres termes et un pas d'intégration peuvent empêcher la décroissance. Pas de fusion d'équations ni de preuve générale de convergence. Le registry confirme dépendance scientifique d'Identité pour 27-003, runtime vide : partager les calculs de propriété définis, pas imposer tout le domaine 26 en préalable.

## 6. Robustesse, Équité, Fidélité : partager les protocoles, pas les scores

| Besoin | Réemploi | Particularité à préserver |
|---|---|---|
| Robustesse | Comparateurs, perturbations, propriétés, scénarios AF14-07 | Préservation, adaptation et récupération ; distinguer technique et systémique |
| Équité | Populations, accès, évaluations multisources, contraintes | Distribution de participation, reconnaissance et bénéfices ; pas uniformité imposée |
| Fidélité | Référence au noyau, propriétés, projection/norme, comparaison | Préserver les invariants pertinents, innovation compatible ; pas distance entre poids par défaut |
| Autonomie | Comparaisons de continuations, initiatives, retrait d'assistance | Contrefactuel défini, conditions de poursuite, pas écart de performance seul |
| Réflexivité | Auto-observation et comparaison, intervention | Sujet et cohérence identitaire ; pas une métrique générique de modèle |

**AF15-05 — Consolider les mécanismes d'épreuve et de comparaison contextualisés.** Une expérience de perturbation peut utiliser les mêmes moyens que l'évaluation ordinaire, en associant référence, variation, protocole, résultats et limites. Garder résultats locaux et globaux distincts ; une moyenne favorable ne remplace pas une condition forte. Les quatre formes de robustesse et les huit facteurs de son indice ne sont pas deux listes à fusionner. Ne pas inventer une correspondance. Un groupe absent des données n'a pas une erreur nulle. Ne pas déduire injustice d'un seul écart ni imposer un critère universel de parité. Conserver preuve et portée de l'invariant ou noyau examiné, sans exiger un noyau complet à la fondation. L'examen peut être partiel et utile.

Cas ROBUSTNESS-002 : contrat et registry préservent min sur F_ess et inf des normes des perturbations satisfaisant performance et fidélité, sans procédure de recherche. Si p=0 appartient au domaine et les deux conditions sont déjà satisfaites à p=0 pour un f admissible, l'infimum correspondant vaut 0. Ce n'est pas une marge avant défaillance. Candidat de produit : évaluer sur un ensemble de perturbations défini les conditions de performance et fidélité, avec épreuves de défaillance ; si le besoin est la marge de défaillance, instruire une révision de l'ensemble recherché (violations), et les cas état déjà défaillant/aucune défaillance observée/domaine fini ou continu. Ne pas transformer un minimum observé en garantie globale. Réutiliser mécanismes d'évaluation et recherche existants. Ne pas confondre cette définition avec ROBUSTNESS-023 (spectrale) ; réemploi du Laplacien AF12-05, révision de la frontière qui exige les quantités finales externes.

## 7. Optimiser sans imposer un modèle universel de l'apprentissage

Les fiches Maître, Principe, Vertu, Finalité, Régulation, Équité, Robustesse et Low Data demandent des recherches de candidats, contraintes, comparaisons, gradients ou solutions. La plupart peuvent mobiliser des outils éprouvés. Les critères TL déterminent ce qu'on examine ou cherche, pas un optimiseur universel.

**AF15-06 — Séparer problème d'optimisation, moyen de résolution, validation du candidat et décision scientifique.** Réutiliser expressions/fonctions AF12, ressources AF13 et activités AF14. Une recherche finie exhaustive, un solveur direct, une méthode de gradient, une recherche discrète ou un algorithme fourni sont des modes possibles. Ne pas imposer différentiabilité, loss, projection, normalisation ni objectif scalaire à toute situation. Conserver contraintes fortes séparées des préférences souples ; ne pas transformer un problème infaisable en succès par relâchement caché. Si une Mission reste ouverte, permettre l'examen de propriétés et la recherche de candidats sans solution cible connue. Un candidat calculé n'est pas un optimum prouvé, ni une décision reconnue. Ne pas faire d'un solveur le Maître.

Cas FAIRNESS-005/006 : 005 décrit une minimisation avec trois bornes supérieures de biais, deux bornes inférieures de performance/fidélité. 006 conserve valeur moins minimum pour les deux dernières, sans convention de signe des multiplicateurs. Candidat : transmettre directement les contraintes 005 à un solveur approprié dans un modèle défini (avec convention d'inégalité explicite), vérifier la faisabilité séparément ; instruire l'autorisation du calcul dans une révision de 005 et la convention duale de 006. Ne pas déduire KKT ou optimalité du Lagrangien brut. Si on utilise convention g<=0 avec multiplicateurs non négatifs pour minimiser, une borne inférieure v>=m s'exprime m-v<=0 : c'est une convention de réalisation proposée, non réécriture normative de 006. FAIRNESS-004 garde le dénominateur nul ; un dénominateur non nul ne suffit pas à établir l'admissibilité scientifique d'une décision corrigée. Ne pas appliquer une multiplication scalaire à une catégorie sans modèle.

Autres rapprochements : juste milieu de Vertu (minimiseurs potentiellement multiples), sélection J_sel non construite (LDA-008), buts évolutifs de Finalité, interventions du Maître et Guidage, adaptation du Contexte. Permettre recherche sur un domaine concret et critères disponibles, sans prétendre résoudre les formulations générales. Un Principe ou une Valeur peut orienter une contrainte, une architecture, une sélection ou une décision sans devenir une loss. Qualifier bibliothèques et algorithmes au chantier 3 ; pas de nouvelle dépendance arrêtée.

## 8. Seuils, calibration et frugalité expérimentale

**AF15-07 — Distinguer constantes source, paramètres contextualisés, quantités estimables et inconnues.** Réutiliser comparaison/gardes AF12 et références/révisions AF11. Une valeur source exacte comme FAIRNESS-017 (E_ctx_T > 0,6) est conservée avec comparaison stricte pour ce contrat ; elle n'est ni seuil universel ni valeur calibrée. Une valeur fournie porte ses conditions ; une calibration demande protocole, données, identification et évaluation indépendante. Ne pas choisir une valeur parce qu'un contrat ne la définit pas. Un paramètre non identifiable ne devient pas estimable par changement d'optimiseur. Distinguer tolérance numérique et seuil scientifique, intervalle d'incertitude et règle de décision. Si plusieurs valeurs satisfont la même observation, documenter l'ambiguïté plutôt que sélectionner arbitrairement un couple. Les paramètres peuvent évoluer selon conditions ; réévaluer les résultats dépendants (lot 1.6).

**AF15-08 — Mesurer l'apport de TL séparément de celui des ressources et connaissances initiales ; maîtriser le coût de ses propres examens.** Reprendre LD et AF13-07/AF14-08. Comparer A (apprentissage classique), B (apprentissage informé/réemploi sans fonctionnement TL) et C (mêmes informations pertinentes et moyens, avec TL), en rendant visibles les écarts de connaissances, modèle initial, ressources et coûts lorsqu'ils ne peuvent être égalisés. Le contraste B–C est indispensable pour attribuer un gain supplémentaire à TL. Distinguer expérience à budget égal et coût pour qualité cible comparable ; utiliser partitions indépendantes, répétitions appariées lorsque appropriées, dispersion et cas défavorables. Comptabiliser observations uniques et annotations, données générées/héritées, sélection, entraînement, temps bout-en-bout, mémoire, transferts, coût des Maîtres/providers et interventions, constitution/amortissement ; énergie seulement si mesurée. La robustesse, l'équité et la fidélité exigent leurs propres observations, pas seulement RMSE ou accuracy. Les benchmarks CPU/GPU cités dans le design sont des expériences techniques, pas des validations du bénéfice TL ; ils n'ont pas été reproduits ici.

Eviter les calculs/observations dupliqués, accéder aux données pertinentes à la demande, conserver un résumé lorsque suffisant au protocole, réutiliser valeurs valides. Une évaluation répétée peut être scientifiquement nécessaire (autre contexte, révision, perturbation, source ou répétition indépendante). Ne pas éliminer les preuves ou participants nécessaires à la reconnaissance au nom de la frugalité. Un cache de calcul ne remplace pas une nouvelle décision. Les coûts de coordination et de collecte doivent être mesurés aussi.

## 9. Existant, conformité et révision du programme

Au commit produit vérifié : Result<T> distingue valeur et erreur structurée ; ScientificReference, ReferenceCollection, UnresolvedItem et descripteurs offrent des mécanismes de provenance/validation documentaire. FeatureRegistry porte statuts scientifiques et d'exécution, provenance, validateurs et dispatch. Ces moyens ne constituent pas encore un moteur d'évaluation scientifique de participants vivants. Les tests partagés vérifient notamment statuts et références ; ils ne démontrent ni maîtrise, ni robustesse, ni réussite d'une régulation. Réutiliser le socle, ne pas transformer Result<T>, FeatureId ou ScientificStatus en états de qualification d'un Disciple.

Le document SPECS-LOCK-AND-CONFORMANCE confirme : handoff seul consommé par la chaîne logicielle verrouillée ; registry et maths servent la conception et l'autorité scientifique, pas des fichiers à interpréter au runtime. Le lock reste inchangé. La population observée (432 structurels, 237 conditionnels, 25 exécutables) n'est pas une cible de nombre d'opérations publiques. Les propositions de révision ci-dessus doivent être réconciliées avec les contrats et acceptances, puis avec une mise à jour auditable du snapshot. Les gardes nécessaires à l'exécution doivent rester ; les descripteurs de contradictions ou théorèmes sans usage opérationnel peuvent devenir références de documentation/conformité plutôt que fonctionnalités autonomes, après décision normative. Les tests scientifiques et techniques doivent rester distincts : exactitude du calcul, conditions et absence d'effet interdit, qualité expérimentale, portée de preuve.

## 10. Sortie cumulative

Les besoins nouveaux se concentrent sur observation/examen contextualisé, contributions multisources, conclusions et conditions, intervention/réexamen, épreuves comparatives, optimisation et calibration. Ils composent les références, calculs, ressources et activités AF11–14. Aucun moteur indépendant ER, Robustesse, Équité, Fidélité, Réflexivité, calibration ou optimisation n'est prescrit. Une spécialisation peut rester nécessaire si les opérations le justifient.

1.6 : déterminer quelles observations, références, révisions, preuves et effets doivent rester disponibles pour mémoire, réemploi, réévaluation et reprise ; distinguer histoire technique et influence scientifique. Le chantier 2 consolidera les besoins cumulés en primitives (et supprimera les doubles inventaires) ; le chantier 3 qualifiera les moyens existants et externes ; les chantiers 4–7 arrêteront les modes, responsabilités, architecture et programme. Les huit décisions AF15-01–08 restent candidates. Voir la matrice pour les sources, arbitrages et épreuves. Prochain lot : 1.6.
