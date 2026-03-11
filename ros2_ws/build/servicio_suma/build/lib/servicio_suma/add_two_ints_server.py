from interfaz_servicio_suma.srv import AddTwoInts

import rclpy
from rclpy.node import Node


class MinimalService(Node):

    def __init__(self):
        super().__init__('minimal_service')
        self.srv = self.create_service(AddTwoInts, 'multi_suma', self.suma_callback)


    def suma_callback(self, request, response):
        if request.e == 0:
            self.get_logger().error('Division por cero, devolviendo 0')
            response.sum = 0.0
        else:
            calculo = (request.a + request.b) - (request.c * request.d) / request.e
            response.sum = float(calculo)

        self.get_logger().info(f'Peticion: {request.a} + {request.b} - {request.c} * {request.d} / {request.e}')
        self.get_logger().info(f'Resultado enviado: {response.sum}')

        return response

def main():
    rclpy.init()

    minimal_service = MinimalService()

    rclpy.spin(minimal_service)

    rclpy.shutdown()


if __name__ == '__main__':
    main()
