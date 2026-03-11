import time
import math
import rclpy
from rclpy.action import ActionServer
from rclpy.node import Node

# Importamos la nueva acción que acabas de crear
from interfaz.action import EjFibonacci

class EjFibonacciActionServer(Node):

    def __init__(self):
        super().__init__('ejercicios_fib_server')
        # Usamos la nueva interfaz EjFibonacci
        self._action_server = ActionServer(
            self,
            EjFibonacci,
            'ej_fibonacci',
            self.execute_callback)

    def execute_callback(self, goal_handle):
        self.get_logger().info('Ejecutando goal modificado...')

        feedback_msg = EjFibonacci.Feedback()
        # Inicializamos la secuencia igual que en Fibonacci normal
        secuencia_actual = [0, 1]

        for i in range(1, goal_handle.request.orden):
            secuencia_actual.append(secuencia_actual[i] + secuencia_actual[i-1])
            
            # --- LA NUEVA LÓGICA DEL FEEDBACK ---
            # 1. Calculamos la media de la secuencia actual
            media = sum(secuencia_actual) / len(secuencia_actual)
            # 2. Calculamos la raíz cuadrada de esa media
            raiz = math.sqrt(media)
            
            # Asignamos el float64 al feedback
            feedback_msg.raiz_media = float(raiz)
            
            self.get_logger().info(f'Feedback (Raíz de la media): {feedback_msg.raiz_media:.4f}')
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1)

        goal_handle.succeed()

        result = EjFibonacci.Result()
        result.secuencia_final = secuencia_actual
        return result

def main(args=None):
    rclpy.init(args=args)
    ej_fibonacci_action_server = EjFibonacciActionServer()
    rclpy.spin(ej_fibonacci_action_server)

if __name__ == '__main__':
    main()
