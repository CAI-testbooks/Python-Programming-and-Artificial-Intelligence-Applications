# -*- coding: utf-8 -*-
"""assembly。P324/PDF336，代码行 1..3。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 8)
else:
    from data.abaqus_stages import RESULTS
    model.rootAssembly.DatumCsysByDefault(CARTESIAN) # 设置默认的坐标系为笛卡儿坐标系
    instance = model.rootAssembly.Instance(dependent=OFF, name='Part-1', part=part) # 在装配体中创建一个独立实例
    model.rootAssembly.regenerate()  # 重新生成装配体，更新实例的位置和方向
