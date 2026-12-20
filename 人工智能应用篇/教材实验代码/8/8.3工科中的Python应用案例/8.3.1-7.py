# -*- coding: utf-8 -*-
"""section。P323–P324/PDF335–PDF336，代码行 1..5。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 7)
else:
    from data.abaqus_stages import RESULTS
    model.HomogeneousSolidSection(material='Material-AL', name='Section-AL', thickness=None)                                     # 创建截面
    region = part.Set(cells=part.cells[:], name= 'Set-AL')                                           # 创建包含所有元素的集合
    part.SectionAssignment(offset=0.0, offsetField='', offsetType=MIDDLE_SURFACE,
                           region=region, sectionName='Section-AL',
                           thicknessAssignment=FROM_SECTION) # 将截面分配给创建好的集合
