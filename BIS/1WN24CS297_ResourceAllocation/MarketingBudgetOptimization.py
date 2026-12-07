import random
import math

random.seed(42)

# Channel data (in thousands of dollars)
minimum = [5, 8, 6, 5, 10, 7, 5, 8]
maximum = [20, 18, 15, 22, 25, 20, 18, 20]

# Conversion parameters
a = [1200, 1500, 1000, 1800, 1300, 1600, 1100, 1400]
k = [8, 10, 7, 12, 14, 9, 8, 11]

BUDGET = 100
N = 8

# Calculate conversions with diminishing returns
def fitness(x):
    return sum(a[i] * (1 - math.exp(-x[i] / k[i]))
               for i in range(N))

# Repair budget and channel constraints
def repair(x):
    x = [max(0, min(maximum[i], int(x[i]))) for i in range(N)]

    for i in range(N):
        if 0 < x[i] < minimum[i]:
            x[i] = 0

    while sum(x) > BUDGET:
        options = [i for i in range(N) if x[i] > minimum[i]]

        if not options:
            break

        losses = [
            (fitness(x) - fitness(
                [x[j] - (1 if j == i else 0) for j in range(N)]
            ), i)
            for i in options
        ]

        i = min(losses)[1]
        x[i] -= 1

    return x


# Initialize population
pop = [
    repair([random.randint(0, maximum[i]) for i in range(N)])
    for _ in range(100)
]

# Genetic Algorithm
for gen in range(301):

    pop.sort(key=fitness, reverse=True)

    if gen in [0, 50, 100, 200, 300]:
        print("Generation:", gen)
        print("Best Conversions:", round(fitness(pop[0]), 2))
        print("Budget Used: $", sum(pop[0]) * 1000)
        print()

    # Selection
    parents = pop[:30]

    # Elitism
    offspring = pop[:2]

    while len(offspring) < 100:

        p1, p2 = random.sample(parents, 2)

        # Crossover
        point = random.randint(1, N-1)
        child = p1[:point] + p2[point:]

        # Mutation
        if random.random() < 0.5:
            i = random.randrange(N)
            child[i] += random.choice([-5, -3, -2, 2, 3, 5])

        if random.random() < 0.15:
            i, j = random.sample(range(N), 2)
            child[i], child[j] = child[j], child[i]

        offspring.append(repair(child))

    pop = offspring


# Final result
pop.sort(key=fitness, reverse=True)

best = pop[0]

print("Optimal Budget Allocation:")

for i in range(N):
    print("Channel", i+1, ": $", best[i] * 1000)

print("\nTotal Budget: $", sum(best) * 1000)
print("Maximum Conversions:", round(fitness(best), 2))