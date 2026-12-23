import os

import cv2
import matplotlib.pyplot as plt
import mindspore as ms
import mindspore.nn as nn
import numpy as np
from mindspore import Tensor, context

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

context.set_context(mode=context.GRAPH_MODE, device_target="CPU")   # 设置运行模式


# 步骤 2：定义 FFA-Net 模型结构
class FFANet(nn.Cell):
    def __init__(self):
        super(FFANet, self).__init__()
        # 定义编码器部分，包含两个卷积层和激活函数，用于提取图像特征
        self.encoder = nn.SequentialCell([
            nn.Conv2d(3, 64, kernel_size=3, stride=1, pad_mode='pad', padding=1),
            nn.ReLU(),
            nn.Conv2d(64, 64, kernel_size=3, stride=1, pad_mode='pad', padding=1),
            nn.ReLU(),
        ])
        # 定义解码器部分，用于将提取的特征转换为去雾后的图像
        self.decoder = nn.SequentialCell([
            nn.Conv2d(64, 3, kernel_size=3, stride=1, pad_mode='pad', padding=1),
            nn.ReLU(),
        ])

    # 实现模型的前向传播函数，将输入图像依次通过编码器和解码器
    def construct(self, x):
        x = self.encoder(x)
        x = self.decoder(x)
        return x


# 步骤 3：加载预训练模型
def load_model(model_path):
    # 实例化 FFA-Net 模型
    model = FFANet()
    # 加载模型参数并将其导入网络中
    if os.path.exists(model_path):
        param_dict = ms.load_checkpoint(model_path)
        ms.load_param_into_net(model, param_dict)
    else:
        print("未找到预训练权重 %s，改用随机初始化权重演示推理流程（输出无实际去雾效果）" % model_path)
    model.set_train(False)          # 设置为推理模式
    return model


# 步骤 4：图像去雾函数
def dehaze_image(model, image):
    # 将输入图像从 BGR 格式转换为 RGB 格式
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)      # 转为 RGB
    # 对图像进行归一化处理
    image = image / 255.0                               # 归一化
    # 将图像转换为 MindSpore 张量格式
    image = Tensor(image.transpose(2, 0, 1)[np.newaxis, :], ms.float32)   # 转为张量
    # 通过模型进行推理，并将输出转换回 NumPy 格式
    output = model(image)
    output = output.asnumpy().squeeze(0).transpose(1, 2, 0)   # 转为 NumPy
    return np.clip(output * 255, 0, 255).astype(np.uint8)      # 反归一化


# 步骤 5：主函数
def main():
    model_path = "ffa_net.ckpt"                     # 替换为预训练权重文件路径
    model = load_model(model_path)
    hazy_image_path = "../images/hazy.jpg"          # 有雾图像路径
    hazy_image = cv2.imread(hazy_image_path)
    if hazy_image is None:
        raise FileNotFoundError("找不到 " + hazy_image_path)
    restored_image = dehaze_image(model, hazy_image)

    plt.figure(figsize=(12, 6))
    plt.subplot(1, 2, 1)
    plt.imshow(cv2.cvtColor(hazy_image, cv2.COLOR_BGR2RGB))
    plt.title("Hazy Image")
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.imshow(restored_image)
    plt.title("Restored Image")
    plt.axis('off')
    plt.show()


if __name__ == "__main__":
    main()
