from collections import deque

def water_jug_bfs(jug1_capacity, jug2_capacity, target):
    # Initial state (both jugs empty)
    start = (0, 0)

    # Queue for BFS
    q = deque([(start, [])])  # (state, path of states)

    # Visited states to avoid repetition
    visited = set([start])

    while q:
        (x, y), path = q.popleft()

        # If we reach target
        if x == target or y == target:
            return path + [(x, y)]

        # All possible operations
        possible_states = [
            (jug1_capacity, y),  # Fill Jug1
            (x, jug2_capacity),  # Fill Jug2
            (0, y),              # Empty Jug1
            (x, 0),              # Empty Jug2
            # Pour Jug1 -> Jug2
            (max(0, x - (jug2_capacity - y)), min(jug2_capacity, y + x)),
            # Pour Jug2 -> Jug1
            (min(jug1_capacity, x + y), max(0, y - (jug1_capacity - x))),
        ]

        for state in possible_states:
            if state not in visited:
                visited.add(state)
                q.append((state, path + [(x, y)]))

    return None  # No solution


# Example usage
if __name__ == "__main__":
    jug1_capacity = 4
    jug2_capacity = 3
    target = 2

    result = water_jug_bfs(jug1_capacity, jug2_capacity, target)

    if result:
        print("Solution found:")
        for step in result:
            print(step)
    else:
        print("No solution exists.")
