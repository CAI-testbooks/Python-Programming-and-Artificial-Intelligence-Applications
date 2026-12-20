import os

import cv2
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)                                  # 保证相对路径能找到素材

# 中文显示设置（教材前文讲过，这里补上，避免标题乱码）
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 设置图像路径，读取带有噪声的图片
img_path = '../images/noisy.jpg'
# 使用 OpenCV 读取图像
noisy_img = cv2.imread(img_path)
if noisy_img is None:
    raise FileNotFoundError("找不到 " + img_path + "，请在 3.3.1图像去噪 目录下运行")
# 将 BGR 图像转换为 RGB 格式以适配 Matplotlib
noisy_img_rgb = cv2.cvtColor(noisy_img, cv2.COLOR_BGR2RGB)

# 显示噪声图像以观察其特性
plt.imshow(noisy_img_rgb)
plt.title("Noisy Image")
plt.axis('off')
plt.show()

print("图像尺寸：", noisy_img_rgb.shape)
