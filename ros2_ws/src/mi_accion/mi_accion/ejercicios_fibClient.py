import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from std_msgs.msg import String

from interfaz.action import EjFibonacci


class EjFibonacciActionClient(Node):

    def __init__(self):
        super().__init__('ejercicios_fib_client')

        self._action_client = ActionClient(self, EjFibonacci, 'ej_fibonacci')
        self.estado_pub = self.create_publisher(String, '/estado_accion', 10)

        self.declare_parameter('orden', 10)
        self.orden = self.get_parameter('orden').value

        self.timer = None
        self.goal_finished = False

    def send_goal(self):
        goal_msg = EjFibonacci.Goal()
        goal_msg.orden = self.orden

        self._action_client.wait_for_server()

        self.timer = self.create_timer(0.5, self.publicar_estado)

        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        )
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def publicar_estado(self):
        if not self.goal_finished:
            msg = String()
            msg.data = 'en proceso'
            self.estado_pub.publish(msg)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            self.goal_finished = True
            if self.timer:
                self.timer.cancel()
            return

        self.get_logger().info('Goal accepted :)')

        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.goal_finished = True

        if self.timer:
            self.timer.cancel()

        self.get_logger().info(f'Result: {result.secuencia_final}')
        rclpy.shutdown()

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f'Received feedback: {feedback.feedback}')


def main(args=None):
    rclpy.init(args=args)

    action_client = EjFibonacciActionClient()
    action_client.send_goal()

    rclpy.spin(action_client)


if __name__ == '__main__':
    main()
