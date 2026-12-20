import os

import cv2
import numpy as np
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

noisy_img = cv2.imread('../images/noisy.jpg')
noisy_img_rgb = cv2.cvtColor(noisy_img, cv2.COLOR_BGR2RGB)

# 高斯滤波去噪（对应教材的 gaussian_blur 函数）
denoised_img = cv2.GaussianBlur(noisy_img_rgb, (5, 5), 1.5)

# 锐化滤波（对应教材的 sharpen_image 函数）
kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)
sharpened_img = cv2.filter2D(denoised_img, -1, kernel)

plt.figure(figsize=(12, 4))
for i, (title, image) in enumerate(
        [("噪声图像", noisy_img_rgb), ("高斯滤波去噪", denoised_img), ("锐化滤波", sharpened_img)]):
    plt.subplot(1, 3, i + 1)
    plt.imshow(image)
    plt.title(title)
    plt.axis('off')
plt.tight_layout()
plt.show()

# 补充：保存对比图，便于写实验报告
cv2.imwrite('result_denoise_sharpen.jpg',
            cv2.cvtColor(np.hstack([noisy_img_rgb, denoised_img, sharpened_img]), cv2.COLOR_RGB2BGR))
print("已保存对比图：result_denoise_sharpen.jpg")
