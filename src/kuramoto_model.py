"""
kuramoto_model.py
=================

Coeur numérique du projet : intégration du modèle de Kuramoto.

Le modèle de Kuramoto décrit N oscillateurs de phase theta_i (i = 1..N).
Chaque oscillateur possède une pulsation propre omega_i (sa fréquence
"naturelle" lorsqu'il est isolé). Le couplage les pousse à s'accorder.

Équation générale (avec matrice de couplage / topologie A) :

    d theta_i / dt = omega_i + (K / N) * somme_j A_ij * sin(theta_j - theta_i)

- omega_i : pulsation propre de l'oscillateur i
- K       : force de couplage (paramètre central de l'étude)
- A_ij    : 1 si i et j sont reliés, 0 sinon (topologie du réseau)
- N       : nombre d'oscillateurs (sert à normaliser le couplage)

Quand K est petit : chaque oscillateur tourne à sa propre vitesse -> désordre.
Quand K dépasse un seuil critique K_c : un "cycle collectif" émerge,
les oscillateurs tournent ensemble -> synchronisation spontanée.

Ce fichier contient :
- derivee_kuramoto : le second membre de l'équation différentielle
- simuler_kuramoto : l'intégration temporelle via scipy.integrate.solve_ivp

Niveau visé : CPGE MP. Code volontairement simple et commenté.
"""

import numpy as np
from scipy.integrate import solve_ivp


def derivee_kuramoto(t, theta, omega, K, A):
    """
    Calcule d(theta)/dt pour tous les oscillateurs (second membre de l'EDO).

    Paramètres
    ----------
    t : float
        Temps (non utilisé explicitement car le système est autonome,
        mais solve_ivp impose cette signature f(t, y)).
    theta : tableau numpy de taille N
        Phases courantes des N oscillateurs.
    omega : tableau numpy de taille N
        Pulsations propres.
    K : float
        Force de couplage.
    A : tableau numpy de taille (N, N)
        Matrice d'adjacence de la topologie (A_ij = 1 si lien, 0 sinon).

    Retour
    ------
    dtheta : tableau numpy de taille N
        Dérivées temporelles des phases.
    """
    N = len(theta)

    # On veut, pour chaque couple (i, j), la quantité sin(theta_j - theta_i).
    # Astuce numpy : on construit une matrice des différences de phases.
    # difference[i, j] = theta_j - theta_i
    difference = theta[np.newaxis, :] - theta[:, np.newaxis]

    # On applique le sinus puis on pondère par la topologie A.
    # La somme sur j (axis=1) réalise la somme_j A_ij sin(theta_j - theta_i).
    couplage = np.sum(A * np.sin(difference), axis=1)

    dtheta = omega + (K / N) * couplage
    return dtheta


def simuler_kuramoto(omega, K, A, t_max=50.0, dt=0.05, theta0=None):
    """
    Intègre numériquement la dynamique de Kuramoto sur [0, t_max].

    Paramètres
    ----------
    omega : tableau numpy de taille N
        Pulsations propres des oscillateurs.
    K : float
        Force de couplage.
    A : tableau numpy de taille (N, N)
        Matrice d'adjacence de la topologie.
    t_max : float
        Durée de la simulation.
    dt : float
        Pas d'échantillonnage des instants de sortie (pour les tracés).
    theta0 : tableau numpy de taille N, optionnel
        Phases initiales. Si None, tirées aléatoirement dans [0, 2*pi).

    Retour
    ------
    t : tableau numpy
        Instants d'échantillonnage.
    theta : tableau numpy de taille (N, len(t))
        Phases de chaque oscillateur au cours du temps.
        theta[i, k] = phase de l'oscillateur i à l'instant t[k].
    """
    N = len(omega)

    # Phases initiales : si non fournies, on les tire au hasard.
    if theta0 is None:
        theta0 = 2.0 * np.pi * np.random.random(N)

    # Instants auxquels on veut connaître la solution.
    t_eval = np.arange(0.0, t_max, dt)

    # Intégration de l'EDO. RK45 = méthode de Runge-Kutta adaptative.
    solution = solve_ivp(
        fun=derivee_kuramoto,
        t_span=(0.0, t_max),
        y0=theta0,
        t_eval=t_eval,
        args=(omega, K, A),
        method="RK45",
        rtol=1e-6,
        atol=1e-8,
    )

    # solution.y est de forme (N, len(t)) : exactement ce qu'on veut.
    return solution.t, solution.y


if __name__ == "__main__":
    # Petit test rapide quand on lance directement ce fichier.
    np.random.seed(0)
    N = 10
    omega_test = np.random.normal(0.0, 1.0, N)
    A_complet = np.ones((N, N)) - np.eye(N)  # couplage tous-à-tous
    t, theta = simuler_kuramoto(omega_test, K=2.0, A=A_complet, t_max=20.0)
    print("Simulation OK :", theta.shape, "phases calculees.")
