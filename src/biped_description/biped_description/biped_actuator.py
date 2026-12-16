import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class BipedActuator(Node):

    def __init__(self):
        super().__init__('biped_actuator')

        # Posición actual de la articulación
        self.q = 0.0

        # Factor de respuesta del actuador
        self.alpha = 0.1

        # Último comando recibido
        self.control = 0.0

        # Recibe el comando del controlador
        self.subscription = self.create_subscription(
            Float64,
            '/control_effort',
            self.control_callback,
            10
        )

        # Publica la posición de la articulación
        self.publisher = self.create_publisher(
            Float64,
            '/joint_angle',
            10
        )

        # Actualiza la posición cada 0.1 s
        self.timer = self.create_timer(
            0.1,
            self.update_position
        )

    def control_callback(self, msg):

        self.control = msg.data

    def update_position(self):

        # Modelo simple del actuador

        disturbance = -5.0

        self.q += self.alpha *( self.control + disturbance)

        # Crear mensaje
        msg = Float64()
        msg.data = self.q

        # Publicar posición
        self.publisher.publish(msg)

        self.get_logger().info(
            f'Posición: {self.q:.2f}° | Control: {self.control:.2f}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = BipedActuator()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
