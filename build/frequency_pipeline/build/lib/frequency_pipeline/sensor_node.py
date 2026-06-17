import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
import random

# hello world
# hello world from GNU nano 7.2

class FFTSensorNode(Node):
    def __init__(self):
        super().__init__('fft_sensor_node')
        self.publisher_ = self.create_publisher(Float32MultiArray, 'fft_spectrum', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('64-point FFT Sensor Initialized.')

    def timer_callback(self):
        msg = Float32MultiArray()
        msg.data = [random.uniform(0.0, 10.0) for _ in range(64)]
        self.publisher_.publish(msg)
        self.get_logger().info('Published new frequency frame.')

def main(args=None):
    rclpy.init(args=args)
    node = FFTSensorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()

