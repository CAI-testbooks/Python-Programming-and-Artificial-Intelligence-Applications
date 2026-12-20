import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = Path(os.environ.get("CHAPTER8_MURAL_DATA", HERE)).resolve()
RESULTS = DATA / "results"


def require_file(name):
    path = DATA / name
    if not path.is_file():
        raise FileNotFoundError(f"缺少壁画案例输入文件：{path}")
    return path


def read_image(name, flags=None):
    import cv2
    import numpy as np

    path = require_file(name)
    flags = cv2.IMREAD_COLOR if flags is None else flags
    image = cv2.imdecode(np.frombuffer(path.read_bytes(), dtype=np.uint8), flags)
    if image is None:
        raise ValueError(f"无法解码图像：{path}")
    return image


def save_image(path, image):
    import cv2

    path.parent.mkdir(parents=True, exist_ok=True)
    success, encoded = cv2.imencode(path.suffix, image)
    if not success:
        raise OSError(f"无法编码图像：{path}")
    path.write_bytes(encoded.tobytes())
