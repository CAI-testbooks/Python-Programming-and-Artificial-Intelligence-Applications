"""按教材编号载入同一节的脚本，保留其直接运行入口。"""

from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

SECTION_DIR = Path(__file__).resolve().parent.parent


@lru_cache(maxsize=None)
def load_block(number):
    path = SECTION_DIR / (number + ".py")
    module_name = "_chapter8_" + number.replace(".", "_").replace("-", "_")
    spec = spec_from_file_location(module_name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
