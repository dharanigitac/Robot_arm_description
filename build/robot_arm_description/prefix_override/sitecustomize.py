import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/dharani/robot_arm_ws/src/robot_arm_description/install/robot_arm_description'
