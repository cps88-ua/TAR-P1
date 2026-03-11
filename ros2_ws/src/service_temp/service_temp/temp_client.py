import sys

import rclpy
from rclpy.node import Node

from interfaz_temp.srv import ConvertTemp


class TempClient(Node):

    def __init__(self):
        super().__init__('temp_client')
        self.cli = self.create_client(ConvertTemp, 'convert_temp')

        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Esperando al servicio...')

        self.req = ConvertTemp.Request()

    def send_request(self, input_temp, conversion_type):
        self.req.input_temp = input_temp
        self.req.conversion_type = conversion_type
        return self.cli.call_async(self.req)


def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) != 3:
        print('Uso: ros2 run service_temp client <temperatura> <Cel_to_Far|Far_to_Cel>')
        return

    temp = float(sys.argv[1])
    conv = sys.argv[2]

    client = TempClient()
    future = client.send_request(temp, conv)
    rclpy.spin_until_future_complete(client, future)

    if future.result() is not None:
        response = future.result()
        client.get_logger().info(
            f'Resultado: {temp} ({conv}) -> {response.converted_temp}'
        )
    else:
        client.get_logger().error('Error al llamar al servicio')

    client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

