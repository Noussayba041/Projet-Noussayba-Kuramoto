"""
03_diagramme_bifurcation.py
===========================

OBJECTIF 5 du TIPE : tracer le diagramme de bifurcation r_final = f(K).

C'est LE résultat central du modèle de Kuramoto. On balaie K de 0 à une
valeur élevée et, pour chaque K, on mesure le niveau de synchronisation
atteint en régime établi (r_final).

On observe une TRANSITION DE PHASE :
- en dessous d'un couplage critique K_c, r_final reste ~ 0 (désynchronisé),
- au-dessus de K_c, r_final croît continûment vers 1 (synchronisation).

Ce diagramme illustre l'émergence spontanée du cycle collectif quand le
couplage devient suffisant.

Le script enregistre la figure dans figures/03_diagramme_bifurcation.png
"""

import os
import sys

import numpy as np
import matplotlib.pyplot as plt

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "src"))

from kuramoto_model import simuler_kuramoto          # noqa: E402
from order_parameter import r_final                 # noqa: E402
from topologies import couplage_complet             # noqa: E402

DOSSIER_FIGURES = os.path.join(RACINE, "figures")
os.makedirs(DOSSIER_FIGURES, exist_ok=True)


def main():
    np.random.seed(42)
    N = 100               # plus d'oscillateurs -> transition plus nette
    t_max = 40.0
    dt = 0.05

    # Pulsations propres (loi normale centrée, écart-type 1).
    omega = np.random.normal(0.0, 1.0, N)
    A = couplage_complet(N)

    # Balayage de K.
    valeurs_K = np.linspace(0.0, 5.0, 26)
    r_finals = []

    print("Calcul du diagramme de bifurcation (cela peut prendre un moment)...")
    for K in valeurs_K:
        # On repart des mêmes conditions initiales pour chaque K.
        np.random.seed(0)
        theta0 = 2.0 * np.pi * np.random.random(N)
        _, theta = simuler_kuramoto(omega, K, A, t_max, dt, theta0)
        rf = r_final(theta, fraction=0.2)
        r_finals.append(rf)
        print(f"  K = {K:4.2f}  ->  r_final = {rf:.3f}")

    r_finals = np.array(r_finals)

    # Estimation théorique du couplage critique (champ moyen, loi normale) :
    # K_c = 2 / (pi * g(0)), avec g densité des omega.
    # Pour une loi normale d'écart-type sigma : g(0) = 1/(sigma*sqrt(2*pi)).
    sigma = 1.0
    g0 = 1.0 / (sigma * np.sqrt(2.0 * np.pi))
    K_c = 2.0 / (np.pi * g0)

    # --- Tracé -----------------------------------------------------------
    plt.figure(figsize=(10, 6))
    plt.plot(valeurs_K, r_finals, "o-", color="tab:blue", lw=2,
             label="simulation")
    plt.axvline(K_c, color="tab:red", ls="--", lw=1.5,
                label=f"K_c theorique ~ {K_c:.2f}")
    plt.xlabel("force de couplage K")
    plt.ylabel("parametre d'ordre final r_final")
    plt.ylim(-0.05, 1.05)
    plt.title("Diagramme de bifurcation : transition vers la synchronisation")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    chemin = os.path.join(DOSSIER_FIGURES, "03_diagramme_bifurcation.png")
    plt.savefig(chemin, dpi=150)
    print(f"Figure enregistree : {chemin}")


if __name__ == "__main__":
    main()
