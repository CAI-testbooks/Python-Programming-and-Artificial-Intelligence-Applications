# 使用NumPy优化矩阵乘积
import numpy as np

def matrix_multiply_optimized(A, B):
    """
    使用NumPy进行矩阵乘积计算。
    :param A: m×n的矩阵
    :param B: n×p的矩阵
    :return: m×p的结果矩阵
    """
    A_np = np.array(A)
    B_np = np.array(B)
    result = np.dot(A_np, B_np)
    return result.tolist()
