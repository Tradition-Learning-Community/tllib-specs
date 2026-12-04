# Continuité et portabilité — appartenance et réalisation

**Groupe 08 — 4 décembre 2026, première passe.** [Design A-10–20 et C](../../conception/TRADITION_DEVELOPPEMENT_TRANSFORMATIONS_CONTINUITE_CONCEPTION_PRE_IMPLEMENTATION.md), [parcours §3](../../conception/parcours_systeme_tl/03_COMPLEMENT_EXECUTION_CONTINUITE.md), commit `9e1577b128a88714b2341d66be2b9c51e9e9ed8c`. Le format .tl est une piste élargie du moyen de transmission du Livre sacré mentionné par le design au §22.5.5 du manuscrit développé; pas une norme déjà publiée ni une définition de Tradition. Manuscrits non relus directement. Aucun format ni API arrêté.

## 1. Quatre usages, exigences distinctes

| Usage | Ce qui doit être disponible |
|---|---|
| Consulter l'histoire | Références, observations, résultats, versions et limites; pas forcément la ressource exécutable |
| Continuer le même système | Identités, relations, acquis, états pertinents, activités et ressources nécessaires aux prochains travaux |
| Reprendre exactement un calcul interrompu | Etat de la ressource, configuration, position, aléa, optimiseur/environnement et dépendances requis par le moyen classique |
| Réutiliser une Tradition | Sélection de contenus/acquis et dépendances utiles, provenance conservée sans réactivation automatique des anciens acteurs |

La transmission interne demeure un phénomène scientifique distinct. Un nouvel apprentissage peut réutiliser une Tradition sans continuation de S0. Un calcul peut reprendre sans nouvelle transformation scientifique. Un reset scientifique n'est pas restore(). La Tradition peut rester vivante après la fin d'un travail.

## 2. Mécanisme de portabilité candidat

Le design prévoit deux exploitations et cinq responsabilités logiques : identification, contenus/acquis, relations/provenance, ressources/dépendances, conditions de reprise. Une sélection par références à partir de l'usage demandé peut parcourir les dépendances utiles, dédupliquer les contenus partageables et signaler ce qui est inclus, référencé, manquant ou incompatible. Respecter les cycles et références hors périmètre; ne pas imposer une fermeture totale sur toutes les relations. L'identité d'instance et la version d'une représentation ne sont pas son hash de contenu. Le hash peut servir à l'intégrité et à la déduplication technique de bytes, pas à reconnaître une Tradition.

| Candidat | Avantage et limites |
|---|---|
| Répertoire + manifeste structuré | Inspection simple, références explicites; cohérence et accès concurrent à assurer |
| Archive ZIP + manifeste versionné | Transport d'un paquet autonome ou référencé; utiliser bibliothèque existante, pas de compresseur TL |
| Références externes + adaptateurs de ressources | Eviter recopier datasets, modèles ou états lourds; dépendances, versions, disponibilité et droits à vérifier |
| Stockage local ou fourni par l'hôte | Continuité sans imposer serveur central; garanties de cohérence et ownership à définir |

Ce sont des alternatives combinables, pas une spécification du format. Un paquet peut contenir des représentations natives des ressources. [Documentation PyTorch](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html) consultée : pour une reprise de training, l'état de l'optimiseur et les autres informations pertinentes peuvent être nécessaires en plus du state_dict du modèle. L'application ou un adaptateur explicite conserve les états requis; tllib ne définit pas la sérialisation universelle des modèles. Une ressource inaccessible ou de version incompatible peut empêcher une reprise précise même si le manifeste est lisible. La lecture d'un paquet ne doit pas lancer du code, désérialiser des objets non fiables ou exécuter des providers automatiquement.

## 3. Cohérence, reprise et sécurité

Réutiliser R-04–R-06 : capture d'une situation cohérente à un point défini, soit par versions stables et contrôle de cohérence, soit par une coordination locale lorsque nécessaire. Une capture ne promet pas une transaction atomique avec tous les frameworks externes. Les ressources en cours de modification doivent être signalées ou capturées par un mécanisme réellement fourni. Une annulation après effet externe peut laisser OUTCOME_INDETERMINATE; examiner l'état observable, ne pas relancer automatiquement. Aucune garantie de reprise exacte si les états nécessaires sont absents. Une publication locale par fichier temporaire puis renommage atomique quand le système de fichiers le permet est une piste simple; la durabilité après coupure demande des garanties supplémentaires. Ne pas imposer event sourcing ou base distribuée.

Si le paquet est une archive, vérifier intégrité, tailles, nombres d'entrées, chemins relatifs, absence de traversée de répertoires et liens dangereux, et capacités avant extraction. [zipfile](https://docs.python.org/3/library/zipfile.html) documente notamment les risques liés aux noms d'entrées; utiliser des moyens existants avec contrôles. Un manifeste versionné peut être lu sans activer les ressources. Les identités importées dans un autre système demandent des règles explicites de résolution et de provenance. Deux continuations à partir du même point ne sont pas fusionnées automatiquement. Aucune autorité scientifique déduite d'une signature cryptographique ou d'un hash.

## 4. Appartenance et dépendances

Inspection ciblée de [PRODUCT-CONTRACT](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/PRODUCT-CONTRACT.md), [ARCHITECTURE](https://github.com/Tradition-Learning-Community/tllib/blob/ee41bfcb73621f297c805ae0249d5fd5dc535204/docs/v1/ARCHITECTURE.md) et de l'arbre du produit au commit `ee41bfcb73621f297c805ae0249d5fd5dc535204` : aucun chemin de service de persistance/checkpoint/continuité identifié par la recherche de noms; ce constat ne prouve pas l'absence de tout mécanisme de sérialisation dans le code. Ne pas prétendre que le format .tl existe déjà. Vérifier les usages des références, enveloppes, runtime et providers lors de la seconde passe.

| Composant | Travail candidat |
|---|---|
| 01 Core/API C++ | Identités, règles de continuité des instances, liens scientifiques et cohérence des révisions; représentation logique minimale |
| 02 Runtime | Capture/coordination des activités et ressources, résolution des capacités, reprise et réconciliation |
| 03 Python | Interfaces d'export/import et orchestration de ressources natives Python; tooling possible sans deuxième moteur |
| 04 Data | Formats, références de ressources, dépendances, I/O, versionnement, adaptateurs et interop; emplacement final de persistance à arbitrer |
| 05 Conformance | Tests round-trip, compatibilité, identités et provenance, reprise vs réutilisation, refus et sécurité |
| 06 Performance | Déduplication, I/O en flux, compression mesurée, capture incrémentale si justifiée, éviter copies |
| 07 Build | Qualifier formats/bibliothèques et migrations, portabilité C++/Python, sécurité des dépendances |
| 08 DX | Documentation des usages, limites, ressources manquantes et exemples de reprise réelle |

Tests futurs : paquet d'acquis seul, reprise S0, état d'optimiseur absent, référence externe inaccessible, capture concurrente, ressource partagée, hash identique et identités distinctes, migration de version, archive malformée, issue externe indéterminée, deux reprises autonomes. Aucun format, dépendance, schéma ni test définitif. Le placement de la persistance n'est pas automatiquement entièrement Data & Interoperability ni Runtime : répartir stockage technique, cohérence, orchestration et science selon leurs responsabilités.

## Complément — mécanismes existants de persistance et reprise

Préférer les mécanismes de checkpoint complets des ressources (modèle, optimiseur, générateur aléatoire, tampon/collecteur lorsque pertinent), plutôt que de reconstruire leur état. Pour historique tabulaire volumineux, [Arrow columnar](https://arrow.apache.org/docs/format/Columnar.html) est un support possible ; [HDF5/h5py](https://docs.h5py.org/en/stable/high/dataset.html) permet l'accès par blocs aux tableaux ; [SQLite transactions](https://sqlite.org/lang_transaction.html) peut assurer une transaction locale de stockage choisie par l'hôte. Ces outils n'offrent ni transaction distribuée entre ressources, ni qualification de Tradition, ni reprise exacte de tout système.

Le core ne réimplémente pas les codecs natifs : il assemble des références et captures selon usage, conserve provenance, garanties et limites, valide compatibilité et cohérence. [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) est une référence de vocabulaire d'échange de provenance, sans assimiler ses entity/activity/agent aux entités et activités TL ; export facultatif à instruire, aucune ontologie imposée. [TorchRL checkpoint](https://docs.pytorch.org/rl/main/tutorials/checkpointing.html) illustre la différence entre export de politique et reprise d'entraînement ; version de livraison à qualifier. PD11 doit vérifier dépendances manquantes, capture partielle, révisions, restauration sans exécution de contenu non fiable, identité en continuation et absence de reconnaissance automatique en réemploi. Ne pas ajouter de DB, de framework de checkpoint ou de format obligatoire.
