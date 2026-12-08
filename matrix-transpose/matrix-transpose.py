import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    row = len(A)
    col = len(A[0])
    trans_mat=np.zeros((col,row))

    for j in range(col):
        for i in range(row):
            trans_mat[j][i] = A[i][j]

    return trans_mat
            
