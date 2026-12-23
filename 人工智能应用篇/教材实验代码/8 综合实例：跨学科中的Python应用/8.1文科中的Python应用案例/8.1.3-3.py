# -*- coding: utf-8 -*-
"""图像修复。P296–P297/PDF308–PDF309，代码行 1..26。"""

import numpy as np
import cv2
from data.mural_paths import DATA, RESULTS, read_image, save_image


def repair(image, mask, target_width=800):
    height, width = image.shape[:2]
    if mask.shape != (height, width):
        raise ValueError("掩码须与修复原图同尺寸，且坐标对应。")
    size = (target_width, max(1, round(height * target_width / width)))
    resized = cv2.resize(image, size, interpolation=cv2.INTER_AREA)
    mask = cv2.resize((mask > 0).astype(np.uint8) * 255, size, interpolation=cv2.INTER_NEAREST)
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    result = cv2.inpaint(resized, mask, 10, cv2.INPAINT_NS)
    return resized, mask, result


if __name__ == "__main__":
    image_name = "before.jpg" if (DATA / "before.jpg").is_file() else "original.jpg"
    image = read_image(image_name)
    mask_name = "mask.png" if (DATA / "mask.png").is_file() else "results/mask.png"
    mask = read_image(mask_name, cv2.IMREAD_GRAYSCALE)
    original, optimized_mask, result = repair(image, mask)
    for name, content in [
        ("repair_input.png", original),
        ("repair_mask.png", optimized_mask),
        ("inpainted.png", result),
    ]:
        save_image(RESULTS / name, content)
    print(f"输出目录：{RESULTS}")
