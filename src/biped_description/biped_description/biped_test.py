import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class BipedTest(Node):

    def __init__(self):
        super().__init__('biped_test')

        self.publisher = self.create_publisher(
            Float64,
            '/joint_angle',
            10
        )

        self.timer = self.create_timer(
            1.0,
            self.timer_callback
        )

        self.angle = 25.0
        self.direction = 1

    def timer_callback(self):
        msg = Float64()
        msg.data = self.angle

        self.publisher.publish(msg)

        self.get_logger().info(
            f'Ángulo de rodilla: {self.angle:.1f} grados'
        )

        self.angle += 5.0 * self.direction

        if self.angle >= 45.0:
            self.direction = -1
        if self.angle <= 25.0:
            self.direction = 1

def main(args=None):
    rclpy.init(args=args)

    node = BipedTest()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

