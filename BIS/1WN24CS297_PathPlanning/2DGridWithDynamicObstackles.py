import heapq
import math

SIZE = 50
START = (0, 0)
GOAL = (49, 49)

# Static obstacles
obstacles = {
    (5, 5), (5, 6), (5, 7),
    (10, 10), (10, 11),
    (15, 15), (15, 16),
    (20, 20), (20, 21),
    (25, 25), (25, 26),
    (30, 30), (30, 31),
    (35, 35), (40, 40)
}

# Moving workers: position and direction
workers = [
    ((10, 5), (1, 0)),
    ((20, 10), (0, 1)),
    ((30, 20), (-1, 0))
]

MOVES = [
    (0, 1), (1, 0), (0, -1), (-1, 0),
    (1, 1), (1, -1), (-1, 1), (-1, -1),
    (0, 0)
]

TURN_PENALTY = 0.5
MAX_TIME = 200


# Predict worker positions
def worker_positions(t):
    blocked = set()

    for (x, y), (dx, dy) in workers:
        nx = x + dx * t
        ny = y + dy * t

        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            blocked.add((nx, ny))

    return blocked


# Octile distance heuristic
def heuristic(a, b):
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])
    return max(dx, dy) + (math.sqrt(2) - 1) * min(dx, dy)


# A* Algorithm
def astar():

    pq = [(heuristic(START, GOAL), 0, START, None, 0, [START])]
    visited = set()

    while pq:

        f, g, current, direction, t, path = heapq.heappop(pq)

        if current == GOAL:
            return path, g

        state = (current, direction, t)

        if state in visited:
            continue

        visited.add(state)

        if t >= MAX_TIME:
            continue

        blocked = worker_positions(t + 1)

        for move in MOVES:

            nx = current[0] + move[0]
            ny = current[1] + move[1]

            nxt = (nx, ny)

            if not (0 <= nx < SIZE and 0 <= ny < SIZE):
                continue

            if nxt in obstacles or nxt in blocked:
                continue

            # Prevent diagonal corner cutting
            if move[0] != 0 and move[1] != 0:
                if ((current[0] + move[0], current[1]) in obstacles or
                    (current[0], current[1] + move[1]) in obstacles):
                    continue

            step = math.sqrt(2) if move[0] and move[1] else 1

            # Add turn penalty
            if direction is not None and move != (0, 0) and direction != move:
                step += TURN_PENALTY

            ng = g + step

            new_direction = direction if move == (0, 0) else move

            heapq.heappush(
                pq,
                (
                    ng + heuristic(nxt, GOAL),
                    ng,
                    nxt,
                    new_direction,
                    t + 1,
                    path + [nxt]
                )
            )

    return None, float('inf')


# Execute A*
path, cost = astar()

if path:

    turns = 0

    for i in range(2, len(path)):
        d1 = (path[i-1][0] - path[i-2][0],
              path[i-1][1] - path[i-2][1])

        d2 = (path[i][0] - path[i-1][0],
              path[i][1] - path[i-1][1])

        if d1 != d2 and d1 != (0, 0) and d2 != (0, 0):
            turns += 1

    print("Path Found!")
    print("Start:", START)
    print("Goal:", GOAL)
    print("Path Length:", len(path) - 1)
    print("Total Cost:", round(cost, 2))
    print("Number of Turns:", turns)
    print("Optimal Path:")

    print(" -> ".join(map(str, path)))

else:
    print("No collision-free path found!")