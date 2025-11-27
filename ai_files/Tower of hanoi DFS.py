# tower_of_hanoi_dfs.py

from collections import deque

# Move generator: returns all valid next states
def get_neighbors(state):
    neighbors = []
    for i in range(3):        # from peg i
        if len(state[i]) == 0:
            continue
        disk = state[i][0]    # top disk

        for j in range(3):    # to peg j
            if i == j:
                continue
            if len(state[j]) == 0 or disk < state[j][0]:
                # Create new state
                new_state = list(list(peg) for peg in state)
                new_state[j].insert(0, new_state[i].pop(0))
                neighbors.append(tuple(tuple(peg) for peg in new_state))
    return neighbors


def dfs(start, goal):
    stack = [(start, [start])]
    visited = set()

    while stack:
        state, path = stack.pop()

        if state == goal:
            return path

        if state in visited:
            continue
        visited.add(state)

        for next_state in get_neighbors(state):
            if next_state not in visited:
                stack.append((next_state, path + [next_state]))

    return None


if __name__ == "__main__":
    start = ((1,2,3), (), ())
    goal = ((), (), (1,2,3))

    solution = dfs(start, goal)

    print("DFS Solution:")
    for step in solution:
        print(step)
