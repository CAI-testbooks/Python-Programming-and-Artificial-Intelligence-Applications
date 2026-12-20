# -*- coding: utf-8 -*-
"""图像预处理。P293–P294/PDF305–PDF306，代码行 1..23。"""

import cv2
from data.mural_paths import read_image, RESULTS, save_image


def preprocess(image):
    denoised = cv2.GaussianBlur(image, (5, 5), 0)
    gray = cv2.cvtColor(denoised, cv2.COLOR_BGR2GRAY)
    equalized = cv2.equalizeHist(gray)
    return denoised, equalized


if __name__ == "__main__":
    denoised, equalized = preprocess(read_image("image_0167.jpg"))
    save_image(RESULTS / "denoised.png", denoised)
    save_image(RESULTS / "equalized.png", equalized)
    print(f"输出目录：{RESULTS}")
