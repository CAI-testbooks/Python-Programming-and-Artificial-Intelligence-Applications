# -*- coding: utf-8 -*-
"""contact_property。P325/PDF337，代码行 1..7。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 12)
else:
    from data.abaqus_stages import RESULTS
    int_prop = model.ContactProperty('IntProp')
    int_prop.TangentialBehavior(dependencies=0, directionality=ISOTROPIC, elasticSlipStiffness=None,
                                formulation=PENALTY, fraction=0.005, maximumElasticSlip=FRACTION,
                                pressureDependency=OFF, shearStressLimit=None, slipRateDependency=OFF,
                                table=((0.1,),), temperatureDependency=OFF)
    int_prop.NormalBehavior(allowSeparation=ON, constraintEnforcementMethod=DEFAULT,
                            pressureOverclosure=HARD)
