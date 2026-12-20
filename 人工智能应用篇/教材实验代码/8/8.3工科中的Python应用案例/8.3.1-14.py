# -*- coding: utf-8 -*-
"""mesh。P326/PDF338，代码行 1..3。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 14)
else:
    from data.abaqus_stages import RESULTS
    model.rootAssembly.seedPartInstance(deviationFactor=0.1, minSizeFactor=0.1,
                                        regions=(model.rootAssembly.instances ['Part-1'],), size=0.7)
    model.rootAssembly.generateMesh(regions=(model.rootAssembly.instances['Part-1'],))
