import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

class SpectrumAnalyzerNode(Node):
	def __init__(self):
		super().__init__('spectrum_analyzer_node')
		self.subscription = self.create_subscription(
			Float32MultiArray,
			'fft_spectrum',
			self.listener_callback,
			10)

	def listener_callback(self, msg):
		if not msg.data:
			return
		peak_magnitude = max(msg.data)
		peak_index = msg.data.index(peak_magnitude)
		self.get_logger().info(f'Peak detected -> Magnitude : {peak_magnitude:.2f} at Bin: {peak_index}')

def main(args = None):
	rclpy.init(args = args)
	node = SpectrumAnalyzerNode()
	rclpy.spin(node)
	node.destroy_node()
	rclpy.shutdown()

if __name__ == '__main__':
	main()
