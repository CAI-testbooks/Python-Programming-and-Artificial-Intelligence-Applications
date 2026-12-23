# -*- coding: utf-8 -*-
"""stress_strain。P328/PDF340，代码行 1..2。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(16, 19)
    state["odb"].close()
else:
    from data.abaqus_stages import RESULTS
    # 工程应力 MPa，工程应变无量纲。
    stress_data = [abs(pair[1]) / (14.0 * 14.0) for pair in xyData_RF3_sum]
    strain_data = [abs(pair[1]) / 14.0 for pair in xyData_U3]
    csv_path = os.path.join(RESULTS, 'stress_strain.csv')
    with open(csv_path, 'w') as output:
        output.write('strain,stress_mpa\n')
        for strain, stress in zip(strain_data, stress_data):
            output.write('%.12g,%.12g\n' % (strain, stress))
