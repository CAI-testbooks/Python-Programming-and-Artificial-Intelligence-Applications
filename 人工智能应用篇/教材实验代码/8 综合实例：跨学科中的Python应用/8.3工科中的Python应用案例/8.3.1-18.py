# -*- coding: utf-8 -*-
"""combine_xy。P327/PDF339，代码行 1..4。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(16, 18)
    state["odb"].close()
else:
    from data.abaqus_stages import RESULTS
    # 对每帧反力求和；同一端面施加相同位移，读取第一节点的位移。
    xyData_RF3_sum = [(time, sum(forces)) for time, forces, _ in node_results]
    xyData_U3 = [(time, displacements[0]) for time, _, displacements in node_results]
