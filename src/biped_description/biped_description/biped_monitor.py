import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class BipedMonitor(Node):

    def __init__(self):
        super().__init__('biped_monitor')

        self.q_ref = 40.0

        self.subscription = self.create_subscription(
            Float64,
            '/joint_angle',
            self.angle_callback,
            10
        )

    def angle_callback(self, msg):
        q = msg.data
        error = self.q_ref - q
        self.get_logger().info(
            f'Ángulo recibido: {q:.1f} | Referencia: {self.q_ref:.1f} | Error:{error:.1f}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = BipedMonitor()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
