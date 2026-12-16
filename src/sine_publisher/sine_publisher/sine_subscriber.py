import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class SineSubscriber(Node):

    def __init__(self) -> None:
        super().__init__('sine_subscriber')
        self.create_subscription(Float64, 'sine', self.on_msg, 10)

    def on_msg(self, msg: Float64) -> None:
        self.get_logger().info(f'{msg.data:.4f}')



def main(args=None):
    rclpy.init(args=args)
    node = SineSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()