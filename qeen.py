N = 8
q = [0] * (N + 1)
solutions = []
calls = 0
column_tests = 0


def safe(row, col):
    for previous_row in range(1, row):
        previous_col = q[previous_row]
        if col == previous_col:
            return False
        if abs(row - previous_row) == abs(col - previous_col):
            return False
    return True


def queens(row):
    global calls, column_tests
    calls += 1

    if row == N + 1:
        solutions.append(q[1:].copy())
        return

    for col in range(1, N + 1):
        column_tests += 1
        if safe(row, col):
            q[row] = col
            queens(row + 1)
            q[row] = 0


if name == "main":
    queens(1)
    for number, solution in enumerate(solutions, start=1):
        print(f"Solution {number}: {solution}")
    print(f"\nTotal solutions: {len(solutions)}")
    print(f"Function calls: {calls}")
    print(f"Column tests: {column_tests}")






N = 8
q = [0] * (N + 1)
solutions = []
calls = 0
column_tests = 0


def safe(row, col):
    for previous_row in range(1, row):
        previous_col = q[previous_row]
        if col == previous_col:
            return False
        if abs(row - previous_row) == abs(col - previous_col):
            return False
    return True


def queens(row):
    global calls, column_tests
    calls += 1

    if row == N + 1:
        solutions.append(q[1:].copy())
        return

    for col in range(1, N + 1):
        column_tests += 1
        if safe(row, col):
            q[row] = col
            queens(row + 1)
            q[row] = 0


if name == "main":
    queens(1)
    for number, solution in enumerate(solutions, start=1):
        print(f"Solution {number}: {solution}")
    print(f"\nTotal solutions: {len(solutions)}")
    print(f"Function calls: {calls}")
    print(f"Column tests: {column_tests}")









N = 8
q = [0] * (N + 1)
solutions = []
calls = 0
column_tests = 0


def safe(row, col):
    for previous_row in range(1, row):
        previous_col = q[previous_row]
        if col == previous_col:
            return False
        if abs(row - previous_row) == abs(col - previous_col):
            return False
    return True


def queens(row):
    global calls, column_tests
    calls += 1

    if row == N + 1:
        solutions.append(q[1:].copy())
        return

    for col in range(1, N + 1):
        column_tests += 1
        if safe(row, col):
            q[row] = col
            queens(row + 1)
            q[row] = 0


if name == "main":
    queens(1)
    for number, solution in enumerate(solutions, start=1):
        print(f"Solution {number}: {solution}")
    print(f"\nTotal solutions: {len(solutions)}")
    print(f"Function calls: {calls}")
    print(f"Column tests: {column_tests}")

