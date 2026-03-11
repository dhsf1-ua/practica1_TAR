import sys
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from interfaz.action import Battery

class BatteryClient(Node):
    def __init__(self):
        super().__init__('battery_client')
        self._action_client = ActionClient(self, Battery, 'simulador_bateria')

    def send_goal(self, target):
        goal_msg = Battery.Goal()
        goal_msg.target_percentage = target

        self._action_client.wait_for_server()
        self.get_logger().info(f'Enviando objetivo: parar al {target}%')

        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg, feedback_callback=self.feedback_callback)

        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rechazado.')
            return

        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'--- RESULTADO RECIBIDO: {result.warning} ---')
        rclpy.shutdown()

    def feedback_callback(self, feedback_msg):
        porcentaje = feedback_msg.feedback.current_percentage
        self.get_logger().info(f'Feedback recibido -> Batería al {porcentaje}%')

def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) < 2:
        print("Error. Debes indicar el % de batería objetivo.")
        print("Ejemplo: ros2 run battery_act battery_client 20")
        return

    target_pct = int(sys.argv[1])
    client = BatteryClient()
    client.send_goal(target_pct)
    rclpy.spin(client)

if __name__ == '__main__':
    main()