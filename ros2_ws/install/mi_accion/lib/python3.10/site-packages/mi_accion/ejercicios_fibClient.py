import sys
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from std_msgs.msg import String

# Importamos la acción modificada
from interfaz.action import EjFibonacci

class EjFibonacciClient(Node):

    def __init__(self):
        super().__init__('ejercicios_fib_client')
        
        # 1. Cliente de la acción
        self._action_client = ActionClient(self, EjFibonacci, 'ej_fibonacci')
        
        # 2. Publicador para el topic de estado
        self.publisher_ = self.create_publisher(String, '/estado_accion', 10)
        
        # 3. Timer que publica a 1 Hz (1 vez por segundo)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.accion_en_proceso = False

    def timer_callback(self):
        # Solo publica si la acción se está ejecutando
        if self.accion_en_proceso:
            msg = String()
            msg.data = 'en proceso'
            self.publisher_.publish(msg)
            # Imprimimos también por pantalla para que lo veas claro en tu terminal
            self.get_logger().info('Publicando en /estado_accion: "en proceso"')

    def send_goal(self, order):
        goal_msg = EjFibonacci.Goal()
        goal_msg.orden = order

        self._action_client.wait_for_server()
        
        # La acción comienza
        self.accion_en_proceso = True

        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg, feedback_callback=self.feedback_callback)

        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rechazado :(')
            self.accion_en_proceso = False
            return

        self.get_logger().info('Goal aceptado :)')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'RESULTADO FINAL OBTENIDO: {result.secuencia_final}')
        
        # La acción termina
        self.accion_en_proceso = False
        rclpy.shutdown()

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f'Feedback recibido (Raiz Media): {feedback.raiz_media:.4f}')

def main(args=None):
    rclpy.init(args=args)

    # Leemos el argumento de la terminal (por defecto 7)
    orden = 7
    if len(sys.argv) > 1:
        try:
            orden = int(sys.argv[1])
        except ValueError:
            print("Valor no válido, usando 7")

    action_client = EjFibonacciClient()
    action_client.send_goal(orden)

    rclpy.spin(action_client)

if __name__ == '__main__':
    main()
