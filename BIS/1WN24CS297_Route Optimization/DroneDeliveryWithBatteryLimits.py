import random
import math
import heapq

random.seed(42)

base = (0, 0)

zones = [
    (2, 1), (4, 2), (6, 1), (8, 2),
    (9, 5), (7, 7), (5, 8), (3, 7),
    (1, 6), (2, 4), (5, 4), (7, 4)
]

pads = [(5, 5), (10, 0), (0, 10)]

LIMIT = 15
N = len(zones)


def distance(a, b):
    return math.hypot(a[0]-b[0], a[1]-b[1])


# Find shortest feasible path using charging pads
def find_path(start, target, battery):
    m = len(pads)
    d = [float('inf')] * (m+1)
    prev = [None] * (m+1)
    pq = []

    direct = distance(start, target)

    if direct <= battery:
        d[m] = direct
        heapq.heappush(pq, (direct, m))

    for i, p in enumerate(pads):
        x = distance(start, p)
        if x <= battery:
            d[i] = x
            heapq.heappush(pq, (x, i))

    while pq:
        cost, u = heapq.heappop(pq)

        if cost > d[u]:
            continue

        if u == m:
            break

        for v in range(m+1):
            dest = pads[v] if v < m else target
            x = distance(pads[u], dest)

            if x <= LIMIT and cost+x < d[v]:
                d[v] = cost+x
                prev[v] = u
                heapq.heappush(pq, (d[v], v))

    if d[m] == float('inf'):
        return None

    path = []
    u = m

    while u is not None:
        path.append(u)
        u = prev[u]

    path.reverse()

    stops = len(path)-1

    if stops:
        last = path[-2]
        remaining = LIMIT-distance(pads[last], target)
    else:
        remaining = battery-direct

    return d[m], stops, remaining


# Fitness evaluation
def evaluate(route):
    current = base
    battery = LIMIT
    total = 0
    stops = 0

    for i in list(route) + [None]:

        target = base if i is None else zones[i]

        result = find_path(current, target, battery)

        if result is None:
            return float('inf'), 999

        cost, recharge, battery = result

        total += cost
        stops += recharge
        current = target

    return total, stops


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
pop = [random.sample(range(N), N) for _ in range(50)]

# Genetic Algorithm
for gen in range(101):

    pop.sort(key=lambda x: evaluate(x)[0])

    best = pop[0]
    best_dist, stops = evaluate(best)

    if gen in [0, 50, 100]:
        print("Generation:", gen)

        if best_dist == float('inf'):
            print("No feasible route found")
        else:
            print("Best Distance:", round(best_dist, 2), "km")
            print("Recharge Stops:", stops)

        print()

    # Selection
    parents = pop[:25]

    # Elitism
    offspring = pop[:2]

    while len(offspring) < 50:

        p1, p2 = random.sample(parents, 2)

        child = crossover(p1, p2)

        # Mutation
        if random.random() < 0.2:
            a, b = random.sample(range(N), 2)
            child[a], child[b] = child[b], child[a]

        offspring.append(child)

    pop = offspring


# Final result
pop.sort(key=lambda x: evaluate(x)[0])

best = pop[0]
best_dist, stops = evaluate(best)

print("Optimal Route:")

print("Base", end="")

for i in best:
    print(" -> Z" + str(i+1), end="")

print(" -> Base")

print("Minimum Distance:", round(best_dist, 2), "km")
print("Recharge Stops:", stops)