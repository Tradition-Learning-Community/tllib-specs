# Culture — appartenance et réalisation

**Première passe critique, groupe 07 — 4 décembre 2026.** [Design V-01 à V-10](../../conception/dimensions_complementaires/DIMENSIONS_COMPLEMENTAIRES_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `aeffe413fe3e0ec57c2ec1d62fe70eda6977f53c`, [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/25-culture/culture.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/culture/catalog.json), 8 contrats lus (objectifs et interdictions; pour 22 et 23 également obligations), statuts vérifiés dans l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json). Snapshot scientifique `07439babd59c657354e3200ed24c55e2e3eeb72c`; code de référence des études précédentes `ee41bfcb73621f297c805ae0249d5fd5dc535204`. Manuscrits non relus directement dans cette passe; les références théoriques aux §§3.18–3.21 proviennent du design. [Méthode R/E/A/Q](../README.md). Étude non normative : les réalisations, approximations et révisions proposées ne sont pas des API, équations scientifiques validées, ni des résultats expérimentaux. Aucun test effectué.

## 1. Fonctionnement à obtenir

La Culture intervient comme milieu actif qui structure la réception du Message, l'application des Principes, l'incarnation des Valeurs et la Pratique des Compétences. Les aspects culturels et symboliques appartiennent au Contexte. La source ne fournit ni espace ni opérateur culturel autonome universel. Réutiliser Contexte, Message/Discours, relations, propriétés et activités plutôt que créer un second moteur d'adaptation. Ne pas déduire une Culture d'une nationalité, d'une langue, d'une étiquette de groupe ou d'un embedding. Une adaptation de forme doit préserver les éléments robustes effectivement caractérisés.

## 2. Réalisations utiles

| Besoin | Solution candidate | Limites |
|---|---|---|
| Informations pertinentes | Références de conventions, formes de présentation, règles, contenus, relations et conditions | Collections ou fonctions usuelles suffisent; représentation partielle possible. |
| Transmission située | Composer présentation d'un Message ou adaptation d'une Pratique avec une condition contextuelle | Le contenu scientifique et la forme restent distincts. |
| Influence et variation | Observations par contexte et examen des propriétés, poids/dynamique via Contexte | Pas d'effet culturel déduit d'une corrélation. |
| Formes adaptables et éléments robustes | Propriétés et preuves par objet, examen de sensibilité lorsque définie; transformation fournie | Ne pas imposer un seuil numérique universel ni supposer que tous Principes restent toujours identiques. |
| Fidélité | Examiner quatre catégories de preuve source, provenance, préservation et résultats d'adaptation | La conjonction de preuves fournies n'est pas un détecteur d'identité culturelle. |
| Deux échecs | Définir dans le cas des propriétés d'adéquation au milieu et de conservation du noyau | Pas de classificateur psychologique ou politique automatique. |

Exemple : dans une Mission de classification, un Maître fournit deux Discours portant le même Message, adaptés aux observations accessibles aux Disciples. Une fonction de présentation ou un adaptateur de source peut réutiliser les outils classiques de l'application. Un examen vérifie les propriétés du contenu conservé et les conditions de compréhension effectivement observées. Si une transformation efface le Principe pertinent, le fait que la présentation soit plus accessible ne prouve pas fidélité. Si elle préserve exactement une propriété définie, cela ne suffit pas à prouver toute la transmission. Une traduction, un changement de modalité ou un prétraitement n'est culturel que lorsque son rôle est établi.

La classification robuste/plastique peut être étudiée à partir de propriétés concrètes et des interventions permises, sans exiger une valeur globale de S_contexte. Lorsqu'un état numérique différentiable est défini, les fonctions de sensibilité déjà étudiées sont réutilisables. Pour des contenus symboliques, comparaison de propriétés ou transformation explicite peut être plus appropriée qu'une dérivée. Une forte pénalisation d'écart aux Valeurs ne garantit pas en soi la proximité au noyau; vérifier contraintes ou bornes effectivement démontrées. Proposer des directives d'adaptation et de vérification utilisables, au lieu de faire d'un catalogue de facteurs un moteur culturel.

## 3. Contrats (TLC-FC-25-CULTURE-)

| ID | Statut | Travail |
|---|---|---|
| 001–003 | S | Facteurs de Contexte, quatre surfaces d'influence, propriété de métrique et poids au domaine 24 |
| 004 | C | Délégation RHS à CONTEXT-004 |
| 005 | S | Classification robuste/plastique non définie |
| 006 | C | Délégation adaptation à Contexte, éléments robustes fournis et preuves |
| 007 | C | Conjonction de quatre catégories de preuve |
| 008 | S | Deux échecs nommés, pas de détection automatique |

5 S/3 C/0 E. Les 004 et 006 expriment explicitement un réemploi; dans une architecture commune, examiner une composition directe des opérations de Contexte plutôt qu'un provider réimplémentant le même calcul. 007 relève des conditions/propriétés réutilisables. 001–003/005/008 ne justifient pas cinq classes publiques de description. Le besoin applicatif est la transmission contextualisée et fidèle; la révision de directives doit préserver ce sens, sans inventer un moteur autonome.

## 4. Appartenance et dépendances

01 : conditions de transmission et préservation propres à TL, réutiliser sémantique du Contexte; 02 : invocation d'adaptation/présentation et effets, pas de runtime culturel; 03 : composer les mécanismes avec ressources de l'application, interfaces de conditions et contenus; 04 : formes symboliques, références, provenance et données pertinentes, pas de profil culturel obligatoire; 05 : tests des délégations, preuves de préservation et portée, échec distinct d'un simple changement de support; 06 : éviter couches redondantes et recalculs; 07 : aucune dépendance culturelle autonome justifiée; 08 : exemples de formes différentes et noyau préservé, limites. Dépendances : Contexte, Message, Principes, Valeurs, Compétences, Pratique, ER, Fidélité et Tradition. Cas : même Message deux Discours, adaptation incomplète, contenu modifié, preuve de sensibilité absente, deux contextes symboliques non comparables.
