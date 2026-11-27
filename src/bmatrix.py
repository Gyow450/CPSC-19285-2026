import numpy as np
import pandas as pd
from numpy.typing import NDArray

class B_matrix(np.ndarray):
    """相关矩阵类"""
    def __new__(cls, data:None|NDArray[np.float64]|list[list[float]] = None)->"B_matrix":
        obj = np.ones((5,5),dtype=np.float64).view(cls)

        if data is not None:
            arr = np.asarray(data, dtype=np.float64)
            if arr.shape != (5, 5):
                raise ValueError(f"优先度矩阵要求 shape=(5,5)，收到 {arr.shape}")
            # 以上三角（不含对角线）为准，强制下三角为倒数
            for i in range(5):
                for j in range(i + 1, 5):
                    v = float(arr[i, j])
                    if v == 0:
                        raise ZeroDivisionError(f"({i},{j}) 不能为 0，否则倒数无意义")
                    np.ndarray.__setitem__(obj, (i, j), v)
                    np.ndarray.__setitem__(obj, (j, i), 1.0 / v)
        return obj


def main():
    # 测试
    # data = np.ones((5,5),dtype=np.float64)
    data = np.array([
        [1,     2,      3,      5,      3],
        [0,     1,      4,      3,      2],
        [0,     0,      1,      2,      1/2],
        [0,     0,      0,      1,      1/3],
        [0,     0,      0,      0,      1]
    ],dtype=np.float64)
    b_matrix = B_matrix(data)
    eigenvalues:NDArray[np.float64]= np.linalg.eig(b_matrix).eigenvalues
    eigenvectors:NDArray[np.float64]= np.linalg.eig(b_matrix).eigenvectors

    # 最大特征值（理论上应为实数，取 real 去掉浮点虚部噪声）
    idx = np.argmax(eigenvalues.real)
    lambda_max = eigenvalues[idx].real

    CI = (lambda_max - 5) / (5 - 1)
    CR = CI / 1.12  # 随机一致性指标 RI=1.12（n=5）
    if CR < 0.1:
        print("一致性检验通过，CR=", CR)
        # 对应特征向量（权向量），取实部并归一化
        w = eigenvectors[:, idx].real
        w = np.abs(w)          # 保证为正（数值误差可能给某个分量加负号）
        w = w / w.sum()

        print("最大特征值:", lambda_max)
        print("权向量:", w)   # 各元素之和为 1
        # print("残差验证:", b_matrix @ w - lambda_max * w)  # 残差验证
    else:
        print("一致性检验不通过，CR=", CR)

if __name__ == "__main__":
    main()