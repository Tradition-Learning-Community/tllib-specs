# Initiation — appartenance et réalisation

**Groupe 09, première passe critique — 4 décembre 2026.** [Parcours D0](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), design au commit `c9690bcab14bf5baed6f01086c0aaa1c4459ce24`; [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/34-transmission-lifecycle/initiation-phase.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/transmission-lifecycle/catalog.json), contrats TLC-FC-34-TRANSMISSION-LIFECYCLE-025–036 (objectifs lus, statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json)). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Manuscrits non relus directement ici; références aux chapitres 14–22 issues du design. Les pistes de réalisation et contre-exemples ne modifient pas les directives en vigueur et ne sont pas des tests exécutés.

## Fonctionnement et réalisations

L'aspirant est un acteur identifiable avant admission. La reconnaissance est réciproque, la préparation et la probation peuvent évoluer; un refus ne détruit ni l'acteur ni son histoire. Réutiliser les instances, relations, conditions, évaluations et décisions étudiées dans les groupes 01–05. Le sextuplet du contrat pédagogique (objectifs respectifs, moyens, règles, sanctions, promesses) est un ensemble de responsabilités relationnelles, éventuellement implicites; ne pas exiger un formulaire ou six champs numériques. Le rite relève d'activités et d'effets à examiner, pas de l'ajout automatique du rôle de Disciple.

| Besoin | Réalisation envisageable |
|---|---|
| Reconnaissance mutuelle | Deux évaluations de quatre termes, pondérations strictement positives de somme 1, seuils respectifs; conserver sources et décisions distinctes. |
| Motivation et réceptivité | Tableau de trois composantes pour la motivation si représentation disponible; quatre composantes de réceptivité, observations et RHS logistic/competition si modèle défini. |
| Affinité et préparation | Norme, produit scalaire et cosinus sur représentations compatibles; agrégats et gardes; valeurs nulles non définies. |
| Confiance | Deux relations orientées, observations et fonctions d'évolution; événements de rupture documentés, pas de détecteur comportemental universel. |
| Accord et probation | Références aux objectifs, pratiques, moyens, conditions et tentatives; examen des incompatibilités et décision habilitée. |
| Admission | Conditions et publication cohérente du rôle et des relations; conserver identité de l'aspirant, distinguer proposition, décision, inscription et activité. |

La motivation vectorielle entre dans une somme scalaire sans agrégation définie. Pour le cas concret, étudier un agrégat justifié par propriétés/observations, ou une conjonction de conditions par composante si cela répond mieux au besoin. Ne pas imposer une moyenne universelle. Un cosinus peut être négatif; il ne devient pas un score [0,1] automatiquement. L'équation de confiance n'assure pas une plage [0,1] sans conditions de champ aux frontières. Dans un modèle scalaire C'=a(E-C), E constant dans [0,1], a>=0, C0 dans [0,1], solution C(t)=E+(C0-E)e^(-at) préserve cette plage; les autres termes exigent des conditions supplémentaires. Une mise à jour discrète sur observations et règles définies peut suffire, sans ODE obligatoire. La cérémonie inscrit un Disciple dans G_t selon 036, alors que 29 réserve ses sommets aux transmetteurs reconnus. Distinguer registre d'appartenance et graphe de transmission, proposer clarification plutôt que promotion fictive.

## Couverture contractuelle

| IDs | Statut | Travail |
|---|---|---|
| 025 | C | Agrégats S_M et S_D |
| 026 | S | Motivation vectorielle/scalarisation absente |
| 027 | C | Compatibilité et affinité cosinus |
| 028–029 | S | Conjonction probation et réceptivité |
| 030 | C | Préparation Pi |
| 031–032 | S | Deux confiances, contrat pédagogique |
| 033 | C | Compatibilité des objectifs |
| 034–036 | S | Rite, premiers enseignements/pratique/évaluation, contradiction G_t |

8 S/4 C. Gardes, fonctions numériques et conditions réutilisables; ne pas transformer 028 ou 036 en service public de description des lacunes. Les conditions réelles d'admission et les moyens de leur évaluation doivent être étudiés, pas simplement externalisés comme booléens. Les tests candidats comprennent admission refusée par l'une des parties, seuil exact, motivation partielle, vecteur nul, reprise de probation, même identité, entrée dans le registre sans statut de transmetteur. 
## Appartenance candidate et dépendances

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Rôles, conditions de reconnaissance et admission, effets scientifiques; réutiliser instances et relations. |
| 02 Runtime & Providers | Activités de candidature, examens et rite, décision et publication cohérente. |
| 03 Python API & Bindings | Fourniture des objectifs, évaluateurs et ressources; composition et consultation. |
| 04 Data & Interoperability | Références, observations, vecteurs et fonctions, temps et preuves. |
| 05 Scientific Conformance | Oracles des scores/gardes, réciprocité, effets et non-promotion G_t. |
| 06 Performance & Optimization | Coût des évaluations et des consultations; calcul vectoriel ordinaire. |
| 07 Build, CI & Distribution | Chaîne existante, outils numériques optionnels. |
| 08 DX & Documentation | Exemples de probation, refus et reprise sans effacer l'acteur. |

La répartition reste une hypothèse à confronter aux mécanismes communs et au code. Pas de classe C++/Python imposée par phase, pas de deuxième moteur scientifique, pas de dépendance arrêtée.
