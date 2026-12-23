import cv2
import numpy as np
import mindspore as ms
from mindspore import context, Tensor
from mindspore import load_checkpoint, load_param_into_net
from mindspore.dataset.vision import transforms as T

# 通过 set_context 方法配置 MindSpore 的运行模式和硬件环境
context.set_context(mode=context.GRAPH_MODE, device_target="CPU")

print("MindSpore 版本：", ms.__version__)
print("运行模式：GRAPH_MODE，设备：CPU")
print("OpenCV 版本：", cv2.__version__)
print("可用的变换：", T.ToTensor)
