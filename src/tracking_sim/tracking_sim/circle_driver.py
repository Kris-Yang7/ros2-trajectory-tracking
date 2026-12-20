import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node


class CircleDriver(Node):

    def __init__(self) -> None:
        super().__init__('circle_driver')
        # 创建发布者：话题 /cmd_vel，消息类型 Twist，队列长度 10
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        # 定时器：0.1s 触发一次 on_timer 回调
        self.create_timer(0.1, self.on_timer)

    def on_timer(self) -> None:
        msg = Twist()
        msg.linear.x = 0.2
        msg.angular.z = 0.4
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = CircleDriver()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()