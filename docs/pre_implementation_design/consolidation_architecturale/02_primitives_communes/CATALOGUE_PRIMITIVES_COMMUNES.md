# Catalogue intégré des primitives communes — chantier 2

[Cadre et arbitrages 2.1–2.4](README.md) · [Traçabilité et épreuves](TRACABILITE_ET_EPREUVES.md).

Version de travail issue du chantier 1, commit `23aafc139434d2e67ce17f610f6c84a4f22b9875`. **41 unités fonctionnelles candidates** dans un catalogue unique ; les regroupements ci-dessous facilitent la lecture, ne définissent ni cinq modules ni des classes. Identifiants PCxx uniquement pour la traçabilité de conception ; aucune API, signature C++/Python, dépendance externe, taille de type ou version normative imposée.

Nature : S = type/structure ou représentation ; O = opération ou famille d'opérations à même garantie de base ; R = responsabilité/service fonctionnel (peut se réaliser par composition sans classe autonome) ; C = contrat de frontière/garantie. Une ligne peut couvrir plusieurs formes compatibles ; ses variantes ne sont pas interchangeables. Les opérations mathématiques élémentaires peuvent être directement réemployées d'une bibliothèque, sans wrapper public. Les conditions spécifiques (p.ex. cosinus à norme nulle, ordre de spectre) restent celles des usages et contrats. Les entrées/sorties sont conceptuelles, pas des champs obligatoires.

Dépendances : dans les fiches, « prérequis » indique les moyens logiques de référence pour la forme étudiée, **lorsqu'ils sont nécessaires à cette forme**, et non des dépendances de compilation ou d'exécution obligatoires pour toute variante. Les références aux PC dans les garanties décrivent des raccords d'usage, parfois dans le sens inverse ; elles ne sont pas des arcs obligatoires du socle. PC06 est une convention transversale de résultat/absence/erreur quand pertinente, même si non citée. Une opération locale sur des valeurs natives peut utiliser les moyens de l'hôte sans créer des instances suivies. Un service est candidat à composition, pas obligation de programmer un nouveau moteur.

## Identités, structures et repères

### PC01 — Identité et portée (S)

- **Entrées :** Catégorie sémantique, espace de résolution, clé fournie ou créée.
- **Sorties :** Identité comparable dans sa portée.
- **Garanties et variantes :** Non-substitution des espaces contrat/acteur/objet/ressource/système ; égalité d'identité distincte d'égalité de contenu ; identité persistante seulement si suivi nécessaire. Rôle contextuel en PC04, non dans la clé par défaut.
- **Prérequis logiques :** aucun autre PC imposé ; moyens standard/hôte selon usage.
- **Réemploi à qualifier (chantier 3) :** ID typé, clés hôte ; core/identity.hpp à distinguer des identités vivantes.
- **Origines :** AF11-01, AF11-02, AF11-05, AF13-01, AF16-01, AF16-05. **Épreuves :** E01, E02, E05, E06, E22.

### PC02 — Référence et résolution (S/R)

- **Entrées :** Identité ou référence de support, espace et contexte d'accès.
- **Sorties :** Cible accessible, référence externe résoluble ou indisponibilité explicite.
- **Garanties et variantes :** Pas d'adresse brute portable ; résolution sans mutation, cycles/alias traités selon besoin ; distinguer référence de définition, cible et moyen d'accès. Une référence éphémère n'exige pas un registre global.
- **Prérequis logiques :** PC01.
- **Réemploi à qualifier (chantier 3) :** ScientificReference, ReferenceCollection ; mécanisme de résolution vivante à qualifier.
- **Origines :** AF11-01, AF11-02, AF11-03, AF11-05, AF11-06, AF13-01, AF13-08, AF15-01, AF16-01, AF16-05, AF16-07. **Épreuves :** E01, E02, E03, E04, E05, E21.

### PC03 — Révision et référence d'état (S)

- **Entrées :** Instance ou ressource, état/référence, garantie de version.
- **Sorties :** Référence déterminée à une révision ou vue actuelle.
- **Garanties et variantes :** Une révision historique ne change pas de cible silencieusement ; contenu égal n'implique pas provenance égale ; révision native ou logique, pas copie obligatoire ; validité d'un résultat en PC38.
- **Prérequis logiques :** PC01, PC02.
- **Réemploi à qualifier (chantier 3) :** Version/Fingerprint ne sont pas à eux seuls versions d'instance.
- **Origines :** AF11-02, AF12-01, AF13-01, AF13-06, AF13-08, AF14-06, AF15-01, AF15-07, AF16-01, AF16-05, AF16-06, AF16-07, AF16-09. **Épreuves :** E01, E02, E03, E17, E18, E20, E21, E25, E33, E34.

### PC04 — Association contextualisée (S/R)

- **Entrées :** Participants/références, rôle ou sens, contexte, règles de liaison.
- **Sorties :** Association identifiable si suivie, accès/navigation/modification permise.
- **Garanties et variantes :** Cardinalité, orientation, portée, multiplicité et continuité propres ; n-aire possible ; appartenance, usage, provenance, filiation et relation qualifiée distincts. Retrait local sans cascade arbitraire ; règles scientifiques fournies, effets via PC34.
- **Prérequis logiques :** PC02.
- **Réemploi à qualifier (chantier 3) :** Collections, conteneurs, relations indexées ; pas d'ORM imposé.
- **Origines :** AF11-01, AF11-02, AF11-03, AF11-04, AF11-05, AF13-01, AF14-02, AF14-05, AF15-01, AF15-03, AF16-01, AF16-03, AF16-05, AF16-06. **Épreuves :** E01, E02, E03, E05, E06, E08, E21, E22, E23, E24, E25.

### PC05 — Composition structurée, collection et vue (S/O)

- **Entrées :** Valeurs ou références, règle de composition/sélection, indices, projections structurelles.
- **Sorties :** Produit/blocs/collection, sous-ensemble ou vue.
- **Garanties et variantes :** Ordre, doublons, cardinalité et révision explicités ; sélection structurelle ≠ projection métrique (PC13) ; produit fibré fini si base et applications compatibles ; pas de duplication d'autorité ni de données par défaut.
- **Prérequis logiques :** aucun autre PC imposé ; moyens standard/hôte selon usage.
- **Réemploi à qualifier (chantier 3) :** Conteneurs, ranges, vues C++ et structures natives ; PC02/04 si références.
- **Origines :** AF11-01, AF11-03, AF11-04, AF12-02, AF12-07, AF13-02, AF13-07, AF16-01, AF16-04, AF16-05, AF16-07, AF16-09. **Épreuves :** E02, E03, E08, E11, E14, E21, E22, E26.

### PC06 — Résultat, disponibilité et erreur (S)

- **Entrées :** Valeur ou résultat d'opération, garantie de disponibilité, motif d'erreur/limitation.
- **Sorties :** Valeur, indication d'absence/indisponibilité ou erreur adaptée.
- **Garanties et variantes :** Zéro, vide établi, inconnu, non applicable, non conservé, accès refusé et faute technique distincts lorsque pertinents ; une réussite technique n'est pas un jugement vrai. Pas de nouvel enum scientifique universel.
- **Prérequis logiques :** aucun autre PC imposé ; moyens standard/hôte selon usage.
- **Réemploi à qualifier (chantier 3) :** Result<T>, erreurs structurées, statuts existants à qualifier.
- **Origines :** AF12-03, AF12-06, AF14-01, AF15-02, AF15-03, AF15-07. **Épreuves :** E04, E07, E10, E13, E19, E26, E30, E35.

### PC07 — Repérage et ordre temporels (S/O)

- **Entrées :** Repère, durée, intervalle, ordre/événement, convention de temps.
- **Sorties :** Repère ou intervalle comparable dans son modèle, relation de précédence.
- **Garanties et variantes :** Horloge monotone ≠ temps civil ≠ simulation ≠ échelle scientifique ; ordre partiel possible ; génération non assimilée au temps ; pas de régularité de trajectoire inférée.
- **Prérequis logiques :** aucun autre PC imposé ; moyens standard/hôte selon usage.
- **Réemploi à qualifier (chantier 3) :** std::chrono et temps natifs ; ExecutionContext pour échéance technique.
- **Origines :** AF14-05, AF15-05, AF15-08, AF16-02, AF16-04. **Épreuves :** E12, E24, E31, E32.

## Représentations, opérations et histoires

### PC08 — Représentation de valeur et support numérique (S)

- **Entrées :** Valeur, forme, type, disposition, espace, support/moyen de représentation.
- **Sorties :** Représentation native ou vue décrite pour les opérations requises.
- **Garanties et variantes :** Scalaires, blocs, vecteurs, matrices, tenseurs, sparse et symbolique seulement selon besoins ; taille/stride/dtype/device/étendue/mutabilité si applicables ; pas de format universel ; lifetime PC25 pour emprunts.
- **Prérequis logiques :** aucun autre PC imposé ; moyens standard/hôte selon usage.
- **Réemploi à qualifier (chantier 3) :** ArrayView CPU rang 1/2 int32/float64 ; autres représentations à qualifier.
- **Origines :** AF11-03, AF12-01, AF12-02, AF12-07, AF13-05, AF16-01, AF16-02. **Épreuves :** E08, E11, E16, E22, E32.

### PC09 — Compatibilité, domaine et passage (O/C)

- **Entrées :** Représentations, domaines/bases/unités/conventions et règle de passage si disponible.
- **Sorties :** Compatibilité établie, transformation explicite ou incompatibilité.
- **Garanties et variantes :** Même shape ne prouve pas même espace ; contrôler domaine, base, alignement, précision et passage ; conversion numérique ≠ équivalence sémantique ; pas de broadcasting, imputation ou conversion tacites.
- **Prérequis logiques :** PC08.
- **Réemploi à qualifier (chantier 3) :** Validation existante, métadonnées et transformations de bibliothèques.
- **Origines :** AF12-01, AF12-02, AF12-04, AF13-02, AF13-05, AF15-02, AF15-06, AF16-02. **Épreuves :** E08, E09, E11, E14, E16, E20, E27, E28, E32.

### PC10 — Expression et descripteur de propriété (S)

- **Entrées :** Expression, relation, référence de propriété, domaine, symboles et conditions.
- **Sorties :** Représentation consultable ou manipulable selon besoin.
- **Garanties et variantes :** Expression symbolique, prédicat, description et référence externe possibles ; relation multivaluée permise ; AST documentaire distinct du contenu vivant ; pas d'évaluabilité ni de preuve inférée. Evaluation PC11/29.
- **Prérequis logiques :** aucun autre PC imposé ; moyens standard/hôte selon usage.
- **Réemploi à qualifier (chantier 3) :** DescriptorEnvelope, référence ou outil symbolique à qualifier.
- **Origines :** AF12-03, AF12-06, AF15-02, AF15-06, AF15-07. **Épreuves :** E07, E08, E13, E15, E27, E30, E35.

### PC11 — Contrat d'opération invocable (S/R)

- **Entrées :** Fonction/opérateur fourni ou natif, signature, domaine, paramètres, effets et conditions techniques.
- **Sorties :** Opération mobilisable et résultat typé/contextualisé si appelée.
- **Garanties et variantes :** Fonction descriptive ≠ callable ; préserver domaine, signature, effets, erreurs ; appel local direct possible ; pas d'exécution d'une simple référence de Message ; pas d'ABI universel fixé.
- **Prérequis logiques :** aucun autre PC imposé ; moyens standard/hôte selon usage.
- **Réemploi à qualifier (chantier 3) :** Callables C++/Python et port existant ; pas de provider par calcul.
- **Origines :** AF12-03, AF12-04, AF12-06, AF13-03, AF13-04, AF14-01, AF14-03, AF15-02, AF15-06. **Épreuves :** E07, E09, E13, E15, E23, E27.

### PC12 — Composition de fonctions et opérateurs purs (O)

- **Entrées :** Fonctions compatibles, raccord des entrées/sorties, paramètres.
- **Sorties :** Fonction composée ou résultat de son application.
- **Garanties et variantes :** Ordre, domaine et compatibilité conservés ; pas de commutation, de linéarité ni de totalisation de relation supposées ; distinction fonction pure/activité mutatrice (PC33).
- **Prérequis logiques :** PC09, PC11.
- **Réemploi à qualifier (chantier 3) :** Composition standard ; pas de moteur DAG requis.
- **Origines :** AF12-04, AF14-03. **Épreuves :** E09.

### PC13 — Algèbre et transformations de représentations (O)

- **Entrées :** Opérandes compatibles, opérations et paramètres définis.
- **Sorties :** Valeur transformée : somme, produit, projection, action linéaire/non linéaire, etc..
- **Garanties et variantes :** Arithmétique, division gardée, dot, produit matriciel/tensoriel, changement de coordonnées, exponentielle selon usage ; sélection ≠ projection orthogonale ; calcul factorisé si équivalent ; domaine et erreur numérique explicités.
- **Prérequis logiques :** PC08, PC09.
- **Réemploi à qualifier (chantier 3) :** Standard C++, algèbre numérique ; réemploi à qualifier.
- **Origines :** AF12-01, AF12-02, AF12-05, AF12-07, AF13-04. **Épreuves :** E08, E10, E11, E27, E28, E32, E33.

### PC14 — Réduction et agrégation (O)

- **Entrées :** Collection/population, axes, poids et règle de réduction.
- **Sorties :** Somme, comptage, min/max, moyenne, produit ou autre agrégat défini.
- **Garanties et variantes :** Règle d'ensemble vide, poids, normalisation, ordre, dénominateur et complétude selon contrat ; pas de score imposé ni de clamp/renormalisation cachés ; préservation des valeurs partielles.
- **Prérequis logiques :** PC05.
- **Réemploi à qualifier (chantier 3) :** Ranges/algorithmes standard et kernels numériques.
- **Origines :** AF12-01, AF12-05, AF13-04, AF15-03, AF15-07, AF15-08. **Épreuves :** E08, E10, E11, E12, E26, E30, E31, E32.

### PC15 — Norme, distance et similarité (O)

- **Entrées :** Représentations dans espace compatible, métrique/norme et paramètres.
- **Sorties :** Mesure dans la portée définie.
- **Garanties et variantes :** Euclidienne, cosinus et autres variantes seulement si définies ; zéro de norme, domaine, symétrie et propriétés selon opération ; pas de similarité sémantique déduite d'égalité de forme.
- **Prérequis logiques :** PC09, PC13, PC14.
- **Réemploi à qualifier (chantier 3) :** Kernels norm/dot et distances existants à qualifier.
- **Origines :** AF12-01, AF12-05, AF13-04, AF15-03, AF15-05, AF16-06. **Épreuves :** E10, E26, E29, E33.

### PC16 — Statistique, distributions et information (O)

- **Entrées :** Population/observations ou distribution, support, estimateur et convention.
- **Sorties :** Statistique, covariance, entropie, divergence ou distribution définie.
- **Garanties et variantes :** Support, normalisation si requise, zéros et estimations ; direction KL conservée ; scores modulés non automatiquement probabilités ; pas d'imputation de groupe absent.
- **Prérequis logiques :** PC08, PC09, PC13, PC14.
- **Réemploi à qualifier (chantier 3) :** Outils statistiques/numériques existants ; pas de framework probabiliste obligatoire.
- **Origines :** AF12-05, AF15-03, AF15-05, AF15-07, AF15-08, AF16-02. **Épreuves :** E10, E29, E30, E31, E32.

### PC17 — Vue et calculs de graphe (S/O)

- **Entrées :** Sommets/arêtes ou associations, orientation, poids et convention.
- **Sorties :** Adjacence, degrés, chemins, densité, Laplacien selon définition.
- **Garanties et variantes :** Relations n-aires non forcées en graphe simple ; vues denses/creuses possibles ; définir boucles, multiplicité, poids, population, Laplacien normalisé ou non. Graphe scientifique non déduit du backend.
- **Prérequis logiques :** PC05, PC08, PC13, PC14.
- **Réemploi à qualifier (chantier 3) :** Structures de graphe/algèbre creuse ; PC04 pour graphe de relations.
- **Origines :** AF11-04, AF12-02, AF12-05, AF12-07, AF15-05, AF16-05. **Épreuves :** E11, E22, E29.

### PC18 — Calcul spectral (O)

- **Entrées :** Matrice/opérateur, propriétés et convention spectrale, précision.
- **Sorties :** Valeurs/vecteurs propres ou quantité spectrale demandée.
- **Garanties et variantes :** Symétrie, ordre de lambda2 et traitement complexe selon modèle ; pas de spectre inventé, ni réemploi entre conventions ; mesure spectrale n'est pas robustesse certifiée.
- **Prérequis logiques :** PC08, PC09, PC13.
- **Réemploi à qualifier (chantier 3) :** Solveurs denses/creux ; PC17 si spectre de graphe.
- **Origines :** AF12-02, AF12-05, AF13-04, AF15-05. **Épreuves :** E11, E20.

### PC19 — Dérivée, gradient et Jacobien (O)

- **Entrées :** Fonction et domaine, régularité ou méthode de dérivation autorisée.
- **Sorties :** Dérivée exacte ou approximation documentée.
- **Garanties et variantes :** AD seulement si supportée ; différence finie avec pas et erreur/limites ; pas de dérivabilité déduite du callable ; signes source et coordonnées préservés.
- **Prérequis logiques :** PC09, PC11, PC13.
- **Réemploi à qualifier (chantier 3) :** AD/numérique/symbolique selon modèle, pas une dépendance universelle.
- **Origines :** AF12-04, AF15-06, AF16-02. **Épreuves :** E09, E13, E28.

### PC20 — Intégration et évolution de modèle (O/R)

- **Entrées :** Fonction/RHS, état initial, domaine/temps, paramètres et méthode.
- **Sorties :** Intégrale, pas ou trajectoire calculée avec garanties.
- **Garanties et variantes :** Calcul RHS ≠ intégration ≠ effet réel ; distinguer ODE/SDE/PDE et modèles discrets, aléa et erreur ; pas de solveur sans modèle ; résultat de simulation non publié dans le réel.
- **Prérequis logiques :** PC07, PC09, PC11, PC13.
- **Réemploi à qualifier (chantier 3) :** Solveurs éprouvés ou récurrence analytique ; PC19 si nécessaire.
- **Origines :** AF12-04, AF14-07, AF16-02. **Épreuves :** E09, E12, E18, E28.

### PC21 — Accès à l'histoire et trajectoires (S/R)

- **Entrées :** Références d'états/observations, repères, fenêtre et modalités d'accès.
- **Sorties :** Séquence, fonction, fenêtre, résumé ou état historique disponible.
- **Garanties et variantes :** Indiquer complétude, échantillonnage, interpolation, révisions et durée de vie ; trace discrète ≠ C1 ; accès partiel distinct de l'histoire entière ; pas de journal exhaustif obligatoire.
- **Prérequis logiques :** PC02, PC03, PC05, PC07.
- **Réemploi à qualifier (chantier 3) :** Ranges, index, ressources natives ; PC23 si histoire externe.
- **Origines :** AF16-02, AF16-03, AF16-04, AF16-09. **Épreuves :** E12, E13.

### PC22 — Opérations sur histoires et noyaux (O)

- **Entrées :** Histoire disponible, noyau ou poids, domaine/temps, modèle de calcul.
- **Sorties :** Convolution, intégrale pondérée, réduction ou accumulateur.
- **Garanties et variantes :** Récurrence stationnaire seulement si équivalente au modèle ; adaptatif état/gradient distinct ; fenêtre et erreur explicites ; pas d'influence scientifique déduite du seul calcul.
- **Prérequis logiques :** PC09, PC11, PC14, PC21.
- **Réemploi à qualifier (chantier 3) :** Quadrature, convolution, filtres ; PC20 si intégration nécessaire.
- **Origines :** AF12-04, AF12-05, AF12-07, AF16-03, AF16-04, AF16-09. **Épreuves :** E09, E12.

## Ressources et frontières d'exécution

### PC23 — Accès aux ressources et sélection de données (R)

- **Entrées :** Référence de moyen/source, demande de lecture/sélection, contexte et limites.
- **Sorties :** Accès natif ou sélection alignée avec portée et disponibilité.
- **Garanties et variantes :** Pas d'inventaire de toute l'application ; préserver paires/cibles, partitions et origine ; flux non rejouable non consommé tacitement ; sélection et reconnaissance distinctes ; pas de DataLoader universel.
- **Prérequis logiques :** PC02, PC05.
- **Réemploi à qualifier (chantier 3) :** Accès hôte, itérateurs, requêtes, datasets ; PC08/09 selon représentation.
- **Origines :** AF11-05, AF13-01, AF13-02, AF13-03, AF13-07, AF13-08, AF14-07, AF14-08, AF15-08, AF16-03, AF16-07. **Épreuves :** E02, E04, E05, E14, E15, E17, E18, E20, E21, E22, E31.

### PC24 — Capacités opératoires et disponibilité (S/R)

- **Entrées :** Moyen disponible, opérations offertes, déclarations techniques/signatures.
- **Sorties :** Capacité effectivement accessible ou indisponible.
- **Garanties et variantes :** Ne pas confondre capacité technique et Capacité TL ; pas de fit/predict/loss obligatoires ; distinguer lecture, modification, interaction, clone, restitution ; catalogue stable ≠ situation vivante ; référence à capacité ne rend pas science exécutable.
- **Prérequis logiques :** PC02, PC11, PC23.
- **Réemploi à qualifier (chantier 3) :** CapabilityId, ProviderRegistry et FeatureRegistry : raccord à qualifier.
- **Origines :** AF11-05, AF11-06, AF12-06, AF13-01, AF13-03, AF13-04, AF14-03, AF14-04. **Épreuves :** E04, E05, E07, E15, E17, E24.

### PC25 — Durée de vie, droits d'accès et alias (C/R)

- **Entrées :** Support/ressource, mode d'emprunt/ownership, lecture/écriture et partage.
- **Sorties :** Accès utilisable pendant sa portée, ou refus/conflit explicite.
- **Garanties et variantes :** Prêt, référence forte, transfert ou copie selon besoin ; allocation, owner, alias, mutabilité, droits et concurrence compatibles ; pas de garantie par simple ID ; coordination effective PC34 et PC33.
- **Prérequis logiques :** PC02, PC23.
- **Réemploi à qualifier (chantier 3) :** RAII, smart pointers, buffer et GIL aux frontières ; modèles natifs.
- **Origines :** AF12-07, AF13-02, AF13-05, AF13-06, AF13-07, AF14-06, AF14-07, AF16-08, AF16-09. **Épreuves :** E02, E14, E16, E17, E18, E19, E22, E25, E34.

### PC26 — Echange et adaptation de représentation (O/R)

- **Entrées :** Source, représentation/cible et conversion ou protocole accepté.
- **Sorties :** Vue compatible, handle in situ ou conversion explicite.
- **Garanties et variantes :** Dtype/rang/layout/device/stream/synchronisation et lifetime selon usage ; zéro-copy si sûr et avantageux ; pas de GPU→CPU tacite ; core indépendant des objets Python ; pas de support universel annoncé.
- **Prérequis logiques :** PC08, PC09, PC25.
- **Réemploi à qualifier (chantier 3) :** ArrayView/buffer, nanobind, DLPack à qualifier seulement si nécessaire.
- **Origines :** AF12-07, AF13-05, AF13-07. **Épreuves :** E16, E22, E35.

### PC27 — Invocation de capacité externe (R)

- **Entrées :** Capacité résolue, arguments, contexte d'exécution, garanties et échéance.
- **Sorties :** Réponse validée ou erreur/issue potentiellement indéterminée.
- **Garanties et variantes :** Pas de port obligatoire pour scalaire local ; gestion des erreurs, version, GIL et cancellation selon capacité ; pas de préemption/rollback promis ; une sortie invalide peut suivre un effet. Réconciliation PC35.
- **Prérequis logiques :** PC11, PC24, PC25.
- **Réemploi à qualifier (chantier 3) :** ProviderRequest/Response, port bytes et pont Python existants ; handles/vues à qualifier.
- **Origines :** AF11-06, AF12-04, AF13-03, AF13-04, AF13-05. **Épreuves :** E07, E15, E16, E17, E19.

## Activités, examens, décisions et effets

### PC28 — Occurrence d'activité et contexte (S/R)

- **Entrées :** Participants, opération/travail, contexte, ressources et référence d'occurrence si utile.
- **Sorties :** Activité contextualisée, liens vers résultats et effets.
- **Garanties et variantes :** Pas de persistance par calcul ; une occurrence peut concerner plusieurs relations ; activité externe observable ; répétition légitime distincte de doublon ; corrélation n'est pas idempotence.
- **Prérequis logiques :** PC02, PC04, PC07.
- **Réemploi à qualifier (chantier 3) :** Références/ExecutionContext comme briques, pas d'ActivityEngine déjà établi.
- **Origines :** AF11-06, AF14-01, AF14-02, AF14-04, AF14-05, AF14-08, AF15-01, AF15-04, AF16-03, AF16-05. **Épreuves :** E05, E09, E19, E23, E24.

### PC29 — Examen de condition, propriété et preuve (O/R)

- **Entrées :** Propriété ou règle définie, sujet/portée, preuves/observations disponibles et évaluateur éventuel.
- **Sorties :** Conclusion justifiée dans sa portée, ou impossibilité d'examen explicite.
- **Garanties et variantes :** Prédicat, ordre, logique de conditions, témoin, vérification finie, preuve fournie selon besoin ; distinguer faux, non établi, inaccessible, erreur ; pas de preuve universelle par échantillon ; seuil exact vs tolérance ; pas d'autorité inférée.
- **Prérequis logiques :** PC06, PC10.
- **Réemploi à qualifier (chantier 3) :** Prédicats/validateurs et opérations de calcul ; PC11 et preuves PC30 selon usage.
- **Origines :** AF11-04, AF11-05, AF12-03, AF12-06, AF13-03, AF13-04, AF14-03, AF14-04, AF14-05, AF14-06, AF15-02, AF15-03, AF15-04, AF15-05, AF15-06, AF15-07, AF16-06. **Épreuves :** E04, E05, E06, E07, E08, E13, E15, E23, E25, E26, E27, E28, E29, E30, E32, E33.

### PC30 — Observation et contribution attribuées (S/R)

- **Entrées :** Source, sujet, résultat ou appréciation, contexte/protocole/révision, occurrence si utile.
- **Sorties :** Observation ou contribution référençable, portée et attribution.
- **Garanties et variantes :** Qualitatif, numérique, simulé, estimé, externe ; observation de modèle ≠ acquis du Disciple ; provenance commune possible ; désaccords conservés ; collecte multi-sources par PC05/14, règles propres ; pas de journal de chaque activation.
- **Prérequis logiques :** PC02, PC03, PC04.
- **Réemploi à qualifier (chantier 3) :** ScientificReference et enveloppes comme briques ; PC28 si activité suivie.
- **Origines :** AF13-02, AF13-07, AF14-01, AF14-02, AF14-07, AF14-08, AF15-01, AF15-02, AF15-03, AF15-04, AF15-05, AF15-07, AF15-08, AF16-03, AF16-05. **Épreuves :** E03, E04, E06, E13, E14, E18, E20, E22, E23, E26, E29, E30, E31.

### PC31 — Sollicitation et orientation d'activité (R)

- **Entrées :** Initiative, cible/travail, contexte, capacités disponibles et règles de mobilisation.
- **Sorties :** Demande/proposition routée, information requise ou absence d'opération admissible.
- **Garanties et variantes :** Origines développeur/Maître/Disciple/Communauté ou réaction ; global/orienté/ciblé utilisent les mêmes voies ; initiative ≠ autorité ; pas de stratégie optimale ou priorité inventée.
- **Prérequis logiques :** PC24, PC28, PC29.
- **Réemploi à qualifier (chantier 3) :** Dispatch et compositions natives ; pas de scheduler universel.
- **Origines :** AF14-01, AF14-04, AF14-05, AF15-04. **Épreuves :** E05, E06, E24.

### PC32 — Décision et qualification contextualisées (R)

- **Entrées :** Sujet, conditions/examens, contributions, autorité habilitée et règle scientifique applicable.
- **Sorties :** Décision attribuée, qualification ou proposition selon règle, sans effet implicite.
- **Garanties et variantes :** Autorité scientifique distincte des droits techniques ; cumul, désaccord, admissibilité et portée propres ; éligibilité ≠ reconnaissance ≠ acte ; décision sur révision déterminée ; pas de vote/quorum/seuil universel.
- **Prérequis logiques :** PC03, PC04, PC29, PC30.
- **Réemploi à qualifier (chantier 3) :** Références et validation ; logique scientifique à composer, pas un agrégateur général.
- **Origines :** AF11-04, AF11-05, AF14-02, AF14-04, AF14-05, AF15-02, AF15-03, AF15-04, AF16-05, AF16-06. **Épreuves :** E03, E05, E06, E13, E23, E24, E25, E26, E33.

### PC33 — Composition et conduite d'activités (R)

- **Entrées :** Travaux/capacités, dépendances et conditions locales, périmètre, limites techniques et moyens de conduite.
- **Sorties :** Exécution/continuation des compositions admissibles, résultats, demande ou arrêt motivé.
- **Garanties et variantes :** Séquences, branches, boucles, concurrence indépendante selon besoin ; budget technique ≠ fin scientifique ; pas de pipeline global de phases/générations ; pas d'appel caché obligatoire ; recours PC34/35 pour effets.
- **Prérequis logiques :** PC24, PC28, PC29, PC31.
- **Réemploi à qualifier (chantier 3) :** FeatureRegistry/Executor/ExecutionContext, compositions simples ; PC27 si externe.
- **Origines :** AF11-06, AF12-04, AF13-06, AF14-01, AF14-03, AF14-04, AF14-05, AF14-08, AF15-04. **Épreuves :** E07, E09, E17, E19, E23, E24.

### PC34 — Publication cohérente de modifications (R)

- **Entrées :** Changements locaux proposés, références/révisions, conditions et décision si requise, conflits/portées.
- **Sorties :** Effets locaux publiés ensemble s'ils sont indivisibles, ou refus/réexamen.
- **Garanties et variantes :** Vérifier conditions au point d'application ; pas d'effet partiel présenté comme complet ; identités préservées, doublon d'effet évité sans supprimer répétition ; conflits locaux, pas verrou global ; effets externes non annulés.
- **Prérequis logiques :** PC03, PC04, PC25, PC29, PC32.
- **Réemploi à qualifier (chantier 3) :** Contrôle de versions/commit local à qualifier ; pas de transaction distribuée.
- **Origines :** AF11-05, AF11-06, AF13-06, AF14-02, AF14-03, AF14-04, AF14-05, AF14-06, AF15-04, AF16-01, AF16-06, AF16-08. **Épreuves :** E02, E05, E06, E09, E17, E18, E19, E23, E25, E33, E34.

### PC35 — Réconciliation des effets externes (R)

- **Entrées :** Issue d'appel, ressources concernées, preuves d'effet, mécanismes de vérification/compensation disponibles.
- **Sorties :** Effet constaté, absence établie, incertitude conservée ou intervention autorisée.
- **Garanties et variantes :** Exception, timeout, annulation et sortie invalide ne prouvent pas absence d'effet ; pas de retry sans garanties ; compensation = nouvelle opération ; conservation et reprise de l'incertitude ; corrélation ≠ idempotence.
- **Prérequis logiques :** PC25, PC27, PC30, PC34.
- **Réemploi à qualifier (chantier 3) :** OUTCOME_INDETERMINATE, validations et annulation existants ; protocole de réconciliation à concevoir.
- **Origines :** AF13-06, AF14-06, AF15-04, AF16-08. **Épreuves :** E19, E34.

### PC36 — Recherche et optimisation contraintes (O/R)

- **Entrées :** Domaine/candidats, objectif ou préférences, contraintes et moyen de recherche défini.
- **Sorties :** Candidat(s), faisabilité, valeur/limite et garanties de résolution.
- **Garanties et variantes :** Recherche discrète, solveur direct, numérique ou fourni ; pas de loss/gradient imposé ; non-unicité, infaisabilité, approximation distinctes ; pas de relâchement caché ni optimum non prouvé ; décision PC32 distincte.
- **Prérequis logiques :** PC09, PC11, PC29.
- **Réemploi à qualifier (chantier 3) :** Solveurs/algorithmes éprouvés ; PC19/20 selon méthode.
- **Origines :** AF12-06, AF13-04, AF15-06, AF15-07. **Épreuves :** E27, E28, E30.

### PC37 — Isolation de situations et scénarios (R)

- **Entrées :** Situation de référence, variations, ressources et garanties d'isolation, modèle/protocole.
- **Sorties :** Situation expérimentale ou continuation indépendante avec hypothèses.
- **Garanties et variantes :** Partager immuable, isoler mutable si nécessaire ; pas de modification du réel, pas de filiation/rupture inférée d'une copie ; pas de contrefactuel déduit d'une seule trajectoire.
- **Prérequis logiques :** PC03, PC23, PC25.
- **Réemploi à qualifier (chantier 3) :** Clone/snapshot natif, ressources hôte ; capture PC39 si nécessaire.
- **Origines :** AF14-07, AF15-05, AF15-08, AF16-06. **Épreuves :** E18, E22, E29, E31.

## Validité et continuité

### PC38 — Validité et réemploi de résultats (O/R)

- **Entrées :** Résultat antérieur, dépendances, révisions, contexte, convention et garanties requises.
- **Sorties :** Résultat réutilisable ou nécessité de réexaminer/recalculer.
- **Garanties et variantes :** Réemploi seulement si compatibilité et validité établies ; pas de cache d'acte mutateur ou décision nouvelle ; ancien résultat historique reste attribué ; cache/invalidation ≠ retrait de qualification ; pas de cache obligatoire.
- **Prérequis logiques :** PC03, PC09.
- **Réemploi à qualifier (chantier 3) :** Clés/versionnement et caches selon besoin ; PC30 si observation.
- **Origines :** AF12-01, AF12-05, AF12-07, AF13-07, AF14-08, AF15-07, AF15-08, AF16-04, AF16-09. **Épreuves :** E03, E11, E20, E22, E30.

### PC39 — Capture et restitution d'état utile (R)

- **Entrées :** Périmètre d'exploitation, références stables, moyens d'état natifs et effets en cours, conditions de reprise.
- **Sorties :** Point de situation cohérent, état restitué ou limitations/conflits explicites.
- **Garanties et variantes :** Capturer seulement ce qui est requis ; inspection, continuation et reprise exacte distinctes ; vérifier état/révisions, backend, aléa selon besoin ; préserver issue indéterminée ; ne pas exiger rollback externe.
- **Prérequis logiques :** PC02, PC03, PC25, PC34, PC35.
- **Réemploi à qualifier (chantier 3) :** Snapshots natifs, manifests, coordination locale à qualifier.
- **Origines :** AF13-08, AF14-06, AF16-03, AF16-07, AF16-08, AF16-09. **Épreuves :** E18, E19, E21, E22, E34, E35.

### PC40 — Encodage, intégrité et compatibilité de versions (O/R)

- **Entrées :** Valeur/descripteur ou état sélectionné, format/version, limites et règle de migration.
- **Sorties :** Représentation encodée/décodée, compatibilité ou refus explicite.
- **Garanties et variantes :** Round-trip selon contrat ; validation taille, version, intégrité, chemin et limite si archive ; lecture sans exécuter code ; format ≠ API/ABI ≠ version scientifique ; empreinte ne valide pas science.
- **Prérequis logiques :** PC06, PC08.
- **Réemploi à qualifier (chantier 3) :** TLHC existant pour descripteurs ; formats natifs et bibliothèques à qualifier.
- **Origines :** AF12-03, AF13-08, AF16-07, AF16-08. **Épreuves :** E07, E21, E34, E35.

### PC41 — Sélection et vérification des dépendances portables (R)

- **Entrées :** Usage (consultation, continuation, reprise exacte ou réutilisation), racines, références et supports accessibles.
- **Sorties :** Ensemble de dépendances utiles incluses/référencées/manquantes/incompatibles ; composition portable.
- **Garanties et variantes :** Parcourir cycles/alias sans duplication ; handle local non portable ; paquet autonome ou référencé ; complétude relative à l'usage, pas capture de toute l'application. Assemblage avec PC39/40 ; pas de format .tl arrêté.
- **Prérequis logiques :** PC02, PC04, PC05, PC23, PC39, PC40.
- **Réemploi à qualifier (chantier 3) :** Manifestes/références, formats natifs, archives sûres ; mécanisme à qualifier.
- **Origines :** AF13-08, AF16-07, AF16-08, AF16-09. **Épreuves :** E21, E22, E34, E35.

## Conditions de lecture du catalogue

Les primitives n'attribuent pas, seules, les significations scientifiques. Par exemple, PC15 donne une distance ; PC29 examine sa portée ; PC32 applique la règle scientifique et l'autorité pertinentes ; PC34 publie un effet autorisé. Une distance de fidélité n'est ni le cosinus générique ni une reconnaissance. PC24 concerne une capacité informatique et non l'objet Capacité. PC40 ne transforme pas un descripteur sérialisable en opération exécutable. PC39 ne transforme pas un checkpoint en Tradition.

Les variantes d'opérations spécifiques restent à qualifier : domaine numérique (CPU/GPU, précision, rank), forme de support, bibliothèque, calcul exact/approximatif, preuve, ownership, effets et coût. Un choix d'implémentation qui ne satisfait pas la norme en vigueur nécessite une révision explicite. Les prescriptions de conformité actuelles restent applicables ; les PC ne sont pas des TLC-FC nouveaux. Aucun code ni test exécuté dans ce chantier.
