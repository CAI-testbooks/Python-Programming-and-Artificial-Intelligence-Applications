from pathlib import Path

DATA = Path(__file__).resolve().parent


def require_data(name):
    path = DATA / name
    if not path.is_file():
        raise FileNotFoundError(f"缺少序列案例数据：{path}")
    return path
