from .utils import create_random_vector

def matrix_vector_multiply(matrix, vector):
    """
    Performs O(n^2) matrix-vector multiplication (y = M * v).
    Assumes M is n x m and v is m x 1.

    Args:
        matrix (list[list[int]]): The n x m matrix.
        vector (list[list[int]]): The m x 1 vector.

    Returns:
        list[list[int]]: The resulting n x 1 vector y.
    """
    n = len(matrix)
    m = len(matrix[0])
    
    # Check for dimension mismatch
    if m != len(vector):
        raise ValueError("Matrix column count must match vector row count.")
    
    result_vector = [[0] for _ in range(n)]
    
    # O(n^2) implementation
    for i in range(n):
        sum_val = 0
        for k in range(m):
            sum_val += matrix[i][k] * vector[k][0]
        result_vector[i][0] = sum_val
        
    return result_vector

def freivalds_test(A, B, C):
    """
    Performs Freivald's randomized test to check if A * B = C.
    Returns True if A(Br) == Cr, False otherwise.
    Assumes A, B, C are n x n matrices.

    Args:
        A (list[list[int]]): The n x n matrix.
        B (list[list[int]]): The n x n matrix.
        C (list[list[int]]): The n x n matrix.

    Returns:
        bool: True if the test passes, False otherwise.
    """
    n = len(A)
    
    # 1. Generate random n x 1 vector r (list of lists)
    r = create_random_vector(n)
    
    # 2. Compute P_1 = B * r  (O(n^2))
    Br = matrix_vector_multiply(B, r)
    
    # 3. Compute P_2 = A * P_1 = A * (B * r)  (O(n^2))
    ABr = matrix_vector_multiply(A, Br)
    
    # 4. Compute P_3 = C * r  (O(n^2))
    Cr = matrix_vector_multiply(C, r)
    
    # 5. Compare P_2 and P_3  (O(n))
    # Note: Using '==' on lists of lists performs a deep, element-wise comparison.
    return ABr == Cr

def k_freivalds_test(A, B, C, k):
    """
    Runs Freivald's test k times to decrease error probability to <= (1/2)^k.

    Args:
        A (list[list[int]]): The n x n matrix.
        B (list[list[int]]): The n x n matrix.
        C (list[list[int]]): The n x n matrix.
        k (int): The number of iterations.

    Returns:
        bool: True if all k tests pass, False if any test fails.
    """
    for _ in range(k):
        if not freivalds_test(A, B, C):
            # If any test fails, we are 100% certain A*B != C
            return False
    # If all k tests passed, we are highly confident A*B = C
    return True