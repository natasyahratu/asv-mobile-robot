import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/tasyaratu/Downloads/asv_mobile_robot-reinforcement-learning-conventional/install/asv-reinforcement-learning'
