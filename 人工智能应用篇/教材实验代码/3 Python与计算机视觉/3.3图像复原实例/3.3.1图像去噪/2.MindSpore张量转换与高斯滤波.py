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

# PyNative 模式便于逐步查看张量结果
context.set_context(mode=context.PYNATIVE_MODE, device_target="CPU")

noisy_img = cv2.imread('../images/noisy.jpg')
noisy_img_rgb = cv2.cvtColor(noisy_img, cv2.COLOR_BGR2RGB)

# 将 RGB 图像转换为 MindSpore 张量格式
noisy_tensor = Tensor(noisy_img_rgb, mindspore.float32)


# 定义高斯滤波函数
def gaussian_blur(tensor, kernel_size=5, sigma=1.5):
    # MindSpore 2.x 已移除 ops.GaussianFilter2D，这里用固定高斯核的分组卷积实现
    axis = np.arange(kernel_size, dtype=np.float32) - (kernel_size - 1) / 2.0
    xx, yy = np.meshgrid(axis, axis)
    kernel = np.exp(-(xx ** 2 + yy ** 2) / (2.0 * sigma ** 2))
    kernel = kernel / kernel.sum()
    # 三个通道共用同一个核，权重形状为 (out_channel, in_channel/group, kH, kW)
    weight = Tensor(np.repeat(kernel[None, None], 3, axis=0), mindspore.float32)
    gaussian_filter = ops.Conv2D(out_channel=3, kernel_size=kernel_size, pad_mode='pad',
                                 pad=kernel_size // 2, group=3)
    # 将图像张量维度调整为 [batch, channels, height, width] 格式，适配卷积操作
    tensor = tensor.expand_dims(0).transpose((0, 3, 1, 2))
    # 应用高斯滤波器，执行去噪处理
    blurred = gaussian_filter(tensor, weight)
    # 将结果转换回 NumPy 格式以便可视化
    blurred = blurred.squeeze().transpose((1, 2, 0))
    return blurred.asnumpy().astype(np.uint8)


denoised_img = gaussian_blur(noisy_tensor)
# 显示去噪后的图像，比较效果
plt.imshow(denoised_img)
plt.title("Denoised Image")
plt.axis('off')
plt.show()

print("去噪前后像素均值：%.2f -> %.2f" % (noisy_img_rgb.mean(), denoised_img.mean()))
