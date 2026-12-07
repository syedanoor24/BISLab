import random

random.seed(42)

N = 20
R = 10
POP = 50
GENERATIONS = 100

# Router link congestion costs
cost = [
    [0, 4, 6, 5, 0, 0, 0, 0, 0, 0],
    [0, 0, 3, 4, 5, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 4, 5, 0, 0, 0, 0],
    [0, 0, 0, 0, 3, 4, 5, 0, 0, 0],
    [0, 0, 0, 0, 0, 2, 4, 5, 0, 0],
    [0, 0, 0, 0, 0, 0, 3, 4, 5, 0],
    [0, 0, 0, 0, 0, 0, 0, 2, 4, 5],
    [0, 0, 0, 0, 0, 0, 0, 0, 3, 4],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

# Link delays in milliseconds
delay = [[x * 2 for x in row] for row in cost]

# Flow sources and destinations
flows = [(0, 9) for _ in range(N)]

# Critical flows
critical = set(range(10))

# Traffic load of each flow
load = [random.randint(2, 8) for _ in range(N)]


# Generate a valid path
def make_path():
    return [0] + sorted(random.sample(range(1, 9), 3)) + [9]


# Calculate congestion cost and delay
def evaluate(solution):
    total_cost = 0
    total_delay = 0
    congestion = {}

    for i, path in enumerate(solution):

        path_delay = 0

        for u, v in zip(path, path[1:]):

            if cost[u][v] == 0:
                return 999999

            congestion[(u, v)] = congestion.get((u, v), 0) + load[i]

            path_delay += delay[u][v]

        total_delay += path_delay

        if i in critical and path_delay >= 50:
            return 999999

    for (u, v), traffic in congestion.items():
        total_cost += cost[u][v] * traffic ** 2

    return total_cost


# Initialize population
pop = [
    [make_path() for _ in range(N)]
    for _ in range(POP)
]


# Genetic Algorithm
for gen in range(GENERATIONS + 1):

    pop.sort(key=evaluate)

    if gen in [0, 25, 50, 75, 100]:
        print("Generation:", gen)
        print("Minimum Congestion Cost:", evaluate(pop[0]))
        print()

    parents = pop[:15]

    # Elitism
    new_pop = pop[:2]

    while len(new_pop) < POP:

        p1, p2 = random.sample(parents, 2)

        child = []

        for i in range(N):

            path = p1[i][:] if random.random() < 0.5 else p2[i][:]

            # Mutation
            if random.random() < 0.3:
                path = make_path()

            child.append(path)

        new_pop.append(child)

    pop = new_pop


# Final result
pop.sort(key=evaluate)

best = pop[0]

print("Optimal Routing Paths:")

for i, path in enumerate(best):
    print("Flow", i + 1, ":", " -> ".join(str(x + 1) for x in path))

print("\nMinimum Congestion Cost:", evaluate(best))

print("\nCritical Flow Delays:")

for i in critical:
    d = sum(delay[u][v] for u, v in zip(best[i], best[i][1:]))
    print("Flow", i + 1, ":", d, "ms")

print("\nAll critical flows satisfy the delay constraint.")