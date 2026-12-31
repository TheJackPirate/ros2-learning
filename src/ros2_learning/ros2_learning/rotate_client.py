from __future__ import annotations

import math
from typing import Any

import rclpy
from rclpy.action import ActionClient
from rclpy.duration import Duration
from rclpy.node import Node
from turtlesim.action import RotateAbsolute


class RotateClient(Node):
    def __init__(self) -> None:
        super().__init__('rotate_client')
        self.client = ActionClient(self, RotateAbsolute, '/turtle1/rotate_absolute')

    def wait_for_server(self, timeout_sec: float = 5.0) -> bool:
        deadline = self.get_clock().now() + Duration(seconds=timeout_sec)
        while not self.client.server_is_ready() and self.get_clock().now() < deadline:
            rclpy.spin_once(self, timeout_sec=0.1)
        return self.client.server_is_ready()

    def send(self, theta: float) -> bool:
        if not self.wait_for_server():
            self.get_logger().error('action server not available')
            return False
        goal = RotateAbsolute.Goal()
        goal.theta = theta
        future = self.client.send_goal_async(goal, feedback_callback=self.on_feedback)
        rclpy.spin_until_future_complete(self, future)
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('goal rejected')
            return False
        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)
        result = result_future.result().result
        self.get_logger().info(f'done, delta={result.delta:.3f} rad')
        return True

    def on_feedback(self, feedback_msg: Any) -> None:
        self.get_logger().info(f'remaining={feedback_msg.feedback.remaining:.3f} rad')


def main(args: list[str] | None = None) -> None:
    rclpy.init(args=args)
    node = RotateClient()
    try:
        node.send(math.pi / 2)
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
