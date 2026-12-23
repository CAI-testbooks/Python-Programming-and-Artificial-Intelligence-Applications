# -*- coding: utf-8 -*-
"""job。P326–P327/PDF338–PDF339，代码行 1..14。"""

from __future__ import print_function

if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from data.abaqus_stages import execute_stage
    state = execute_stage(5, 15)
else:
    from data.abaqus_stages import RESULTS
    # 作业
    job = mdb.Job(atTime=None, contactPrint=OFF, description='', echoPrint=OFF,
                  explicitPrecision=SINGLE, getMemoryFromAnalysis=True, historyPrint=OFF,
                  memory=50, memoryUnits=PERCENTAGE, model='MyModel', modelPrint=OFF,
                  multiprocessingMode=DEFAULT, name='Job', nodalOutputPrecision=SINGLE,
                  numCpus=1, numDomains=1, numGPUs=0, numThreadsPerMpiProcess=1, queue=None
                  , resultsFormat=ODB, scratch='', type=ANALYSIS, userSubroutine='',
                  waitHours=0, waitMinutes=0)

    if not os.path.isdir(RESULTS):
        os.makedirs(RESULTS)
    original_dir = os.getcwd()
    os.chdir(RESULTS)
    try:
        job.writeInput()
        job.submit()
        job.waitForCompletion()
        if job.status != COMPLETED:
            raise RuntimeError("Abaqus solver did not complete: %s" % job.status)
        save_path = os.path.join(RESULTS, "MyModel.cae")
        mdb.saveAs(save_path)   # 保存模型
    finally:
        os.chdir(original_dir)
