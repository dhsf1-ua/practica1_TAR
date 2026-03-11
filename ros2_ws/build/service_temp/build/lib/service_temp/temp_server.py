import rclpy
from rclpy.node import Node
from interfaz.srv import ConversionTemp

class TempServer(Node):
    def __init__(self):
        super().__init__('temp_server')
        # Creamos el servicio
        self.srv = self.create_service(ConversionTemp, 'convertir_temp', self.convert_callback)
        self.get_logger().info('Servidor de temperatura listo. Esperando peticiones...')

    def convert_callback(self, request, response):
        temp = request.input_temp
        tipo = request.conversion_type

        if tipo == 'Cel_to_Far':
            response.converted_temp = (temp * 9.0/5.0) + 32.0
            self.get_logger().info(f'Recibido: {temp} Celsius -> Convirtiendo a Fahrenheit')
        
        elif tipo == 'Far_to_Cel':
            response.converted_temp = (temp - 32.0) * 5.0/9.0
            self.get_logger().info(f'Recibido: {temp} Fahrenheit -> Convirtiendo a Celsius')
        
        else:
            self.get_logger().warn('Tipo de conversion no valido. Usa Cel_to_Far o Far_to_Cel')
            response.converted_temp = 0.0
            
        return response

def main(args=None):
    rclpy.init(args=args)
    node = TempServer()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()