import random

print("Name: Yashavanth J Nayaka USN: 1BM25CS547")

random.seed(42)

HEAD = 5
TAIL = HEAD + 1
POP = 50
GENERATIONS = 50
MUTATION = 0.1

FUNCTIONS = "+-*"
TERMINALS = "x1"
X = list(range(-5, 6))

def create_gene():
    return [random.choice(FUNCTIONS + TERMINALS)
            for _ in range(HEAD)] + [
            random.choice(TERMINALS)
            for _ in range(TAIL)]

def decode(gene):
    children = {}
    end = 1
    i = 0

    while i < end:
        if gene[i] in FUNCTIONS:
            children[i] = (end, end + 1)
            end += 2
        i += 1

    def expression(i):
        if i not in children:
            return gene[i]

        a, b = children[i]
        return f"({expression(a)}{gene[i]}{expression(b)})"

    return expression(0)

def fitness(gene):
    expr = decode(gene)
    return sum(
        (eval(expr, {"__builtins__": {}}, {"x": x})
         - (x*x + 1)) ** 2 for x in X
    ) / len(X)

def mutate(gene):
    return [
        random.choice(FUNCTIONS + TERMINALS
                      if i < HEAD else TERMINALS)
        if random.random() < MUTATION else s
        for i, s in enumerate(gene)
    ]

def gep():
    population = [create_gene() for _ in range(POP)]

    for gen in range(1, GENERATIONS + 1):
        population.sort(key=fitness)
        best = population[0]

        if gen % 10 == 0:
            print(f"Generation {gen:2d} | "
                  f"Error: {fitness(best):.4f}")

        new_pop = [best[:]]

        while len(new_pop) < POP:
            p1, p2 = random.sample(population[:10], 2)

            point = random.randint(1, HEAD + TAIL - 1)
            child = p1[:point] + p2[point:]

            new_pop.append(mutate(child))

        population = new_pop

    return min(population, key=fitness)

if __name__ == "__main__":
    best = gep()

    print("\nBest chromosome:", "".join(best))
    print("Best expression:", decode(best))
    print(f"Minimum error: {fitness(best):.4f}")
