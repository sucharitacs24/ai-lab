
def get_neighbours(state):
    neighbours = []
    pos = state.index(0)
    row, col = pos // 3, pos % 3

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            new_state = list(state)
            new_state[pos], new_state[new_pos] = new_state[new_pos], new_state[pos]
            neighbours.append(tuple(new_state))

    return neighbours


def DFS(state, goal, depth, path, visited):
    if state == goal:
        return True

    if depth == 0:
        return False

    visited.add(state)

    for next_state in get_neighbours(state):
        if next_state not in visited:
            path.append(next_state)

            if DFS(next_state, goal, depth - 1, path, visited):
                return True

            path.pop()

    visited.remove(state)

    return False


def IDS(initial, goal):
    for depth in range(32):
        path = [initial]
        visited = set()

        result = DFS(initial, goal, depth, path, visited)

        if result:
            return path

    return None


initial = tuple(map(int, input("Enter initial state (9 numbers, use 0 for blank): ").split()))
goal = tuple(map(int, input("Enter goal state (9 numbers, use 0 for blank): ").split()))

if len(initial) != 9 or len(goal) != 9 or sorted(initial) != list(range(9)) or sorted(goal) != list(range(9)):
    print("Invalid input")
else:
    result = IDS(initial, goal)

    if result:
        print("Goal Found!")
        print("Path:")

        for state in result:
            for i in range(0, 9, 3):
                print(state[i:i+3])
            print()
    else:
        print("Goal Not Found")
