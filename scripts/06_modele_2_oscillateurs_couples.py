"""
06_modele_2_oscillateurs_couples.py
===================================

PARTIE EXPÉRIMENTALE (modèle théorique associé) du TIPE.

Ce script simule DEUX OSCILLATEURS LINÉAIRES couplés mécaniquement, par
exemple deux chariots identiques (masse m) reliés à des murs par des ressorts
de raideur k et couplés entre eux par un ressort de raideur k_c.

Équations du mouvement (loi de Newton sur chaque chariot) :

    m * x1'' = -k * x1 - k_c * (x1 - x2)
    m * x2'' = -k * x2 - k_c * (x2 - x1)

Ce système possède deux MODES NORMAUX :
- mode symétrique     (x1 = x2)  : pulsation w_s = sqrt(k / m)
      le ressort de couplage ne travaille pas.
- mode antisymétrique (x1 = -x2) : pulsation w_a = sqrt((k + 2*k_c) / m)
      le ressort de couplage est fortement sollicité -> fréquence plus élevée.

Quand on lance un seul chariot, le mouvement est la superposition des deux
modes : on observe des BATTEMENTS (transfert périodique d'énergie de l'un
à l'autre).

IMPORTANT : ce modèle linéaire N'EST PAS le modèle de Kuramoto. Il sert à
introduire physiquement les notions de couplage, de modes collectifs et de
transfert d'énergie. Kuramoto généralise ensuite l'idée à des oscillateurs
à cycle limite capables de synchronisation collective STABLE (pas de
battement, mais un verrouillage de phase durable).

Le script enregistre la figure dans figures/06_modele_2_oscillateurs_couples.png
"""

import os
import sys

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOSSIER_FIGURES = os.path.join(RACINE, "figures")
os.makedirs(DOSSIER_FIGURES, exist_ok=True)


def derivee(t, y, m, k, k_c):
    """
    Second membre du système. État y = [x1, x2, v1, v2].

    On transforme les deux EDO d'ordre 2 en un système d'ordre 1 :
        x1' = v1
        x2' = v2
        v1' = (-k*x1 - k_c*(x1 - x2)) / m
        v2' = (-k*x2 - k_c*(x2 - x1)) / m
    """
    x1, x2, v1, v2 = y
    a1 = (-k * x1 - k_c * (x1 - x2)) / m
    a2 = (-k * x2 - k_c * (x2 - x1)) / m
    return [v1, v2, a1, a2]


def simuler(m, k, k_c, x1_0, x2_0, t_max=30.0, dt=0.01):
    """Intègre le système pour des positions initiales données (vitesses nulles)."""
    t_eval = np.arange(0.0, t_max, dt)
    y0 = [x1_0, x2_0, 0.0, 0.0]
    sol = solve_ivp(
        derivee, (0.0, t_max), y0, t_eval=t_eval,
        args=(m, k, k_c), method="RK45", rtol=1e-8, atol=1e-10,
    )
    return sol.t, sol.y[0], sol.y[1]   # t, x1(t), x2(t)


def main():
    # --- Paramètres physiques (valeurs arbitraires mais réalistes) -------
    m = 0.5       # masse de chaque chariot (kg)
    k = 10.0      # raideur des ressorts de rappel (N/m)
    k_c = 1.0     # raideur du ressort de couplage (N/m), faible -> battements nets
    A = 0.05      # amplitude initiale (m), soit 5 cm comme dans le protocole

    # Pulsations propres théoriques des deux modes.
    w_s = np.sqrt(k / m)
    w_a = np.sqrt((k + 2 * k_c) / m)
    print(f"Mode symetrique     : w_s = {w_s:.3f} rad/s")
    print(f"Mode antisymetrique : w_a = {w_a:.3f} rad/s")

    fig, axes = plt.subplots(3, 1, figsize=(11, 10), sharex=True)

    # --- 1) Mode symétrique : x1(0) = x2(0) = +A -------------------------
    # Les deux partent du même côté -> ils oscillent ensemble (mode propre).
    t, x1, x2 = simuler(m, k, k_c, +A, +A)
    axes[0].plot(t, x1, color="tab:blue", lw=1.2, label="x1(t)")
    axes[0].plot(t, x2, color="tab:orange", lw=1.2, ls="--", label="x2(t)")
    axes[0].set_title(
        f"Mode symetrique (memes deplacements) - w_s = {w_s:.2f} rad/s"
    )
    axes[0].set_ylabel("position (m)")
    axes[0].legend(loc="upper right")
    axes[0].grid(alpha=0.3)

    # --- 2) Mode antisymétrique : x1(0) = +A, x2(0) = -A -----------------
    # Déplacements opposés -> opposition de phase, fréquence plus élevée.
    t, x1, x2 = simuler(m, k, k_c, +A, -A)
    axes[1].plot(t, x1, color="tab:blue", lw=1.2, label="x1(t)")
    axes[1].plot(t, x2, color="tab:orange", lw=1.2, ls="--", label="x2(t)")
    axes[1].set_title(
        f"Mode antisymetrique (deplacements opposes) - w_a = {w_a:.2f} rad/s"
    )
    axes[1].set_ylabel("position (m)")
    axes[1].legend(loc="upper right")
    axes[1].grid(alpha=0.3)

    # --- 3) Battements : seul le chariot 1 est lancé ---------------------
    # x1(0) = +A, x2(0) = 0 -> superposition des deux modes -> battements.
    t, x1, x2 = simuler(m, k, k_c, +A, 0.0)
    axes[2].plot(t, x1, color="tab:blue", lw=1.2, label="x1(t)")
    axes[2].plot(t, x2, color="tab:orange", lw=1.2, label="x2(t)")
    axes[2].set_title(
        "Battements (seul le chariot 1 est lance) - transfert d'energie"
    )
    axes[2].set_xlabel("temps t (s)")
    axes[2].set_ylabel("position (m)")
    axes[2].legend(loc="upper right")
    axes[2].grid(alpha=0.3)

    fig.suptitle(
        "Deux oscillateurs LINEAIRES couples : modes normaux et battements\n"
        "(experience preliminaire - a distinguer de la synchronisation de Kuramoto)",
        fontsize=13, fontweight="bold",
    )
    fig.tight_layout(rect=[0, 0, 1, 0.95])

    chemin = os.path.join(DOSSIER_FIGURES, "06_modele_2_oscillateurs_couples.png")
    fig.savefig(chemin, dpi=150)
    print(f"Figure enregistree : {chemin}")


if __name__ == "__main__":
    main()
