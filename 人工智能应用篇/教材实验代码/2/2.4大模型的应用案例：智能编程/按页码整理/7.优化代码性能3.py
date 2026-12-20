import time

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


# 测试
# 生成较大的随机矩阵
import random
matrix_size = 500
A_large = [[random.randint(1, 10) for _ in range(matrix_size)] for _ in range(matrix_size)]
B_large = [[random.randint(1, 10) for _ in range(matrix_size)] for _ in range(matrix_size)]

# 测试原始实现时间
start = time.time()
matrix_multiply(A_large, B_large)
end = time.time()
print(f"原始实现运行时间：{end - start:.2f} 秒")

# 测试优化实现时间
start = time.time()
matrix_multiply_optimized(A_large, B_large)
end = time.time()
print(f"优化实现运行时间：{end - start:.2f} 秒")
