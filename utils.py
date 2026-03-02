from scipy.spatial.distance import cityblock

def manhattan_distance(x, y):
    """
    Calculeaza distanta manhattan intre doi vectori
    x - primul vector
    y - al doilea vector
    return: distanta manhattan suma valorilor absolute ale diferentelor intre elementele de pe aceeasi pozitie din cei doi vectori
    """
    if len(x) != len(y):
        raise ValueError("Vectorii trebuie sa aiba aceeasi dimensiune.")
    
    distanta = sum(abs(a - b) for a, b in zip(x, y))
    return distanta

def manhattan_distance_scipy(x, y):
    """
    Calculeaza distanta manhattan intre doi vectori folosind scipy, functia cityblock
    x - primul vector
    y - al doilea vector
    return: distanta manhattan cu cityblock
    """
    return cityblock(x, y)

def citire_vectori(fname):
    """
    Citeste vectorii dintr-un fisier
    fname - numele fisierului
    return: o lista de vectori
    """
    with open(fname, 'r') as f:
        linii = f.readlines()
        x = [float(num) for num in linii[0].split()]
        y = [float(num) for num in linii[1].split()]
    return x, y