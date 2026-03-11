#!/usr/bin/env python3
import sys
import rclpy
from rclpy.node import Node
from interfaz.msg import P2pkgMensaje
from datetime import datetime
from random import random

class NodoPub(Node):
    def __init__(self, numero):
        super().__init__('nodopub_ejercicio2')
        self.publisher_ = self.create_publisher(P2pkgMensaje, '/topic_ejercicio2', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.numero = numero

    def timer_callback(self):
        msg = P2pkgMensaje()
        msg.numero = self.numero
        msg.fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Valores aleatorios para la posición
        msg.posicion.position.x = random()
        msg.posicion.orientation.w = random()
        
        self.publisher_.publish(msg)
        self.get_logger().info(f"Enviado -> Fecha: {msg.fecha}, Num: {msg.numero}, PosX: {msg.posicion.position.x:.2f}, OriW: {msg.posicion.orientation.w:.2f}")

def main(args=None):
    rclpy.init(args=args)
    
    # Asignar 5 por defecto, o el argumento si se proporciona
    numero = 5
    if len(sys.argv) > 1:
        try:
            numero = int(sys.argv[1])
        except ValueError:
            print("Argumento inválido. Usando 5 por defecto.")
            
    nodo = NodoPub(numero)
    rclpy.spin(nodo)
    nodo.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
