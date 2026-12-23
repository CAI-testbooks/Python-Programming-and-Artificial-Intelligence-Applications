# -*- coding: utf-8 -*-
from __future__ import print_function

import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.abspath(os.environ.get('CHAPTER8_ABAQUS_RESULTS', os.path.join(HERE, 'results')))

def execute_stage(first, last):
    # CAE 脚本的各阶段共享同一个模型和命名空间。
    state = {'__name__': 'chapter8_stage'}
    for number in range(first, last + 1):
        filename = os.path.join(HERE, '8.3.1-%d.py' % number)
        state['__file__'] = filename
        with open(filename, 'rb') as script:
            eval(compile(script.read(), filename, 'exec'), state)
    print('Completed Abaqus stage %d.' % last)
    return state
