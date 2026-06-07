"""
04_comparaison_topologies.py
============================

OBJECTIF 6 du TIPE : comparer plusieurs topologies de couplage.

La façon dont les oscillateurs sont reliés (la "boucle de couplage") change
la facilité avec laquelle la synchronisation apparaît. On compare :
- couplage complet : chacun relié à tous (réseau très connecté),
- anneau           : chacun relié à 2 voisins (boucle fermée, peu connecté),
- étoile           : un centre relié à tous (réseau en moyeu).

Pour comparer équitablement, on trace pour chaque topologie le diagramme
r_final = f(K).

Attention pédagogique : ici la normalisation du couplage est en 1/N pour
toutes les topologies (voir kuramoto_model). L'anneau, qui a peu de liens
par oscillateur, synchronise donc plus difficilement : c'est attendu et
intéressant à discuter dans le TIPE.

Le script enregistre la figure dans figures/04_comparaison_topologies.png
"""

import os
import sys

import numpy as np
import matplotlib.pyplot as plt

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "src"))

from kuramoto_model import simuler_kuramoto          # noqa: E402
from order_parameter import r_final, parametre_ordre  # noqa: E402
from topologies import TOPOLOGIES                    # noqa: E402

DOSSIER_FIGURES = os.path.join(RACINE, "figures")
os.makedirs(DOSSIER_FIGURES, exist_ok=True)


def main():
    np.random.seed(42)
    N = 50
    t_max = 40.0
    dt = 0.05

    omega = np.random.normal(0.0, 1.0, N)
    theta0 = 2.0 * np.pi * np.random.random(N)

    valeurs_K = np.linspace(0.0, 6.0, 25)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # --- Sous-figure de gauche : diagrammes r_final = f(K) ---------------
    for nom, construire in TOPOLOGIES.items():
        A = construire(N)
        r_finals = []
        for K in valeurs_K:
            _, theta = simuler_kuramoto(omega, K, A, t_max, dt, theta0)
            r_finals.append(r_final(theta, fraction=0.2))
        axes[0].plot(valeurs_K, r_finals, "o-", lw=2, label=nom)
        print(f"Topologie '{nom}' : r_final(K max) = {r_finals[-1]:.3f}")

    axes[0].set_xlabel("force de couplage K")
    axes[0].set_ylabel("parametre d'ordre final r_final")
    axes[0].set_ylim(-0.05, 1.05)
    axes[0].set_title("r_final = f(K) selon la topologie")
    axes[0].legend(title="topologie")
    axes[0].grid(alpha=0.3)

    # --- Sous-figure de droite : r(t) à K fixé pour chaque topologie -----
    K_fixe = 4.0
    for nom, construire in TOPOLOGIES.items():
        A = construire(N)
        t, theta = simuler_kuramoto(omega, K_fixe, A, t_max, dt, theta0)
        r, _ = parametre_ordre(theta)
        axes[1].plot(t, r, lw=2, label=nom)

    axes[1].set_xlabel("temps t")
    axes[1].set_ylabel("parametre d'ordre r(t)")
    axes[1].set_ylim(-0.05, 1.05)
    axes[1].set_title(f"r(t) a couplage fixe K = {K_fixe}")
    axes[1].legend(title="topologie")
    axes[1].grid(alpha=0.3)

    fig.suptitle("Comparaison des topologies de couplage",
                 fontsize=14, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])

    chemin = os.path.join(DOSSIER_FIGURES, "04_comparaison_topologies.png")
    fig.savefig(chemin, dpi=150)
    print(f"Figure enregistree : {chemin}")


if __name__ == "__main__":
    main()
