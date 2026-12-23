# -*- coding: utf-8 -*-
"""extract_xy。P327/PDF339，代码行 1..14。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(16, 17)
    state["odb"].close()
else:
    from data.abaqus_stages import RESULTS
    # 从装配体端面集合逐帧提取节点反力和位移。
    load_nodes = odb.rootAssembly.nodeSets['SET-LOAD']
    node_results = []
    for frame in odb.steps['Step-1'].frames:
        force = frame.fieldOutputs['RF'].getSubset(region=load_nodes, position=NODAL)
        displacement = frame.fieldOutputs['U'].getSubset(region=load_nodes, position=NODAL)
        if not force.values or not displacement.values:
            raise ValueError('No RF/U nodal values on SET-LOAD at time %s.' % frame.frameValue)
        node_results.append((frame.frameValue,
                             [value.data[2] for value in force.values],
                             [value.data[2] for value in displacement.values]))
