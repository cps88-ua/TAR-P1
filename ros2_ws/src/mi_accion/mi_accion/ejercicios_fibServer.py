import time
import math

import rclpy
from rclpy.action import ActionServer
from rclpy.node import Node

from interfaz.action import EjFibonacci


class EjFibonacciActionServer(Node):

    def __init__(self):
        super().__init__('ejercicios_fib_server')
        self._action_server = ActionServer(
            self,
            EjFibonacci,
            'ej_fibonacci',
            self.execute_callback
        )

    def execute_callback(self, goal_handle):
        self.get_logger().info('Executing EjFibonacci goal...')

        # Secuencia inicial de Fibonacci
        secuencia = [0, 1]

        # Crear mensaje de feedback
        feedback_msg = EjFibonacci.Feedback()

        # Si el orden es 0 o 1, ajustamos el resultado
        if goal_handle.request.orden <= 1:
            secuencia = [0]
        elif goal_handle.request.orden == 2:
            secuencia = [0, 1]
        else:
            for i in range(1, goal_handle.request.orden - 1):
                secuencia.append(secuencia[i] + secuencia[i - 1])

                # Media de la secuencia actual
                media = sum(secuencia) / len(secuencia)

                # Raíz cuadrada de la media
                feedback_msg.feedback = math.sqrt(media)

                self.get_logger().info(
                    f'Feedback (sqrt(media)): {feedback_msg.feedback}'
                )

                goal_handle.publish_feedback(feedback_msg)
                time.sleep(1)

        goal_handle.succeed()

        result = EjFibonacci.Result()
        result.secuencia_final = secuencia
        return result


def main(args=None):
    rclpy.init(args=args)

    action_server = EjFibonacciActionServer()

    rclpy.spin(action_server)

    action_server.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
