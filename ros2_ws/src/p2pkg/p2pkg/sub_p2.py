#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

from interfaz.msg import P2pkgMensaje


class P2Subscriber(Node):
    def __init__(self):
        super().__init__('p2_subscriber')
        self.sub = self.create_subscription(
            P2pkgMensaje,
            '/p2topic',
            self.cb,
            10
        )

    def cb(self, msg: P2pkgMensaje):
        self.get_logger().info(
            f'Received: numero={msg.numero}, '
            f'pos=({msg.posicion.position.x},{msg.posicion.position.y},{msg.posicion.position.z}), '
            f'fecha={msg.fecha}'
        )


def main():
    rclpy.init()
    node = P2Subscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
