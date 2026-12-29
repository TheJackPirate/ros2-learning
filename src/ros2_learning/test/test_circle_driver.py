from __future__ import annotations

from geometry_msgs.msg import Twist
import rclpy

from ros2_learning.circle_driver import CircleDriver


def test_tick_publishes_circle_command(monkeypatch) -> None:
    rclpy.init()
    node = CircleDriver()
    try:
        published: list[Twist] = []
        monkeypatch.setattr(node.pub, 'publish', published.append)
        node.tick()
        assert len(published) == 1
        assert published[0].linear.x == 2.0
        assert published[0].angular.z == 1.0
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
