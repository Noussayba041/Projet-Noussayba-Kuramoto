"""
topologies.py
=============

Construction des matrices d'adjacence A pour différentes TOPOLOGIES de réseau.

La topologie décrit QUI est couplé à QUI. Elle est encodée par une matrice
d'adjacence A de taille (N, N) :

    A_ij = 1  si l'oscillateur i est relié à l'oscillateur j
    A_ij = 0  sinon

On impose toujours A_ii = 0 (un oscillateur ne se couple pas à lui-même).
Les réseaux étudiés ici sont non orientés : A est symétrique (A_ij = A_ji).

Trois topologies classiques, en lien avec le thème "cycles, boucles" :
- couplage complet : chacun est relié à tous les autres (réseau dense).
- anneau           : chaque oscillateur n'est relié qu'à ses 2 voisins,
                     formant une BOUCLE fermée (illustration directe du thème).
- étoile           : un oscillateur central relié à tous, les autres reliés
                     uniquement au centre (réseau en moyeu).
"""

import numpy as np


def couplage_complet(N):
    """
    Topologie tous-à-tous : chaque oscillateur est relié à tous les autres.

    C'est le cas "historique" du modèle de Kuramoto (champ moyen).
    """
    A = np.ones((N, N)) - np.eye(N)  # des 1 partout sauf sur la diagonale
    return A


def anneau(N):
    """
    Topologie en anneau : chaque oscillateur i est relié à i-1 et i+1.

    Les indices "bouclent" (l'oscillateur N-1 est voisin de 0), ce qui ferme
    le cercle : c'est une véritable boucle de couplage.
    """
    A = np.zeros((N, N))
    for i in range(N):
        A[i, (i - 1) % N] = 1.0  # voisin de gauche (avec rebouclage)
        A[i, (i + 1) % N] = 1.0  # voisin de droite (avec rebouclage)
    return A


def etoile(N):
    """
    Topologie en étoile : l'oscillateur 0 est le centre, relié à tous.

    Les oscillateurs 1..N-1 (périphérie) ne sont reliés qu'au centre.
    """
    A = np.zeros((N, N))
    for i in range(1, N):
        A[0, i] = 1.0  # le centre voit la périphérie
        A[i, 0] = 1.0  # la périphérie voit le centre
    return A


# Dictionnaire pratique pour parcourir les topologies dans les scripts.
TOPOLOGIES = {
    "complet": couplage_complet,
    "anneau": anneau,
    "etoile": etoile,
}


if __name__ == "__main__":
    N = 5
    for nom, fonction in TOPOLOGIES.items():
        A = fonction(N)
        print(f"Topologie '{nom}' (N={N}) : {int(A.sum())} liens orientes")
        print(A, "\n")
