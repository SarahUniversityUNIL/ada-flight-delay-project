# ADA — Prediction des retards de vols

## Video de presentation (regle 4.2(d))

https://youtu.be/vBcnPvY72TI

Repartition en 6 notebooks, chacun couvrant une etape et tournant du debut
a la fin dans un kernel frais (regle 4.8) :

1. `01_nettoyage_donnees.ipynb` — lecture du fichier brut `data/ontime.td.202610.asc.gz`,
   filtrage sur un seul aeroport de depart (JFK), retrait des vols
   annules (code d'annulation A/B/C/D), calcul de la distance
   (coordonnees GPS des aeroports, `data/aeroports_coordonnees.csv`),
   nettoyage, calcul de `cible` (retard >= 15 min), de `retardavant`
   (retard du vol precedent du meme avion, via une boucle `for` explicite
   et un dictionnaire) et de `jour` (jour de la semaine du vol).
   Sauvegarde `data/processed/donneespropres.csv`.
2. `02_construction_features.ipynb` — construit les jeux de variables J-1
   (compagnie, destination, heure, distance, jour) et H-1 (les memes +
   `retardavant`), encode en 0/1 (`get_dummies`), decoupe chronologiquement
   en train/test (80/20). Sauvegarde les fichiers dans `data/processed/`.
3. `03_modelisation_j1.ipynb` — scenario J-1 : baseline aleatoire stratifiee,
   regression logistique, gradient boosting.
4. `04_modelisation_h1_et_analyse.ipynb` — scenario H-1, puis analyse du
   Gradient Boosting (matrice de confusion, importance par permutation).
5. `05_resultats_et_graphiques.ipynb` — tableau de comparaison J-1 vs H-1
   et les figures, dont celle utilisee dans le papier (Figure 1,
   `paper/figures/comparaisonrocauc.png`, seul fichier de ce dossier
   garde dans le depot).
6. `06_robustesse_et_interpretation.ipynb` — verification de robustesse
   (splits 70/30, 80/20, 90/10) et coefficients de la regression logistique
   (H-1), pour que chaque tableau du papier soit reproductible par du code
   du depot (regle 4.11).

Aucun dictionnaire de modeles ni boucle sur les modeles : chaque modele
(baseline, regression logistique, gradient boosting) est ecrit
explicitement, pour rester facile a expliquer a l'oral. La seule
exception est `notebooks/helpers.py`, qui contient trois petites fonctions
(`evaluation`, `matrice`, `importance`) reprenant le calcul des metriques,
de la matrice de confusion et de l'importance par permutation : ce calcul
etait sinon recopie a l'identique dans les notebooks 03 et 04 (une fois par
modele, et une fois par scenario J-1/H-1), ce que la regle 4.9 interdit
("le code utilise a plusieurs endroits doit etre dans un module .py et
importe, pas copie-colle"). La logique de modelisation elle-meme
(quelles variables, quels algorithmes, quels hyperparametres) reste
entierement dans les notebooks. Le partage d'information entre notebooks
se fait par fichiers CSV intermediaires dans `data/processed/`, pas par
code importe. Tous les noms de colonnes et de variables sont des mots
simples, sans majuscules ni tiret bas (`compagnie`, `depart`, `arrivee`,
`retard`, `cible`, `xentrainement`, `predictionboosting`, etc.).

## Pour faire tourner le code (regle 4.24)

- Dependances : voir `requirements.txt` (`pip install -r requirements.txt`).
- Aucune ressource particuliere au-dela de l'espace de travail fourni par
  le cours n'est necessaire (pas de GPU, pas de gros volume memoire :
  un seul aeroport represente environ 10 000 vols sur le mois).
- Temps d'execution total : moins de 2 minutes sur cet espace de travail.
- Ordre d'execution : les notebooks doivent etre executes dans l'ordre
  01 a 06, chacun dans un kernel fraichement demarre (regle 4.8) ; chacun
  lit les fichiers produits par le precedent dans `data/processed/`.
- `data/processed/` n'est **pas** versionne dans git (voir `.gitignore`) :
  ce sont des resultats intermediaires entierement regeneres en executant
  les notebooks 01 a 06 dans l'ordre.

## Donnees et licence (regle 4.15)

Les donnees viennent directement du Bureau of Transportation Statistics
(BTS) americain : fichier officiel "Airline On-Time Performance" du mois
d'octobre 2026 (`ONTIME.TD.202610...zip`, format ASQP brut, donnee
publique / domaine public, comme pour tout travail du gouvernement
federal americain). Seuls les vols au depart de l'aeroport JFK (New York)
sont gardes, et les vols reellement annules sont retires, ce qui donne
10 225 vols sur un mois — assez pour entrainer et evaluer les trois
modeles, tout en restant simple a manipuler et a expliquer.

Le fichier brut (`data/ontime.td.202610.asc.gz`, 24 Mo) est commite
directement dans le depot plutot que telecharge par un script : la regle
4.15 n'impose un script de telechargement que pour des donnees sous
licence ou trop volumineuses, et autorise explicitement a commiter le
fichier quand la donnee est dans le domaine public, ce qui est le cas ici.

Le fichier brut ne contient pas directement la distance entre aeroports :
elle est recalculee ici avec la formule de la distance orthodromique
(grand cercle) a partir des coordonnees GPS de chaque aeroport
(`data/aeroports_coordonnees.csv`, construit avec le paquet Python
`airportsdata`, lui-meme base sur les donnees publiques OurAirports).
Cette distance est une approximation (vol a vol d'oiseau) ; elle est
tres proche de la distance reelle de vol (ecart de quelques % en
pratique) mais pas identique au kilometrage officiel de la route.
