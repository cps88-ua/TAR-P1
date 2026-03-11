#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

from interfaz.msg import P2pkgMensaje
from geometry_msgs.msg import Pose


class P2Publisher(Node):
    def __init__(self):
        super().__init__('p2_publisher')
        self.pub = self.create_publisher(P2pkgMensaje, '/p2topic', 10)
        self.timer = self.create_timer(1.0, self.tick)
        self.i = 0

    def tick(self):
        msg = P2pkgMensaje()
        msg.numero = self.i

        # Pose: position + orientation
        msg.posicion = Pose()
        msg.posicion.position.x = float(self.i)
        msg.posicion.position.y = float(self.i) * 2.0
        msg.posicion.position.z = 0.0
        msg.posicion.orientation.w = 1.0  # identidad

        msg.fecha = self.get_clock().now().to_msg().__str__()  # simple, texto

        self.pub.publish(msg)
        self.get_logger().info(
            f'Published: numero={msg.numero}, '
            f'pos=({msg.posicion.position.x},{msg.posicion.position.y},{msg.posicion.position.z}), '
            f'fecha={msg.fecha}'
        )

        self.i += 1


def main():
    rclpy.init()
    node = P2Publisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
