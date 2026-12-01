# TL-RSRC-CPU-GPU-REG-001 — Première exécution CPU

**Statut : observation expérimentale réellement exécutée sur CPU ; aucun GPU testé et aucune comparaison CPU/GPU disponible.**  
**Protocole :** [README.md](README.md) ; **script exécuté :** [experiment.py](experiment.py).  
**Date :** 2 décembre 2026 à Lubumbashi (horodatage UTC exact dans le JSON brut).

## 1. Environnement et paramètres observés

- Linux virtualisé : `Linux-6.18.64-x86_64-with-glibc2.41` ; CPU signalé : **AMD EPYC 9V74 80-Core Processor** ; **5 processeurs logiques visibles** ; RAM signalée par le système : **5,81 Gio**. Le nom du processeur physique ne signifie pas que 80 cœurs étaient disponibles pour cet essai.
- Python `3.13.5` ; PyTorch `2.10.0+cpu` ; NumPy `2.3.5` ; psutil `7.2.2` ; `torch_threads=2`.
- CUDA **indisponible**, `torch.cuda.is_available() = False`.
- Deux charges : **1 600** et **32 768** exemples d'entraînement ; **512** exemples de test par charge.
- MLP `3→64→64→1`, Tanh, FP32, Adam (`lr=0,01`), lot complet ; **150 mises à jour** par répétition ; **3 graines** `20261202`, `20261203`, `20261204`.
- Cinq mises à jour d'échauffement **hors temps mesuré**, puis restauration des poids initiaux et réinitialisation de l'optimiseur ; **50 passages d'inférence** sur 512 exemples après échauffement.

## 2. Mesures réelles

| N entraînement | Graine | Entraînement (s) | ms/mise à jour | RMSE test (kUSD fictifs) | MAE test (kUSD fictifs) |
|---:|---:|---:|---:|---:|---:|
| 1 600 | 20261202 | 0,1704 | 1,136 | 0,872 | 0,690 |
| 1 600 | 20261203 | 0,1676 | 1,117 | 0,861 | 0,683 |
| 1 600 | 20261204 | 0,1675 | 1,117 | 0,891 | 0,703 |
| 32 768 | 20261202 | 4,6221 | 30,814 | 0,875 | 0,697 |
| 32 768 | 20261203 | 4,3983 | 29,322 | 0,863 | 0,691 |
| 32 768 | 20261204 | 4,3736 | 29,157 | 0,899 | 0,714 |

| Médiane sur trois répétitions | N=1 600 | N=32 768 |
|---|---:|---:|
| Entraînement, secondes | **0,1676** | **4,3983** |
| Par mise à jour, millisecondes | 1,117 | 29,322 |
| Inférence, millisecondes pour 512 exemples | 0,154 | 0,148 |
| RMSE test, kUSD fictifs | 0,872 | 0,875 |

Ces temps caractérisent **cet environnement virtualisé au moment de l'exécution**, pas tous les CPU. Trois répétitions et deux charges ne constituent pas un essai statistique exhaustif. Les résultats ne permettent pas de dire si le GPU serait plus rapide ou plus lent, ni si une ressource plus petite maintiendrait les mêmes propriétés.

Les instantanés RSS du processus incluent Python et PyTorch ; ils ne donnent pas le **pic RAM** ni la taille mémoire réelle du modèle seul. L'énergie, les températures, la fréquence CPU effective et la puissance ont **été laissées non mesurées**.

## 3. Identité et provenance du programme et des données

- **Identifiant :** `TL-RSRC-CPU-GPU-REG-001`.
- SHA-256 du script exécuté : `46b2b1a6cae354a11210712c3599cbdef6e49f0b7da0ff9c50fb224e23e8271b`.
- SHA-256 du script dans Git (blob Git) : `45619bc7208690bf6cc446b52572ff92d22e34d5` — ce SHA Git **diffère par construction** du SHA-256, car Git utilise son propre hachage d'objet.
- SHA-256 des tenseurs train/test pour N=1 600 : `4541129e1235230118b3a53ffe78aad0588a8e8fde55dbe9f871ab22b6a1c5ea`.
- SHA-256 des tenseurs train/test pour N=32 768 : `6b4d0b1354b8025957b5daf3d741fa29e4bf1025767ae86145bd3c97973a0b12`.
- SHA-256 du JSON brut de cette exécution : `e3927afec2a37a3cb817a9910761851cc1e9876b9dc78ea67a7254b28a65d1d6`.

Commande reproductible, à exécuter depuis la racine du dépôt :

```sh
python docs/pre_implementation_design/benchmarks/ressources_cpu_gpu/experiment.py --devices cpu --samples 1600 32768 --steps 150 --repeats 3 --threads 2 --inference-reps 50 --output cpu_initial_20261202.json
```

Le JSON brut est **conservé séparément** comme artefact de travail ; il n'est **pas** publié dans ce dépôt. Ce document conserve le protocole, les six observations principales, les versions, les graines et les empreintes. Toute nouvelle exécution devra produire un nouveau relevé sans présenter ses temps comme ceux de l'exécution initiale.

## 4. Conclusions limitées et conséquence pour tllib

**Observation validée :** le prototype de régression Python/PyTorch fonctionne sur CPU pour les deux tailles et produit les mesures indiquées.

**Non démontré :** gain GPU, consommation énergétique, comparabilité à d'autres machines, causalité du gain d'un mécanisme TL, conformité scientifique, dynamique d'un Disciple ou bénéfices de transmission.

**Conséquence de conception candidate, non décidée :** réutiliser le cadre de séparation calcul/transfert/mémoire/inférence pour définir ultérieurement des mesures du runtime et des bindings C++/Python, dans l'[issue de performance #12](https://github.com/Tradition-Learning-Community/tllib/issues/12), mais **sans transférer les durées PyTorch à tllib**.

**Prochaine preuve nécessaire :** exécution CPU+GPU sur un **même hôte** avec cinq répétitions pour chaque taille, validation des SHA-256 appariés, mesure de dispersion et documentation de la configuration GPU ; puis, dans une étude distincte, mesure des ressources et de l'énergie avec instruments adaptés.
