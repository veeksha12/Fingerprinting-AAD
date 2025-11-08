import random

def create_random_matrix(n, m=None, max_val=9):
    """
    Creates a random n x m matrix with integer values [0, max_val].

    Args:
        n (int): Number of rows.
        m (int, optional): Number of columns. If None, m=n.
        max_val (int): The maximum integer value for a cell.

    Returns:
        list[list[int]]: The n x m matrix.
    """
    if m is None:
        m = n
    matrix = []
    for _ in range(n):
        row = [random.randint(0, max_val) for _ in range(m)]
        matrix.append(row)
    return matrix

def create_random_vector(n):
    """
    Creates a random n x 1 vector with 0s and 1s.

    Args:
        n (int): The dimension of the vector.

    Returns:
        list[list[int]]: The n x 1 vector.
    """
    # Representing as list[list[int]] (n x 1 matrix) for easier multiplication
    vector = [[random.randint(0, 1)] for _ in range(n)]
    return vector