import cv2                       # OpenCV：pip install opencv-python
import skimage                   # Scikit-Image：pip install scikit-image
from skimage import io, filters
from PIL import Image            # Pillow：pip install Pillow
import numpy as np               # NumPy：pip install numpy matplotlib
import matplotlib.pyplot as plt

print("OpenCV      :", cv2.__version__)
print("Scikit-Image:", skimage.__version__)
print("Pillow      :", Image.__version__ if hasattr(Image, "__version__") else "已导入")
print("NumPy       :", np.__version__)
print("Matplotlib  :", plt.matplotlib.__version__ if hasattr(plt, "matplotlib") else "已导入")
