import numpy as np
import math

print("Name: Yashavanth J Nayaka USN: 1BM25CS547")

NESTS = 20
ITERATIONS = 50
PA = 0.25
LB, UB = -10, 10

def fitness(x):
    return x ** 2

def levy_flight():
    beta = 1.5

    sigma = (
        math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
        / (math.gamma((1 + beta) / 2) * beta
           * 2 ** ((beta - 1) / 2))
    ) ** (1 / beta)

    u = np.random.normal(0, sigma)
    v = np.random.normal(0, 1)

    return u / (abs(v) + 1e-12) ** (1 / beta)

def cuckoo_search():
    nests = np.random.uniform(LB, UB, NESTS)
    best = min(nests, key=fitness)

    for it in range(1, ITERATIONS + 1):

        for i in range(NESTS):
            new = nests[i] + 0.1 * levy_flight()
            new = np.clip(new, LB, UB)

            j = np.random.randint(NESTS)

            if fitness(new) < fitness(nests[j]):
                nests[j] = new

        worst = np.argsort(nests ** 2)[-int(PA * NESTS):]

        for i in worst:
            nests[i] = np.random.uniform(LB, UB)

        current = min(nests, key=fitness)

        if fitness(current) < fitness(best):
            best = current

        if it % 10 == 0:
            print(f"Iteration {it:2d} | "
                  f"Best fitness: {fitness(best):.6f}")

    return best

if __name__ == "__main__":
    best = cuckoo_search()

    print(f"\nBest solution: {best:.6f}")
    print(f"Minimum fitness: {fitness(best):.6f}")
