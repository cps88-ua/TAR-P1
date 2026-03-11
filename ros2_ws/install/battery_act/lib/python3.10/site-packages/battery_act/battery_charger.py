import time

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.node import Node

from interfaz.action import Battery


class BatteryCharger(Node):

    def __init__(self):
        super().__init__('battery_charger')

        self._action_server = ActionServer(
            self,
            Battery,
            'battery_status',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback
        )

    def goal_callback(self, goal_request):
        self.get_logger().info(f'Received goal: target_percentage={goal_request.target_percentage}')
        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        self.get_logger().info('Received cancel request')
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):
        self.get_logger().info('Executing battery discharge simulation...')

        current_battery = 100
        target = goal_handle.request.target_percentage

        feedback_msg = Battery.Feedback()

        while current_battery > target:
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                result = Battery.Result()
                result.warning = 'Acción cancelada.'
                self.get_logger().info('Goal canceled')
                return result

            feedback_msg.current_percentage = current_battery
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(f'Feedback: batería actual = {current_battery}%')

            time.sleep(1)
            current_battery -= 5

        goal_handle.succeed()

        result = Battery.Result()
        result.warning = 'Batería Baja, por favor cargue el robot!'
        self.get_logger().info('Goal succeeded')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = BatteryCharger()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
