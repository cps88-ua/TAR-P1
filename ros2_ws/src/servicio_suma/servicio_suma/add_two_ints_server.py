from interfaz_servicio_suma.srv import AddTwoInts

import rclpy
from rclpy.node import Node


class MinimalService(Node):

    def __init__(self):
        super().__init__('minimal_service')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        if request.e == 0:
            self.get_logger().error('Division by zero detected')
            response.result = 0.0
        else:
            response.result = float(request.a + request.b) - \
                              (float(request.c) * float(request.d) / float(request.e))

        self.get_logger().info(
            f'Incoming request: a={request.a}, b={request.b}, '
            f'c={request.c}, d={request.d}, e={request.e}'
        )

        return response


def main():
    rclpy.init()

    minimal_service = MinimalService()

    rclpy.spin(minimal_service)

    rclpy.shutdown()


if __name__ == '__main__':
    main()
