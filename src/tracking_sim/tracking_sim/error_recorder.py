import csv
from pathlib import Path

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray


class ErrorRecorder(Node):

    def __init__(self) -> None:
        super().__init__('error_recorder')
        self.csv_path = Path('data') / 'error_log.csv'
        self.csv_path.parent.mkdir(parents=True, exist_ok=True)
        self.file = open(self.csv_path, 'w', newline='')
        self.writer = csv.writer(self.file)
        self.writer.writerow(['t', 'e_y', 'e_psi'])
        self.file.flush()
        self.create_subscription(
            Float64MultiArray, '/tracking_error', self.on_error, 10)

    def on_error(self, msg: Float64MultiArray) -> None:
        # 防御：如果 data 不足 2 个元素就直接返回
        if len(msg.data) < 2:
            return
        #节点当前时间，单位秒
        t = self.get_clock().now().nanoseconds * 1e-9  

        e_y = msg.data[0]
        e_psi = msg.data[1]

        self.writer.writerow([t, e_y, e_psi])
        self.file.flush()



def main(args=None):
    rclpy.init(args=args)
    node = ErrorRecorder()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()
    node.file.close()


if __name__ == '__main__':
    main()