import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE


def chinese_font():
    from matplotlib import font_manager

    override = os.environ.get("CHAPTER8_CJK_FONT")
    if override:
        path = Path(override)
        if not path.is_file():
            raise FileNotFoundError(f"CHAPTER8_CJK_FONT 文件不存在：{path}")
        return str(path)
    available = {entry.name: entry.fname for entry in font_manager.fontManager.ttflist}
    for family in (
        "Microsoft YaHei",
        "SimHei",
        "Noto Sans CJK SC",
        "Noto Sans CJK JP",
        "PingFang SC",
        "WenQuanYi Zen Hei",
    ):
        if family in available:
            return available[family]
    raise FileNotFoundError(
        "缺少中文字体。请安装微软雅黑、黑体或 Noto CJK，或用 CHAPTER8_CJK_FONT 指定字体文件。"
    )
