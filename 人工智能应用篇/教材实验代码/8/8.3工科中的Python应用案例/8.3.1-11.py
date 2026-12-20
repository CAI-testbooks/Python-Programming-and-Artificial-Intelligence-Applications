# -*- coding: utf-8 -*-
"""history。P325/PDF337，代码行 1..4。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 11)
else:
    from data.abaqus_stages import RESULTS
    model.HistoryOutputRequest(createStepName='Step-1', name='H-Output-2', numIntervals=200,
                               rebar=EXCLUDE,
                               region=model.rootAssembly.sets['Set-LOAD'],
                               sectionPoints=DEFAULT, variables=('RF3', 'U3'))

    model.fieldOutputRequests['F-Output-1'].setValues(variables=('RF', 'U'))
