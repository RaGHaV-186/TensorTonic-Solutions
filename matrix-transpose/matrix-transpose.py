import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    # Write code here
    A = np.array(A)
    
    rows = A.shape[1]
    cols = A.shape[0]

    transposed = np.zeros((rows,cols))

    for i in range(len(A)):
        for j in range(len(A[0])):
            transposed[j][i] = A[i][j]

    return transposed
