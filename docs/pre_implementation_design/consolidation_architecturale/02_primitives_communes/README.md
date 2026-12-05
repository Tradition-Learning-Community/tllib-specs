# Chantier 2 — Identification et catalogue des primitives communes

**Deuxième passe, 4 décembre 2026.** [Méthode](../METHODE_ET_ORIENTATIONS.md) · [Consolidation](../README.md). Source : les douze documents du chantier 1 (six études et six matrices) au commit `23aafc139434d2e67ce17f610f6c84a4f22b9875`, plus les décisions de conception et vérifications contractuelles/produit qu'ils référencent. Pas de retour au manuscrit ni de troisième étude indépendante des douze groupes.

**Livrables du chantier :** [Catalogue unique](CATALOGUE_PRIMITIVES_COMMUNES.md) — 41 primitives candidates avec entrées, sorties, garanties, variantes, prérequis, réemploi à qualifier et sources ; [Traçabilité et épreuves](TRACABILITE_ET_EPREUVES.md) — 46 décisions, couverture des douze groupes et 236 épreuves rattachées à 35 familles de vérification. Ces identifiants PC/E sont internes à la consolidation, pas des contrats scientifiques, classes, issues ou engagements d'API.

## 1. Lot 2.1 — Extraction et rapprochement

Le travail repart des résultats cumulés AF11–16. Une lecture croisée relève les besoins réellement partageables, et distingue ce qui représente, calcule, accède, compose, examine, décide, conserve ou garantit. Les résultats du premier lot réapparaissent dans tous les autres : ne pas créer identité, provenance, révision, association ou résolution une fois pour les acteurs, une autre pour les ressources, et encore une pour la mémoire. Les opérations de calcul, accès, examen et modification sont rapprochées indépendamment du nom scientifique.

| Convergence issue du chantier 1 | Sortie du rapprochement |
|---|---|
| Identités, références, rôle, ressources, versions, provenance | PC01–05 ; provenance = association/référence contextualisée, non second registre |
| Inconnu, erreur, disponibilité, temps et état | PC06–08, PC21 ; portée et représentation distinctes |
| Espaces, expressions, fonctions, projections, réductions et propriétés | PC09–16, PC29 ; expression non exécutable par défaut |
| Graphes, métrique et spectre ; dynamiques, dérivation, intégration, noyaux | PC15–22 ; séparer conventions et modèles |
| Données, modèles, algorithmes et moyens externes | PC23–27 ; capacité technique et accès au moyen distingués |
| Activités, relations, transmission, initiative, phases, Rites et corrections | PC28–35 ; composer les moyens précédents et garder les lois scientifiques |
| Optimisation, calibration, robustesse, équité et expérimentation | PC29–30, PC36–37 avec calculs et activités ; protocoles composites |
| Réemploi valide, état, capture, portabilité et dépendances | PC38–41 avec références, histoire, accès et effets |

Le détail exhaustif des **46 décisions candidates de ce périmètre** et leurs destinataires est dans la matrice. Le catalogue ne réplique pas les six inventaires.

## 2. Lot 2.2 — Consolidation et granularité

**Critère de sélection :** une primitive candidate représente un moyen suffisamment stable et réutilisable pour exprimer plusieurs opérations ou répondre à une garantie indispensable au produit. Elle peut être un type, une opération, une famille de calculs compatibles ou une responsabilité de service réalisable par composition. Elle ne doit pas être un simple nom de concept scientifique, un symbole isolé, un statut de préparation, une règle de gouvernance, un écran ou un lot humain. La granularité n'est ni un nombre de classes ni une prétention d'irréductibilité mathématique.

### Arbitrages de mutualisation

| Rapprochement concret | Décision de catalogue | Distinction conservée / raison |
|---|---|---|
| Identités de rôles, objets, relations, ressources et systèmes | PC01 + PC02 communs ; PC04 pour rôle/usage | Portées distinctes ; référence et identité non interchangeables ; qualification via PC32 |
| Révision d'objet, état de modèle, preuve historique, vue | PC03, PC05, PC38 ; PC39 seulement pour capture utile | Une révision n'est pas copie, une vue n'est pas état propriétaire, validité et restauration différentes |
| Cohortes, collectifs, corpus, provenance et ressources partagées | PC04/05 ; PC17 seulement pour vue/calcul de graphe | Sens des associations, relation n-aire, filiation, cardinalité et reconnaissance |
| Fibré, espace, produit, métamodèle et tenseur | PC05/08/09/13 ; pas une primitive par abstraction | Bloc ≠ produit tensoriel ; join fibré fini conditionnel ; fonctions compatibles ≠ foncteur général |
| AST, prédicat, callable, opérateur, conditions | PC10 description, PC11 signature/invocation, PC12 composition pure, PC29 examen | Conserver vs évaluer vs prouver ; pas de CAS ni moteur de règles universel |
| Norme, cosinus, distance, KL, évaluation et agrégats | PC13–16 et PC29/30 | Réductions et produits communs ; métrique, support, domaine, règle, preuve et conclusion propres |
| Degré, Laplacien et spectre | PC17/18 | Graphe et résolution spectrale distincts (autres matrices possibles), variantes normalisé/non normalisé |
| Dérivées, RHS, intégration, histoire, noyaux | PC11, PC19–22 | Ne pas confondre calcul de terme, intégration, accès historique et mémoire opératoire |
| Accès dataset/modèle, callable, provider, buffer | PC23–27 avec PC02/08/11 | Accès ≠ invocation, échange ≠ ownership ; ne pas transformer tout calcul en RPC/bytes |
| Pratique, Guidage, Rite, transmission, régulation | PC28–35 + autres PC | Occurrence, sollicitation, décision, conduite, publication et réconciliation distinctes ; pas de workflow universel |
| Evaluation, validation, fidélité, maîtrise, invariants | PC29/30/32 + calculs | Distinguer résultat technique, propriété, preuve, autorité et effet |
| Optimisation et calibration | PC36 + PC29/30/37 | Objectifs, contraintes et algorithmes particuliers ; calibrer = protocole composé, pas un moteur par seuil |
| Simulation et branches | PC37 + PC20/39 selon besoin | Isolation de situations distincte de la reconnaissance d'une branche ; pas moteur de simulation TL parallèle |
| Historique, cache, sauvegarde, format .tl | PC21/38–41 | Résultat valide ≠ état capturé ≠ format ≠ fermeture de dépendances pour usage |
| Low Data, coûts, conformance, sécurité | Garanties transversales et compositions, pas primitives scientifiques supplémentaires | Mesures via PC07/30, calculs PC14/16, contrôle PC33 ; conformance via obligations et tests ; pas moteur frugal universel |

Cette granularité est **provisoire mais explicite** : une seule entrée PC13 couvre des familles de kernels d'algèbre, PC15 la garantie des mesures, PC18 l'opération spectrale ; les variantes sont conservées. Une norme peut être une seule fonction de bibliothèque. PC33 ou PC39 peut être une composition de plusieurs fonctions et types, non un service logiciel autonome. Si le chantier 3 montre qu'une entrée est trop large, trop fine ou déjà réalisée par une composition disponible, la scinder/fusionner ou la déplacer avec les références AF et E concernées. Ne pas créer un wrapper supplémentaire uniquement pour exposer un PC.

### Ce qui n'est pas une primitive nouvelle

- Maître, Disciple, Communauté, huit objets, Cohorte, Tradition, Mission/Problème, Artefact et autres notions : identités, représentations, opérations et conditions scientifiques propres qui composent le socle ; leurs façades d'API restent à décider.
- Admission, reconnaissance, évaluation–régulation, transmission secondaire, Rituel, maturation, formation de Tradition, réutilisation et continuation : opérations ou compositions scientifiques réelles ; ne pas les remplacer par un mécanisme générique sans règle de science.
- Fibré universel, CAS général, moteur de graphes par domaine, scheduler global, état universel TL, framework d'apprentissage universel, sérialisation universelle : pas de besoin suffisant démontré. Des spécialisations peuvent être retenues si elles apportent une opération nécessaire.
- Descripteurs de contrats, réservations, théorèmes et anomalies : conservation/validation possible par PC10/40 ; lorsque purement documentaires, candidats au déplacement vers conformité/documentation. Ne pas supprimer la garde utile ni déclarer le contrat exécuté.
- Robustesse, équité, fidélité, Low Data, sûreté, observabilité et frugalité : exigences et usages transversaux et opérations spécifiques à composer, pas des métadonnées de tout objet ou des moteurs autonomes obligatoires.

### Garanties transversales (non primitives supplémentaires)

| Repère | Garantie | Mécanismes concernés |
|---|---|---|
| G01 | Identité, sens scientifique et provenance distincts ; aucun effet par analogie | PC01–05, PC28–34 |
| G02 | Disponibilité, erreur, portée de preuve, état historique et qualification distincts | PC06, PC29–32, PC38 |
| G03 | Compatibilité, domaines, précision, singularités et approximation documentée | PC08–22, PC26, PC29, PC36 |
| G04 | Lifetime, alias, effets, autorité et cohérence au point d'application | PC25, PC27–35, PC39 |
| G05 | Révisions pertinentes, non-substitution rétroactive, réemploi seulement valide | PC03, PC21, PC30, PC34, PC38–41 |
| G06 | Séparation simulation/réel et independence des travaux ; pas d'état scientifique inventé | PC33–37, PC39 |
| G07 | Frugalité : accès, copies, calcul, stockage, transmission, coordination et restitution mesurés ; supports et preuves utiles préservés | PC05, PC07–09, PC13–18, PC21–27, PC30, PC33, PC37–41 |
| G08 | Frontières explicites, validation, erreurs et sécurité de restitution ; pas de code exécuté par inspection | PC06, PC24–27, PC35, PC39–41 |
| G09 | Conformité actuelle vs modèle expérimental ou proposition de révision ; respecter lock et acceptances | Tous les PC selon usage, matrice E et futurs tests |

## 3. Lot 2.3 — Définition fonctionnelle et dépendances

Le [catalogue](CATALOGUE_PRIMITIVES_COMMUNES.md) contient les 41 fiches à la granularité retenue. Leurs prérequis représentent les moyens logiques nécessaires **lorsque la variante les utilise**, pas les dépendances d'une implémentation encore inconnue. Les conditions scientifiques et les dépendances documentaires ne deviennent pas des imports C++.

Exemples de compositions à éprouver (non nouvelles primitives) :

| Cas | Composition des moyens | Particularité scientifique maintenue |
|---|---|---|
| Constituer puis compléter | PC01/02/04/05 + PC23/24 + PC29/32/34 | Six responsabilités de constitution, formulation fournie, conditions initiales ; aucune admission ni acquisition déduite |
| Mobiliser une Pratique | PC23–27 + PC28/31/33 + PC30 | Modèle/algorithme natif, résultats et effets attribués ; ni framework ML ni loss obligatoires |
| Examiner un Principe pendant cette Pratique | PC10/11/29 + PC09/13–16 + PC30 | Propriété sur domaine défini, observation partagée, preuve/appropriation distinctes |
| Evaluer et réguler | PC30 + PC14/29/32 + PC31/33/34/35, PC36 si recherche | Choix d'intervention, autorité et examen après effet ; score non auto-exécutable |
| Reconnaître un relais et transmettre | PC04 + PC28–34 + preuves requises | Quatre conditions FIDELITY-017, autres règles de reconnaissance applicables ; graphe G_t à réviser selon AF14-05 |
| Mobiliser le passé | PC21 + PC22/11 + PC28/30/29/34 | Mémoire opératoire et acquis, pas stockage seul |
| Examiner fidélité à des Artefacts | PC02/03/04/23 + PC13/15/14 + PC29/30/32 | Candidats validés ; projection et norme définies ; révision de FIDELITY-006 si calcul interne élargi |
| Expérimenter une variante | PC37 + PC11/20/23/33 + PC30/29 | Isoler hypothèses et effets ; épreuve de robustesse/autonomie selon protocole, pas preuve générale |
| Continuer ou réutiliser | PC02/03/04/21/23 + PC39–41 et PC35 si effet non réconcilié | Quatre usages distincts ; ne pas confondre héritage interne et réutilisation développeur |

Les enchaînements ne prescrivent pas un ordre d'exécution obligatoire ; une composition simple peut être un appel synchrone. Les limites d'un provider, la disponibilité d'une preuve ou une condition scientifique peuvent empêcher un usage sans bloquer le calcul indépendant.

### Graphe de prérequis logique (orientation, pas architecture)

```mermaid
flowchart TD
 A["Références, représentations, repères (PC01–10)"] --> B["Fonctions et calculs (PC11–22)"]
 A --> C["Accès et capacités (PC23–27)"]
 B --> D["Activités, observations et examens (PC28–33)"]
 C --> D
 D --> E["Effets et réconciliation (PC34–35)"]
 B --> F["Recherche et scénarios (PC36–37)"]
 D --> F
 A --> G["Validité et continuité (PC38–41)"]
 E --> G
 F --> G
```

Le diagramme regroupe des prérequis de réalisation fréquents, il n'interdit pas les retours de la continuité vers les activités, les boucles de feedback, l'observation d'un calcul ou le réemploi d'un état capturé. La liste des prérequis de chaque fiche est la référence ; les cinq groupes de lecture ne sont pas des packages de compilation.

## 4. Lot 2.4 — Catalogue intégré et couverture

Le [document de traçabilité](TRACABILITE_ET_EPREUVES.md) relie tous les AF aux PC, puis les épreuves à 35 familles de vérification. Les cas sont classés une seule fois en famille principale ; les usages associés et variantes restent visibles dans les matrices originales. Les vérifications documentaires de couverture ont été effectuées lors de la génération. Il ne s'agit ni de tests logiciels exécutés, ni de l'acceptation de chaque réalisation, ni d'une nouvelle norme.

| Sous-lot | Résultat livré | Etat |
|---|---|---|
| 2.1 | Extraction des décisions et rapprochements, couverture cumulative | Réalisé |
| 2.2 | Arbitrages de granularité, 41 PC uniques, garanties transversales | Réalisé, candidats à qualifier |
| 2.3 | Fiches entrées/sorties/garanties/prérequis et compositions | Réalisé |
| 2.4 | Catalogue unique, 46 décisions, 236 épreuves en 35 familles, contrôles de couverture | Réalisé au niveau conception |

## 5. Passage au chantier 3 et limites

Le catalogue est désormais l'entrée principale de la qualification. Pour chaque PC (ou groupe d'opérations ayant réellement les mêmes moyens), vérifier ce qui existe dans le code au HEAD retenu, ce que les standards, bibliothèques et algorithmes fournissent, les incompatibilités, licences, coûts, maintenance, contraintes C++20/Python et garanties. Ne pas refaire six audits ; distinguer réemploi de code existant, standard, dépendance interne, intégration optionnelle, ressource hôte et outil expérimental. Les indications de réemploi des fiches viennent des vérifications du chantier 1 ou sont des pistes explicites, pas une nouvelle validation des bibliothèques. Les prototypes ciblés doivent trancher les risques, non démontrer à nouveau les mathématiques générales. La production ou modification du code de tllib nécessite un périmètre accepté.

Au chantier 4, instruire les révisions de directives (entre autres Cohorte 12/81, frontières de calcul spectral/projection, AST et opacité, TRL-036, signes de correction, validation et contraintes, opérateurs historiques), la granularité et les modes de réalisation avec les résultats de qualification. Les chantiers 5–7 fixeront responsabilités, architecture et réorganisation du programme. Le catalogue peut être réduit ou augmenté avec une justification ; aucun nombre PC ne devient objectif de produit.

**Périmètre :** aucun test logiciel, benchmark ou prototype exécuté ; aucun contrat normatif, code produit, snapshot verrouillé, choix définitif de bibliothèque ou API modifié. Les quatre sous-lots sont documentés et clôturés dans leur périmètre. La couverture porte sur les résultats du chantier 1, pas encore sur chaque contrat parmi les 694. Le chantier 3 peut commencer.
