# Imprégnation — appartenance et réalisation

**Groupe 09, première passe critique — 4 décembre 2026.** [Parcours D0](../../conception/SEPT_PHASES_PARCOURS_D0_ET_APPRENTISSAGE_IA.md), design au commit `c9690bcab14bf5baed6f01086c0aaa1c4459ce24`; [mathématiques](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/maths/34-transmission-lifecycle/impregnation-phase.md), [catalogue](https://github.com/Tradition-Learning-Community/tllib-specs/blob/07439babd59c657354e3200ed24c55e2e3eeb72c/handoff/domains/transmission-lifecycle/catalog.json), contrats TLC-FC-34-TRANSMISSION-LIFECYCLE-037–052 (objectifs lus, statuts de l'[index généré](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/generated/specs/feature_index.json)). Snapshot `07439babd59c657354e3200ed24c55e2e3eeb72c`, produit main vérifié `ee41bfcb73621f297c805ae0249d5fd5dc535204`. [Méthode](../README.md). Manuscrits non relus directement ici; références aux chapitres 14–22 issues du design. Les pistes de réalisation et contre-exemples ne modifient pas les directives en vigueur et ne sont pas des tests exécutés.

## Fonctionnement et réalisations

Immersion dans un cadre de pratique, observation, démonstration, exposition cachée, résonance sélective et mémoires distinctes. Une exposition peut avoir lieu sans instruction individualisée ni mise à jour ML. Réutiliser les références de Pratique, Discours, acteurs, contextes et observations, ainsi que les histoires et opérateurs de Mémoire. Ne pas réduire l'imprégnation à une boucle d'entraînement, ni ses huit bandes à huit attributs obligatoires d'un tenseur. L'imitation différée I_imit=0 est une condition source de cette phase; elle ne signifie pas arrêt de toute activité informatique.

| Besoin | Réalisation envisageable |
|---|---|
| Exposition | Activité/observation référencée, modalité, source, contexte et temps; plusieurs objets concernés sans copier leur contenu. |
| Authenticité | Max-min de distances définies sur populations/états compatibles, gardes d'ensemble vide. |
| Résonance | Tableau de huit valeurs lorsque observables définies, projections par bande, RHS vectorisé et activation stricte. |
| Fenêtres | Agrégation temporelle sur histoire complète; files/index/sommes cumulées suivant échantillonnage. |
| Mémoire implicite | Convolution causale, noyau exponentiel et évolution, filtre récurrent si hypothèses satisfaites. |
| Mémoire explicite | Représentations accessibles, opérateurs d'encodage/rappel et couplages définis; pas de confusion avec stockage de fichiers. |
| Sortie | Profondeur et toutes les bandes aux minima dans 051; ne pas remplacer par nombre d'expositions. |

Pour I_k constant, bruit nul, a=alpha I_k>=0, b=beta>=0 et a+b>0, le RHS de 043 donne w(t+h)=a/(a+b)+(w(t)-a/(a+b))exp(-(a+b)h). Exact sur ce segment, préserve [0,1] si w initial dans cet intervalle. Si a+b=0, w reste constant. Cette réalisation est plus simple qu'un solveur général pour ce cas; bruit non nul et I variable exigent d'autres moyens. Pour 047, réutiliser la récurrence exponentielle étudiée dans [Mémoire](../dimensions_complementaires/MEMOIRE.md) avec le coefficient alpha_impl et le noyau appropriés; distinguer l'intégrale de l'état M_impl, qui a sa propre dynamique. La fenêtre mobile peut utiliser une somme incrémentale pour observations régulières et interpolation définie, pas pour toute intégrale sans hypothèses. A t<T, signaler histoire requise ou instruire une fenêtre initiale différente, sans la présenter comme 045.

038 attire D vers zéro et non un cadre non nul. Pour un modèle vectoriel où un état de référence X_C est effectivement défini, dX/dt=k(X_C-X), k>0, produit une attraction vers X_C; c'est une proposition de révision conditionnelle, non la loi actuelle ni un modèle général de Disciple. Etudier les fonctions d'observation et rappel de manière concrète, par exemple accès à un contenu référencé et rappel sur situation définie, sans prétendre détecter universellement les schèmes. La tension entre activation sélective et sortie toutes bandes demande une décision scientifique sur portée/nécessité des bandes; conserver 051/052 jusqu'à révision. Une exposition limitée peut rester utile sans déclarer toute la phase accomplie.

## Couverture contractuelle

| IDs | Statut | Travail |
|---|---|---|
| 037–038 | S | Immersion intégrale et approximation contradictoire |
| 039 | C | Authenticité max-min |
| 040–041 | S | Modalités, trace, attention, imitation différée |
| 042 | C | Intensité par bande |
| 043 | S | RHS de résonance |
| 044–045 | C | Activation et moyenne mobile |
| 046–050 | S | Histoire, mémoires, rappel, notation, profondeur |
| 051 | C | Sortie conjointe |
| 052 | S | Sélectivité vs toutes bandes |

11 S/5 C. Candidats : réutiliser [scipy.signal](https://docs.scipy.org/doc/scipy/reference/signal.html), intégrateurs existants ou récurrences élémentaires selon besoins, aucun choix de dépendance; la documentation n'est pas revalidée dans cette passe. Tests proposés : absence d'exposition, fenêtre courte, w=theta, résonance d'une bande sans sortie, bruit nul, filtre vs intégrale de référence, rappel absent, identité du contenu conservée.
## Appartenance candidate et dépendances

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Conditions, compositions de résonance et mémoire propres à TL, réutiliser propriétés et temps. |
| 02 Runtime & Providers | Mobiliser cadre/observations et activités, accès aux histoires et providers. |
| 03 Python API & Bindings | Composer fonctions d'exposition, projection et rappel, moyens classiques. |
| 04 Data & Interoperability | Traces, fenêtres, bandes, états, références et espaces, sans copie complète. |
| 05 Scientific Conformance | Oracles de RHS, récurrences, gardes, conditions de sortie, exposition distincte d'acquis. |
| 06 Performance & Optimization | Filtrage incrémental, accès historique et coût des projections. |
| 07 Build, CI & Distribution | Outils de signal/solveurs facultatifs, chaîne commune. |
| 08 DX & Documentation | Exemples d'immersion, mémoire et résonance partielle. |

La répartition reste une hypothèse à confronter aux mécanismes communs et au code. Pas de classe C++/Python imposée par phase, pas de deuxième moteur scientifique, pas de dépendance arrêtée.
