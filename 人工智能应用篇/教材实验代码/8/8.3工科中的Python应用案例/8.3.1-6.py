# -*- coding: utf-8 -*-
"""material。P323/PDF335，代码行 1..5。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 6)
else:
    from data.abaqus_stages import RESULTS
    # 材料
    material = model.Material(name='Material-AL')
    material.Density(table=((2.7e-09,),))
    material.Elastic(table=((70000.0, 0.33),))
    material.Plastic(scaleStress=None, table=((35.5, 0.0),))
