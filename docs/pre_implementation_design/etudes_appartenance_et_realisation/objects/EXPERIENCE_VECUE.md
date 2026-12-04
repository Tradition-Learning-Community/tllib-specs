# Expérience vécue — appartenance et réalisation

**Première passe, étude critique non normative — 4 décembre 2026.** Design au commit `444783fd54053494d44c5d18cb06eaf8cd319442`, handoff verrouillé `07439babd59c657354e3200ed24c55e2e3eeb72c`. Sources : [étude de conception](../../conception/objects/PRATIQUE_ET_EXPERIENCE_VECUE_FORMALISATION_COMPUTATIONNELLE.md), [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/14-lived-experience/lived-experience.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/lived-experience/catalog.json), 12 fichiers contract.json examinés; statuts confrontés à l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). [Méthode R/E/A/Q](../README.md) : représenter, réaliser exactement dans un modèle défini, approximer sous hypothèses, ou approfondir une question scientifique. Toutes les propositions sont candidates, pas des API ou dépendances arrêtées.

## 1. Travail à réaliser

Le design considère l'Expérience vécue comme des schèmes acquis/modifiés, intégrés et conservés, pas nécessairement exhaustifs ou utiles à toute activité future. Elle peut résulter de plusieurs Pratiques; une Pratique peut contribuer à plusieurs expériences. Les supports peuvent être distribués, poids, structures apprises, mémoire, état, politique ou autres. L'expérience appartient scientifiquement à l'unité, non au checkpoint. La source LE=(T,H) distingue traces temporelles et interprétation holistique. Leur rapport au contenu intégré du design doit être instruit, non supposé équivalent.

## 2. Déclinaison computationnelle

| Structure | Réalisation candidate | Limites |
|---|---|---|
| T traces (t,s,a) | E : événements/observations ordonnés, références d'état et action; E : représentation par morceaux si la fonction d'état et interpolation sont définies; A : échantillonnage, compression, fenêtre | Ne pas enregistrer toutes les activations; préciser les événements retenus, temps et portée; ordre du catalogue ≠ chronologie. |
| H interprétation holistique | R : référence de fonction; E : opérateur linéaire entre espaces définis, représentation matricielle si bases finies | La source §12.1 décrit H comme espace de Hilbert alors que §2 en fait une fonction vers espace de sens; distinguer opérateur/codomaine, à réconcilier. Embedding ou résumé n'établit pas le sens intégré. |
| Synthèse Sigma | E : opérateur d'extraction d'une structure invariante si défini; A : compression/projection conditionnelle | Pas de synthèse universelle, ni découverte automatique de schèmes; mesurer ce qui est conservé ou perdu. |
| Norme et légitimité | E : norme produit et métrique de traces lorsque espaces définis; A : quadrature de norme L2 selon signaux et interpolation | Norme d'un checkpoint ou nombre d'événements n'est pas richesse expérientielle. Ne pas définir la légitimité par une norme brute. |
| Encodages, consolidation, rappel, transmission | E : signatures, fonction et composition définies, éventuellement attention softmax fournie; A : intégration Langevin quand potentiel/loi précisés | Softmax seul n'est pas le rappel TL; vérifier isométrie, Lipschitz et projection selon modèle; pas de solveur choisi par défaut. |
| Acquis dans les ressources classiques | E : référence vers version de modèle/arbre/mémoire et manifestations, états disponibles | Le support n'est pas l'objet scientifique; absence de sonde n'implique pas absence de contenu acquis. |
| Mémoire collective | E : composition/partage sous conditions, agrégation si espaces compatibles | Ne pas moyenner des modèles hétérogènes ni réduire l'expérience collective à un stockage. |

Une trace discrète de l'environnement (temps, état, action) peut être gérée par une source existante (table, flux, objet externe). Un contenu représentationnel persistant peut être référencé par un identifiant/version de ressource, sans dupliquer ses poids. Dans un modèle fini où une trace est explicitement constante sur chaque intervalle, la norme L2 se calcule exactement pour cette interpolation par somme pondérée des normes carrées (sous la métrique définie); si la trace réelle varie entre observations, cette somme est une approximation et sa précision doit être étudiée. Une projection linéaire sur une base de sens n'est possible qu'après définition du domaine et de la correspondance. L'opérateur d'encodage source est une isométrie : une compression avec perte ne peut pas être déclarée isométrique. Comparer distances avant/après sur un domaine défini et conserver la limite.

La dynamique de consolidation avec bruit et potentiel de cohérence peut être étudiée avec intégrateurs stochastiques appropriés à un modèle fini; vérifier hypothèses de stationnarité, bornes et convergence, ne pas annoncer le théorème sur la base d'une simulation. Les techniques de continual learning, mémoire, probing, replay ou distillation peuvent soutenir l'étude des acquis. Un probe révèle certaines manifestations ou informations accessibles, pas l'inventaire exhaustif des schèmes; un gain de performance ne démontre ni fidélité de compréhension ni tradition. Les supports, checkpoints et états d'optimiseur restent propriété des moyens classiques selon leur cycle de vie; une continuation TL peut avoir besoin de leur référence et de preuves de compatibilité, pas forcément de leurs copies.

## 3. Contrats

Préfixe TLC-FC-14-LIVED-EXPERIENCE-. Douze structural_only.

| ID | Obligation |
|---|---|
| 001,002 | Descripteur d'axiome (039), théorème (040), pas de vérité/convergence |
| 004,005 | Consolidation (064), mémoire collective, pas de solver ni modèle de synergie inventé |
| 006 | Domaine de validité (054), non évalué |
| 007,008 | Synthèse temporelle (044), invariant composite (003) à conserver sans scission |
| 009,010 | Catégorie de mesure (017), trois expressions quantitatives (018), non calculées |
| 011 | Deux objets (043,051) dans l'ordre d'inventaire, pas de chronologie inférée |
| 012 | Cinq signatures d'opérateurs du (038), pas d'encodage/rappel/consolidation/transmission exécutés |
| 013 | Fonction source de légitimité (046), non évaluée |

001 demande aussi comparaison et sérialisation structurelles du descripteur; elles ne sont pas un mécanisme de sauvegarde du système TL. Les 12 obligations sont traitables par références, descripteurs, assemblage et signature communes; aucun format de checkpoint imposé. Les questions de traces, mémoire vivante, interprétation et attribution doivent rester des travaux opérationnels à instruire, et ne pas être remplacées par des journaux administratifs.

## 4. Appartenance candidate

01 : identité et association de l'expérience, conditions scientifiques, structures/références, opérateurs autorisés; 04 : données de trace, ressources et versions, vues/handles, interfaces de sauvegarde et échange seulement où nécessaires; 02 : activités, provenance d'effets, consolidation/rappel si autorisés, reprise et cohérence; 03 : accès aux supports externes et à leur état, orchestration sans moteur scientifique bis. 05 : préserver l'invariant composite, ordre d'inventaire, tests de refus, comparaison structurelle, critères des projections et attribution. 06 : volume des traces et coût de copies, stratégie d'échantillonnage documentée. 07 : dépendances mémoire/solveurs seulement justifiées. 08 : montrer poids/checkpoint ≠ schème ≠ expérience, non-exhaustivité et continuation distinctes.

Dépendances candidates : individu, identité, activité, Pratique, Message et Discours, états et observations, temps, fonctions et projections, mémoire, relations, Compétence, Tradition et transmission. Examiner avec le groupe entities les liens de provenance et références d'état; persistance réelle à étudier plus tard sans présumer un moteur de stockage. Cas à éprouver : deux pratiques vers un acquis, poids identiques sans provenance commune, état modifié non conservé, contenu conservé sans utilité future, trace incomplète, reprise de ressource externe incompatible.

Aucun test logiciel ou scientifique exécuté, aucune dépendance choisie, aucune modification des contrats. Les acceptances détaillées et la sélection finale des bibliothèques seront examinées lors de la qualification; les questions ouvertes n'interdisent pas les travaux indépendants.
