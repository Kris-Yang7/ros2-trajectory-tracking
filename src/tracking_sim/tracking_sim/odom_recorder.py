import csv
from pathlib import Path

import math
import rclpy
from nav_msgs.msg import Odometry
from rclpy.node import Node


class OdomRecorder(Node):

    def __init__(self) -> None:
        super().__init__('odom_recorder')
        self.csv_path = Path('data') / 'odom_log.csv'
        self.csv_path.parent.mkdir(parents=True, exist_ok=True)
        self.file = open(self.csv_path, 'w', newline='')
        self.writer = csv.writer(self.file)
        self.writer.writerow(['t', 'x', 'y', 'yaw'])
        self.file.flush()
        self.create_subscription(Odometry, '/odom', self.on_odom, 10)

    def on_odom(self, msg: Odometry) -> None:
        stamp = msg.header.stamp
        t = stamp.sec + stamp.nanosec * 1e-9
        x = msg.pose.pose.position.x
        y = msg.pose.pose.position.y
        q = msg.pose.pose.orientation
        yaw = math.atan2(
            2.0 * (q.w * q.z + q.x * q.y),
            1.0 - 2.0 * (q.y * q.y + q.z * q.z),
        )
        self.writer.writerow([t, x, y, yaw])
        self.file.flush()


def main(args=None):
    rclpy.init(args=args)
    node = OdomRecorder()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()
    node.file.close()


if __name__ == '__main__':
    main()