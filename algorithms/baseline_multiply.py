def deterministic_multiply(A, B):
    """
    Performs the standard O(n^3) matrix multiplication (C = A * B).
    Assumes A is n x m and B is m x p.

    Args:
        A (list[list[int]]): The n x m matrix.
        B (list[list[int]]): The m x p matrix.

    Returns:
        list[list[int]]: The resulting n x p matrix C.
    """
    n = len(A)
    m = len(B)
    p = len(B[0])
    
    # Initialize result matrix C with zeros
    C = [[0 for _ in range(p)] for _ in range(n)]

    # O(n^3) implementation
    for i in range(n):
        for j in range(p):
            for k in range(m):
                C[i][j] += A[i][k] * B[k][j]
    return C