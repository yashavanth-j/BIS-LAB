import numpy as np

print("Name: Yashavanth J Nayaka USN: 1BM25CS547")

WOLVES = 20
ITERATIONS = 50
LB, UB = -10, 10

def fitness(x):
    return x ** 2

def grey_wolf_optimizer():
    wolves = np.random.uniform(LB, UB, WOLVES)

    alpha = beta = delta = 0.0
    alpha_score = beta_score = delta_score = float("inf")

    for it in range(ITERATIONS):

        for i in range(WOLVES):
            wolves[i] = np.clip(wolves[i], LB, UB)
            score = fitness(wolves[i])

            if score < alpha_score:
                delta, delta_score = beta, beta_score
                beta, beta_score = alpha, alpha_score
                alpha, alpha_score = wolves[i], score

            elif score < beta_score:
                delta, delta_score = beta, beta_score
                beta, beta_score = wolves[i], score

            elif score < delta_score:
                delta, delta_score = wolves[i], score

        a = 2 - 2 * it / ITERATIONS

        for i in range(WOLVES):
            positions = []

            for leader in [alpha, beta, delta]:
                r1, r2 = np.random.random(2)

                A = 2 * a * r1 - a
                C = 2 * r2

                D = abs(C * leader - wolves[i])
                X = leader - A * D

                positions.append(X)

            wolves[i] = np.mean(positions)

        if (it + 1) % 10 == 0:
            print(f"Iteration {it + 1:2d} | "
                  f"Best fitness: {alpha_score:.6f}")

    return alpha, alpha_score

if __name__ == "__main__":
    best, score = grey_wolf_optimizer()

    print(f"\nBest solution: {best:.6f}")
    print(f"Minimum fitness: {score:.6f}")
