import time
import rclpy
from rclpy.action import ActionServer, CancelResponse
from rclpy.node import Node
from interfaz.action import Battery

class BatteryCharger(Node):
    def __init__(self):
        super().__init__('battery_charger')
        self._action_server = ActionServer(
            self,
            Battery,
            'simulador_bateria',
            execute_callback=self.execute_callback,
            cancel_callback=self.cancel_callback) # <--- Permitimos cancelar

    def cancel_callback(self, cancel_request):
        self.get_logger().info('¡PETICIÓN DE CANCELACIÓN RECIBIDA!')
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):
        target = goal_handle.request.target_percentage
        self.get_logger().info(f'Iniciando descarga. Avisar al {target}%')

        feedback_msg = Battery.Feedback()
        bateria_actual = 100

        while bateria_actual > target:
            # Comprobamos si el cliente ha pedido cancelar
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Simulación CANCELADA.')
                return Battery.Result(warning='Cancelado por el usuario')

            bateria_actual -= 5
            feedback_msg.current_percentage = bateria_actual
            
            self.get_logger().info(f'Nivel de Batería: {bateria_actual}%')
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1.0) # Espera 1 segundo

        # Si termina de forma natural
        goal_handle.succeed()
        result = Battery.Result()
        result.warning = 'Batería Baja, por favor cargue el robot!'
        self.get_logger().info('Enviando Result al cliente.')
        
        return result

def main(args=None):
    rclpy.init(args=args)
    node = BatteryCharger()
    rclpy.spin(node)

if __name__ == '__main__':
    main()