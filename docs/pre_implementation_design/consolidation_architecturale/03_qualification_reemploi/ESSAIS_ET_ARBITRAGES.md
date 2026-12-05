# Essais de qualification et arbitrages — lot 3.4

[Chantier 3](README.md) · [Cartographie](CARTOGRAPHIE_REEMPLOI.md). Expériences indépendantes exécutées le 4 décembre 2026. **Ce ne sont pas des tests de tllib ni des preuves des bénéfices TL.** Les prototypes servent à choisir les moyens computationnels. Les tailles, tolérances et scénarios ci-dessous sont des fixtures expérimentales, non des seuils scientifiques ou de produit.

## 1. Reproduction et environnement

Linux x86_64 6.18.64, AMD EPYC 9V74, 5 CPU visibles, GCC 14.2.0, CMake 3.31.6 ; CPython 3.13.5 (différent du CPython 3.12 du produit), NumPy 2.3.5, SciPy 1.17.0, PyTorch 2.10.0+cpu. Debian libblas3/liblapack3 3.12.1-6 et Boost 1.83.0.2+b2. OpenBLAS 0.3.30 fourni par wheel SciPy, symboles préfixés, configuration DYNAMIC_ARCH SkylakeX ; NumPy utilise son propre OpenBLAS ILP64. Un thread demandé par OPENBLAS_NUM_THREADS/OMP_NUM_THREADS/MKL_NUM_THREADS=1. Pas de CPU pinning, contrôle thermique, benchmark GPU, Windows/macOS. Les mesures sont médianes après échauffement, 7 répétitions (5 mémoire) ; C++ lots de 2000/30/2 opérations pour n=12/128/512, médiane de coût moyen. Allocations initiales exclues des temps GEMM et matvec, sauf indication. Mémoire : bytes de tableaux/supports mesurés, pas RSS isolée ni coût total de l'application. RSS max du processus Python combiné 415072 KiB (inclut imports et allocations), non comparable entre cas. Tests de précision par assert avec oracles explicites.

Sources exécutées : [native.cpp](spikes/native.cpp), [experiments.py](spikes/experiments.py), [factorized.py](spikes/factorized.py). Empreintes SHA-256 respectives : 9e6802a3b8268d5fec9e6dc4adf1cfb567a84cdd6a0ab76e8ba58c83c59a21e1, 2f894304826f9f2f79c21bc3d01767dca52ec0f4324571bbd224d5abd995e6b2, 00c35a1443e52888dc8dcb9b584664347b9cca8f362105cadbb7ff1b400493f3.

```sh
cd spikes
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
g++ -std=c++20 -O3 -Wall -Wextra native.cpp -lblas -llapack -o native
./native
python experiments.py
python factorized.py
```

Pour reproduire exactement la comparaison OpenBLAS optimisé locale (Linux, wheel SciPy exportant scipy_cblas_dgemm, ABI LP64 vérifiée par configuration/symboles) :
```sh
p=$(python -c 'import scipy,pathlib; print(next((pathlib.Path(scipy.__file__).parent.parent/"scipy.libs").glob("*openblas*")))')
nm -D "$p" | grep scipy_cblas_dgemm
g++ -std=c++20 -O3 -Wall -Wextra -Dcblas_dgemm=scipy_cblas_dgemm native.cpp "$p" -Wl,-rpath,"$(dirname "$p")" -lblas -llapack -o native_openblas
./native_openblas
```
Le second build est un montage de mesure local, **pas une méthode d'intégration/distribution de tllib** : ne pas lier au BLAS privé d'un wheel dans le produit. Utiliser fournisseur natif explicitement qualifié, CMake, ABI et licences. Eigen, nanobind, pybind11, NLopt, HiGHS natif non installés dans le conteneur ; le clone du dépôt tllib a échoué par DNS. Aucun build/test produit ni ajout de dépendance ; les quatre chantiers 3.x sont clôturés au niveau qualification de conception, pas validation de release.

## 2. P01 — Standard C++20, BLAS de référence et OpenBLAS optimisé (PC13/18, E08–E11)

Multiplication double de matrices carrées mêmes opérandes déterministes, boucles i-k-j C++ optimisées vs CBLAS DGEMM. Quatre tableaux préalloués ; même coût brut pour les quatre tableaux (4608, 524288, 8388608 octets). Deux exécutables, même source ; secondes mesures std correspondent au build OpenBLAS. Résultats bruts en microsecondes.

| n | C++ standard (build référence) | BLAS référence | C++ standard (build optimisé) | OpenBLAS optimisé | Ecart max absolu standard/optimisé |
|---:|---:|---:|---:|---:|---:|
| 12 | 0.360273 | 0.689084 | 0.37509 | 0.12581 | 1.77636e-15 |
| 128 | 346.512 | 721.595 | 349.913 | 89.2192 | 1.77636e-15 |
| 512 | 21438.2 | 46337.7 | 21483.8 | 5465.17 | 1.46549e-14 |

Les écarts standard/référence sont 0 dans ces trois cas ; asserts passent. Le BLAS référence est plus lent que la boucle utilisée, mais OpenBLAS optimisé est environ 3–4 fois plus rapide que la boucle du même build. Le fournisseur et l'ABI importent davantage que le simple nom BLAS. Pas de seuil de taille universel établi, pas de comparaison avec Eigen ni mesure du coût packaging. Raccord conditionnel à un backend optimisé pour GEMM/factorisation si charge réelle ; conserver standard pour petits calculs simples, ne pas construire une BLAS maison.

LAPACK dsyev (liblapack système) sur Laplacien symétrique du triangle : eigenvalues -1.11022e-16,3,3, info=0 (oracle exact 0,3,3). Le bruit numérique ne représente pas une propriété scientifique négative. Utiliser convention et tolérances du contrat, pas de clamp universel. La routine Fortran/ABI testée localement n'est pas une API portable garantie. Spectre partiel creux séparé.

## 3. P02 — Dense vs CSR et spectre partiel (PC17/18, E11)

Laplacien non normalisé d'un chemin non orienté, poids 1. Même vecteur et même opérateur ; SciPy CSR vs NumPy dense, temps matvec médian, stockage des données + index/indptr, hors overhead Python et résultats.

| n | Dense octets | CSR octets | Dense ms | CSR ms | Ecart max |
|---:|---:|---:|---:|---:|---:|
| 256 | 524288 | 10220 | 0.006440 | 0.003425 | 2.220446e-16 |
| 1024 | 8388608 | 40940 | 0.114393 | 0.004837 | 2.220446e-16 |
| 4096 | 134217728 | 163820 | 4.341036 | 0.011087 | 2.220446e-16 |

n=4096 : 128 MiB contre environ 160 KiB (819 fois moins de bytes de support). Construction non mesurée, graphe très creux, résultat ne s'étend pas aux graphes denses ou opérations de mise à jour. Un graphe de relations TL ne doit pas être forcé à un simple graphe de chemin. Utiliser liste/CSR ou opérateur sans matrice selon le besoin, ne pas créer de matrice dense uniquement pour calculer degré/densité.

eigsh sur chemin n=256, k=2, which=SM, v0 déterministe : valeurs -2.616879154064731e-18 et 0.00015059632171113225 ; oracle lambda2=2-2cos(pi/256)=0.00015059632171099402 ; résidu Frobenius 5.539589486928959e-15. Test passé. Pas de garantie générale d'ARPACK, ni validation de ROBUSTNESS-023 actuel ; distinguer spectre partiel, complet et conventions, prévoir non-convergence.

## 4. P03 — Odeint (PC20, E09/E28)

Fixture x'=-x, x(0)=1, t=2 ; solution analytique exp(-2). Boost.Odeint controlled runge_kutta_dopri5, tolérances locales 1e-10, pas initial 0.01. 43 pas, valeur 0.135335, erreur absolue 2.12511e-11 (assert <1e-8 passé). Montre réemploi du solveur ODE sans implémenter RK5(4). Ce n'est pas une validation de REGULATION-016 ni une comparaison avec SUNDIALS ; pas de benchmark ODE. Conserver uniquement le besoin de solveur pour modèles effectivement définis, pas de dynamique fictive.

## 5. P04 — Récurrence historique (PC21/22, E12)

Modèle du lot 1.6 : noyau exponentiel stationnaire beta=0.4, h=0.01, signal constant sur chaque pas, x_k=sin(0.03k). Comparaison de toutes sorties avec somme discrète exacte par pas, vs récurrence ; temps inclut sorties ; même histoire d'entrée dans ce benchmark. Accumulateur seul pour poursuite en ligne de ce modèle, pas mémoire complète.

| Pas | Sommes complètes ms | Récurrence ms | Ecart max | Histoire signal octets | Accumulateur octets |
|---:|---:|---:|---:|---:|---:|
| 1000 | 1.378448 | 0.195895 | 6.106227e-16 | 8000 | 8 |
| 5000 | 12.053686 | 1.016603 | 8.326673e-16 | 40000 | 8 |

Le temps mesuré inclut le calcul de l'ensemble des sorties et la récurrence en boucle Python, les poids de référence préconstruits ; ce n'est pas une mesure de RSS ni un benchmark optimisé de convolution. En ligne, l'accumulateur remplace l'histoire pour CE calcul ; autres examens ou reprise peuvent exiger les traces. Le noyau adaptatif MEMORY-004 ne satisfait pas nécessairement la récurrence. Préférer réalisation exacte spécialisée si modèle compatible, sinon quadrature/approximation justifiée.

## 6. P05 — Produit tensoriel factorisé et produit fibré fini (PC05/08/13, E08/E22)

A,B matrices n×n, X n×n, générateur NumPy seed=42 ; comparer (A kron B) @ X.ravel() à (A @ X @ B.T).ravel() dans convention row-major. Matérialisation séparée, même résultat à tolérance 1e-11.

| n | Opérateur dense octets | Facteurs octets | Action dense ms | Action factorisée ms | Matérialisation ms | Ecart max |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 32768 | 1024 | 0.001453 | 0.002194 | 0.017717 | 2.664535e-15 |
| 16 | 524288 | 4096 | 0.006771 | 0.002754 | 0.075373 | 2.842171e-14 |
| 32 | 8388608 | 16384 | 0.113131 | 0.005048 | 0.786828 | 9.947598e-14 |

n=32 : 512 fois moins de stockage opérateur, action environ 22 fois plus rapide, hors coût du X et temporaires. A n=8, action dense préconstruite plus rapide. Le résultat ne justifie pas une compression universelle. Autre fixture : deux applications finies f=[0,1,1], g=[1,2,0] vers même base ; produit fibré par égalité des images, paires d'indices [(0,2),(1,0),(2,0)], oracle vérifié. Aucune construction de fibré différentiel général. Préférer produit de blocs/jointure/tenseur ou opérateur factorisé selon propriété réellement nécessaire ; réviser frontière source si requise.

## 7. P06 — Interopérabilité sans copie et clone indépendant (PC25/26/37, E16/E18/E22)

NumPy float64 CPU 1024×1024, 8388608 octets (8 MiB), torch.from_dlpack(x) contre torch.from_numpy(x.copy()). Adresse égale pour emprunt, différente pour clone ; consommateur encore utilisable après suppression de la référence producteur et GC ; asserts passés. Médiane création d'un emprunt 0.001182 ms, création avec copie 0.408506 ms. Mesure inclut création/copie, pas un calcul ni transfert GPU ; les deux bibliothèques sont déjà importées, empreinte de runtime non comptée. Le clone isolé porte sur un tenseur, pas un état complet de modèle ; le partage exige règles de mutation et propriétaire. Candidat DLPack pour besoin réel, conserver ArrayView/PEP buffer actuel dans sa portée. Aucun GPU, stream ou pont tllib testé ici.

## 8. P07 — Optimisation sous contraintes (PC36, E27)

Problème LP de démonstration min x+2y, x+y>=1, 0<=x,y<=1. SciPy linprog(method="highs") : x=1,y=-0.0, objectif 1, assertions de résultat satisfaites. Remplacer borne x+y>=3 : status=2 (infaisable) vérifié. Pas de chronométrage, ni qualification HiGHS natif directe, ni résolution du problème général FAIRNESS-005. Le candidat solveur est sélectionné par classe de problème et conditions ; vérifier indépendamment faisabilité et autorité scientifique, ne pas réécrire un solveur LP ni inventer une loss.

## 9. Résultat et arbitrages

P01–P07 : assertions exécutées et satisfaites dans les scripts sur cette machine. Pas de tests de conformité TL. Les résultats observés sont des arguments de qualification, pas des seuils de produit. Noms et tailles choisis pour des preuves de principe et décisions de représentation, pas corpus d'usage normatif. Les essais qui restent utiles avant engagement d'une dépendance : comparaison Eigen vs CBLAS réellement packagé avec mêmes dimensions et layout ; benchmark dense/creux à plusieurs densités et coûts de construction ; extension de ArrayView/buffer/nanobind sous 3.12 et DLPack GPU si besoin ; solveur natif approprié au problème réel ; concurrence/capture et réconciliation d'un provider mutateur. Ne pas refaire des tests sans conséquence sur décision. Mesurer précision, RSS isolée, allocations/latence, build/offline et trois plateformes selon exigences produit.

Les choix de réalisation et révisions du chantier 4 sont désormais informés par 41/41 lignes, sources officielles et mesures locales. Aucun seuil automatique, dépendance définitive, API ou mécanisme scientifique nouveau validé. Le cœur doit posséder les règles TL et réutiliser les opérations générales ; les adaptateurs exposent les moyens, pas les qualifications. Les économies de mémoire et de temps concernent des opérations génériques ; aucun gain Low Data de TL n'est démontré.

## Complément — épreuves des mécanismes réemployés (à réaliser, non exécutées)

P01–P07 et leurs résultats bruts restent inchangés. Lorsque les besoins apparaissent dans PD02–12, compléter les épreuves E existantes, sans prétendre à de nouveaux résultats : E03/E12/E20–21 comparer accès à révision/histoire, index exact vs approximatif, état du filtre et sauvegarde native ; E15–19/E22 tester accès hôte, copies, modèles/owners partagés et erreurs d'un mécanisme complet ; E23–26 vérifier transmission, activité et qualification distinctes même si l'algorithme externe réussit ; E27–31 comparer correction/sélection/mesure existantes aux baselines de même portée, en incluant coût complet ; E32–35 vérifier évolution, sources absentes, effet indéterminé et reprise. Les variantes ANN, mémoire apprenante, replay, distillation, flux et simulation ne sont pas validées par P04 ou P06. C06 mesure, C05 vérifie les acceptances et C07 qualifie le backend seulement si intégré. Pas de nouveaux IDs d'épreuves ni de résultats inventés.
