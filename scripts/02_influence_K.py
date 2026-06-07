"""
02_influence_K.py
=================

OBJECTIF 4 du TIPE : étudier l'influence de la force de couplage K.

On superpose les courbes r(t) pour plusieurs valeurs de K croissantes.
On voit ainsi que :
- pour K petit, r(t) reste faible (désordre),
- à mesure que K augmente, r(t) monte de plus en plus haut,
- au-delà d'un certain seuil, la synchronisation devient quasi complète.

Le script enregistre la figure dans figures/02_influence_K.png
"""

import os
import sys

import numpy as np
import matplotlib.pyplot as plt

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "src"))

from kuramoto_model import simuler_kuramoto          # noqa: E402
from order_parameter import parametre_ordre          # noqa: E402
from topologies import couplage_complet              # noqa: E402

DOSSIER_FIGURES = os.path.join(RACINE, "figures")
os.makedirs(DOSSIER_FIGURES, exist_ok=True)


def main():
    np.random.seed(42)
    N = 50
    t_max = 40.0
    dt = 0.05

    omega = np.random.normal(0.0, 1.0, N)
    theta0 = 2.0 * np.pi * np.random.random(N)
    A = couplage_complet(N)

    # Plage de valeurs de K à tester.
    valeurs_K = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0]

    plt.figure(figsize=(10, 6))

    for K in valeurs_K:
        t, theta = simuler_kuramoto(omega, K, A, t_max, dt, theta0)
        r, _ = parametre_ordre(theta)
        plt.plot(t, r, lw=2, label=f"K = {K}")

    plt.xlabel("temps t")
    plt.ylabel("parametre d'ordre r(t)")
    plt.ylim(-0.05, 1.05)
    plt.axhline(1.0, color="gray", ls="--", lw=0.8)
    plt.title("Influence du couplage K sur la synchronisation r(t)")
    plt.legend(title="force de couplage")
    plt.grid(alpha=0.3)
    plt.tight_layout()

    chemin = os.path.join(DOSSIER_FIGURES, "02_influence_K.png")
    plt.savefig(chemin, dpi=150)
    print(f"Figure enregistree : {chemin}")


if __name__ == "__main__":
    main()
