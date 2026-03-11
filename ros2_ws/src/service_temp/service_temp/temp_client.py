import sys
import rclpy
from rclpy.node import Node
from interfaz.srv import ConversionTemp

class TempClient(Node):
    def __init__(self):
        super().__init__('temp_client')
        self.cli = self.create_client(ConversionTemp, 'convertir_temp')
        
        # Espera hasta que el servidor esté activo
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servicio no disponible, esperando...')
        
        self.req = ConversionTemp.Request()

    def send_request(self, temp, conv_type):
        self.req.input_temp = float(temp)
        self.req.conversion_type = conv_type
        
        # Llamada asíncrona
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)
    
    # Verificamos que el usuario introduzca los datos por terminal
    if len(sys.argv) != 3:
        print("Uso incorrecto. Debe ser: ros2 run service_temp client <temperatura> <Cel_to_Far | Far_to_Cel>")
        print("Ejemplo: ros2 run service_temp client 25.0 Cel_to_Far")
        return

    client = TempClient()
    
    # Enviamos la petición con los argumentos de la terminal
    temperatura = sys.argv[1]
    tipo_conversion = sys.argv[2]
    
    response = client.send_request(temperatura, tipo_conversion)
    
    client.get_logger().info(f'RESULTADO: {temperatura} convertido es {response.converted_temp:.2f}')
    
    client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()