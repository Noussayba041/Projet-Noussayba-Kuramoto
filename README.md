# Projet TIPE — Modèle de Kuramoto

**TIPE CPGE MP — Thème 2025-2026 : « Cycles, boucles »**

## Titre

**Émergence d'un cycle collectif : synchronisation spontanée d'oscillateurs
couplés via le modèle de Kuramoto.**

## Problématique

> Comment la boucle de couplage entre oscillateurs permet-elle l'émergence
> d'un cycle collectif synchronisé, du cas simple à la dynamique collective,
> et comment les simulations/expériences valident-elles les prédictions du
> modèle de Kuramoto ?

---

## 1. Idée physique

Un **oscillateur** est un système qui repasse périodiquement par les mêmes
états : il décrit un **cycle**. Lorsqu'on relie plusieurs oscillateurs entre
eux (on referme une **boucle de couplage**), ils peuvent s'influencer
mutuellement jusqu'à se mettre à battre **ensemble** : c'est la
**synchronisation spontanée**.

Le **modèle de Kuramoto** décrit chaque oscillateur par sa seule **phase**
`θ_i` et son rythme propre `ω_i`. Le couplage tend à rapprocher les phases :

```
dθ_i/dt = ω_i + (K/N) · Σ_j A_ij · sin(θ_j − θ_i)
```

- `ω_i` : pulsation propre de l'oscillateur *i* (son rythme isolé)
- `K`   : **force de couplage** (le paramètre central de l'étude)
- `A_ij`: topologie du réseau (`1` si *i* et *j* sont reliés, `0` sinon)
- `N`   : nombre d'oscillateurs

On mesure la synchronisation par le **paramètre d'ordre** `r(t)` ∈ [0, 1] :

```
r(t)·e^{iψ(t)} = (1/N) · Σ_j e^{iθ_j(t)}
```

- `r ≈ 0` : phases dispersées → **désordre** ;
- `r ≈ 1` : phases alignées → **cycle collectif synchronisé**.

En augmentant `K`, on observe une **transition** : au-delà d'un couplage
critique `K_c`, un cycle collectif émerge spontanément.

---

## 2. Structure du projet

```
Projet-Noussayba-Kuramoto/
├── README.md                  ← ce fichier
├── requirements.txt           ← dépendances Python
├── src/                       ← briques de calcul réutilisables
│   ├── kuramoto_model.py      ← intégration du modèle de Kuramoto
│   ├── order_parameter.py     ← calcul de r(t) et r_final
│   └── topologies.py          ← matrices de couplage (complet, anneau, étoile)
├── scripts/                   ← scripts qui produisent les figures
│   ├── 01_evolution_temporelle.py        ← r(t), couplage faible vs fort
│   ├── 02_influence_K.py                 ← r(t) pour plusieurs K
│   ├── 03_diagramme_bifurcation.py       ← r_final = f(K) (transition)
│   ├── 04_comparaison_topologies.py      ← complet / anneau / étoile
│   ├── 05_analyse_tracker_battements.py  ← analyse des données vidéo (Tracker)
│   └── 06_modele_2_oscillateurs_couples.py ← modes normaux & battements
├── data/                      ← gabarits de données (à remplir)
│   ├── experimental_data_template.csv    ← t, r_mesure
│   └── tracker_template.csv              ← t, x1, x2
└── figures/                   ← figures générées (sortie des scripts)
```

---

## 3. Installation

Il faut **Python 3.8+**. Installez les dépendances :

```bash
pip install -r requirements.txt
```

(Dépendances : `numpy`, `scipy`, `matplotlib`.)

---

## 4. Lancer les scripts

Chaque script s'exécute **depuis la racine du projet** et enregistre sa
figure dans `figures/` :

```bash
# --- Partie numérique : modèle de Kuramoto ---
python scripts/01_evolution_temporelle.py      # r(t) : couplage faible vs fort
python scripts/02_influence_K.py               # r(t) pour plusieurs valeurs de K
python scripts/03_diagramme_bifurcation.py     # diagramme r_final = f(K)
python scripts/04_comparaison_topologies.py    # complet / anneau / étoile

# --- Partie expérimentale : oscillateurs couplés ---
python scripts/06_modele_2_oscillateurs_couples.py        # modèle théorique
python scripts/05_analyse_tracker_battements.py [mon.csv] # analyse vidéo
```

Pour le script 05, vous pouvez passer **votre** export Tracker en argument ;
sans argument, il utilise `data/tracker_template.csv` (données fictives de
démonstration, à remplacer par vos mesures).

### Objectifs couverts par chaque script

| Objectif TIPE | Script |
|---|---|
| 1. Modéliser des oscillateurs couplés | `src/kuramoto_model.py` |
| 2. Simuler N oscillateurs | `01`, `02` |
| 3. Calculer r(t) | `src/order_parameter.py`, `01`, `02` |
| 4. Influence du couplage K | `02` |
| 5. Diagramme de bifurcation r_final(K) | `03` |
| 6. Comparer les topologies | `04` |
| 7. Générer les courbes pour la présentation | tous (sortie `figures/`) |
| 8. README explicatif | ce fichier |

---

## 5. Partie expérimentale : deux oscillateurs couplés

> ⚠️ **Cette expérience n'est pas le modèle de Kuramoto.** Elle sert
> d'**introduction physique** au couplage et aux modes collectifs. Voir
> la section 5.4 pour la différence avec la synchronisation de Kuramoto.

### 5.1 Montage

Deux versions possibles :

- **A.** Deux chariots identiques sur un rail horizontal, reliés par des
  ressorts (recommandé : facile à filmer et à analyser).
- **B.** Deux pendules couplés par un ressort.

Le modèle théorique associé (deux oscillateurs **linéaires** couplés) est
simulé par `scripts/06_modele_2_oscillateurs_couples.py` :

```
m·x1'' = −k·x1 − k_c·(x1 − x2)
m·x2'' = −k·x2 − k_c·(x2 − x1)
```

Il possède deux **modes normaux** :

- **mode symétrique** (`x1 = x2`) : pulsation `ω_s = √(k/m)`, le ressort de
  couplage ne travaille pas ;
- **mode antisymétrique** (`x1 = −x2`) : pulsation `ω_a = √((k+2k_c)/m)` >
  `ω_s`, le ressort de couplage est fortement sollicité.

Lorsqu'on ne lance qu'un seul chariot, le mouvement est la **superposition**
des deux modes → on observe des **battements** : l'énergie passe
périodiquement d'un chariot à l'autre.

### 5.2 Protocole expérimental

**Préparation**
- Mettre le rail parfaitement horizontal (niveau à bulle).
- Vérifier que les chariots ne roulent pas seuls.
- Mesurer les masses pour s'assurer que `m1 ≈ m2`.
- Placer une **règle graduée** visible dans le champ pour calibrer Tracker.
- Filmer avec un téléphone **fixé sur trépied**.

**Vidéo 1 — mode symétrique**
- Déplacer les deux chariots **du même côté** de 5 cm, lâcher simultanément.
- Attendu : oscillation **ensemble**, ressort de couplage peu sollicité.

**Vidéo 2 — mode antisymétrique**
- Déplacer le chariot 1 à gauche et le chariot 2 à droite (5 cm), lâcher.
- Attendu : **opposition de phase**, fréquence **plus élevée**.

**Vidéo 3 — battements**
- Laisser le chariot 2 au repos, déplacer **seulement** le chariot 1 de 5 cm,
  lâcher.
- Attendu : **transfert périodique d'énergie** — le chariot 1 ralentit
  pendant que le chariot 2 démarre, puis inversement.

### 5.3 Rôle de Tracker

[Tracker](https://physlets.org/tracker/) est un logiciel gratuit d'analyse
vidéo. Il permet d'extraire les **positions** des objets image par image :

1. Calibrer l'échelle avec la règle graduée filmée.
2. Définir le repère et l'origine.
3. Pointer le **centre du chariot 1** → on obtient `x1(t)`.
4. Pointer le **centre du chariot 2** → on obtient `x2(t)`.
5. **Exporter** les données en CSV (colonnes `t, x1, x2`).

Ensuite, `scripts/05_analyse_tracker_battements.py` lit ce CSV, trace
`x1(t)` et `x2(t)`, et calcule les **enveloppes** des battements (via la
transformée de Hilbert) pour visualiser le transfert d'énergie.

Le gabarit `data/tracker_template.csv` montre le format attendu.

### 5.4 Battements ≠ synchronisation de Kuramoto

| | Oscillateurs **linéaires** couplés (l'expérience) | Modèle de **Kuramoto** |
|---|---|---|
| Nature | ressort + masse, **linéaire** | oscillateurs à **cycle limite**, non linéaire |
| Phénomène | **modes normaux** et **battements** | **verrouillage de phase** durable |
| Énergie | **échangée périodiquement** entre oscillateurs | dissipée puis entretenue, **régime stable** |
| `r(t)` | **oscille** (pas de valeur stable < 1) | **converge** vers une valeur stable |
| Amplitude | dépend des conditions initiales | fixée par le **cycle limite** |

Dans les battements, **rien ne se stabilise** : l'énergie fait des
allers-retours, c'est un comportement **réversible** typique d'un système
linéaire conservatif. Dans Kuramoto au contraire, le système **converge**
vers un **cycle collectif stable** : c'est une **synchronisation** au sens
fort, robuste aux conditions initiales.

### 5.5 Pourquoi cette expérience reste utile dans le TIPE

- Elle introduit **physiquement et concrètement** la notion de **couplage**
  entre oscillateurs, mesurable et filmable.
- Elle met en évidence des **modes collectifs** (symétrique / antisymétrique)
  et le **transfert d'énergie** — des idées fondatrices.
- Elle fournit un **pont pédagogique** : on part d'un système simple et
  maîtrisable, puis on **généralise**. Le modèle de Kuramoto étend l'idée à
  un grand nombre d'oscillateurs **à cycle limite**, capables d'une
  **synchronisation collective stable** que le système linéaire ne produit
  pas.

> En résumé : l'expérience **ne valide pas** Kuramoto, mais elle **motive**
> et **éclaire** le passage du couplage simple à l'émergence d'un cycle
> collectif synchronisé.

---

## 6. Comparer ses mesures aux simulations (optionnel)

Le gabarit `data/experimental_data_template.csv` (colonnes `t, r_mesure`)
est prévu pour y reporter une estimation expérimentale du paramètre d'ordre
(par exemple à partir de vidéos de métronomes). Aucune donnée n'est inventée
ici : c'est un fichier **vide à remplir** avec vos propres mesures.

---

## 7. Remarques

- Le code est volontairement **simple et commenté en français** (niveau
  CPGE MP).
- Les simulations utilisent une **graine aléatoire fixe** (`seed`) pour être
  **reproductibles** d'une exécution à l'autre.
- Toutes les figures sont enregistrées en **PNG 150 dpi** dans `figures/`,
  directement réutilisables dans la présentation.