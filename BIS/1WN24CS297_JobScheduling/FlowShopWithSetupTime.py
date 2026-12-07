import random

random.seed(42)

# Processing times of 12 jobs on 4 machines
P = [
    [5, 7, 4, 6],
    [8, 5, 6, 7],
    [6, 8, 5, 4],
    [7, 6, 8, 5],
    [4, 7, 6, 8],
    [9, 4, 7, 6],
    [5, 6, 5, 7],
    [8, 7, 4, 5],
    [6, 5, 9, 4],
    [7, 8, 6, 6],
    [4, 6, 7, 5],
    [8, 5, 5, 8]
]

# Product types of jobs (0, 1, 2)
types = [0, 1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 2]

# Setup times for each machine
S = [
    [[0, 2, 3], [1, 0, 2], [2, 3, 0]],
    [[0, 3, 2], [2, 0, 4], [3, 2, 0]],
    [[0, 2, 4], [3, 0, 2], [2, 3, 0]],
    [[0, 4, 2], [2, 0, 3], [3, 2, 0]]
]

N = 12
M = 4


# Calculate makespan
def fitness(route):
    C = [[0] * M for _ in range(N)]

    for i in range(N):
        job = route[i]

        for m in range(M):
            prev = 0 if i == 0 else types[route[i-1]]

            setup = S[m][prev][types[job]]

            a = C[i-1][m] if i > 0 else 0
            b = C[i][m-1] if m > 0 else 0

            C[i][m] = max(a, b) + setup + P[job][m]

    return C[N-1][M-1]


# Order crossover
def crossover(p1, p2):
    a, b = sorted(random.sample(range(N), 2))

    child = [-1] * N
    child[a:b+1] = p1[a:b+1]

    remaining = [x for x in p2 if x not in child]

    j = 0
    for i in range(N):
        if child[i] == -1:
            child[i] = remaining[j]
            j += 1

    return child


# Initialize population
pop = [random.sample(range(N), N) for _ in range(80)]

# Genetic Algorithm
for gen in range(301):

    pop.sort(key=fitness)

    if gen in [0, 50, 100, 200, 300]:
        print("Generation:", gen)
        print("Best Makespan:", fitness(pop[0]))
        print()

    # Selection
    parents = pop[:20]

    # Elitism
    offspring = pop[:2]

    while len(offspring) < 80:

        p1, p2 = random.sample(parents, 2)

        # Crossover
        child = crossover(p1, p2)

        # Mutation
        if random.random() < 0.25:
            a, b = random.sample(range(N), 2)
            child[a], child[b] = child[b], child[a]

        offspring.append(child)

    pop = offspring


# Final result
pop.sort(key=fitness)

best = pop[0]

print("Optimal Job Sequence:")

print(" -> ".join("J" + str(x+1) for x in best))

print("Minimum Makespan:", fitness(best))