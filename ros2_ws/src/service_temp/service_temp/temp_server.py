import rclpy
from rclpy.node import Node

from interfaz_temp.srv import ConvertTemp


class TempServer(Node):

    def __init__(self):
        super().__init__('temp_server')
        self.srv = self.create_service(
            ConvertTemp,
            'convert_temp',
            self.convert_callback
        )

    def convert_callback(self, request, response):
        temp = request.input_temp
        conv = request.conversion_type

        if conv == 'Cel_to_Far':
            response.converted_temp = (temp * 9.0 / 5.0) + 32.0
        elif conv == 'Far_to_Cel':
            response.converted_temp = (temp - 32.0) * 5.0 / 9.0
        else:
            self.get_logger().info('Tipo de conversión no válido')
            response.converted_temp = 0.0

        self.get_logger().info(
            f'Petición recibida: {temp} ({conv}) -> {response.converted_temp}'
        )

        return response


def main(args=None):
    rclpy.init(args=args)
    node = TempServer()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
