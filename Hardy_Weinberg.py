import numpy as np
import matplotlib.pyplot as plt

def parents(n: int):
    population = []
    for i in range(0,n):
        if i < int(n/2):
            population.append("AA")
        else:
            population.append("aa") #Bei ungeraden Popgrößen überwiegt der rezessive Anteil!
    return population


def F1(parents: list):
    children = []
    while len(children) != len(parents):
        parent1 = parents[np.random.randint(0, len(parents))]
        parent2 = parents[np.random.randint(0, len(parents))]
        child = parent1[np.random.randint(0, 2)]+parent2[np.random.randint(0, 2)]
        children.append(child)
    return children

parent = ["Aa"] * 100
f1_gen = F1(parent)

AA = 0
Aa_aA = 0
aa = 0
pop_size = len(f1_gen)

for child in f1_gen:
    if child == "AA":
        AA += 1
    elif child == "Aa" or child == "aA":
        Aa_aA += 1
    elif child == "aa":
        aa += 1
print(AA/pop_size, Aa_aA/pop_size, aa/pop_size)

