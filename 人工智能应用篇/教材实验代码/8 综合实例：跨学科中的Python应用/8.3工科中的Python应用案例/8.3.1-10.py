# -*- coding: utf-8 -*-
"""sets。P324/PDF336，代码行 1..2。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 10)
else:
    from data.abaqus_stages import RESULTS
    HEIGHT = 14.0
    model.rootAssembly.Set(name='Set-LOAD', faces=instance.faces.findAt(((1.0, 1.0, HEIGHT),)))
    model.rootAssembly.Set(name='Set-FIX', faces=instance.faces.findAt(((1.0, 1.0, 0.0),)))
