import random

random.seed(42)

N = 15
POP = 80
GEN = 200
LIMIT = 8.0

# Electricity price for 24 hours ($/kWh)
prices = [
    0.12, 0.11, 0.10, 0.10, 0.11, 0.14,
    0.20, 0.25, 0.28, 0.26, 0.22, 0.20,
    0.19, 0.18, 0.19, 0.22, 0.28, 0.32,
    0.35, 0.34, 0.30, 0.24, 0.18, 0.14
]

# Name, Power, Duration, Earliest Start, Latest Start
appliances = [
    ("EV Charger", 3.0, 3, 0, 5),
    ("Washing Machine", 0.8, 2, 8, 18),
    ("Dishwasher", 1.2, 2, 0, 18),
    ("Dryer", 2.0, 2, 8, 20),
    ("Water Heater 1", 2.0, 1, 5, 20),
    ("HVAC", 1.5, 3, 0, 20),
    ("Pool Pump", 1.0, 3, 0, 15),
    ("Refrigerator", 0.5, 1, 0, 22),
    ("Water Heater 2", 1.5, 1, 5, 20),
    ("EV Charger 2", 2.0, 2, 0, 6),
    ("Robot Vacuum", 0.2, 1, 9, 20),
    ("Oven", 2.0, 1, 16, 19),
    ("Iron", 1.0, 1, 17, 20),
    ("Laundry", 0.7, 2, 8, 18),
    ("Dehumidifier", 0.8, 3, 0, 18)
]


# Repair schedule and check constraints
def repair(genes):
    load = [0.0] * 24
    starts = []

    for i, (name, power, duration, earliest, latest) in enumerate(appliances):

        candidates = []

        for s in range(earliest, latest + 1):

            if all(load[h] + power <= LIMIT
                   for h in range(s, s + duration)):

                cost = sum(power * prices[h]
                           for h in range(s, s + duration))

                cost += 0.002 * abs(s - genes[i])

                candidates.append((cost, s))

        if not candidates:
            return None

        start = min(candidates)[1]
        starts.append(start)

        for h in range(start, start + duration):
            load[h] += power

    return starts, load


# Fitness function
def fitness(genes):
    result = repair(genes)

    if result is None:
        return float('inf')

    starts, load = result

    total = 0

    for i, start in enumerate(starts):
        power = appliances[i][1]
        duration = appliances[i][2]

        for h in range(start, start + duration):
            total += power * prices[h]

    return total


# Initialize population
pop = [
    [random.randint(a[3], a[4]) for a in appliances]
    for _ in range(POP)
]

best = None

# Genetic Algorithm
for gen in range(GEN + 1):

    pop.sort(key=fitness)

    if best is None or fitness(pop[0]) < fitness(best):
        best = pop[0][:]

    if gen in [0, 50, 100, 150, 200]:
        print("Generation:", gen)
        print("Minimum Electricity Cost: $", round(fitness(best), 3))
        print()

    # Selection
    parents = pop[:20]

    # Elitism
    new_pop = pop[:4]

    while len(new_pop) < POP:

        p1, p2 = random.sample(parents, 2)

        # Crossover
        child = [
            p1[i] if random.random() < 0.5 else p2[i]
            for i in range(N)
        ]

        # Mutation
        if random.random() < 0.5:
            i = random.randrange(N)
            child[i] = random.randint(
                appliances[i][3],
                appliances[i][4]
            )

        new_pop.append(child)

    pop = new_pop


# Final result
starts, load = repair(best)

print("Optimal Appliance Schedule:\n")

for i, start in enumerate(starts):
    print(
        appliances[i][0],
        "-> Start:", start,
        "Duration:", appliances[i][2], "hours"
    )

print("\nMinimum Electricity Bill: $", round(fitness(best), 3))

print("Peak Hourly Load:", round(max(load), 2), "kW")

print("\nHourly Load:")

for h in range(24):
    print("Hour", h, ":", round(load[h], 2), "kW")

print("\nAll Constraints Satisfied!")