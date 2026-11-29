GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def get_neighbours(state):
    result = []
    pos = state.index(0)
    row, col = pos // 3, pos % 3
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new = list(state)
            new[pos], new[r * 3 + c] = new[r * 3 + c], new[pos]
            result.append(tuple(new))
    return result

def print_state(state):
    for i in range(0, 9, 3):
        print(" ".join("_" if x == 0 else str(x) for x in state[i:i + 3]))
    print()

def dfs(start, goal):
    stack = [start]
    visited = set()
    parent = {start: None}
    nodes = 0
    while stack:
        state = stack.pop()
        if state in visited:
            continue
        visited.add(state)
        nodes += 1
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1], nodes
        for nxt in get_neighbours(state):
            if nxt not in visited:
                if nxt not in parent:
                    parent[nxt] = state
                stack.append(nxt)
    return None, nodes

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
print("INITIAL STATE:")
print_state(start)
path, nodes = dfs(start, GOAL)
if path:
    print("Goal Found using DFS!")
    print("Number of moves:", len(path) - 1)
    print("Number of nodes explored:", nodes)
    print()
    print("FINAL GOAL STATE:")
    print_state(path[-1])
else:
    print("Goal Not Found")