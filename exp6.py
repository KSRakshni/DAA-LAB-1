def matrix_chain_order(dims):
    """
    Matrix Chain Multiplication using Dynamic Programming.
    dims: List of dimensions where matrix i has dimensions
          dims[i-1] x dims[i].

    Time Complexity: O(n^3)
    Space Complexity: O(n^2)
    """
    n = len(dims) - 1

    # m[i][j] stores the minimum number of multiplications
    m = [[0] * (n + 1) for _ in range(n + 1)]

    # s[i][j] stores the index at which the optimal split occurs
    s = [[0] * (n + 1) for _ in range(n + 1)]

    # l is the chain length
    for l in range(2, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            m[i][j] = float('inf')

            for k in range(i, j):
                cost = (
                    m[i][k]
                    + m[k + 1][j]
                    + dims[i - 1] * dims[k] * dims[j]
                )

                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k

    return m, s


def print_optimal_parens(s, i, j):
    """Print the optimal parenthesization."""
    if i == j:
        return f"A{i}"

    k = s[i][j]
    left = print_optimal_parens(s, i, k)
    right = print_optimal_parens(s, k + 1, j)

    return f"({left} x {right})"


def print_dp_table(m, n):
    """Print the DP cost table."""
    print("\nDP Cost Table m[i][j]:")

    print(f'{"":>6}', end="")
    for j in range(1, n + 1):
        print(f'A{j:>8}', end="")
    print()

    for i in range(1, n + 1):
        print(f'A{i:<5}', end="")

        for j in range(1, n + 1):
            if j < i:
                print(f'{"---":>9}', end="")
            else:
                print(f'{m[i][j]:>9}', end="")

        print()


# Example dimensions:
# A1 = 40 x 20
# A2 = 20 x 30
# A3 = 30 x 10
# A4 = 10 x 30

dims = [40, 20, 30, 10, 30]
n = len(dims) - 1

print("Matrix Dimensions:")
for i in range(n):
    print(f"A{i + 1}: {dims[i]} x {dims[i + 1]}")

# Compute the minimum cost and optimal splits
m, s = matrix_chain_order(dims)

# Display results
print(f"\nMinimum scalar multiplications: {m[1][n]}")
print(f"Optimal parenthesization: {print_optimal_parens(s, 1, n)}")

# Print the DP table
print_dp_table(m, n)