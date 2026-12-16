import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class BipedController(Node):

    def __init__(self):
        super().__init__('biped_controller')

        # Referencia deseada
        self.q_ref = 40.0

        # Ganancia proporcional
        self.Kp = 15.0
        #Ganancia integral
        self.Ki = 2.0
        self.Kd = 0.05
        self.integral = 0.0
        self.dt = 0.1
        self.previous_q = None

        # Suscriptor: recibe el ángulo actual
        self.subscription = self.create_subscription(
            Float64,
            '/joint_angle',
            self.angle_callback,
            10
        )

        # Publicador: publica la acción de control
        self.publisher = self.create_publisher(
            Float64,
            '/control_effort',
            10
        )

    def angle_callback(self, msg):

        # Ángulo actual
        q = msg.data

        # Error
        error = self.q_ref - q
        #control proporcional

        u_p = self.Kp * error

        # accion derivativa

        if self.previous_q is None:
            derivative = 0.0
        else:
            derivative = -(q - self.previous_q) / self.dt

        u_d = self.Kd * derivative

        self.previous_q = q

        # Control provisional
        integral_candidate = ( self.integral + error * self.dt )

        u_candidate = u_p + self.Ki * integral_candidate + u_d

        u_max = 100.0

        #Anti windup
        if not((u_candidate >= u_max and error > 0) or
              (u_candidate <= -u_max and error < 0)):
              self.integral = integral_candidate

        # Recalcular el control después de actualizar el integral
        u = u_p + self.Ki * self.integral + u_d

        # 6. Saturacion
        u = max(-u_max, min(u_max, u))
 
        # Crear mensaje
        control_msg = Float64()
        control_msg.data = u

        # Publicar control
        self.publisher.publish(control_msg)

        self.get_logger().info(
            f'q: {q:.2f}° | '
            f'error: {error:.2f}° | '
            f'P: {u_p:.2f} | '
            f'I: {self.Ki * self.integral:.2f} | '
            f'D: {u_d:.2f} | '
            f'control: {u:.2f}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = BipedController()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
