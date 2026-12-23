import os

import cv2
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)


def calculate_psnr(reference, restored):
    mse = np.mean((reference - restored) ** 2)
    return 20 * np.log10(255.0 / np.sqrt(mse)) if mse > 0 else float('inf')


def calculate_mse(reference, restored):
    return np.mean((reference - restored) ** 2)


def calculate_color_fidelity(reference, restored):
    color_difference = np.sum(np.abs(restored - reference))
    total_color = np.sum(reference)
    return max(0, 1 - (color_difference / total_color))


if __name__ == '__main__':
    # 参考图像与待评价图像都以 float 计算，避免 uint8 相减溢出
    reference = cv2.imread('../images/clean.jpg').astype(np.float64)
    noisy = cv2.imread('../images/noisy.jpg').astype(np.float64)
    denoised = cv2.GaussianBlur(noisy, (5, 5), 1.5)

    for name, image in [("带噪声图像", noisy), ("高斯滤波后", denoised)]:
        print(f"—— {name} ——")
        print("PSNR: %.2f dB" % calculate_psnr(reference, image))
        print("MSE : %.2f" % calculate_mse(reference, image))
        print("Color Fidelity: %.4f" % calculate_color_fidelity(reference, image))
