import math
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class SinePublisher(Node):

    def __init__(self) -> None:
        super().__init__('sine_publisher')
        self.pub = self.create_publisher(Float64, 'sine', 10)
        self.t0 = self.get_clock().now()
        self.create_timer(0.1, self.on_timer)

    def on_timer(self) -> None:
        t = self.get_clock().now() - self.t0
        #纳秒转秒
        t_sec = t.nanoseconds * 1e-9
        value = math.sin(2 * math.pi * 0.5 * t_sec)
        msg = Float64()
        msg.data = value
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = SinePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()