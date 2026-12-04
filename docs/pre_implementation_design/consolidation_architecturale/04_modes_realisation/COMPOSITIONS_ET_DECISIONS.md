# 4.3 — Compositions et décisions de réalisation intégrées

[Chantier 4](README.md) · [Modes](MODES_PRIMITIVES.md) · [Arbitrages](ARBITRAGES_CONTRACTUELS.md).

La réalisation doit être directement exploitable depuis les API C++ et Python. Les compositions ci-dessous sont des responsabilités et effets concrets de première réalisation, non des signatures figées, nouveaux modules ou règles scientifiques universelles. Ne pas reconstruire un workflow à côté du runtime.

## 1. Structures et fonctionnement vivant

**MR01 — Constitution et complément.** Première réalisation : espace d'identités et associations de situation, références aux contenus et ressources natifs ; stocker les formulations de Mission/Problème fournies, inventorier seulement les moyens utiles, constituer les rôles initiaux, associer les capacités offertes, examiner les conditions scientifiques applicables, rendre le système disponible avec limites explicites. Six responsabilités non nécessairement séquentielles. PC01–06/23–25/29/32/34. Une instance constituée ne signifie ni opération exécutable ni apprentissage. Les huit objets gardent leur sens et peuvent apparaître progressivement. Ajout et retrait de participants, Cohortes, rôles, relations et contenus par mêmes mécanismes ; aucun reset du système ou du registry gelé. Pas de classe par contrat, pas de modèle assimilé automatiquement au Maître. E01–E07/E24/E25.

**MR02 — Travail et transmission.** Demande depuis développeur, Maître, Disciple ou Communauté selon conditions applicables ; résolution des références/capacités, choix ou composition de fonctions et activités, invocation locale ou externe ; observation attribuée ; examen et publication des effets autorisés. Un Message reste contenu transmis, pas appel arbitraire ; une Pratique peut utiliser un modèle hôte ou un solveur, sans imposer entraînement, loss, batch ou epoch. Résultat technique, réception, transformations, acquis et reconnaissance ne se déduisent pas automatiquement les uns des autres. Réutiliser une occurrence pour les relations qu'elle concerne ; garder effets propres. PC02/04/10–12/23–35. Phases, rites et voies de maturation restent opérations scientifiques conditionnées, pas pipeline global. E06/E09/E15/E19/E23–E26.

**MR03 — Examen et intervention.** Observer une fois et réutiliser données valides (PC30/38), calculer propriétés/agrégats (PC13–18/29), conserver conclusion avec portée, mobiliser décision/autorité (PC32), solliciter/pratiquer intervention (PC31/33/36), publier effets si établis (PC34/35) puis réexaminer. EVALUATION-013 conserve quatre sources et poids conformes. Une correction peut concerner contenu, relation, Pratique, Guidage ou ressource : pas uniquement les poids. Un échec de recherche n'est pas réfutation ; une réduction de loss n'est pas qualification. E10/E13/E25–E31.

**MR04 — Mémoire, Tradition et filiation.** Accéder à l'histoire utile et aux acquis via PC02/03/21/23 ; mobiliser opérateurs et activités définis PC22/28/33 ; examiner ce qui est intégré ou transmis avec preuves PC29/30/32. Reconnaissances et filiations distinctes de dérivation technique, vues dérivées PC04/17. Artefacts, Livre sacré et corpus référencent les productions reconnues, pas hash comme autorité. Une révision ne remplace pas rétroactivement la source d'une activité. Continuité du système, héritage interne, réemploi de Tradition et continuation indépendante distincts. Réutiliser structures et règles de révision, pas d'infrastructure de mémoire par objet. E03/E06/E12/E21/E33.

**MR05 — Capture et réutilisation.** Choisir usage (consultation, continuation, reprise exacte d'une activité, réutilisation de Tradition), sélectionner racines/dépendances pertinentes, capturer états natifs requis et références, conserver provenance et effets non réconciliés, encoder sans exécution, restituer et vérifier compatibilité. PC39–41 + PC02/03/23/25/35. Un manifeste logique n'est pas la Tradition ; pas d'exigence d'ancien optimiseur pour continuation si non requis. Paquet autonome/référencé, manque signalé. Aucune transformation de la bibliothèque en système complet de stockage de l'application. E18/E21/E34/E35.

## 2. Effets locaux et externes : première décision technique

**MR06 — Cohérence locale.** Choix initial : contrôle de révisions des dépendances d'une modification et coordination locale courte pour publier les effets internes indivisibles. Préparer hors section critique lorsque sûr ; au point d'application vérifier révisions et conditions dont dépend la décision, publier ensemble ou refuser/réexaminer. Les travaux indépendants ne sont pas bloqués par une règle scientifique globale. Si une condition nécessite un accès externe non verrouillable, ne pas promettre validation atomique du monde externe ; conserver portée et réconciliation. Ne pas faire d'une empreinte un verrou, ni de correlation_id une clé d'idempotence. Les opérations de stockage et allocations doivent satisfaire les garanties d'exception requises ; un exemple de fixture triviale n'établit pas ces garanties pour des types réels.

**MR07 — Effets externes.** Réutiliser ProviderRegistry et ExecutionContext. Une réponse invalide ou exception après effet possible conserve l'issue indéterminée avec occurrence et ressource ; ne pas annuler par hypothèse ni relancer automatiquement. Si le provider expose un moyen d'inspection attestant effet/absence, réconcilier la situation ; sinon garder incertitude et limiter les travaux qui en dépendent. Une compensation est une nouvelle activité définie et autorisée. Une réussite technique ne suffit pas à publier une qualification. Conserver l'incertitude à la capture. E17/E19/E25/E34.

### P08 — Epreuve indépendante exécutée

Source [effects.cpp](spikes/effects.cpp), sortie [effects.txt](spikes/effects.txt). Linux, GCC 14.2.0 ; commande :
```sh
g++ -std=c++20 -O2 -Wall -Wextra -Werror -pthread effects.cpp -o effects
./effects
```
Quatre assertions/scénarios réussis :
- Deux propositions concurrentes même révision : exactement une publication réussie.
- Proposition obsolète ou paire invalide : aucun effet partiel dans la fixture.
- Faux provider modifie sa ressource puis renvoie une réponse invalide : pas de retry automatique.
- Inspection explicite du faux provider réconcilie l'effet observé dans ce scénario contrôlé.

Ce prototype n'est pas une implémentation de PC34/35, n'utilise pas le runtime tllib, n'établit ni atomicité distribuée, ni isolation de ressources réelles, ni résilience après panne, ni modèle de science. Il démontre la faisabilité du mécanisme local choisi sur un état trivial. Les effets externes réels nécessitent preuve suffisante d'attribution, capacité d'inspection et protocole propre. Les épreuves E17/E19/E25/E34 restent intégralement applicables. Pas de benchmark, ni tests produit exécutés ici. Empreintes Git du code et journal local : f6e4de7a3c5ebb27f64892c4596dad1b93948b2f et c549a3ff797831036651003b7e210998e647ed21.

## 3. Parcours discriminants à conserver pour l'architecture

| Parcours | Conditions et observations attendues | Cas négatif |
|---|---|---|
| Régression informée (Mission définie, modèle natif) | Constituer, mobiliser Pratique, observer prédictions, examiner propriété définie, intervention autorisée, réexaminer ; les huit objets ne sont pas sept métadonnées d'un feature | Prédiction correcte seule ne reconnaît pas Compétence |
| Génération ou décision en Mission ouverte | Constituer sans cible connue, moyens d'exploration/évaluation définis, contributions et décisions attribuées | Ne pas inventer solution, loss, label, ni imposer apprentissage supervisé |
| Transmission secondaire et nouvelles Cohortes | Participant reconnu selon conditions, association locale, travaux simultanés et filiation ; réutiliser acquis et ressources accessibles | Admis seul non transmetteur reconnu ; pas de passage automatique ou génération synchronisée |
| Régulation et ressource externe mutable | Observation, condition, proposition, appel, incertitude éventuelle et réconciliation | Réponse invalide après mutation : pas de retry, aucun effet TL inventé |
| Expérience comparative A/B/C | Même informations/moyens pertinents, mesures séparées, scénario isolé et protocole | Gain par information supplémentaire ne prouve pas apport propre TL |
| Continuer / réutiliser | Capture relative à usage et provenance, accès aux acquis pertinents, vérifier disponibilité | Paquet ouvert mais ressource manquante : ne pas annoncer reprise exacte |

Ces parcours n'imposent pas d'effectuer toutes les phases ou opérations à chaque utilisation. Les conditions scientifiques spécifiques restent à réconcilier avec chaque contrat. Les cas E01–E35 et leurs 236 variantes restent dans le chantier 2 ; aucune nouvelle obligation de 8 moteurs ou 41 services. Le chantier 5 répartira travaux et vérification entre les huit composants existants ; le chantier 6 fixera modules, interfaces et dépendances réelles.

## 4. Décisions d'ensemble, limites et passage au chantier 5

Les moyens retenus se composent autour d'un noyau scientifique C++20 unique, ressources natives et port explicite, références/associations vivantes et examens, conduite et effets cohérents, continuité selon besoin. Le langage et les bibliothèques réalisent les calculs généraux ; tllib possède les règles et effets scientifiques. Aucun rôle TL attribué automatiquement à un backend. Les MR01–07 sont des choix de première réalisation soumis à vérification de conformité et intégration, pas des normes nouvelles. Les RV01–15 proposent des modifications localisées : les modèles concrets exploitables ne doivent pas être bloqués par les parties indépendantes non résolues. Ne pas annoncer conformité à une version non révisée. La migration des contrats, inventaire 694 et lots/issues est au chantier 7. Le choix des dépendances précises, versions, ABI, ownership détaillé, format physique, interfaces et concurrence de production reste à qualifier selon charge au chantier 5/6 et aux tests d'implémentation. Aucun nouveau code de tllib, lock ou directive normative modifié.

## Complément — composition avec mécanismes hôte

MR01–07 restent les compositions scientifiques de référence. Réemployer un mécanisme entier à l'intérieur de l'activité quand il est adéquat : MR01 exploite inventaire/données et accès existants, MR02 un apprentissage/transfert ou une simulation fournie, MR03–07 les évaluateurs, dynamiques, mémoire, correction et captures existants selon leurs responsabilités respectives. Les frontières traversent le même runtime et les PC communs ; la ressource fournit un résultat ou effet attribuable, le core vérifie les conditions et décide uniquement les effets scientifiques autorisés. Ne pas exiger un appel provider par étape interne de l'algorithme, ni lui déléguer des qualifications TL par défaut. S'il manque une interface normative, instruire le RV ciblé ; s'il manque une observation, conserver l'indisponibilité. Voir [réemploi](../03_qualification_reemploi/SOLUTIONS_ET_METHODES.md#complément--choix-des-mécanismes-complets). Pas de nouveau workflow ou signature.
