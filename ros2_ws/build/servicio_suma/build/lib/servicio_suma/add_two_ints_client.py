#!/usr/bin/env python3
import sys
from interfaz_servicio_suma.srv import AddTwoInts
import rclpy
from rclpy.node import Node

class MinimalClientAsync(Node):

    def __init__(self):
        super().__init__('minimal_client_async')
        self.cli = self.create_client(AddTwoInts, 'multi_suma')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servicio no disponible, esperando...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b, c, d, e):
        self.req.a = int(a)
        self.req.b = int(b)
        self.req.c = int(c)
        self.req.d = int(d)
        self.req.e = int(e)
        return self.cli.call_async(self.req)

def main(args=None):
    rclpy.init(args=args)

    # Necesitamos 5 argumentos + el nombre del script = 6
    if len(sys.argv) != 6:
        print("USO: ros2 run servicio_suma add_two_ints_client.py A B C D E")
        return

    minimal_client = MinimalClientAsync()
    future = minimal_client.send_request(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])

    rclpy.spin_until_future_complete(minimal_client, future)
    response = future.result()

    minimal_client.get_logger().info(f'Resultado recibido: {response.sum}')
    minimal_client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
