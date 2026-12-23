# -*- coding: utf-8 -*-
"""boundary。P325–P326/PDF337–PDF338，代码行 1..7。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 13)
else:
    from data.abaqus_stages import RESULTS
    model.EncastreBC(createStepName='Initial', localCsys=None,
                     name='BC-1', region=model.rootAssembly.sets['Set-FIX'])
    model.SmoothStepAmplitude(data=((0.0, 0.0), (1.0, 1.0)), name='Amp', timeSpan=STEP)
    model.DisplacementBC(amplitude="Amp", createStepName='Step-1',
                         distributionType=UNIFORM, fieldName='', fixed=OFF, localCsys=None, name='BC-2',
                         region=model.rootAssembly.sets['Set-LOAD'],
                         u1=0.0, u2=0.0, u3=-11.0, ur1=0.0, ur2=0.0, ur3=0.0)
