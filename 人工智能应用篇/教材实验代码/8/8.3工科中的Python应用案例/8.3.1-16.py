# -*- coding: utf-8 -*-
"""open_odb。P327/PDF339，代码行 1..9。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(16, 16)
    state["odb"].close()
else:
    from data.abaqus_stages import RESULTS
    import os
    try:
        import visualization
        from abaqus import session
        from abaqusConstants import NODAL
    except ImportError:
        raise ImportError("Run inside licensed Abaqus/CAE: abaqus cae noGUI=8.3.1-19.py")

    odb_file = os.path.join(RESULTS, 'Job.odb')
    if not os.path.isfile(odb_file):
        raise IOError('Missing %s. Run 8.3.1-15.py first.' % odb_file)
    odb = session.openOdb(name=odb_file)
