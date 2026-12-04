# Cadre pratique — appartenance et réalisation

**Groupe 12, première passe critique — 4 décembre 2026.** Sources de conception : [CP-01–12](../../conception/CADRE_PRATIQUE_CONCEPTION_PRE_IMPLEMENTATION.md) au commit `e43142e64001e5700c446b736c947675cf59bdf6`. Contrats de référence : snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c` ; produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Aucun nouveau domaine ou TLC-FC dénombré ; réemploi des études précédentes. Propositions non normatives, manuscrits non relus directement dans cette passe, aucun test exécuté.

## 1. Fonctionnement

Le CP est une composition identifiable, partageable et évolutive des ressources, environnements, défis et conditions de réalisation des Pratiques. Les douze composantes L/R/D/C/T/I/E/S/A/P/M/V conservent les significations locales : lieux, ressources, défis, contexte, temps, interface, écologie, sécurité, accès, régulation, motivation, valeurs. Elles ne sont ni douze classes ni douze arguments obligatoires. CP n'est pas environnement RL, Cohorte, Communauté, Mission ou Pratique. Le même cadre accueille plusieurs Pratiques/participants et peut partager des moyens avec d'autres cadres. Une définition de Pratique peut être réalisée dans plusieurs CP.

| Besoin | Solution candidate |
|---|---|
| Constituer | Référence de cadre, associations explicites ou composées à partir de ressources et conditions du système. |
| Évoluer | Modifier les associations et versions selon conditions ; garder le cadre identifiable si continuité justifiée. |
| Accéder | Résoudre les participants, activités, ressources et productions selon le cadre et la portée choisie. |
| Réaliser | Référencer cadre et situation effective dans l'activité de Pratique ; exécuter par runtime commun. |
| Examiner | Conditions d'accès, adéquation au défi, authenticité et résultats ; ER et observations, pas de qualification par existence du cadre. |
| Continuer | Références des ressources et configurations réellement nécessaires, sans capture intégrale par activité. |

## 2. Modèle discret simple et coût

Un CP1 de régression et CP2 de décision peuvent référencer le même dataset mais des défis, environnements et conditions différents. Une activité D0/CP1 peut produire un Artefact A1 qui devient accessible dans CP2 ; conserver les liens d'origine et de destination sans réattribuer l'auteur au cadre. Un index cadre→activités et cadre→ressources rend une requête de k références potentiellement O(k) hors accès index, contre balayage de N activités dans une représentation naïve. Compter coût d'entretien, stockage, contrôle de versions et résolution externe ; une indexation n'établit pas gain d'apprentissage. Si un index ne répond pas aux conditions d'accès, la sélection reste à filtrer ; ne pas exposer une ressource protégée. Le cadre n'est pas une partition physique ni un worker. Un retrait d'accès CP1 ne détruit pas la ressource utilisée ailleurs. La révision d'une configuration peut garder référence du cadre mais doit identifier ce que la Pratique a effectivement mobilisé.

CP-08 rattache l'authenticité à la proximité des défis avec des situations réelles. Une distance entre deux vecteurs n'établit pas cette proximité sans représentation et métrique pertinentes. Examiner dans un cas concret des propriétés de situations (p. ex. contraintes du simulateur, observations et conséquences) et tester les conditions ; ne pas exiger un calcul géométrique universel. Le cadre peut être constitué par associations avant qualification complète. Raccord domaine 13/34, Contexte, relations, activités, Artefacts et ER ; le contrat 13-001 relu conserve une contrainte déclarative et ne fournit pas l'exécution de la Pratique. Il faut concevoir les interfaces communes pour rendre les activités effectives. Pas de nouveau domaine contractuel compté. Tests CP-T01–16 : cadre partiel, partagé, même Pratique dans deux CP, changement de ressource, accès refusé, authenticité non établie, sélection ciblée, import et performance.
## Appartenance candidate

| Composant | Contribution |
|---|---|
| 01 Core/API C++ | Structure composée et conditions scientifiques de cadre, associations et identités communes. |
| 02 Runtime & Providers | Mobilisation des activités, conditions et ressources ; pas de scheduler CP. |
| 03 Python API & Bindings | Constitution/composition et consultation, ressources externes classiques. |
| 04 Data & Interoperability | Références et vues, index, contexte, provenance et ownership. |
| 05 Scientific Conformance | Tests de partage, authenticité, accès, cohérence et non-qualification fictive. |
| 06 Performance & Optimization | Accès ciblé et indexation, coût réel de maintenance et résolution. |
| 07 Build, CI & Distribution | Réutiliser chaîne, stockage ou index spécialisé seulement si nécessaire. |
| 08 DX & Documentation | Exemples de cadres partagés et évolutifs, sans douze champs obligatoires. |

Aucune décision définitive de classe, langage, dépendance ou répartition. Réutiliser les fondations et mécanismes des groupes précédents ; revoir les directives si elles ne permettent pas le fonctionnement utile.
