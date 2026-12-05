# Pipeline et transmission secondaire — appartenance et réalisation

**Groupe 09, première passe critique — 4 décembre 2026.** [Parcours D0](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), design au commit `c9690bcab14bf5baed6f01086c0aaa1c4459ce24`; [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/34-transmission-lifecycle/operational-pipeline.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/transmission-lifecycle/catalog.json), contrats TLC-FC-34-TRANSMISSION-LIFECYCLE-001–024 (objectifs lus, statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json)). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Manuscrits non relus directement ici; références aux chapitres 14–22 issues du design. Les pistes de réalisation et contre-exemples ne modifient pas les directives en vigueur et ne sont pas des tests exécutés.

## 1. Architecture fonctionnelle candidate

Le design distingue quatre grandes étapes, sept phases détaillées et six états de l'automate source; aucune bijection complète n'est fournie. La transition explicite delta(s3,failure)=s2 revient de l'épreuve à l'apprentissage actif. Ne pas inventer la table complète ni une séquence rigide; ne pas créer sept moteurs, ni une machine à états comme unique vérité scientifique. Un même Disciple peut recevoir Guidage et pratiquer de façon autonome, poursuivre une activité pendant une validation, recevoir de nouvelles interventions après autonomisation. Les opérations scientifiques s'appuient sur les instances et conditions disponibles. Les phases peuvent être des vues de parcours et rattachements d'activités/constats, sans imposer une enum exclusive sur le Disciple. Les conditions de qualification et effets autorisés doivent rester explicites. Un échec d'épreuve permet le retour source, sans effacer acquis et historique.

Un mécanisme commun de gestion des activités, déjà étudié dans Relations/ER, permet d'organiser les invocations, les ressources, les conditions, les résultats, les effets et la provenance. Une activité peut concerner plusieurs phases et plusieurs relations. Les participants, développeur ou hôte peuvent solliciter les opérations, les capacités définies peuvent aussi initier des activités; pas de planification manuelle par Disciple/génération, ni scheduler global obligatoire. Le runtime natif et providers explicites restent communs. L'application gère ses propres algorithmes et leur exécution; tllib ajoute les opérations scientifiques de transmission, transformation, régulation et continuité.

## 2. Besoins du pipeline

| Besoin | Réalisation candidate |
|---|---|
| Admission | Agrégats et seuils de sélection, conditions d'Initiation et publication du rôle; ne pas confondre les deux formulations de sélection. |
| Imprégnation active | Opérateur d'observation et modèle fini de différence d'état si compatible; pas de dérivation universelle. |
| Apprentissage actif | Composer Pratiques, interventions et propriétés TL avec les algorithmes classiques; trois RHS spécialisés si modèle défini. |
| Epreuve | Prédicat/probabilité sur Phi1/2/3 et contexte lorsque définis; fonction sigma explicite; pas de verdict déduit de probabilité seule. |
| Validation collective | Moyenne de reconnaissances sur Communauté non vide et conditions du pipeline; distincte de la matrice M et légitimité L du chapitre Validation. |
| Sortie | Rôle de relais, statut et autorité, filiation; passage conditionnel et cohérent. |
| Transitions et état | Références aux situations, événements, conditions et résultats; états X4/X5 et homonymes source distincts. |

Les 001–009 (9 S) portent sur autorités, décompositions, symboles, transitions partielles, états locaux, seuils, automate et dépendances. Les 010–024 (11 S/4 C) : 011 sélection, 017 probabilité d'épreuve, 019 moyenne collective, 021 readiness (C); 010,012–016,018,020,022–024 (S) admission, typages et dynamiques, providers, garde, sortie/composition et ellipses. La composition d'admission et observation n'est pas typée; une composition d'activités avec résultats vérifiables peut servir le besoin, sans imposer un produit d'opérateurs incompatibles. Les RHS utilisent racine, log et exponentielle; réutiliser math générale et gardes de domaine. Dans la dynamique imitation, C=0 donne dC/dt=0 pour facteurs finis; il faut examiner amorçage et modèle avant d'utiliser l'équation comme apprentissage depuis zéro. Un algorithme externe peut continuer à apprendre sans calculer un RHS TL; ne pas déclarer la phase accomplie sur cette base.

## 3. Transmission secondaire : continuation, pas huitième phase

Sources : [parcours §10.5](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), [35 Fidélité](../tradition/FIDELITE.md) (35-017), [Génération](../structures/GENERATION.md), [Cascade](../structures/CASCADE.md), [Tradition](../tradition/README.md). Les quatre conditions cumulatives de passage au Maître-relais sont capacité de transmission au-dessus du seuil applicable, validation communautaire, au moins un aspirant et accord explicite du Maître d'origine. Ces conditions ne sont pas les seules mesures d'autonomie. L'autorité du graphe G_t revient à 29; la référence d'origine est conservée et l'acteur peut occuper un nouveau rôle contextualisé sans duplication. Une activité de transmission ultérieure et son effet restent distincts de l'autorisation. Le relais peut recevoir conseil/feedback, adapter des Pratiques et mobiliser des Artefacts avec fidélité; le design des Artefacts/Livre sacré reste à étudier séparément. Un nouveau Disciple peut suivre un autre parcours. Une Cohorte ou Génération n'apparaît pas automatiquement à chaque transmission. La continuation interne n'est ni import d'un .tl ni restauration d'un checkpoint.

Candidat : réutiliser gestion de rôles et relations, mécanismes de preuve/qualification, activités de transmission, graphes de lignée et doctrine, références aux acquis et pratiques. Pas de nouvelle classe de participant obligatoire ni de pipeline secondaire indépendant. Préparer les changements locaux du rôle et des relations, vérifier les conditions et versions, publier de façon cohérente. Les activités de formation peuvent continuer en parallèle. Si accord ou preuve manque, ne pas attribuer le relais mais permettre les autres activités autorisées. Un graphe de référence à des contenus ne suffit pas à constituer une filiation. Pas de copie du modèle du Maître dans chaque Disciple.

## 4. Parcours témoin et tests à réaliser

Le design utilise w0=0, SGD eta=0,1, alternance (1,2)/(2,4), huit mises à jour, w8=1,82993888, prédiction 5,48981664 en x=3. Ces chiffres sont l'oracle analytique du travail classique, pas d'une transformation TL; tllib devrait mobiliser l'algorithme existant et relier les observations à des activités. Vérifier deux chronologies, identité continue de D0, distinction entrée candidate/admission, exposition sans changement de poids, intervention sans réception, retour d'épreuve, validation sans promotion, autonomie sans relais, relais reconnu et nouvel aspirant, activités concurrentes, interruption après effet externe et reprise sans doublon. Comparer travaux ML, informés sans TL et TL sur protocole/budget comparable; ne pas annoncer de gain sans essais. Aucun test exécuté ici.

## Appartenance candidate et dépendances

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Opérations et conditions scientifiques communes, transitions autorisées, rôle et filiation, compositions spécifiques. |
| 02 Runtime & Providers | Exécution globale/orientée/ciblée, activités concurrentes, providers et effets, pas de scheduler par phase. |
| 03 Python API & Bindings | Façades de parcours et composition avec ressources, consultation et reprise. |
| 04 Data & Interoperability | Références, états locaux, observations, ressources, événements et graphes. |
| 05 Scientific Conformance | Tests de parcours, parité et contrats, retour, conditions et absence de promotion fictive. |
| 06 Performance & Optimization | Coût des opérations, éviter copies par génération, mesurer appels et concurrence. |
| 07 Build, CI & Distribution | Chaîne commune, qualification des intégrations externes. |
| 08 DX & Documentation | Exemples de cycle vivant, issues défavorables, relais et poursuite de Mission. |

La répartition reste une hypothèse à confronter aux mécanismes communs et au code. Pas de classe C++/Python imposée par phase, pas de deuxième moteur scientifique, pas de dépendance arrêtée.

## Complément — réemploi à l'échelle de la transmission

Réutiliser le mécanisme complet de transmission informatique lorsqu'il est défini par le travail (transfert de modèle, distillation, imitation, curriculum, pratique informée, stratégies d'apprentissage continu ; voir [revue de recherche](../../conception/REEMPLOI_TRAVAUX_APPRENTISSAGE_EFFICACE_FAIBLES_RESSOURCES.md)). La préparation scientifique reste distincte : sélectionner les contenus/Discours et les moyens réellement utilisables, associer source et destinataire, examiner les conditions et les effets attribués. Le backend peut effectuer plusieurs étapes d'apprentissage sans réexposer chacune au core ; ne pas lui déléguer le jugement de réception, d'incorporation, de maturation, de légitimité ou de relais. Une capacité externe de transfert ne permet pas de déduire une transmission secondaire.

Pour PD08/09, commencer avec une Pratique externe déjà fonctionnelle et le runtime actuel adapté ; pas de formateur TL générique, nouveau trainer, automate scientifique imposé ou scheduler par génération. Cas à intégrer aux E/V existants : même mécanisme de transfert réussi/échoué, acquisition non établie malgré score élevé, Maître ignorant solution, changement de ressources/Disciple pendant le parcours, effets partiels et transmission secondaire indépendante. Source documentaire : [PyTorch distillation](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html). Aucune API ou phase nouvelle ni essai exécuté.
