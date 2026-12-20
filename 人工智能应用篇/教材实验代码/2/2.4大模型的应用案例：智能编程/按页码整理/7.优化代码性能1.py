# 原始矩阵乘积实现
def matrix_multiply(A, B):
    """
    计算矩阵A和矩阵B的乘积
    :param A: m×n的矩阵
    :param B: n×p的矩阵
    :return: m×p的结果矩阵
    """
    m, n = len(A), len(A[0])
    p = len(B[0])
    result = [[0] * p for _ in range(m)]

    for i in range(m):
        for j in range(p):
            for k in range(n):
                result[i][j] += A[i][k] * B[k][j]

    return result
