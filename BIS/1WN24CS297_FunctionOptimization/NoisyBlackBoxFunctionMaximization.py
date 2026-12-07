import random
import math

random.seed(42)

DIM = 5
POP = 20
BUDGET = 500
SIGMA = 0.05

def objective(x):
    center = [2.45, 7.12, 4.36, 8.21, 3.58]
    q = sum((x[i] - center[i])**2 for i in range(5))

    ripple = 1 - 0.08 * sum(
        1 - math.cos(2 * math.pi * (x[i] - center[i]) / 2.5)
        for i in range(5)
    ) / 5

    return math.exp(-q / 18) * ripple

def fitness(x):
    return objective(x) + random.gauss(0, SIGMA)

population = []
evaluations = 0

for _ in range(POP):
    x = [random.uniform(0, 10) for _ in range(DIM)]
    population.append((fitness(x), x))
    evaluations += 1

best = max(population, key=lambda p: p[0])
generation = 0

while evaluations < BUDGET:
    population.sort(key=lambda p: p[0], reverse=True)
    parents = population[:10]
    new_population = [population[0]]

    while len(new_population) < POP and evaluations < BUDGET:
        p1 = random.choice(parents)[1]
        p2 = random.choice(parents)[1]

        child = [
            (a + b) / 2 if random.random() < 0.5
            else random.choice([a, b])
            for a, b in zip(p1, p2)
        ]

        for i in range(DIM):
            if random.random() < 0.3:
                child[i] += random.gauss(0, 1)

            child[i] = max(0, min(10, child[i]))

        score = fitness(child)
        evaluations += 1

        new_population.append((score, child))

        if score > best[0]:
            best = (score, child[:])

    population = new_population
    generation += 1

print("Optimization Completed!")
print("Total Evaluations:", evaluations)
print("Generations:", generation)

print("\nBest Parameter Vector:")

for i, value in enumerate(best[1]):
    print("x" + str(i+1), "=", round(value, 4))

print("\nMaximum Noisy Fitness:", round(best[0], 4))
print("True Function Value:", round(objective(best[1]), 4))