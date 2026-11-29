
import random
import math

N = 8

def heuristic(state):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
            if abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def get_neighbour(state):
    new_state = state[:]

    i, j = random.sample(range(N), 2)

    new_state[i], new_state[j] = new_state[j], new_state[i]

    return new_state


def simulated_annealing(initial):
    current = initial[:]

    T = 100
    alpha = 0.99
    Tmin = 0.001

    while T > Tmin:

        E = heuristic(current)

        if E == 0:
            return current

        neighbour = get_neighbour(current)
        new_E = heuristic(neighbour)

        delta = new_E - E

        if delta < 0 or random.random() < math.exp(-delta / T):
            current = neighbour

        T = T * alpha

    if heuristic(current) == 0:
        return current

    return None


initial = list(map(int, input("Enter 8 queen positions (0-7): ").split()))

if len(initial) != 8 or sorted(initial) != list(range(8)):
    print("Invalid input! Enter 8 distinct numbers from 0 to 7.")

else:
    print("Initial Conflicts:", heuristic(initial))

solution = simulated_annealing(initial)

if solution:
    print("\nSolution Found!")

    for row in range(N):
        for col in range(N):
            if solution[row] == col:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()

    print("Final Conflicts:", heuristic(solution))

else:
    print("Solution Not Found")

    if solution:
        print("\nSolution Found!")

        for row in range(N):
            for col in range(N):
                if solution[row] == col:
                    print("Q", end=" ")
                else:
                    print(".", end=" ")
            print()

        print("Number of Conflicts:", heuristic(solution))

    else:
        print("Solution Not Found")
