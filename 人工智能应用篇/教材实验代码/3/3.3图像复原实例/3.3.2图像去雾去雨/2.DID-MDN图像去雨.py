import os

import cv2
import matplotlib.pyplot as plt
import mindspore as ms
import mindspore.nn as nn
import numpy as np
from mindspore import Tensor, context

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

# 设置运行模式
context.set_context(mode=context.GRAPH_MODE, device_target="CPU")   # 可选择 "CPU" 或 "GPU"


# 步骤 2：定义去雨网络（DID-MDN 模型）
class DIDMDN(nn.Cell):
    def __init__(self):
        super(DIDMDN, self).__init__()
        # 定义编码器部分，包括两个卷积层和激活函数，用于特征提取
        self.encoder = nn.SequentialCell([
            nn.Conv2d(3, 64, kernel_size=3, pad_mode='pad', padding=1),
            nn.ReLU(),
            nn.Conv2d(64, 128, kernel_size=3, pad_mode='pad', padding=1),
            nn.ReLU(),
        ])
        # 定义解码器部分，包括两个卷积层和 Sigmoid 函数，用于生成去雨后的图像
        self.decoder = nn.SequentialCell([
            nn.Conv2d(128, 64, kernel_size=3, pad_mode='pad', padding=1),
            nn.ReLU(),
            nn.Conv2d(64, 3, kernel_size=3, pad_mode='pad', padding=1),
            nn.Sigmoid(),
        ])

    # 实现模型的前向传播函数，将输入依次通过编码器和解码器
    def construct(self, x):
        x = self.encoder(x)
        x = self.decoder(x)
        return x


# 步骤 3：加载预训练模型
def load_model(model_path):
    model = DIDMDN()
    if os.path.exists(model_path):
        param_dict = ms.load_checkpoint(model_path)
        ms.load_param_into_net(model, param_dict)
    else:
        print("未找到预训练权重 %s，改用随机初始化权重演示推理流程（输出无实际去雨效果）" % model_path)
    model.set_train(False)          # 设置为推理模式
    return model


# 步骤 4：图像去雨函数
def remove_rain(model, image):
    # 将输入图像从 BGR 转为 RGB 格式，并进行归一化处理
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)      # 转为 RGB
    image = image / 255.0                               # 归一化
    # 将图像转换为 MindSpore 的张量格式，适配模型输入
    image_tensor = Tensor(image.transpose(2, 0, 1)[np.newaxis, :], ms.float32)

    # 通过模型推理生成去雨后的图像，并将结果转换回 NumPy 格式
    output = model(image_tensor)
    output = output.asnumpy().squeeze(0).transpose(1, 2, 0)   # 转为 NumPy
    output = np.clip(output * 255, 0, 255).astype(np.uint8)   # 去归一化
    return output


# 步骤 5：主函数
def main():
    # 加载预训练模型
    model_path = "did-mdn.ckpt"                     # 替换为实际的预训练模型路径
    model = load_model(model_path)

    # 加载有雨图像
    rainy_image_path = "../images/rainy.jpg"        # 有雨图像路径
    rainy_image = cv2.imread(rainy_image_path)
    if rainy_image is None:
        raise FileNotFoundError("找不到 " + rainy_image_path)

    # 去雨处理
    clean_image = remove_rain(model, rainy_image)

    # 显示结果
    plt.figure(figsize=(12, 6))
    plt.subplot(1, 2, 1)
    plt.imshow(cv2.cvtColor(rainy_image, cv2.COLOR_BGR2RGB))
    plt.title("Rainy Image")
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.imshow(clean_image)
    plt.title("Clean Image (No Rain)")
    plt.axis('off')
    plt.show()


if __name__ == "__main__":
    main()
