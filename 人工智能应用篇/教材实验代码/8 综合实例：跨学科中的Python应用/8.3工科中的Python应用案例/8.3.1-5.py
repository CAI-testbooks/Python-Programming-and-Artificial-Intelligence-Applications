# -*- coding: utf-8 -*-
"""part。P322–P323/PDF334–PDF335，代码行 1..15。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 5)
else:
    from data.abaqus_stages import RESULTS
    try:
        from abaqus import *
    except ImportError:
        raise ImportError("Run inside licensed Abaqus/CAE: abaqus cae noGUI=8.3.1-5.py")
    from abaqusConstants import *
    from driverUtils import *
    import os
    from caeModules import *

    executeOnCaeStartup()
    # 模型
    model = mdb.Model(name="MyModel")  # 创建模型

    # 部件
    sketch = model.ConstrainedSketch(name="sketch", sheetSize=200.0) # 创建草图画板
    sketch.rectangle(point1=(0.0, 0.0), point2=(14.0, 14.0)) # 绘制边长为14 的正方形
    part = model.Part(dimensionality=THREE_D, name='Part', type=DEFORMABLE_BODY) # 创建部件
    part.BaseSolidExtrude(depth=14.0, sketch=sketch) # 设置深度，即为14×14×14 的正方体
