#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from interfaz.msg import P2pkgMensaje

class NodoSub(Node):
    def __init__(self):
        super().__init__('nodosub_ejercicio2')
        self.subscription = self.create_subscription(
            P2pkgMensaje, '/topic_ejercicio2', self.listener_callback, 10)

    def listener_callback(self, msg):
        self.get_logger().info(f"Recibido -> Fecha: {msg.fecha}, Num: {msg.numero}, PosX: {msg.posicion.position.x:.2f}, OriW: {msg.posicion.orientation.w:.2f}")

def main(args=None):
    rclpy.init(args=args)
    nodo = NodoSub()
    rclpy.spin(nodo)
    nodo.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
