import numpy as np
import pylab as pl

def parents(n: int):
    """Returns a parent population of size n containing
    only homozygous individuals in equal parts."""
    population = []
    for i in range(0,n):
        if i < int(n/2):
            population.append("AA")
        else:
            population.append("aa") #Bei ungeraden Popgrößen überwiegt der rezessive Anteil!
    return population


def next_generation(parents: list):
    """Returns an F1-generation of size n. Allele are distributed through
    random paring of parents"""
    children = []
    while len(children) != len(parents):
        parent1 = parents[np.random.randint(0, len(parents))]
        parent2 = parents[np.random.randint(0, len(parents))]
        child = parent1[np.random.randint(0, 2)]+parent2[np.random.randint(0, 2)]
        children.append(child)
    return children


def frequency_count(children: list):
    """Returns a dictionary containing the frequency
    of the allele combinations in a given population"""
    AA = 0
    Aa_aA = 0
    aa = 0
    pop_size = len(children)
    for child in children:
        if child == "AA":
            AA += 1
        elif child == "Aa" or child == "aA":
            Aa_aA += 1
        elif child == "aa":
            aa += 1
    return {"AA": AA/pop_size, "Aa_aA": Aa_aA/pop_size, "aa": aa/pop_size}


def run_simulation(parents, n_generations: int):
    frequencies = []
    frequencies.append(frequency_count(parents))
    for i in range(n_generations):
        child_gen = next_generation(parents)
        frequencies.append(frequency_count(child_gen))
        parents = child_gen
    return frequencies


def plot_data(frequencies):
    y_values = [entry["AA"] + 0.5*entry["Aa_aA"] for entry in frequencies]
    x_values = range(len(y_values))
    pl.plot(x_values, y_values)
    pl.ylim(0,1)
    pl.xlabel("N Generations")
    pl.ylabel("Allele frequency p")
    pl.grid()
    pl.show()

print("0 for exiting interface")
while True:
    num_parents = int(input("Number of individuals in the first generation: "))
    if num_parents < 0:
        print("invalid input")
        continue
    if num_parents == 0:
        print("exiting...")
        break
    parent_gen = parents(num_parents)
    num_simsteps = int(input("Number of generations to be simulated: "))

    f_after_n_gens = run_simulation(parent_gen, num_simsteps)
    plot_data(f_after_n_gens)
    



