import os

import cv2
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)                        # 保证相对路径能找到素材

img = cv2.imread('images/scene_demo.jpg')
if img is None:
    raise FileNotFoundError("找不到 images/scene_demo.jpg，请确认素材是否完整")

# 教材中的示例检测结果（真实使用时由 SSD 模型输出）
boxes = np.array([[95, 262, 288, 372],      # 房子
                  [290, 225, 390, 385],     # 树
                  [374, 274, 486, 386]],    # 球
                 dtype=np.float32)
scores = np.array([0.98, 0.92, 0.96])
classes = np.array([1, 2, 3])

# 用示例掩膜模拟 DeepLabV3 的分割结果：把房子区域标为红色
seg_mask = np.zeros(img.shape[:2], dtype=np.uint8)
polygon = np.array([[72, 262], [180, 186], [288, 262], [288, 372], [95, 372]], np.int32)
cv2.fillPoly(seg_mask, [polygon], 255)

# 说明：教材直接对整幅掩膜做 applyColorMap，背景（值为 0）也会被染成蓝色；
#      这里只把掩膜内的像素着色，背景保持原样，更接近教材图 3.8 的效果。
colored_mask = cv2.applyColorMap(seg_mask, cv2.COLORMAP_JET)
seg_colormap = np.zeros_like(img)
seg_colormap[seg_mask > 0] = colored_mask[seg_mask > 0]
overlayed_img = cv2.addWeighted(img, 0.7, seg_colormap, 0.3, 0)

# 过滤低置信度目标并绘制
for box, score, cls in zip(boxes, scores, classes):
    if score > 0.5:                                  # 过滤低置信度
        x1, y1, x2, y2 = map(int, box)
        cv2.rectangle(overlayed_img, (x1, y1), (x2, y2), (255, 0, 0), 2)   # 绘制边界框
        cv2.putText(overlayed_img, f'Class {int(cls)}: {score:.2f}', (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)

# 显示生成的检测与分割图像
cv2.imshow('SSD Detection and DeepLabV3 Segmentation', overlayed_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 补充：把结果保存下来，便于写报告（教材未保存）
cv2.imwrite('detection_result.jpg', overlayed_img)
print("已保存检测结果：detection_result.jpg")
