import rclpy
import math
from nav_msgs.msg import Odometry
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray

from tracking_sim.errors import circle_errors


class TrackingErrorNode(Node):

    def __init__(self) -> None:
        super().__init__('tracking_error')
        self.pub = self.create_publisher(Float64MultiArray, '/tracking_error', 10)
        self.create_subscription(Odometry, '/odom', self.on_odom, 10)

    def on_odom(self, msg: Odometry) -> None:

        x = msg.pose.pose.position.x
        y = msg.pose.pose.position.y
        q = msg.pose.pose.orientation
        yaw = math.atan2(
            2.0 * (q.w * q.z + q.x * q.y),
            1.0 - 2.0 * (q.y * q.y + q.z * q.z),
        )
 
        e_y, e_psi = circle_errors(x, y, yaw)

        msg = Float64MultiArray()
        msg.data = [e_y, e_psi]
        self.pub.publish(msg)



def main(args=None):
    rclpy.init(args=args)
    node = TrackingErrorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()