# Simulations du design pré-implémentation de Tradition Learning

**Statut :** exercices mentaux et documentaires, non normatifs et non exécutés scientifiquement.  
**Objet :** éprouver la cohérence de la conception avant le codage et conserver la progression des constats dans des documents datés.  
**Autorités :** manuscrits TL → contrats et handoffs de `tllib-specs/main` → décisions préparatoires de conception → produit réel `tllib/main`.

## Méthode commune

Une simulation suit **un système TL identifiable** depuis la demande du développeur et sa Constitution jusqu'à ses activités, apprentissages éventuels, relations, vie communautaire, filiations, Cascades, Tradition possible et Continuité. Les événements doivent conserver l'état du système, sans recommencer la fondation à chaque étape.

Les trois perspectives sont toujours distinguées :

1. **Développeur :** Mission, Problème, ressources, Capacités, demandes, configuration, observations et responsabilités de l'application.
2. **`tllib` :** opérandes, références, invocations et ressources réellement utilisables, contraintes scientifiques, résultats, refus, providers, concurrence et persistance.
3. **Système TL résultant :** Maîtres, Disciples, Communauté, huit objets, relations, Pratiques, acquisitions éventuelles, Cohortes, générations, transmissions, branches et Tradition éventuelle.

La simulation doit être **réaliste, sans scénario favorable imposé** : certaines activités peuvent réussir, d'autres non, et certaines restent indéterminées. À chaque obstacle scientifique, conserver la limitation puis continuer explicitement sous hypothèse conditionnelle si nécessaire pour étudier les mécanismes suivants. Distinguer fait documentaire, résultat numérique classique, hypothèse conditionnelle et effet scientifique non établi.

**La vérification de couverture** examine notamment les 3 entités, 8 objets, 30 types de relations, 7 phases, dimensions complémentaires, Évaluation–Régulation, Mémoire, Cadre pratique, Artefacts, Livre sacré, rites/ritualisation, Cohortes, Générations, Cascade, Tradition, faible volume de ressources, robustesse, équité, reprises et plusieurs systèmes TL. Elle ne force pas toutes ces dimensions à être scientifiquement exécutées.

Chaque étude conserve : scénario et ressources ; déroulement événementiel ; hypothèses ; état final des instances et acquis ; matrice de couverture ; constats de conception référencés ; limites contractuelles ; décisions encore nécessaires ; verdict. **Un cas documentaire ne remplace jamais un test de conformité ni la preuve d'une transformation TL.**

## Études consignées

| ID | Date | Sujet | Couverture et résultats | État |
| --- | --- | --- | --- | --- |
| **SIM-001** | 2026-12-03 | [Estimation immobilière : S0 de la Constitution à la Continuité](01_SIMULATION_INTEGRALE_IMMOBILIERE.md) | 30 événements E01–E30 ; H1–H4 ; 30 relations examinées ; 7 phases et 7 dimensions ; 13 constats F01–F13 ; priorités F01, F02–F03, F04–F05, F09–F11 | Étude documentaire achevée ; aucune correction ni implémentation annoncée |

## Suivi de l'évolution

Les études suivantes seront ajoutées **dans de nouveaux fichiers** (`02_...`, `03_...`) au lieu de réécrire silencieusement SIM-001. Elles devront renvoyer aux constats déjà repérés et distinguer :

- **Confirmé :** le même risque ou défaut demeure, avec source et nouveau contexte.
- **Précisé :** le problème était plus localisé qu'initialement observé.
- **Infirmé :** une réponse vérifiée existe déjà dans le design ou le code.
- **Résolu :** une modification identifiable a été réalisée puis vérifiée ; citer le commit ou le test.
- **Ouvert :** aucune conclusion suffisante.

Ces étiquettes constituent un **suivi documentaire**, pas des états scientifiques TL. Il faut dater les vérifications et ne pas qualifier de « résolu » un simple projet de correction.

## Résultat initial à préserver

SIM-001 conclut que la conception générale est largement couverte, mais que la simulation ne démontre pas une exécution scientifique TL complète. Quatre raccords sont prioritaires :

1. Constitution et qualification initiale, surtout M0 et C0 ;
2. contenu/intervention vers fonction numérique et Pratique effectivement mobilisée ;
3. résultats informatiques, ressources partagées, observations et acquis TL ;
4. initiatives, cohérence, interruption, reprise et continuité intergénérationnelle.

Les autres constats F06–F08, F10 et F12–F13 restent documentés. La simulation ne modifie ni les mathématiques ni les contrats de `tllib-specs`.
