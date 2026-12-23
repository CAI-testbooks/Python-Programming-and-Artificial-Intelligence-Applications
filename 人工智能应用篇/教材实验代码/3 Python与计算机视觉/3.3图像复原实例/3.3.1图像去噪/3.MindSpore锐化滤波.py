import os

import cv2
import numpy as np
import matplotlib.pyplot as plt
import mindspore
from mindspore import Tensor, ops, context

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

context.set_context(mode=context.PYNATIVE_MODE, device_target="CPU")

noisy_img = cv2.imread('../images/noisy.jpg')
noisy_img_rgb = cv2.cvtColor(noisy_img, cv2.COLOR_BGR2RGB)
noisy_tensor = Tensor(noisy_img_rgb, mindspore.float32)

# 先做高斯去噪（与上一步相同）：MindSpore 2.x 已移除 ops.GaussianFilter2D，改用固定高斯核的分组卷积
def gaussian_denoise(tensor, kernel_size=5, sigma=1.5):
    axis = np.arange(kernel_size, dtype=np.float32) - (kernel_size - 1) / 2.0
    xx, yy = np.meshgrid(axis, axis)
    kernel = np.exp(-(xx ** 2 + yy ** 2) / (2.0 * sigma ** 2))
    kernel = kernel / kernel.sum()
    weight = Tensor(np.repeat(kernel[None, None], 3, axis=0), mindspore.float32)
    conv = ops.Conv2D(out_channel=3, kernel_size=kernel_size, pad_mode='pad',
                      pad=kernel_size // 2, group=3)
    out = conv(tensor.expand_dims(0).transpose((0, 3, 1, 2)), weight)
    return out.squeeze().transpose((1, 2, 0)).asnumpy().astype(np.uint8)


denoised_img = gaussian_denoise(noisy_tensor)


def sharpen_image(image):
    # 定义锐化滤波器核，用于增强图像边缘
    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)
    # 3 个通道共用同一个核，权重形状 (out_channel, in_channel/group, kH, kW)
    kernel_tensor = Tensor(np.repeat(kernel[None, None], 3, axis=0), mindspore.float32)
    # 将图像转换为 MindSpore 张量，准备应用卷积
    image_tensor = Tensor(image, mindspore.float32).expand_dims(0).transpose((0, 3, 1, 2))
    # 定义卷积操作：分组卷积，每个通道单独卷积
    conv = ops.Conv2D(out_channel=3, kernel_size=3, pad_mode="same", group=3)
    # 应用卷积操作并将结果转换回 NumPy 格式
    sharpened = conv(image_tensor, kernel_tensor)
    sharpened = sharpened.squeeze().transpose((1, 2, 0)).asnumpy().astype(np.uint8)
    return sharpened


sharpened_img = sharpen_image(denoised_img)
# 显示锐化后的图像，比较效果
plt.imshow(sharpened_img)
plt.title("Sharpened Image")
plt.axis('off')
plt.show()

print("锐化前后像素标准差：%.2f -> %.2f" % (denoised_img.std(), sharpened_img.std()))
