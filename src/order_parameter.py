"""
order_parameter.py
==================

Calcul du paramètre d'ordre de Kuramoto r(t).

Le paramètre d'ordre est l'outil clé pour QUANTIFIER la synchronisation.
On le définit par la moyenne des phases vues comme des vecteurs unitaires
du plan complexe :

    r(t) * exp(i * psi(t)) = (1/N) * somme_j exp(i * theta_j(t))

- r(t) est le module : il vaut entre 0 et 1.
    * r proche de 0  -> phases dispersées : oscillateurs DÉSYNCHRONISÉS.
    * r proche de 1  -> phases alignées   : oscillateurs SYNCHRONISÉS.
- psi(t) est l'argument : la phase moyenne du groupe (le "cycle collectif").

Image mentale : chaque oscillateur est une petite flèche de longueur 1 sur
un cercle. r est la longueur de la flèche moyenne. Si toutes les flèches
pointent dans la même direction, la moyenne est grande (r ~ 1). Si elles
pointent dans tous les sens, elles se compensent (r ~ 0).
"""

import numpy as np


def parametre_ordre(theta):
    """
    Calcule r(t) et psi(t) à partir des phases.

    Paramètres
    ----------
    theta : tableau numpy de taille (N,) ou (N, T)
        Phases. Soit un instant unique (vecteur de N phases),
        soit une trajectoire complète (N oscillateurs x T instants).

    Retour
    ------
    r : float ou tableau numpy de taille (T,)
        Module du paramètre d'ordre (degré de synchronisation).
    psi : float ou tableau numpy de taille (T,)
        Phase moyenne du groupe.
    """
    # exp(i*theta) transforme chaque phase en un vecteur unitaire complexe.
    # On moyenne sur les oscillateurs (axis=0 = dimension des N oscillateurs).
    z = np.mean(np.exp(1j * theta), axis=0)

    r = np.abs(z)        # module : niveau de synchronisation
    psi = np.angle(z)    # argument : phase collective moyenne
    return r, psi


def r_final(theta, fraction=0.2):
    """
    Estime la valeur "finale" (en régime établi) du paramètre d'ordre.

    On moyenne r(t) sur la dernière fraction de la simulation pour lisser
    les fluctuations et obtenir une valeur représentative du régime permanent.

    Paramètres
    ----------
    theta : tableau numpy de taille (N, T)
        Trajectoire des phases.
    fraction : float
        Proportion finale de la trajectoire utilisée pour la moyenne
        (0.2 = les 20 derniers pourcents).

    Retour
    ------
    valeur : float
        Valeur moyenne de r(t) en régime établi.
    """
    r, _ = parametre_ordre(theta)
    T = len(r)
    debut = int((1.0 - fraction) * T)
    return float(np.mean(r[debut:]))


if __name__ == "__main__":
    # Test : phases toutes égales -> r doit valoir 1.
    theta_sync = np.zeros((20,))
    r, _ = parametre_ordre(theta_sync)
    print("Phases identiques -> r =", round(r, 3), "(attendu : 1.0)")

    # Phases réparties uniformément -> r doit être proche de 0.
    theta_disp = np.linspace(0, 2 * np.pi, 20, endpoint=False)
    r, _ = parametre_ordre(theta_disp)
    print("Phases dispersees -> r =", round(r, 3), "(attendu : ~0.0)")
