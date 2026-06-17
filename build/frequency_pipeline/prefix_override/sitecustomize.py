import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/hanif-ubuntu/ros2_ws/install/frequency_pipeline'
