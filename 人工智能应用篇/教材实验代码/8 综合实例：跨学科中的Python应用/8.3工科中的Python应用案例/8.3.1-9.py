# -*- coding: utf-8 -*-
"""step。P324/PDF336，代码行 1..1。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 9)
else:
    from data.abaqus_stages import RESULTS
    model.StaticStep(initialInc=0.01, maxNumInc=1000000, minInc=1e-07, name='Step-1', nlgeom=ON, previous='Initial')
