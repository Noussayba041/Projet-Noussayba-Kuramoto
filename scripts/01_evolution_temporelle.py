"""
01_evolution_temporelle.py
===========================

OBJECTIF 1 & 2 & 3 du TIPE :
Simuler la dynamique de N oscillateurs de Kuramoto et observer dans le temps :
- l'évolution des phases (et de leurs sinus, plus parlant visuellement),
- le paramètre d'ordre r(t) qui mesure la synchronisation.

On compare deux situations :
- couplage FAIBLE  -> r(t) reste petit : pas de synchronisation.
- couplage FORT    -> r(t) monte vers 1 : un cycle collectif émerge.

Le script enregistre la figure dans figures/01_evolution_temporelle.png
"""

import os
import sys

import numpy as np
import matplotlib.pyplot as plt

# On ajoute le dossier src/ au chemin pour importer nos modules.
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "src"))

from kuramoto_model import simuler_kuramoto          # noqa: E402
from order_parameter import parametre_ordre          # noqa: E402
from topologies import couplage_complet              # noqa: E402

# Dossier de sortie des figures.
DOSSIER_FIGURES = os.path.join(RACINE, "figures")
os.makedirs(DOSSIER_FIGURES, exist_ok=True)


def main():
    # --- Paramètres de la simulation -------------------------------------
    np.random.seed(42)        # reproductibilité : mêmes tirages à chaque run
    N = 50                    # nombre d'oscillateurs
    t_max = 40.0              # durée de simulation
    dt = 0.05                 # pas d'échantillonnage

    # Pulsations propres tirées d'une loi normale (dispersion des fréquences).
    omega = np.random.normal(loc=0.0, scale=1.0, size=N)

    # Mêmes conditions initiales pour comparer les deux couplages équitablement.
    theta0 = 2.0 * np.pi * np.random.random(N)

    # Topologie : couplage complet (champ moyen classique).
    A = couplage_complet(N)

    # --- Deux couplages : un faible, un fort -----------------------------
    K_faible = 0.5
    K_fort = 4.0

    t, theta_faible = simuler_kuramoto(omega, K_faible, A, t_max, dt, theta0)
    _, theta_fort = simuler_kuramoto(omega, K_fort, A, t_max, dt, theta0)

    r_faible, _ = parametre_ordre(theta_faible)
    r_fort, _ = parametre_ordre(theta_fort)

    # --- Tracé -----------------------------------------------------------
    fig, axes = plt.subplots(2, 2, figsize=(13, 8))

    # Ligne du haut : sin(theta_i) au cours du temps (visualisation des phases).
    # On trace sin(theta) plutôt que theta car c'est borné et lisible.
    for i in range(N):
        axes[0, 0].plot(t, np.sin(theta_faible[i]), lw=0.6, alpha=0.6)
        axes[0, 1].plot(t, np.sin(theta_fort[i]), lw=0.6, alpha=0.6)

    axes[0, 0].set_title(f"Couplage faible K = {K_faible}\n(phases dispersees)")
    axes[0, 1].set_title(f"Couplage fort K = {K_fort}\n(phases qui s'accordent)")
    for ax in (axes[0, 0], axes[0, 1]):
        ax.set_xlabel("temps t")
        ax.set_ylabel(r"$\sin(\theta_i)$")

    # Ligne du bas : paramètre d'ordre r(t) dans les deux cas.
    axes[1, 0].plot(t, r_faible, color="tab:red", lw=2)
    axes[1, 0].set_title("Parametre d'ordre r(t) - couplage faible")
    axes[1, 1].plot(t, r_fort, color="tab:green", lw=2)
    axes[1, 1].set_title("Parametre d'ordre r(t) - couplage fort")
    for ax in (axes[1, 0], axes[1, 1]):
        ax.set_xlabel("temps t")
        ax.set_ylabel("r(t)")
        ax.set_ylim(-0.05, 1.05)
        ax.axhline(1.0, color="gray", ls="--", lw=0.8)

    fig.suptitle(
        "Modele de Kuramoto : emergence d'un cycle collectif synchronise",
        fontsize=14, fontweight="bold",
    )
    fig.tight_layout(rect=[0, 0, 1, 0.96])

    chemin = os.path.join(DOSSIER_FIGURES, "01_evolution_temporelle.png")
    fig.savefig(chemin, dpi=150)
    print(f"Figure enregistree : {chemin}")
    print(f"  r final (K faible) = {r_faible[-1]:.3f}")
    print(f"  r final (K fort)   = {r_fort[-1]:.3f}")


if __name__ == "__main__":
    main()
