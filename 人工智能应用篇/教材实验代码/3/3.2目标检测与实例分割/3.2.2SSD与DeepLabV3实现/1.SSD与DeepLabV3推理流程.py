import os

import cv2
import numpy as np
import mindspore as ms
from mindspore import context, Tensor
from mindspore import load_checkpoint, load_param_into_net
from mindspore.dataset.vision import transforms as T

context.set_context(mode=context.GRAPH_MODE, device_target="CPU")

# 让相对路径以本文件所在目录为准
BASE = os.path.dirname(os.path.abspath(__file__))
# OpenCV 在 Windows 下读不了含中文的绝对路径，切到本目录后用相对路径读取素材
os.chdir(BASE)

# ---------------- 1）加载模型 ----------------
ssd_model_path = os.path.join(BASE, 'ssd_checkpoint.ckpt')            # ★ 替换为实际路径
deeplab_model_path = os.path.join(BASE, 'deeplab_checkpoint.ckpt')    # ★ 替换为实际路径

# 教材写法（MindSpore 中不存在该接口，保留仅为对照）：
# ssd_model = ms.load_model(ssd_model_path)
# ssd_model.set_train(False)

# 正确写法应类似下面两步，其中 build_ssd() / build_deeplabv3() 需自行实现：
# ssd_model = build_ssd(num_classes=81)                 # ★ 网络结构
# load_param_into_net(ssd_model, load_checkpoint(ssd_model_path))
# ssd_model.set_train(False)
#
# deeplab_model = build_deeplabv3(num_classes=21)       # ★ 网络结构
# load_param_into_net(deeplab_model, load_checkpoint(deeplab_model_path))
# deeplab_model.set_train(False)

# ---------------- 2）图像预处理 ----------------
img_path = os.path.join('images', 'scene_demo.jpg')                   # ★ 替换为图像路径
img = cv2.imread(img_path)
if img is None:
    raise FileNotFoundError("找不到示例图片：" + img_path)
# 将图像从 BGR 转换为 RGB 格式
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
transform = T.ToTensor()
img_tensor = Tensor(transform(img_rgb), ms.float32).expand_dims(0)    # 转为张量并加 batch 维
print("输入张量形状：", img_tensor.shape)

# ---------------- 3）目标检测 ----------------
# 调用 SSD 模型对输入图像进行推理
# ssd_results = ssd_model(img_tensor)          # ★ 需先完成第 1 步的模型构建
# 教材随后用示例值代替真实推理结果，便于讲解后续绘图：
boxes = np.array([[10, 10, 50, 50]])          # 示例值
scores = np.array([0.9])
classes = np.array([1])

# ---------------- 4）图像分割 ----------------
# deeplab_results = deeplab_model(img_tensor)  # ★ 需先完成第 1 步的模型构建
# seg_mask = np.argmax(deeplab_results.asnumpy(), axis=1)[0]           # 获取分割掩膜
# seg_colormap = cv2.applyColorMap((seg_mask * 15).astype('uint8'), cv2.COLORMAP_JET)
# overlayed_img = cv2.addWeighted(img, 0.7, seg_colormap, 0.3, 0)       # 叠加到原图

print("流程示意结束：完成模型构建后，取消上面带 ★ 语句的注释即可继续。")
