"""
05_analyse_tracker_battements.py
================================

PARTIE EXPÉRIMENTALE du TIPE : analyse des données vidéo (Tracker).

Ce script lit un fichier CSV exporté depuis Tracker contenant les positions
x1(t) et x2(t) de deux chariots (ou deux pendules) couplés, puis :
- trace x1(t) et x2(t) sur le même graphe,
- calcule et superpose les ENVELOPPES des battements (si la durée le permet),
- sauvegarde la figure dans figures/.

Les battements sont la signature du transfert périodique d'énergie entre les
deux oscillateurs : quand x1 diminue en amplitude, x2 augmente, et vice versa.

ATTENTION : cette expérience illustre des oscillateurs LINÉAIRES couplés
(modes normaux + battements). Ce n'est PAS le modèle de Kuramoto. Voir le
README pour la différence avec la synchronisation collective de Kuramoto.

Utilisation :
    python scripts/05_analyse_tracker_battements.py [chemin_csv]

Si aucun chemin n'est donné, le script utilise data/tracker_template.csv.
"""

import os
import sys

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import hilbert

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOSSIER_FIGURES = os.path.join(RACINE, "figures")
os.makedirs(DOSSIER_FIGURES, exist_ok=True)


def lire_csv_tracker(chemin):
    """
    Lit un CSV avec colonnes t, x1, x2.

    On ignore les lignes de commentaire (commençant par '#'), les lignes
    vides, et la ligne d'en-tête "t,x1,x2". Cette lecture "à la main" est
    volontairement robuste car les exports Tracker varient (lignes de
    commentaire, en-têtes, etc.).

    Retour : t, x1, x2 (tableaux numpy).
    """
    t_list, x1_list, x2_list = [], [], []
    with open(chemin, "r", encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.strip()
            # On saute les commentaires et les lignes vides.
            if not ligne or ligne.startswith("#"):
                continue
            colonnes = ligne.split(",")
            if len(colonnes) < 3:
                continue
            # On tente de convertir : si c'est l'en-tête (texte), on saute.
            try:
                t_list.append(float(colonnes[0]))
                x1_list.append(float(colonnes[1]))
                x2_list.append(float(colonnes[2]))
            except ValueError:
                continue  # ligne d'en-tête "t,x1,x2"

    return np.array(t_list), np.array(x1_list), np.array(x2_list)


def enveloppe(signal):
    """
    Calcule l'enveloppe d'amplitude d'un signal oscillant.

    On utilise la transformée de Hilbert : le module du signal analytique
    donne l'enveloppe instantanée. C'est l'outil standard pour visualiser
    les battements.
    """
    # On retire la valeur moyenne pour centrer le signal sur 0.
    centre = signal - np.mean(signal)
    return np.abs(hilbert(centre))


def main():
    # Chemin du CSV : argument de ligne de commande ou gabarit par défaut.
    if len(sys.argv) > 1:
        chemin_csv = sys.argv[1]
    else:
        chemin_csv = os.path.join(RACINE, "data", "tracker_template.csv")

    if not os.path.exists(chemin_csv):
        print(f"Fichier introuvable : {chemin_csv}")
        print("Exportez vos donnees Tracker ou utilisez data/tracker_template.csv")
        return

    t, x1, x2 = lire_csv_tracker(chemin_csv)
    print(f"Donnees lues : {len(t)} points depuis {os.path.basename(chemin_csv)}")

    # --- Tracé -----------------------------------------------------------
    fig, axes = plt.subplots(2, 1, figsize=(11, 8), sharex=True)

    # Sous-figure 1 : les deux positions.
    axes[0].plot(t, x1, color="tab:blue", lw=1.5, label="x1(t) chariot 1")
    axes[0].plot(t, x2, color="tab:orange", lw=1.5, label="x2(t) chariot 2")
    axes[0].set_ylabel("position")
    axes[0].set_title("Positions des deux chariots couples (donnees Tracker)")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    # Sous-figure 2 : enveloppes des battements.
    # On ne calcule l'enveloppe que si on a assez de points (sinon peu fiable).
    if len(t) >= 20:
        env1 = enveloppe(x1)
        env2 = enveloppe(x2)
        axes[1].plot(t, x1, color="tab:blue", lw=0.8, alpha=0.4)
        axes[1].plot(t, env1, color="tab:blue", lw=2, label="enveloppe x1")
        axes[1].plot(t, -env1, color="tab:blue", lw=2)
        axes[1].plot(t, env2, color="tab:orange", lw=2, label="enveloppe x2")
        axes[1].plot(t, -env2, color="tab:orange", lw=2)
        axes[1].set_title("Enveloppes des battements (transfert d'energie)")
        axes[1].legend()
    else:
        axes[1].text(
            0.5, 0.5,
            "Pas assez de points pour estimer les enveloppes.\n"
            "Augmentez la duree / le nombre de points dans Tracker.",
            ha="center", va="center", transform=axes[1].transAxes,
        )
        axes[1].set_title("Enveloppes des battements (donnees insuffisantes)")

    axes[1].set_xlabel("temps t (s)")
    axes[1].set_ylabel("position")
    axes[1].grid(alpha=0.3)

    fig.tight_layout()

    chemin = os.path.join(DOSSIER_FIGURES, "05_analyse_tracker_battements.png")
    fig.savefig(chemin, dpi=150)
    print(f"Figure enregistree : {chemin}")


if __name__ == "__main__":
    main()
